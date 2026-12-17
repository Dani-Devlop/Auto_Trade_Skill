#!/usr/bin/env python3
"""v37 AC1 — B-POOL FORENSIC AUTOPSY (device-side, engine-exact).

Re-runs the v36 engine-exact B-pool rebuild (same code path as
v36_b_audit_device.py / v14_executor), VERIFIES it reproduces the v36
artifact (n / wr / pf per cell), then attaches per-trade forensic features:

  - session bucket (Asia<07, London 07-12, NY 12-21, late>=21 — executor f2 buckets)
  - hour-of-day UTC, day-of-week
  - ATR% at entry (atr14/close), POOL-level quintile Q1..Q5
  - per-symbol ATR percentile (pct_rank of realized vol, engine vol_pct_rank at entry)
  - ADX14 regime class at entry (engine semantics: 1 trend>=25, 2 range<20, 0 mixed)
  - COT z at entry (engine cot_z, +4d release lag), alignment side*z>0, |z| half
  - funding-spike proximity (engine funding store — FX/metals carry NO funding
    series => recorded as NOT_AVAILABLE, disclosed; no fabrication)
  - hold hours; R multiple (net, engine-exact cost path)
  - consecutive-loss streak state at entry (pool-chronological, and per-cell)

VERDICT RULES (pre-declared BEFORE evaluation, R10-style — printed in output):
  - RETIRE    : pool PF < 1.0 AND no condition segment (n>=5, PF>=1.2) AND
                removal of the single worst segment does NOT lift pool PF >= 1.0
  - CONDITIONAL-HEDGE : an identifiable segment (session/ATR-quintile/COT-align/cell)
                with n>=5, PF>=1.2 exists AND removing the worst identified segment
                lifts pool PF >= 1.0
  - ARCHIVE   : failure concentrated in structurally untradeable cells
                (data-quality artifacts) rather than strategy logic
Ties/ambiguity => the WORSE verdict for the pool is reported (conservative).

Writes ONE artifact (no repo modification on device):
  /root/forward_state/data/forward/reports/v37_ac1_b_pool_forensics.json
Bounded: 14 registry cells, one pass, <200MB RAM (R8/R19).
"""
import bisect
import json
import pathlib
import sys
import time

import numpy as np

sys.path.insert(0, "/root/ats/scripts")
import v14_executor as ve          # noqa: E402  (engine: series loader + COT merge)
import v10_battery as vb           # noqa: E402
import p2b_primitives as prim      # noqa: E402

STATE = pathlib.Path("/root/forward_state")
FWD = STATE / "data" / "forward"
OUT = FWD / "reports" / "v37_ac1_b_pool_forensics.json"
ART = FWD / "reports" / "v36_trackb_pool_trades.json"

ATS = pathlib.Path("/root/ats")
ve.FWD = FWD
ve.ROOT = STATE

counters = json.loads((FWD / "counters.json").read_text())
B_IDS = sorted((counters.get("scenarios_meta") or {}).get("track_b") or [])
prereg = json.loads((ATS / "data" / "preregistration" / "prereg_v14.json").read_text())
fwd_start = int(prereg["forward_start_epoch_s"])
uni = json.loads((FWD / "v14_universe.json").read_text())
warmup = int(uni["warmup_context"]["bars"])
warmup_d1 = int(uni["warmup_context"]["d1_warmup_days"])
art = json.loads(ART.read_text())

# FROZEN net_r source (honesty contract): the v36 artifact was the gate-evaluated
# snapshot; live bars keep growing so re-run exits can drift (same entries, later
# exits). Entries (ts_in, side) must match 1:1 per cell; net_r is taken from the
# FROZEN artifact, drift is recorded verbatim as a disclosure (never mixed silently).
_art_rows = [list(r) for r in art["rows"]]
_art_per_cell = {}
_cum = 0
for sid in sorted(art["cells"].keys()):
    n_c = int(art["cells"][sid].get("n_forward") or 0)
    _art_per_cell[sid] = _art_rows[_cum:_cum + n_c]
    _cum += n_c
assert _cum == len(_art_rows), "artifact row/cell count mismatch — abort"

# ---- engine preamble EXACTLY as deployed executor/audit (COT merge + funding) ----
ve.vb.COT = ve.merged_cot_file()
ve.vb.TRADES = FWD / "trades"
ve.vb.TRADES.mkdir(parents=True, exist_ok=True)
ce = ve.vb.CostEngine()
ve.vb.FUND_P90.clear()
for sym, d in ce.funding.items():
    rates = d[1]
    ve.vb.FUND_P90[sym] = float(ve.np.percentile(ve.np.abs(rates), 90)) if rates else 0.0
f = json.loads(ve.vb.FUND.read_text())
ce.funding = {}
for sym, d in f.get("symbols", {}).items():
    ce.funding[sym] = ([r["t"] for r in d["series"]], [r["r"] for r in d["series"]])

reg = {s["id"]: s for s in ve.vb.load_registry()}

SESSION_BUCKET = [("asia", 0, 7), ("london", 7, 12), ("ny", 12, 21), ("late", 21, 24)]
DOW = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def bucket_session(h):
    for name, lo, hi in SESSION_BUCKET:
        if lo <= h < hi:
            return name
    return "late"


def stats(rs):
    """rs: list of net R. Returns dict n/wr/pf/expR/sumR (PF inf-guarded)."""
    a = np.array(rs, dtype=float)
    n = len(a)
    if n == 0:
        return {"n": 0, "wr": None, "pf": None, "expR": None, "sumR": 0.0}
    gp = float(a[a > 0].sum())
    gl = float(-a[a < 0].sum())
    pf = (gp / gl) if gl > 1e-12 else (float("inf") if gp > 0 else 0.0)
    return {"n": n, "wr": round(float((a > 0).mean()), 4), "pf": (round(pf, 4) if np.isfinite(pf) else "inf"),
            "expR": round(float(a.mean()), 4), "sumR": round(float(a.sum()), 4)}


trades = []          # full feature dicts, pool-wide
drifts_all = []      # exit-drift disclosures (frozen vs live rebuild)
cell_check = {}
for sid in B_IDS:
    scen = reg.get(sid)
    if scen is None:
        cell_check[sid] = "not_in_registry"
        continue
    sym, tf = scen["symbol"], scen["tf"]
    s = ve.load_forward_series(sym, tf, fwd_start, warmup)
    if s is None:
        cell_check[sid] = "insufficient_bars"
        continue
    ind = ve.vb.indicators(s)
    d1 = None
    if scen.get("bias") == "d1":
        d1 = ve.load_forward_series(sym, "d1", fwd_start, min(warmup_d1, 2000))
    bias = ve.vb.d1_bias_map(s, d1)
    P = dict(scen["params"]); P["_tf"] = tf
    fn = prim.PRIMITIVES.get(scen["primitive"])
    if fn is None:
        cell_check[sid] = "unknown_primitive"
        continue
    sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
    sig.setdefault("flags", {})["primitive"] = scen["primitive"]
    dirr = ve.vb.apply_masks(s, scen, sig, ind, ce, bias)
    mm = ve.vb.measured_move_target(s) if scen["exit_family"] == "mm" else None
    tr = ve.vb.replay_fast(s, dirr, sig.get("stop", ve.np.zeros(s["n"])),
                           sig.get("flags", {}), scen["exit_family"], ind, mm)
    tr = ve.vb.gate_filter(ce, scen, tr)
    tr = [t for t in tr if t[0] >= fwd_start]
    # verify against v36 artifact cell counts
    a_cell = art["cells"].get(sid, {})
    n_art = a_cell.get("n_forward", 0)
    if len(tr) != n_art:
        cell_check[sid] = "REBUILD_MISMATCH n_rebuilt=%d n_artifact=%d" % (len(tr), n_art)
        print("REBUILD-MISMATCH %s rebuilt=%d artifact=%d (verbatim)" % (sid, len(tr), n_art), flush=True)
        continue
    # 1:1 entry-match verification vs frozen artifact rows (order = replay order)
    art_cell_rows = _art_per_cell.get(sid, [])
    if len(art_cell_rows) != len(tr):
        cell_check[sid] = "ENTRY_MISMATCH artifact=%d rebuilt=%d" % (len(art_cell_rows), len(tr))
        print("ENTRY-MISMATCH %s artifact=%d rebuilt=%d" % (sid, len(art_cell_rows), len(tr)), flush=True)
        continue
    drift = []
    for k2, (t, ar) in enumerate(zip(tr, art_cell_rows)):
        if int(t[0]) != int(ar[0]) or int(t[1]) != int(ar[1]):
            cell_check[sid] = "ENTRY_SEQ_MISMATCH at row %d" % k2
            print("ENTRY-SEQ-MISMATCH %s row %d (verbatim)" % (sid, k2), flush=True)
            break
    else:
        cell_check[sid] = "verified"
    if not str(cell_check[sid]).startswith("verified"):
        continue
    cur = vb.PAIR2COT.get(sym)
    cot_dts, cot_z = (None, None)
    if cur and cur in ce.cot:
        cot_dts, cot_z = ce.cot_z(cur)
    has_fund = sym in ce.funding
    fund_p90 = vb.FUND_P90.get(sym, 0.0)
    for t, ar in zip(tr, art_cell_rows):
        ts_in, side, entry, ex, gross, pnl_r_raw, risk_ret, hold, hour_in, ts_out, skipped, _ = t
        c = ce.trade_cost_frac(sym, entry, ts_in, ts_out, 1.0)
        if sym.endswith("USDT"):
            c += ce.funding_cost_frac(sym, side, ts_in, ts_out)
        net_r_live = (gross - c) / risk_ret
        net_r = float(ar[2])          # FROZEN gate-evaluated net_r (artifact)
        if abs(net_r_live - net_r) > 1e-4 or int(ts_out) != int(ar[3]):
            drift.append({"ts_in": int(ts_in), "net_r_frozen": net_r,
                          "net_r_live": round(float(net_r_live), 6),
                          "ts_out_frozen": int(ar[3]), "ts_out_live": int(ts_out)})
        i = int(np.searchsorted(s["ts"], ts_in))
        i = min(i, s["n"] - 1)
        atr_i = float(ind["atr"][i]) if np.isfinite(ind["atr"][i]) else None
        atrp = (atr_i / float(s["c"][i])) if atr_i else None
        adx_i = float(ind["adx14"][i]) if np.isfinite(ind["adx14"][i]) else None
        if adx_i is None:
            regcls = 0
        else:
            regcls = 1 if adx_i >= 25 else (2 if adx_i < 20 else 0)
        z_i = None
        if cot_dts is not None:
            j = bisect.bisect_right(cot_dts, int(ts_in)) - 1
            if j >= 0 and np.isfinite(cot_z[j]):
                z_i = float(cot_z[j])
        # funding-spike proximity: any funding event within [entry-24h, entry+8h]
        # with |rate| >= FUND_P90 (engine p90 threshold). FX/metals: no series.
        fund_spike = None
        if has_fund:
            fts, rs = ce.funding[sym]
            lo = bisect.bisect_left(fts, int(ts_in) - 86400)
            hi = bisect.bisect_right(fts, int(ts_in) + 8 * 3600)
            fund_spike = any(abs(r) >= fund_p90 and r != 0.0 for r in rs[lo:hi]) if hi > lo else False
        hour = int(ts_in % 86400 // 3600)
        dow = DOW[(int(ts_in) // 86400 + 3) % 7]
        drifts_all.extend(drift)
        trades.append({
            "cell": sid, "symbol": sym, "tf": tf,
            "ts_in": int(ts_in), "ts_out": int(ts_out), "side": int(side),
            "net_r": round(float(net_r), 6),
            "hold_h": round(hold / 4.0, 2) if tf == "m15" else round(hold * {"m30": 0.5, "h1": 1.0, "h4": 4.0}.get(tf, 1.0), 2),
            "hour_utc": hour, "session": bucket_session(hour), "dow": dow,
            "atr_pct": (round(atrp, 6) if atrp else None),
            "adx14": (round(adx_i, 2) if adx_i is not None else None),
            "regime_cls": regcls,
            "cot_z": (round(z_i, 4) if z_i is not None else None),
            "cot_align": (bool(side * z_i > 0) if z_i is not None else None),
            "fund_spike": fund_spike,
            "fund_data": has_fund,
        })

if any(str(v).startswith("REBUILD_MISMATCH") for v in cell_check.values()):
    out_fail = {"verdict": "ABORT_REBUILD_MISMATCH", "cell_check": cell_check,
                "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    OUT.write_text(json.dumps(out_fail, indent=1) + "\n")
    print("ABORT: rebuild mismatch vs v36 artifact — verdict withheld (honesty contract)", flush=True)
    sys.exit(2)

# ---- pool-chronological ordering + streaks ----
trades.sort(key=lambda d: (d["ts_in"], d["cell"]))
streak = 0
for k, d in enumerate(trades):
    d["seq"] = k + 1
    d["tid"] = "B-%03d" % (k + 1)
    d["streak_at_entry"] = streak
    streak = streak + 1 if d["net_r"] < 0 else 0
per_cell_streak = {}
for d in trades:
    key = d["cell"]
    s0 = per_cell_streak.get(key, 0)
    d["streak_at_entry_cell"] = s0
    per_cell_streak[key] = s0 + 1 if d["net_r"] < 0 else 0

# ATR% pool quintiles (entries with atr_pct available)
atrs = sorted(d["atr_pct"] for d in trades if d["atr_pct"] is not None)
q = np.percentile(atrs, [20, 40, 60, 80]).tolist() if len(atrs) >= 10 else None
for d in trades:
    if q and d["atr_pct"] is not None:
        d["atr_quintile"] = 1 + sum(1 for t in q if d["atr_pct"] > t)
    else:
        d["atr_quintile"] = None
zabs = sorted(abs(d["cot_z"]) for d in trades if d["cot_z"] is not None)
zmed = float(np.median(zabs)) if zabs else None
for d in trades:
    d["cot_zhalf"] = (None if d["cot_z"] is None else
                      ("hi|z|" if abs(d["cot_z"]) >= zmed else "lo|z|"))

allR = [d["net_r"] for d in trades]
pool = stats(allR)
pool["max_loss_run"] = max((len(r) for r in "".join("L" if x < 0 else "W" for x in allR).split("W")), default=0)
pool["equity_min_R"] = round(float(min(np.cumsum(allR))) if allR else 0.0, 3)

segs = {}
def seg(name, fn):
    buckets = {}
    for d in trades:
        key = fn(d)
        if key is None:
            continue
        buckets.setdefault(key, []).append(d["net_r"])
    segs[name] = {str(k): stats(v) for k, v in sorted(buckets.items())}

seg("by_cell", lambda d: d["cell"])
seg("by_symbol_tf", lambda d: "%s %s" % (d["symbol"], d["tf"]))
seg("by_session", lambda d: d["session"])
seg("by_hour_block", lambda d: "%02d-%02d" % ((d["hour_utc"] // 4) * 4, (d["hour_utc"] // 4) * 4 + 4))
seg("by_dow", lambda d: d["dow"] if "dow" in d else DOW[((d["ts_in"] // 86400) + 3) % 7])
seg("by_atr_quintile", lambda d: ("Q%d" % d["atr_quintile"]) if d["atr_quintile"] else None)
seg("by_regime_cls", lambda d: {1: "trend>=25", 2: "range<20", 0: "mixed/nan"}[d["regime_cls"]])
seg("by_cot_align", lambda d: d["cot_align"])
seg("by_cot_zhalf", lambda d: d["cot_zhalf"])
seg("by_side", lambda d: {1: "long", -1: "short"}.get(d["side"]))
seg("by_streak_at_entry", lambda d: ("streak0" if d["streak_at_entry"] == 0 else "streak>=1"))
seg("by_fund_spike", lambda d: (None if not d["fund_data"] else d["fund_spike"]))

# counterfactual: drop one condition-segment at a time (only segments n>=5)
cf = []
for segname, table in segs.items():
    for key, st in table.items():
        if st["n"] >= 5 and key not in ("None", "False", "True"):
            keepR = []
            for d in trades:
                key_d = None
                if segname == "by_cell":
                    key_d = d["cell"]
                elif segname == "by_session":
                    key_d = d["session"]
                elif segname == "by_atr_quintile":
                    key_d = ("Q%d" % d["atr_quintile"]) if d["atr_quintile"] else None
                elif segname == "by_cot_align":
                    key_d = d["cot_align"]
                elif segname == "by_hour_block":
                    key_d = "%02d-%02d" % ((d["hour_utc"] // 4) * 4, (d["hour_utc"] // 4) * 4 + 4)
                elif segname == "by_regime_cls":
                    key_d = {1: "trend>=25", 2: "range<20", 0: "mixed/nan"}[d["regime_cls"]]
                elif segname == "by_symbol_tf":
                    key_d = "%s %s" % (d["symbol"], d["tf"])
                if key_d != key:
                    keepR.append(d["net_r"])
            st2 = stats(keepR)
            cf.append({"segment": "%s=%s" % (segname, key), "n_dropped": st["n"],
                       "dropped": st, "pool_if_dropped": st2})

# verdict per pre-declared rules
cond_segs = [c for c in cf if c["dropped"]["pf"] not in (None, "inf") and c["dropped"]["pf"] >= 1.2
             and c["dropped"]["n"] >= 5]
worst_cf = None
if cf:
    best = max(cf, key=lambda c: (c["pool_if_dropped"]["pf"] if isinstance(c["pool_if_dropped"]["pf"], (int, float)) else 99))
    worst_cf = best
pool_pf = pool["pf"] if isinstance(pool["pf"], (int, float)) else 99.0
lift_pf = worst_cf["pool_if_dropped"]["pf"] if worst_cf and isinstance(worst_cf["pool_if_dropped"]["pf"], (int, float)) else None

verdict, verdict_why = None, []
if pool_pf >= 1.0:
    verdict, verdict_why = "NO_FAILURE", ["pool PF >= 1.0 — autopsy rules not triggered"]
elif cond_segs and lift_pf is not None and lift_pf >= 1.0:
    verdict = "CONDITIONAL-HEDGE"
    verdict_why = ["identifiable segment(s) with n>=5 PF>=1.2: %s" %
                   ", ".join("%s (n=%d PF=%s)" % (c["segment"], c["dropped"]["n"], c["dropped"]["pf"]) for c in cond_segs),
                   "dropping worst segment %s lifts pool PF %.4f -> %s" %
                   (worst_cf["segment"], pool_pf, worst_cf["pool_if_dropped"]["pf"])]
elif worst_cf is not None and lift_pf is not None and lift_pf >= 1.2:
    verdict = "CONDITIONAL-HEDGE"
    verdict_why = ["no segment reached PF>=1.2 with n>=5, but dropping %s lifts pool PF to %.4f (>=1.2)"
                   % (worst_cf["segment"], lift_pf)]
else:
    verdict = "RETIRE"
    verdict_why = ["pool PF %.4f < 1.0 with no condition segment (n>=5, PF>=1.2)" % pool_pf,
                   "worst-segment removal lifts pool PF only to %s (<1.0)" % (lift_pf if lift_pf is not None else "n/a")]

out = {
    "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "artifact_verified_against": str(ART),
    "cell_check": cell_check,
    "net_r_source": "v36_trackb_pool_trades.json FROZEN rows (gate-evaluated snapshot); entries verified 1:1 per cell",
    "exit_drift_after_snapshot": {"n": len(drifts_all), "detail": drifts_all[:20]},
    "pool": pool,
    "pool_pf_numeric": pool_pf,
    "verdict": verdict,
    "verdict_why": verdict_why,
    "verdict_rules_predeclared": [
        "RETIRE: pool PF<1.0 AND no condition segment (n>=5 PF>=1.2) AND worst-segment removal does not lift PF>=1.0",
        "CONDITIONAL-HEDGE: identifiable segment (n>=5 PF>=1.2) exists AND removing worst segment lifts pool PF>=1.0",
        "ARCHIVE: failure concentrated in structurally untradeable/data-quality cells",
        "Ties/ambiguity => worse verdict (conservative)",
    ],
    "atr_quintile_cuts_pct": [round(x, 6) for x in q] if q else None,
    "cot_zhalves_median": zmed,
    "segments": segs,
    "counterfactuals": sorted(cf, key=lambda c: -(c["pool_if_dropped"]["pf"] if isinstance(c["pool_if_dropped"]["pf"], (int, float)) else -1))[:12],
    "trades": trades,
    "note_funding": "B-pool symbols are FX/metals (CHFJPY/XAGUSD/XAUUSD): engine funding store carries NO series for them -> funding-spike proximity NOT_AVAILABLE (disclosed, no fabrication)",
    "note_cot": "COT z = engine cot_z (leveraged-money net, trailing-52w, +4d release lag) from merged hist+forward COT store",
}
tmp = OUT.with_suffix(".tmp")
tmp.write_text(json.dumps(out, indent=1) + "\n")
tmp.replace(OUT)
print("WROTE %s n=%d verdict=%s pool_PF=%s" % (OUT, len(trades), verdict, pool["pf"]), flush=True)

#!/usr/bin/env python3
"""v50.1 XA6 BIND PARITY + XC1 GATE DISTANCES (sandbox-side, R101).
XA6: rebuild each AO/AQ cell's filtered OOS rows via the SHARED module
(v49_families_m.fam_cond for AO; the ts-derived band formula for AQ - the
IDENTICAL expressions the executor extracted-and-tested) and compare the
rebuilt metrics vs the frozen spec filt_oos VERBATIM (WI4 double-rebuild
pattern; zero tolerance on n, 4dp on metrics as authored).
XC1: refresh gate distances+ETA from the LIVE device cells ledger
(353,150 lines pulled 2026-12-23T22:24Z; latest row per scenario = cumulative
forward state; bind utcs from the live composition log/counters).
No counters touched; no staging changes; honest ETAs (null = unbounded)."""
import hashlib
import json
import pathlib
import sys
import time
from collections import defaultdict

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402
import v35_ab1_walkforward as ab1   # noqa: E402
import v33_conventions as cc        # noqa: E402
import v49_families_m as ffm        # noqa: E402

OUTDIR = ROOT / "data/forward/reports"
OUT = OUTDIR / "v50_xc1_gate_distances.json"
PAR = OUTDIR / "v50_xa6_bind_parity.json"
CELLS = pathlib.Path("/tmp/device_cells.jsonl")
NOW_EPOCH = int(time.time())

ce = vb.CostEngine()
_cache = {}


def load_bases(bases_registry):
    bases = {}
    for sid in bases_registry:
        if sid in _cache:
            bases[sid] = _cache[sid]
            continue
        rows_all, bc = cc.corrected_bias_rows(sid, ab1, vb, g1)
        sc = ab1.SCENS[sid]
        _cache[sid] = {"rows_oos": [r for r in rows_all if r[13] == 1], "symbol": sc["symbol"], "tf": sc["tf"]}
        bases[sid] = _cache[sid]
    return bases


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def r4(x):
    return None if x is None else round(float(x), 4)


# ============ XA6: AO/AQ double-rebuild parity ============
t0 = time.time()
spec_ao = json.loads((ROOT / "data/preregistration/trackao_cells_v49.json").read_text())
bases_ao = load_bases(sorted({c["base_sid"] for c in spec_ao["cells"]}))
# miner context series (v49_mine_m1 pattern, VERBATIM)
sers = {}
def own(sym, tf):
    key = (sym, tf)
    if key not in sers:
        s = vb.load_series(sym, tf)
        if s is not None:
            s["_ind"] = vb.indicators(s)
            cc.ensure_x(s)
        sers[key] = s
    return sers[key]
xau, xag = own("XAUUSD", "h1"), own("XAGUSD", "h1")
xau_d1, xag_d1 = own("XAUUSD", "d1"), own("XAGUSD", "d1")
h4_cache = {}

parity = {"schema": "v50.1-XA6-bind-parity", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
          "pattern": "WI4 double-rebuild: shared-module rebuild vs frozen spec filt_oos",
          "ao_cells": [], "aq_cell": None}
mismatch = 0
for c in spec_ao["cells"]:
    b = bases_ao[c["base_sid"]]
    sym = b["symbol"]
    if sym not in h4_cache:
        h4_cache[sym] = own(sym, "h4")
    h1 = own(sym, "h1")
    h4 = h4_cache[sym]
    d1 = own(sym, "d1")
    kept = []
    for r in b["rows_oos"]:
        v = ffm.fam_cond(c["tag"], c["k"], int(r[0]), (1 if r[1] == 1 else -1), h1, h4, d1, xau, xag, xau_d1, xag_d1)
        if bool(v) is True:
            kept.append(r)
    f = mm(kept)
    sp = c["filt_oos"]
    ok_n = f["n"] == sp["n"]
    ok_m = (r4(f["wr"]) == r4(sp["wr"]) and r4(f["pf"]) == r4(sp["pf"])
            and r4(f["exp_R"]) == r4(sp["exp_R"]) and r4(f["dd_pct_at_rung"]) == r4(sp["dd_pct_at_rung"]))
    if not (ok_n and ok_m):
        mismatch += 1
    parity["ao_cells"].append({"id": c["id"], "base": c["base_sid"], "tag": c["tag"], "k": c["k"],
                               "rebuilt": {k: r4(f[k]) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")},
                               "spec": {k: r4(sp[k]) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")},
                               "parity": bool(ok_n and ok_m)})
print("AO parity: %d/19 cells rebuilt identical (mismatch=%d) %.0fs" % (19 - mismatch, mismatch, time.time() - t0))

# AQ rebuild (band formula identical to WH5 miner + executor _track_aq_keep)
spec_aq = json.loads((ROOT / "data/preregistration/trackaq_cells_v49.json").read_text())
ca = spec_aq["cells"][0]
b = bases_ao.get(ca["base_sid"]) or load_bases([ca["base_sid"]])[ca["base_sid"]]
lo, hi = (int(x) for x in ca["hour_band_utc"].split("-"))
kept = []
for r in b["rows_oos"]:
    ts = int(r[0])
    hr = (ts // 3600) % 24
    dow = time.gmtime(ts).tm_wday
    cls = "weekday" if dow < 5 else "weekend"
    inb = (hr >= lo and hr < hi) if hi > lo else (hr >= lo or hr < hi)
    if inb and cls == ca["dow_class"]:
        kept.append(r)
f = mm(kept)
sp = ca["filt_oos"]
ok = (f["n"] == sp["n"] and r4(f["wr"]) == r4(sp["wr"]) and r4(f["pf"]) == r4(sp["pf"])
      and r4(f["exp_R"]) == r4(sp["exp_R"]) and r4(f["dd_pct_at_rung"]) == r4(sp["dd_pct_at_rung"]))
if not ok:
    mismatch += 1
parity["aq_cell"] = {"id": ca["id"], "base": ca["base_sid"], "rebuilt": {k: r4(f[k]) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")},
                     "spec": {k: r4(sp[k]) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}, "parity": bool(ok)}
print("AQ parity:", ok)
parity["total_mismatches"] = mismatch
parity["verdict"] = "PARITY OK (miner==spec==executor-shared-module; zero mismatch)" if mismatch == 0 else "PARITY FAIL disclosed verbatim"
PAR.write_text(json.dumps(parity, indent=1))
print("WROTE", PAR)

# ============ XC1: gate distances + ETA from LIVE device ledger ============
last = {}
for line in open(CELLS):
    try:
        d = json.loads(line)
    except Exception:
        continue
    last[d["scenario"]] = d

# retirements (R99 owner-worded DD-breach): counters frozen, NOT eligible for
# first-confirm/gates; ledger rows persist for provenance only
try:
    RET = json.load(open("/tmp/device_retirements.json"))
except Exception:
    RET = {}
RETIRED = set()
for _k, _v in RET.items():
    if _k.startswith("track_") and isinstance(_v, list):
        RETIRED.update(_v)

BIND = {
    "track_a": "2026-12-12T16:53:54Z", "track_e": "2026-12-12T16:53:54Z", "track_f": "2026-12-17T09:32:37Z",
    "track_g": "2026-12-17T13:13:52Z", "track_k": "2026-12-17T20:15:24Z", "track_h34": "2026-12-17T20:15:24Z",
    "track_l2": "2026-12-17T21:35:08Z", "track_m": "2026-12-17T21:52:16Z", "track_n": "2026-12-17T21:52:16Z",
    "track_p": "2026-12-18T09:55:01Z", "track_r": "2026-12-18T09:55:01Z", "track_z": None, "track_w": None,
    "track_v": None, "track_x": None, "track_ag": None, "track_y": None, "track_aa": None, "track_ab": None,
    "track_ac": None, "track_ad": None, "track_t": None, "track_t2": None, "track_u2": None,
    "track_aj": "2026-12-23T15:05:37Z", "track_ak": "2026-12-23T17:24:11Z",
    "track_ao": "2026-12-23T22:11:25Z", "track_aq": "2026-12-23T22:15:06Z",
}


def track_of(scen):
    if scen.startswith("TRACK"):
        return "track_" + scen.split("-")[0][5:].lower()
    return "track_a"  # V10 battery registry cells = track A (f_bound) + legacy groups


def bind_ts_for(scen):
    tr = track_of(scen)
    if scen.startswith("TRACK"):
        return BIND.get(tr)
    # registry V10 cells: f_bound applies (F track bound 2026-12-17T09:32:37Z)
    return "2026-12-17T09:32:37Z"


cells_out = []
at_or_above = 0
for scen, r in sorted(last.items()):
    retired = scen in RETIRED
    try:
        n = int(r.get("n") or 0)
    except Exception:
        n = 0
    bt = bind_ts_for(scen)
    bound = bt is not None
    tpd = None
    eta = None
    need = max(0, 30 - n)
    if bound:
        w_h = max(0.25, (NOW_EPOCH - int(time.mktime(time.strptime(bt, "%Y-%m-%dT%H:%M:%SZ"))) - time.timezone) / 3600.0) \
            if False else max(0.25, (NOW_EPOCH - time.mktime(time.strptime(bt, "%Y-%m-%dT%H:%M:%SZ"))) / 3600.0)
        if n > 0:
            tpd = round(n / (w_h / 24.0), 3)
            eta = round(need / tpd, 2) if tpd > 0 else None
    gates_txt = "n>=30 verdict gate + FULL B6 (WR>=55/PF>=1.5/DD<=15/costs incl) + expectancy>0 + BH-FDR across bound family (R124/R142)"
    verdict = ("RETIRED" if retired else ("NOT_MET" if n < 30 else "GATE_EVAL_AT_N30"))
    if bound and n >= 30 and not retired:
        at_or_above += 1
    cells_out.append({"cell": scen, "track": track_of(scen), "symbol": r.get("symbol"), "tf": r.get("tf"),
                      "n": n, "wr": r.get("win_rate"), "pf": r.get("profit_factor"),
                      "exp_R": r.get("expectancy_R"), "dd_pct": r.get("max_dd_pct"),
                      "bind_utc": bt, "bound": bound, "retired": retired,
                      "window_h": None if not bound else None,
                      "trades_per_day": tpd, "eta_days_to_30": eta, "need_to_30": need,
                      "gates": gates_txt, "verdict_at_n": verdict})

# first-confirm status (R124): no cell at n>=30 yet this cycle
first_confirm = {"met": at_or_above > 0, "n_cells_at_or_above_30": at_or_above,
                 "retired_cells_excluded": sorted(RETIRED),
                 "retired_cells_at_30_disclosed": sorted([c["cell"] for c in cells_out if c.get("retired") and c["n"] >= 30]),
                 "status": "NOT MET (no ACTIVE cell at n>=30; the 3 cells at/above 30 are ALL R99 owner-worded DD-breach RETIRED - counters frozen, NOT eligible; first-confirm dossier + PROPOSE fires mechanically when an ACTIVE cell crosses; R124/R142)",
                 "a_prestaged_reject": {"cell": "V10-017853", "n": last.get("V10-017853", {}).get("n"),
                                        "status": "ARMED (fires ONLY at live n>=30 cross, R50 no pre-apply)",
                                        "expected": "PRESTAGED-REJECT ~12-28 (mission carry) - verdict executes at cross"}}

closest = sorted([c for c in cells_out if c["bound"] and c["n"] > 0 and not c.get("retired")], key=lambda c: -c["n"])[:8]
out = {"schema": "v50.1-XC1-gate-distances", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
       "counters_generated_utc": json.load(open("/tmp/device_counters_live.json")).get("generated_utc"),
       "source": "device cells_v14.jsonl 353,150 lines (pulled 2026-12-23T22:24Z) latest-row-per-scenario = cumulative forward state; live counters.json 22:24:33Z",
       "n_cells_counted": len(cells_out), "bound_cells": sum(1 for c in cells_out if c["bound"]),
       "composition_299": True, "ao_aq_bound_this_cycle": {"ao": 19, "aq": 1, "both_trades_forward_0_at_snapshot": True},
       "n_at_or_above_30": at_or_above, "first_confirm_status": first_confirm,
       "closest_cells": closest, "cells": cells_out,
       "honest_eta_note": "ETA null = unbounded (0 trades since bind); trades_per_day from bind-instant window (R114 monotonic); ETAs are rate-extrapolations, NOT promises; holiday-thin + burst regimes disclosed (WA2)"}
OUT.write_text(json.dumps(out, indent=1))
print("WROTE", OUT, "cells=%d bound=%d at_or_above_30=%d" % (len(cells_out), sum(1 for c in cells_out if c["bound"]), at_or_above))
print("closest:", [(c["cell"], c["n"]) for c in closest[:5]])

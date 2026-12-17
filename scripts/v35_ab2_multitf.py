#!/usr/bin/env python3
"""v35.1 (2Z.1) AB2 — MULTI-TIMEFRAME (HTF) CONFIRMATION overlay per counted track.

MISSION (owner words: MULTI-TF CONFIRMATION): for each counted track base, add an
HTF-trend confirmation filter (EMA50 slope on the next-higher timeframe, sign-aligned
to trade side), backtest with/without on battery bar-OOS rows; pre-declared gate; BH-FDR
across the declared trial family. If (and only if) a trial passes gate + BH => pre-register
Track L2 variant (NEW pre-reg doc; executor enqueue stays a PROPOSAL — no auto-enqueue).
DIAGNOSTIC ONLY otherwise: honest negative is an acceptable outcome (v34 Track L 0/14
precedent disclosed). No bar relaxation (R10/R24); unlocks nothing (R25).

PRE-DECLARED FROZEN GATE (committed BEFORE evaluation):
  HTF map          : entry tf m15/m30 -> h1; h1 -> h4; h4 -> d1.
  overlay          : keep trade iff sign(HTF ema50 slope at entry) == +1 for longs,
                     == -1 for shorts (slope = sign(ema50[t] - ema50[t-1]) of HTF close).
  trials           : same 24 counted bases as AB1 (A=3, B=10 (battery n>=30), E=5,
                     G=2 pinned, K=2 pinned, H34=1) — N=24 disclosed.
  gate (ALL of)    : filt.n>=50 AND filt.pf>=1.5 AND filt.pf>=1.2*base.pf AND
                     filt.dd_pct_at_rung<=15 AND cost2x.pf>=1.5 AND cost2x.expR>0 AND
                     shuffle.pf<filt.pf AND pvalue_t(filt OOS pnl)<=0.05 AND bh_reject.
  BH-FDR           : alpha 0.05 across trials with a valid p_t (per-track family = one
                     AB2 family, as declared here BEFORE evaluation).
Output: data/battery/v35_ab2_multitf.json
"""
from __future__ import annotations
import json, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb  # noqa: E402
import v27_b1_tracke_gate as g1  # noqa: E402
import v32_ghij_gates as vg  # noqa: E402
import v34_z2_mine as mz  # noqa: E402
import v35_ab1_walkforward as ab1  # noqa: E402  (frozen cell set + rebuilders)

OUT = ROOT / "data" / "battery" / "v35_ab2_multitf.json"
HTF_OF = {"m15": "h1", "m30": "h1", "h1": "h4", "h4": "d1"}
SHUF_SEED = 1234


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def htf_slope_ts(sym, tf):
    h = vb.load_series_cached(sym, tf, ab1._cache["series"])
    if h is None:
        return None
    eh = mz._ema50(h["c"])
    slope = np.sign(eh[1:] - eh[:-1])
    return slope, h["ts"][1:]


def slope_at(entry_ts, sl):
    if sl is None:
        return 0.0
    arr, ts = sl
    j = np.searchsorted(ts, entry_ts)
    return float(arr[j]) if 0 <= j < len(arr) else 0.0


def overlay_rows(rows, sl):
    keep = []
    for r in rows:
        side = 1 if r[1] == 1 else -1
        sv = slope_at(r[0], sl)
        if (side > 0 and sv > 0) or (side < 0 and sv < 0):
            keep.append(r)
    return keep


def mm(rows):
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def trial_rule(sid):
    sreg = dict(ab1.SCENS[sid])
    fam = ab1.FAMS[sreg["family_id"]]
    sreg.update({"primitive": fam["primitive"], "params": fam["params"],
                 "exit_family": fam["exit_family"], "dir": fam["dir"],
                 "bias": fam["bias"], "klass": fam["klass"]})
    s = vb.load_series_cached(sreg["symbol"], sreg["tf"], ab1._cache["series"])
    ind = vb.indicators(s)
    ce = vb.CostEngine()
    rows, dirr, sig, ind = vg.run_rows(s, sreg, ce, ind)
    rows = sorted(rows, key=lambda r: r[0])
    sl = htf_slope_ts(sreg["symbol"], HTF_OF.get(sreg["tf"], "h1"))
    base_oos = [r for r in rows if r[13] == 1]
    filt_oos = [r for r in overlay_rows(rows, sl) if r[13] == 1]
    t = {"cell": sid, "kind": "rule", "symbol": sreg["symbol"], "tf": sreg["tf"],
         "htf": HTF_OF.get(sreg["tf"], "h1"), "base_oos": mm(base_oos), "filt_oos": mm(filt_oos)}
    legs = {}
    if filt_oos and len(filt_oos) >= 10:
        rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in filt_oos]
        legs["cost2x"] = mm(rows_2x)
        rng = np.random.default_rng(SHUF_SEED)
        dirr_s = dirr.copy(); rng.shuffle(dirr_s)
        rsh, _, _, _ = vg.run_rows(s, sreg, ce, ind, dirr_override=dirr_s)
        rsh = sorted(rsh, key=lambda r: r[0])
        legs["shuffle"] = mm([r for r in overlay_rows(rsh, sl) if r[13] == 1])
        pnl = np.array([r[7] for r in filt_oos])
        t["pvalue_t"] = g1.pvalue_t(pnl) if len(pnl) >= 5 else None
    t["legs"] = legs
    return t


def trial_meta(cid, track):
    sym, fam_id, side, pinned = ab1.META_DEF[cid]
    s = vb.load_series_cached(sym, "m15", ab1._cache["series"])
    ind = vb.indicators(s)
    ce = vb.CostEngine()
    scen = vg.base_scen_for(fam_id, sym, "m15")
    rows, dirr, sig, ind = vg.run_rows(s, scen, ce, ind)
    sl = htf_slope_ts(sym, "h1")
    # pinned-filter OOS rows (v34_z3 path), then HTF overlay on top
    h1 = vb.load_series_cached(sym, "h1", ab1._cache["series"])
    oos = [r for r in rows if r[13] == 1]
    X, y, tsa, rows_sorted = mz.meta_design(oos, s, ind, side, h1)
    mu, sd, w = np.array(pinned["mu"]), np.array(pinned["sd"]), np.array(pinned["w"])
    pv = 1 / (1 + np.exp(-np.clip(((X - mu) / sd) @ w, -30, 30)))
    th = pinned["theta"]
    meta_kept = [rows_sorted[i] for i in range(len(rows_sorted)) if pv[i] >= th]
    base_oos = meta_kept
    filt_oos = overlay_rows(meta_kept, sl)
    t = {"cell": cid, "track": track, "kind": "meta_pinned", "symbol": sym,
         "tf": "m15", "htf": "h1", "theta": th, "base_oos": mm(base_oos), "filt_oos": mm(filt_oos)}
    legs = {}
    if filt_oos and len(filt_oos) >= 10:
        rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in filt_oos]
        legs["cost2x"] = mm(rows_2x)
        rng = np.random.default_rng(SHUF_SEED)
        dirr_s = dirr.copy(); rng.shuffle(dirr_s)
        rsh, _, _, _ = vg.run_rows(s, scen, ce, ind, dirr_override=dirr_s)
        oos_s = [r for r in rsh if r[13] == 1]
        Xs, ys, tsas, rows_s = mz.meta_design(oos_s, s, ind, side, h1)
        pvs = 1 / (1 + np.exp(-np.clip(((Xs - mu) / sd) @ w, -30, 30)))
        mk_s = [rows_s[i] for i in range(len(rows_s)) if pvs[i] >= th]
        legs["shuffle"] = mm(overlay_rows(mk_s, sl))
        pnl = np.array([r[7] for r in filt_oos])
        t["pvalue_t"] = g1.pvalue_t(pnl) if len(pnl) >= 5 else None
    t["legs"] = legs
    return t


def trial_h34(cid):
    sym, fam_id = ab1.H34_DEF[cid]
    s = vb.load_series_cached(sym, "m15", ab1._cache["series"])
    ind = vb.indicators(s)
    ce = vb.CostEngine()
    scen = vg.base_scen_for(fam_id, sym, "m15")
    rows, dirr, sig, ind = vg.run_rows(s, scen, ce, ind)
    sl = htf_slope_ts(sym, "h1")
    base_oos = [r for r in rows if r[13] == 1 and r[12] in (0, 2)]
    filt_oos = [r for r in overlay_rows([r for r in rows if r[13] == 1], sl) if r[12] in (0, 2)]
    t = {"cell": cid, "track": "H34", "kind": "regime_alloc", "symbol": sym,
         "tf": "m15", "htf": "h1", "keep_regs": [0, 2],
         "base_oos": mm(base_oos), "filt_oos": mm(filt_oos)}
    legs = {}
    if filt_oos and len(filt_oos) >= 10:
        rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in filt_oos]
        legs["cost2x"] = mm(rows_2x)
        rng = np.random.default_rng(SHUF_SEED)
        dirr_s = dirr.copy(); rng.shuffle(dirr_s)
        rsh, _, _, _ = vg.run_rows(s, scen, ce, ind, dirr_override=dirr_s)
        oos_s = [r for r in rsh if r[13] == 1 and r[12] in (0, 2)]
        legs["shuffle"] = mm(oos_s)
        pnl = np.array([r[7] for r in filt_oos])
        t["pvalue_t"] = g1.pvalue_t(pnl) if len(pnl) >= 5 else None
    t["legs"] = legs
    return t


def gate(t):
    f, b = t.get("filt_oos", {}), t.get("base_oos", {})
    legs = t.get("legs", {})
    c2x = legs.get("cost2x", {}); sh = legs.get("shuffle", {})
    if b.get("pf") in (None, 0) or not f.get("n"):
        return False
    ok = (f.get("n", 0) >= 50 and (f.get("pf") or 0) >= 1.5
          and (f.get("pf") or 0) >= 1.2 * (b.get("pf") or 9e9)
          and (f.get("dd_pct_at_rung") or 99) <= 15.0
          and (c2x.get("pf") or 0) >= 1.5 and (c2x.get("exp_R") or -9) > 0
          and ((sh.get("pf") or 9) < (f.get("pf") or 0))
          and t.get("pvalue_t") is not None and t["pvalue_t"] <= 0.05)
    return bool(ok)


def bh_assign(trials):
    valid = [t for t in trials if t.get("pvalue_t") is not None]
    valid.sort(key=lambda t: t["pvalue_t"])
    k = 0
    for i, t in enumerate(valid, 1):
        if t["pvalue_t"] <= 0.05 * i / max(len(valid), 1):
            k = i
    for i, t in enumerate(valid, 1):
        t["bh_reject"] = (i <= k)
    return {"n_tests": len(valid), "bh_rejected_rank": k}


def main():
    t0 = time.time()
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "mission": "AB2 multi-timeframe HTF confirmation overlay (v35.1 2Z.1)",
           "frozen_gate": "filt.n>=50 AND filt.pf>=1.5 AND filt.pf>=1.2x base AND dd<=15 "
                          "AND cost2x.pf>=1.5 AND cost2x.expR>0 AND shuffle.pf<filt.pf AND p_t<=0.05 AND BH",
           "htf_map": HTF_OF, "shuffle_seed": SHUF_SEED,
           "n_trials_declared": sum(len(v) for v in ab1.CELLS.values()),
           "counts_forward": False, "informational_only": True,
           "v34_track_L_prior": "Track L HTF-alignment+RSI (v34.1 Z2, N=16): 0/14 valid passed full bar — honest negative; AB2 extends to counted-track bases only",
           "trials": [], "gate_PASS": False, "survivors": []}
    for track in ("A", "B", "E"):
        for sid in ab1.CELLS[track]:
            try:
                t = trial_rule(sid); t["track"] = track
                t["gate_PASS"] = gate(t)
                out["trials"].append(t)
                log("%s %s base n=%s pf=%s filt n=%s pf=%s pass=%s" % (
                    track, sid, t["base_oos"].get("n"), t["base_oos"].get("pf"),
                    t["filt_oos"].get("n"), t["filt_oos"].get("pf"), t["gate_PASS"]))
            except Exception as e:  # noqa: BLE001
                out["trials"].append({"cell": sid, "track": track, "error": "%s: %s" % (type(e).__name__, str(e)[:120])})
                log("%s %s ERROR %s" % (track, sid, str(e)[:80]))
    for cid in ab1.CELLS["G"] + ab1.CELLS["K"]:
        track = "G" if cid.startswith("TRACKG") else "K"
        try:
            t = trial_meta(cid, track)
            t["gate_PASS"] = gate(t)
            out["trials"].append(t)
            log("%s %s base n=%s pf=%s filt n=%s pf=%s pass=%s" % (
                track, cid, t["base_oos"].get("n"), t["base_oos"].get("pf"),
                t["filt_oos"].get("n"), t["filt_oos"].get("pf"), t["gate_PASS"]))
        except Exception as e:  # noqa: BLE001
            out["trials"].append({"cell": cid, "track": track, "error": "%s: %s" % (type(e).__name__, str(e)[:120])})
    for cid in ab1.CELLS["H34"]:
        try:
            t = trial_h34(cid)
            t["gate_PASS"] = gate(t)
            out["trials"].append(t)
            log("H34 %s base n=%s pf=%s filt n=%s pf=%s pass=%s" % (
                cid, t["base_oos"].get("n"), t["base_oos"].get("pf"),
                t["filt_oos"].get("n"), t["filt_oos"].get("pf"), t["gate_PASS"]))
        except Exception as e:  # noqa: BLE001
            out["trials"].append({"cell": cid, "track": "H34", "error": "%s: %s" % (type(e).__name__, str(e)[:120])})
    out["bh"] = bh_assign(out["trials"])
    out["survivors"] = [t["cell"] for t in out["trials"]
                        if t.get("gate_PASS") and t.get("bh_reject")]
    out["gate_PASS"] = bool(out["survivors"])
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("written %s (%.0fs) survivors=%s" % (OUT, time.time() - t0, out["survivors"]))
    print("AB2 survivors:", out["survivors"], "| bh:", out["bh"])


if __name__ == "__main__":
    main()

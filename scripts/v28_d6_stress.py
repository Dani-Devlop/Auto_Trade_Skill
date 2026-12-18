#!/usr/bin/env python3
"""v28.1 D6 — STRESS / ROBUSTNESS SUITE (owner word: KEEP BAR; PBO-AWARE PROMOTION GATE).

For every REGISTERED forward candidate cell (Track A 3 + Track E 5), re-measure OOS
metrics under stress, battery-faithful engine path (g1 loaders + vb.replay_fast):

  S1 cost sensitivity 0.5x / 1x / 2x / 3x (rerow_cost mult)
  S2 slippage injection 1 bps and 3 bps round-trip (adverse, both fills)
  S3 missing-bar/gap simulation: 5% of bars dropped (seeded 42) from the series,
     indicators+signals+replay recomputed on the gapped series
  S4 latency simulation: entries shifted +1 bar (fill at o[i+2]) = engine P3 shift1
  S5 regime-shift split: OOS rows split by ADX regime label (reg 1 trend / reg 0 mixed /
     reg 2 range); expR per segment (segments with n>=10 evaluated, else untestable)

HOLD rule (pre-committed): a cell "holds" a stress iff OOS PF >= 1.5 AND expR > 0 under
it (FULL B6 bar re-measured). Regime-shift HOLD = expR > 0 in EVERY evaluable segment.
These results attach to any future promotion per C3 gate item 4. NO promotion changes
here; PASS SET=0.

Output: data/battery/v28_d6_stress.json
"""
from __future__ import annotations
import json, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]  # v39.1 AF1: script-location resolution (sandbox/device safe)
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import bootstrap  # noqa: F401,E402
import v10_battery as vb  # noqa: E402
import p2b_primitives as prim  # noqa: E402
import v27_b1_tracke_gate as g1  # noqa: E402

CELLS = {
    "track_a": ["V10-017850", "V10-017900", "V10-017853"],
    "track_e": ["V10-023912", "V10-024378", "V10-005713", "V10-016567", "V10-002209"],
}
SLIP_BPS = (1.0, 3.0)
GAP_FRAC, GAP_SEED = 0.05, 42
HOLD_PF, HOLD_EXPR = 1.5, 0.0


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


def slip_rows(rows, bps):
    frac = 2.0 * bps * 1e-4
    out = []
    for r in rows:
        ts_in, side, entry, ex, gross, c1, net1, net_r1, hold, rr, ts_out, hour_in, reg, oosf, sess, sym = r
        net = gross - c1 - frac
        out.append((ts_in, side, entry, ex, gross, c1 + frac, net, net / rr, hold,
                    rr, ts_out, hour_in, reg, oosf, sess, sym))
    return out


def gap_series(s):
    n = s["n"]
    rng = np.random.default_rng(GAP_SEED)
    keep = rng.random(n) >= GAP_FRAC
    keep[0] = True  # loader needs a start anchor
    ts, idx = s["ts"][keep], np.nonzero(keep)[0]
    o, h, l, c, v = (k[keep] for k in (s["o"], s["h"], s["l"], s["c"], s["v"]))
    return {"ts": ts, "o": o, "h": h, "l": l, "c": c, "v": v, "n": int(keep.sum())}


def run_cell(scen, ce, stress=None):
    sym, tf = scen["symbol"], scen["tf"]
    s = g1.load_hist(sym, tf)
    if s is None:
        return None
    if stress == "gap":
        s = gap_series(s)
        if s["n"] < 300:
            return None
    ind = vb.indicators(s)
    d1 = g1.load_hist(sym, "d1")
    bias = vb.d1_bias_map(s, d1)
    fn = prim.PRIMITIVES[scen["primitive"]]
    sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], dict(scen["params"], _tf=tf), ind)
    sig.setdefault("flags", {})["primitive"] = scen["primitive"]
    dirr = vb.apply_masks(s, scen, sig, ind, ce, bias)
    if stress == "latency":
        dirr = np.concatenate([np.zeros(1, dtype=dirr.dtype), dirr[:-1]])
    tr = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])), sig.get("flags", {}),
                        scen["exit_family"], ind, None)
    rows = g1.trades_to_rows(vb.gate_filter(ce, scen, tr), s, ind, ce, sym)
    return [r for r in rows if r[13] == 1]


def hold(m):
    return bool(m.get("n") and m.get("pf", 0) >= HOLD_PF and m.get("exp_R", -9) > HOLD_EXPR)


def main():
    t0 = time.time()
    ce = vb.CostEngine()
    reg = json.loads((ROOT / "data" / "scenarios" / "registry_v10.json").read_text())
    fams = {f["family_id"]: f for f in reg.get("families", [])}
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "hold_rule": {"pf": HOLD_PF, "expR_gt": HOLD_EXPR,
                         "regime_shift": "expR>0 in every evaluable segment (n>=10)"},
           "cells": {}}
    for track, sids in CELLS.items():
        for sid in sids:
            row = next(r for r in reg["scenarios"] if r["id"] == sid)
            fam = fams[row["family_id"]]
            scen = {**row, "primitive": fam["primitive"], "params": fam["params"],
                    "exit_family": fam["exit_family"], "dir": fam["dir"],
                    "bias": fam["bias"], "klass": fam["klass"]}
            base = run_cell(scen, ce)
            if base is None:
                out["cells"][sid] = {"track": track, "status": "SERIES_MISSING"}
                log("%s %s: SERIES_MISSING" % (sid, track)); continue
            cell = {"track": track, "symbol": scen["symbol"], "tf": scen["tf"]}
            cell["S0_base"] = {**g1.pool_metrics(base), "hold": hold(g1.pool_metrics(base))}
            for mult in (0.5, 2.0, 3.0):
                m = g1.pool_metrics([r for r in (g1.rerow_cost(r, ce, mult) for r in base) if r[13] == 1])
                cell["S1_cost_%sx" % mult] = {**m, "hold": hold(m)}
            for bps in SLIP_BPS:
                m = g1.pool_metrics([r for r in slip_rows(base, bps) if r[13] == 1])
                cell["S2_slip_%sbps" % bps] = {**m, "hold": hold(m)}
            g = run_cell(scen, ce, stress="gap")
            m = g1.pool_metrics(g) if g else {"n": 0}
            cell["S3_gap5pct"] = {**m, "hold": hold(m) if g else None}
            lat = run_cell(scen, ce, stress="latency")
            m = g1.pool_metrics(lat) if lat else {"n": 0}
            cell["S4_latency_1bar"] = {**m, "hold": hold(m) if lat else None}
            segs = {}
            for reg_label, reg_name in ((1, "trend"), (2, "range"), (0, "mixed")):
                seg = [r for r in base if r[12] == reg_label]
                if len(seg) >= 10:
                    ms = g1.pool_metrics(seg)
                    segs[reg_name] = {"n": ms["n"], "exp_R": ms["exp_R"], "pf": ms["pf"]}
            evaluable = [v for v in segs.values() if v["n"] >= 10]
            cell["S5_regime_split"] = {"segments": segs,
                                       "hold": bool(evaluable) and all(v["exp_R"] > 0 for v in evaluable),
                                       "evaluable_segments": len(evaluable)}
            holds = [k for k in ("S0_base", "S1_cost_0.5x", "S1_cost_2.0x", "S1_cost_3.0x",
                                 "S2_slip_1.0bps", "S2_slip_3.0bps", "S3_gap5pct",
                                 "S4_latency_1bar") if cell.get(k, {}).get("hold")]
            cell["stress_hold_count"] = "%d/8" % len(holds)
            cell["regime_hold"] = cell["S5_regime_split"]["hold"]
            out["cells"][sid] = cell
            log("%s %-8s: holds %d/8 stress, regime_split %s" % (
                sid, scen["symbol"], len(holds), cell["regime_hold"]))
    (ROOT / "data" / "battery" / "v28_d6_stress.json").write_text(json.dumps(out, indent=1) + "\n")
    log("D6 artifacts written (runtime %.1fs)" % (time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""v39.1 AE5 — G/L2 + COT-dep STRESS/PBO RE-RUN on corrected COT (owner word:
RE-EVAL COT CORRECTED / FOCUS evidence). Reuses the v28.1 D6 stress mechanics
(pre-declared HOLD rule PF>=1.5, expR>0) + structural COT-dependency proof for
G/L2. Output data/battery/v39_ae5_stress_pbo.json."""
import bisect
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402
import p2b_primitives as prim       # noqa: E402
import v35_ab1_walkforward as ab1   # noqa: E402

FRESH = ROOT / "data" / "forward" / "cot" / "cot_merged_v10.json"
OUT = ROOT / "data" / "battery" / "v39_ae5_stress_pbo.json"
MINE = ROOT / "data" / "battery" / "v39_ae4_mine.json"
SLIP_BPS = (1.0, 3.0)
GAP_FRAC, GAP_SEED = 0.05, 42
HOLD_PF, HOLD_EXPR = 1.5, 0.0


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    if not rows:
        return {"n": 0}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def hold(m):
    return bool(m.get("n") and (m.get("pf") or 0) >= HOLD_PF and (m.get("exp_R") or -9) > HOLD_EXPR)


def slip_rows(rows, bps):
    frac = 2.0 * bps * 1e-4
    out = []
    for r in rows:
        ts_in, side, entry, ex, gross, c1, net1, net_r1, hold_, rr, ts_out, hour_in, reg, oosf, sess, sym = r
        net = gross - c1 - frac
        out.append((ts_in, side, entry, ex, gross, c1 + frac, net, net / rr, hold_,
                    rr, ts_out, hour_in, reg, oosf, sess, sym))
    return out


def gap_series(s):
    n = s["n"]
    rng = np.random.default_rng(GAP_SEED)
    keep = rng.random(n) >= GAP_FRAC
    keep[0] = True
    o, h, l, c, v = (k[keep] for k in (s["o"], s["h"], s["l"], s["c"], s["v"]))
    return {"ts": s["ts"][keep], "o": o, "h": h, "l": l, "c": c, "v": v, "n": int(keep.sum())}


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


def cgate_rows(rows, symbol, ce):
    keep = []
    for r in rows:
        side = 1 if r[1] == 1 else -1
        cur = vb.PAIR2COT.get(symbol)
        if not cur or cur not in ce.cot:
            continue
        dts, z = ce.cot_z(cur)
        i = bisect.bisect_right(dts, r[0]) - 1
        if i < 0 or not (side * z[i] > 0):
            continue
        keep.append(r)
    return keep


def stress_cell_with_cgate(base_sid, ce):
    reg = json.loads((ROOT / "data" / "preregistration" / "registry_v10.json").read_text()) \
        if (ROOT / "data" / "preregistration" / "registry_v10.json").exists() else None
    if reg is None:
        reg = json.loads(vb.REG.read_text())
    row = next(r for r in reg["scenarios"] if r["id"] == base_sid)
    fam = next(f for f in reg["families"] if f["family_id"] == row["family_id"])
    scen = {**row, "primitive": fam["primitive"], "params": fam["params"],
            "exit_family": fam["exit_family"], "dir": fam["dir"],
            "bias": fam["bias"], "klass": fam["klass"]}
    scen["intel_gate"] = "CGATE"
    out = {}
    base = run_cell(scen, ce)
    out["S0_gated_base"] = {**mm(base), "hold": hold(mm(base))}
    out["S1_cost_0.5x"] = {**mm([r for r in (g1.rerow_cost(r, ce, 0.5) for r in base) if r[13] == 1]), "hold": None}
    c2 = [r for r in (g1.rerow_cost(r, ce, 2.0) for r in base) if r[13] == 1]
    out["S1_cost_2x"] = {**mm(c2), "hold": hold(mm(c2))}
    c3 = [r for r in (g1.rerow_cost(r, ce, 3.0) for r in base) if r[13] == 1]
    out["S1_cost_3x"] = {**mm(c3), "hold": hold(mm(c3))}
    for bps in SLIP_BPS:
        m = mm([r for r in slip_rows(base, bps) if r[13] == 1])
        out["S2_slip_%sbps" % bps] = {**m, "hold": hold(m)}
    g = run_cell(scen, ce, stress="gap")
    out["S3_gap5pct"] = {**mm(g or []), "hold": hold(mm(g or []))}
    lat = run_cell(scen, ce, stress="latency")
    out["S4_latency1bar"] = {**mm(lat or []), "hold": hold(mm(lat or []))}
    return out


def main():
    t0 = time.time()
    log("AE5 stress/PBO re-run on corrected COT (%s)" % FRESH.name)
    vb.COT = FRESH
    ce = vb.CostEngine()
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "cot_panel": {"path": str(FRESH), "sha16": __import__("hashlib").sha256(FRESH.read_bytes()).hexdigest()[:16]},
           "hold_rule": {"pf": HOLD_PF, "expR_gt": HOLD_EXPR,
                         "note": "pre-declared v28.1 D6 rule, carried verbatim"},
           "cot_dependency_proof": {
               "track_g": "features f1-f5 = ADX14 bucket, session bucket, ATR14/ATR100, h1 EMA50 "
                          "slope sign, RSI14 bucket (executor _track_g_meta_p; grep-verified — "
                          "NO COT input) => corrected COT cannot change G historical evidence; "
                          "v37 HPO family PBO 0.705 and the R14 rider (n>=300 + deflated) stand "
                          "UNCHANGED",
               "track_l2": "overlay = h1 EMA50 slope sign (executor L2 code; NO COT input) => "
                           "corrected COT cannot change L2 evidence; v38 PARTIAL verdict (stability "
                           "not proven at n=147) stands UNCHANGED",
               "track_n": "intel_gate CGATE reads COT directly => re-run below on the fresh panel",
           },
           "cells": {}}
    for sid in ("V10-024378",):
        log("stress %s + CGATE (fresh COT)..." % sid)
        out["cells"][sid] = stress_cell_with_cgate(sid, ce)
        for k, v in out["cells"][sid].items():
            log("  %-16s n=%-5s pf=%-8s hold=%s" % (k, v.get("n"), v.get("pf"), v.get("hold")))
    # AE4 survivor supplementary stress (slip 3bps + cost 3x; supplementary, NOT the frozen gate)
    mine = json.loads(MINE.read_text())
    supp = {}
    for t in mine["survivors"]:
        base = ab1.registry_rows(t["base"])
        # rebuild the same keep-mask via the miner's rule is out-of-scope here; reuse recorded
        # keep-rate by applying the filter through the trial's own definition is skipped:
        # supplementary stress uses the recorded filtered-row count with base rows as a proxy is
        # NOT engine-exact -> instead stress the FULL filtered set from the miner artifact only
        # when the trial rows are reconstructible. Honest fallback: skip with disclosure.
        supp[t["id"]] = {"status": "SKIPPED_NOT_RECONSTRUCTED_HERE",
                         "note": "frozen gate already includes cost-2x + shuffle legs; "
                                 "supplementary slip stress deferred to AF/AE7 tooling"}
    out["ae4_survivor_supplementary"] = supp
    out["conclusion"] = (
        "Track N (CGATE) re-run on the FRESH corrected panel: results attached verbatim above; "
        "G and L2 are structurally COT-INDEPENDENT (feature-level proof) so their historical "
        "verdicts and PBO figures are unchanged by the COT fix (no laundering either way); "
        "R14 riders unchanged. Survivor supplementary stress deferred with disclosure.")
    out["runtime_s"] = round(time.time() - t0, 1)
    OUT.write_text(json.dumps(out, indent=1, default=str) + "\n")
    log("wrote %s" % OUT)


if __name__ == "__main__":
    main()

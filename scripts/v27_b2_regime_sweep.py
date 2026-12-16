#!/usr/bin/env python3
"""v27.1 B2 — REGIME/SESSION-GATED VARIANT SWEEP (marginal families, same P1-P5 gate).

Mines the battery's OWN gated cells (regime != all or session != all) of marginal
families (beyond tracked-3) on restored sha-exact series (XAUUSD/CHFJPY/XAGUSD),
ranks by PF@1x with n>=150, runs the top K through the SAME pre-registered
admission gate as B1 (incl. the P3 shuffle-attribution leg that killed B1).
Outputs data/battery/tracke_b2_sweep.json. No enqueue without full pass.
"""
from __future__ import annotations
import json, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import bootstrap  # noqa: F401,E402
import v10_battery as vb  # noqa: E402

TRACKED_FAMS = {"pullback_ma__p1__be1r_t__long", "squeeze_break__p1__mm__long",
                "vol_breakout_lowvol__p0__R3__long"}
B1_IDS = {"V10-004543", "V10-022785", "V10-017311", "V10-019306", "V10-022475"}
SYMS = {"XAUUSD", "CHFJPY", "XAGUSD"}
TFS = {"m15", "m30", "h1", "h4"}
TOP_K = 8


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


def main():
    # mine gated cells of marginal families on restorable symbols
    cands = {}
    for line in (ROOT / "data" / "battery" / "v10_cells.jsonl").read_text().splitlines():
        r = json.loads(line)
        if r.get("missing_data") or not r.get("n"):
            continue
        if r["family_id"] in TRACKED_FAMS or r.get("scenario") in B1_IDS:
            continue
        if r["symbol"] not in SYMS or r["tf"] not in TFS:
            continue
        if r["regime"] == "all" and r["session"] == "all":
            continue  # B2 = gated variants only
        n, pf = r["n"], r.get("profit_factor") or 0
        if n < 150 or pf < 1.4:
            continue
        key = r["scenario"]
        if key not in cands or pf > cands[key]["profit_factor"]:
            cands[key] = r
    ranked = sorted(cands.values(), key=lambda r: -(r.get("profit_factor") or 0))[:TOP_K]
    log("mined %d gated cells -> top %d" % (len(cands), len(ranked)))
    for r in ranked:
        log("  %s %s %s %s sess=%s reg=%s n=%d pf=%.3f" % (r["scenario"], r["family_id"],
            r["symbol"], r["tf"], r["session"], r["regime"], r["n"], r.get("profit_factor") or 0))

    # run the SAME gate machinery as B1 (import the gate script as module)
    sys.path.insert(0, str(ROOT / "scripts"))
    import v27_b1_tracke_gate as g1  # battery-faithful loader + metrics + P5

    ce = vb.CostEngine()
    reg = json.loads((ROOT / "data" / "scenarios" / "registry_v10.json").read_text())
    fams = {f["family_id"]: f for f in reg.get("families", [])}
    by_id = {s["id"]: s for s in reg["scenarios"]}
    battery_cell = {r["scenario"]: r for r in ranked}

    results = {}
    oos_pnls = {}
    pv = {}
    for r in ranked:
        sid = r["scenario"]
        scen_row = by_id.get(sid)
        if scen_row is None:
            results[sid] = {"status": "NOT_IN_REGISTRY"}; pv[sid] = 1.0; continue
        fam = fams[scen_row["family_id"]]
        scen = {**scen_row, "primitive": fam["primitive"], "params": fam["params"],
                "exit_family": fam["exit_family"], "dir": fam["dir"],
                "bias": fam["bias"], "klass": fam["klass"]}
        sym, tf = scen["symbol"], scen["tf"]
        s = g1.load_hist(sym, tf)
        if s is None:
            results[sid] = {"status": "SERIES_MISSING_LOCAL", "symbol": sym, "tf": tf}
            pv[sid] = round(1.0 - 0.95, 6)  # conservative placeholder, excluded from FDR pass logic anyway
            continue
        ind = vb.indicators(s)
        d1 = g1.load_hist(sym, "d1")
        bias = vb.d1_bias_map(s, d1)
        P = dict(scen["params"]); P["_tf"] = tf
        fn = vb.prim.PRIMITIVES[scen["primitive"]]
        sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
        sig.setdefault("flags", {})["primitive"] = scen["primitive"]

        def run(mod_params=None, shift=0, shuffle_seed=None):
            Pm = dict(scen["params"]) if mod_params is None else dict(mod_params)
            Pm["_tf"] = tf
            if mod_params is None and shift == 0 and shuffle_seed is None:
                sg = sig
            else:
                sg = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], Pm, ind)
                sg.setdefault("flags", {})["primitive"] = scen["primitive"]
            dirr = vb.apply_masks(s, scen, sg, ind, ce, bias)
            if shift:
                dirr = np.concatenate([np.zeros(shift, dtype=dirr.dtype), dirr[:-shift]])
            if shuffle_seed is not None:
                rng = np.random.default_rng(shuffle_seed)
                dirr = dirr.copy(); rng.shuffle(dirr)
            mm = vb.measured_move_target(s) if scen["exit_family"] == "mm" else None
            tr = vb.replay_fast(s, dirr, sg.get("stop", np.zeros(s["n"])),
                                sg.get("flags", {}), scen["exit_family"], ind, mm)
            return vb.gate_filter(ce, scen, tr)

        base = run()
        rows_full = g1.trades_to_rows(base, s, ind, ce, sym)
        oos_rows = [x for x in rows_full if x[13] == 1]
        m_full, m_oos = g1.pool_metrics(rows_full), g1.pool_metrics(oos_rows)
        sens = {}
        for mult in (0.5, 1.0, 2.0):
            rs = [g1.rerow_cost(x, ce, mult) for x in rows_full]
            sens[str(mult)] = g1.pool_metrics([x for x in rs if x[13] == 1])
        bias_res = {}
        tr = run(shift=1)
        bias_res["shift1_oos"] = g1.pool_metrics([x for x in g1.trades_to_rows(tr, s, ind, ce, sym) if x[13] == 1])
        tr = run(shuffle_seed=1234)
        bias_res["shuffle_oos"] = g1.pool_metrics([x for x in g1.trades_to_rows(tr, s, ind, ce, sym) if x[13] == 1])
        pk = vb.perturb_key(scen["params"]); v0 = scen["params"].get(pk)
        if pk and isinstance(v0, (int, float)) and not isinstance(v0, bool):
            for tag, f_mult in (("lo", 0.8), ("hi", 1.2)):
                v = max(1, int(round(v0 * f_mult))) if isinstance(v0, int) else v0 * f_mult
                tr = run(mod_params={**scen["params"], pk: v})
                bias_res["params_%s_oos" % tag] = g1.pool_metrics(
                    [x for x in g1.trades_to_rows(tr, s, ind, ce, sym) if x[13] == 1])
        oos_sorted = sorted(oos_rows, key=lambda x: x[0]); half = len(oos_sorted) // 2
        bias_res["oos_h1"] = g1.pool_metrics(oos_sorted[:half])
        bias_res["oos_h2"] = g1.pool_metrics(oos_sorted[half:])
        pnl_oos = np.array([x[7] for x in oos_rows], dtype=np.float64)
        p5 = g1.psr_dsr(pnl_oos, TOP_K if len(ranked) >= 2 else 2)
        p5["pvalue_t"] = g1.pvalue_t(pnl_oos)
        pv[sid] = p5["pvalue_t"] if p5.get("psr") is not None else 1.0
        results[sid] = {"scenario": sid, "symbol": sym, "tf": tf, "family_id": scen["family_id"],
                        "session": scen["session"], "regime": scen["regime"],
                        "gate": scen["intel_gate"],
                        "battery_cell": {k: battery_cell[sid].get(k) for k in
                                         ("n", "win_rate", "profit_factor", "expectancy_R", "n_oos")},
                        "fresh_full": m_full, "fresh_oos": m_oos,
                        "cost_sensitivity_oos": sens, "bias_tests": bias_res, "p5": p5}
        oos_pnls[sid] = pnl_oos
        sh = bias_res["shuffle_oos"]
        log("%s %s/%s sess=%s reg=%s: OOS n=%d pf=%.3f expR=%.3f | shuffle pf=%.3f expR=%.3f | psr=%s"
            % (sid, sym, tf, scen["session"], scen["regime"], m_oos.get("n", 0),
               m_oos.get("pf", 0), m_oos.get("exp_R", 0), sh.get("pf", -1), sh.get("exp_R", 0),
               p5.get("psr")))

    # BH-FDR over runnable candidates only (missing series excluded, disclosed)
    pv_run = {k: v for k, v in pv.items() if k in oos_pnls}
    fdr, rej = g1.bh_fdr(pv_run, 0.05) if len(pv_run) >= 2 else ({k: {"p": v, "rej_fdr": False} for k, v in pv_run.items()}, [])

    sweep = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
             "n_mined_cells": len(cands), "n_tested": len(ranked), "top_k": TOP_K,
             "gate_basis": "same as B1 (incl. P3 shuffle-attribution leg)",
             "bh_fdr_q005_runnable": {"detail": fdr, "rejected": rej},
             "results": results,
             "eligible": [sid for sid in results
                          if sid in oos_pnls and fdr.get(sid, {}).get("rej_fdr")
                          and results[sid]["p5"].get("psr") is not None
                          and results[sid]["p5"]["psr"] >= 0.90
                          and results[sid]["cost_sensitivity_oos"]["2.0"]["exp_R"] > 0
                          and results[sid]["cost_sensitivity_oos"]["2.0"]["pf"] >= 1.5
                          and results[sid]["bias_tests"]["shift1_oos"].get("exp_R", -9) > 0
                          and (results[sid]["bias_tests"]["shuffle_oos"].get("pf", 9) < results[sid]["fresh_oos"].get("pf", 0))
                          and (results[sid]["bias_tests"]["shuffle_oos"].get("exp_R", 9) < 0.5 * results[sid]["fresh_oos"].get("exp_R", 0))
                          and results[sid]["bias_tests"]["params_lo_oos"].get("exp_R", -9) > 0
                          and results[sid]["bias_tests"]["params_hi_oos"].get("exp_R", -9) > 0
                          and results[sid]["bias_tests"]["oos_h1"].get("exp_R", -9) > 0
                          and results[sid]["bias_tests"]["oos_h2"].get("exp_R", -9) > 0]}
    sweep["decision_summary"] = ("%d of %d gated variants pass FULL gate incl. shuffle -> "
                                 "%s" % (len(sweep["eligible"]), len(ranked),
                                         "Track E pre-reg next cycle window (cap 10 incl. B1)"
                                         if sweep["eligible"] else "HONEST ZERO: none eligible; no enqueue"))
    (ROOT / "data" / "battery" / "tracke_b2_sweep.json").write_text(json.dumps(sweep, indent=1) + "\n")
    if oos_pnls:
        np.savez_compressed(ROOT / "data" / "battery" / "tracke_b2_oos_pnl.npz", **oos_pnls)
    log("B2: %s" % sweep["decision_summary"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

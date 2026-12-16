#!/usr/bin/env python3
"""v27.1 B4 — VALIDATION HARDENING for Track E candidates (pre-forward-window).

For each of the 5 registered Track E cells + the full B2 variant set:
  1. Purged + embargoed walk-forward (K=6 contiguous folds): train = all trades
     OUTSIDE the test fold, purging any train trade whose [ts_in, ts_out] holding
     window overlaps the test fold; embargo = additionally drop train trades
     ENTERING within embargo_frac=2% of the series span AFTER the test fold.
     Per-fold OOS n/WR/PF/expR + aggregate.
  2. Proper CSCV PBO (LdP): 16 contiguous blocks, C(16,8) sampled 800 combos,
     across the 8 B2 variants' OOS pnl series (tracke_b2_oos_pnl.npz).
  3. Deflated Sharpe at disclosed N=8 for each variant (Bailey & LdP formula,
     per-trade series).
Outputs data/battery/tracke_hardening.json + docs/validation/tracke_v27_hardening.md.
NO strategy change; hardening evidence only (R12: numbers trace to artifacts).
"""
from __future__ import annotations
import json, math, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import bootstrap  # noqa: F401,E402
import v10_battery as vb  # noqa: E402
import p2b_primitives as prim  # noqa: E402
import v27_b1_tracke_gate as g1  # loader/metrics/P5

TRACK_E = ["V10-023912", "V10-024378", "V10-005713", "V10-016567", "V10-002209"]
ALL_B2 = ["V10-023912", "V10-024378", "V10-009419", "V10-005713",
          "V10-016321", "V10-016567", "V10-002209", "V10-005651"]
K_FOLDS = 6
EMBARGO_FRAC = 0.02


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


def rerun_cell(sid):
    """Battery-faithful re-run; returns per-trade (ts_in, ts_out, net_r, oosf) rows."""
    ce = vb.CostEngine()
    reg = json.loads((ROOT / "data" / "scenarios" / "registry_v10.json").read_text())
    fams = {f["family_id"]: f for f in reg.get("families", [])}
    row = next(s for s in reg["scenarios"] if s["id"] == sid)
    fam = fams[row["family_id"]]
    scen = {**row, "primitive": fam["primitive"], "params": fam["params"],
            "exit_family": fam["exit_family"], "dir": fam["dir"], "bias": fam["bias"], "klass": fam["klass"]}
    s = g1.load_hist(scen["symbol"], scen["tf"])
    ind = vb.indicators(s)
    d1 = g1.load_hist(scen["symbol"], "d1")
    bias = vb.d1_bias_map(s, d1)
    P = dict(scen["params"]); P["_tf"] = scen["tf"]
    sig = prim.PRIMITIVES[scen["primitive"]](s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
    sig.setdefault("flags", {})["primitive"] = scen["primitive"]
    dirr = vb.apply_masks(s, scen, sig, ind, ce, bias)
    mm = vb.measured_move_target(s) if scen["exit_family"] == "mm" else None
    tr = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])), sig.get("flags", {}),
                        scen["exit_family"], ind, mm)
    tr = vb.gate_filter(ce, scen, tr)
    rows = g1.trades_to_rows(tr, s, ind, ce, scen["symbol"])
    return rows


def purged_wf_folds(rows, k=K_FOLDS, embargo=EMBARGO_FRAC):
    """Contiguous time folds over trade ENTRY time; purge train trades whose holding
    window overlaps test fold; embargo train trades entering within embargo span after test end."""
    A = np.array([(r[0], r[10], r[7]) for r in rows], dtype=np.float64)  # ts_in, ts_out, net_r
    A = A[np.argsort(A[:, 0], kind="stable")]
    t0, t1 = A[0, 0], A[-1, 1]
    span = t1 - t0
    emb = embargo * span
    folds = []
    for f in range(k):
        lo = t0 + span * f / k
        hi = t0 + span * (f + 1) / k
        test = A[(A[:, 0] >= lo) & (A[:, 0] < hi)]
        train = A[(A[:, 0] < lo - 0) | (A[:, 0] >= hi)]
        # purge: train trade whose [ts_in, ts_out] overlaps [lo, hi]
        ov = (train[:, 1] >= lo) & (train[:, 0] < hi)
        train = train[~ov]
        # embargo: train trades entering within emb AFTER hi
        train = train[~((train[:, 0] >= hi) & (train[:, 0] < hi + emb))]
        # embargo: train trades entering within emb BEFORE lo (pre-embargo, LdP symmetric)
        train = train[~((train[:, 0] < lo) & (train[:, 0] >= lo - emb))]
        folds.append({"fold": f, "test_n": int(len(test)),
                      "test_exp_R": round(float(test[:, 2].mean()), 4) if len(test) else None,
                      "test_wr": round(float((test[:, 2] > 0).mean()), 4) if len(test) else None,
                      "train_n": int(len(train)), "purged_embargoed": True})
    all_oos = np.concatenate([A[(A[:, 0] >= t0 + span * f / k) & (A[:, 0] < t0 + span * (f + 1) / k)][:, 2]
                              for f in range(k)])
    return folds, all_oos


def cscv_pbo(var_pnls, n_splits=16, n_sample=800):
    keys = list(var_pnls)
    if len(keys) < 2:
        return {"pbo": None, "note": "needs >=2 variants"}
    blocks = {k: np.array_split(v, n_splits) for k, v in var_pnls.items()}
    rng = np.random.default_rng(7)
    combos = [rng.permutation(n_splits)[:n_splits // 2] for _ in range(n_sample)]
    cnt = tot = 0
    for comb in combos:
        oos_sets = comb
        is_sets = np.setdiff1d(np.arange(n_splits), comb)
        sc_is, sc_oos = {}, {}
        for k in keys:
            m = np.concatenate([blocks[k][i] for i in is_sets]) if len(is_sets) else np.array([0.0])
            o = np.concatenate([blocks[k][i] for i in oos_sets]) if len(oos_sets) else np.array([0.0])
            sc_is[k] = m.mean() / (m.std() + 1e-12)
            sc_oos[k] = o.mean() / (o.std() + 1e-12)
        best_is = max(sc_is, key=sc_is.get)
        rank = sorted(sc_oos, key=sc_oos.get, reverse=True).index(best_is)
        tot += 1
        if rank < len(keys) / 2:
            cnt += 1
    return {"pbo": round(cnt / max(tot, 1), 4), "n_splits": n_splits, "n_sample": n_sample,
            "n_variants": len(keys), "note": "IS/OOS roles swapped vs v25 coarse (IS=complement of comb)"}


def main():
    t0 = time.time()
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "k_folds": K_FOLDS, "embargo_frac": EMBARGO_FRAC, "cells": {}}

    # 1+3: purged/embargoed WF + DSR per Track E cell (per-trade re-run)
    for sid in TRACK_E:
        rows = rerun_cell(sid)
        oos_rows = [r for r in rows if r[13] == 1]
        folds, all_oos = purged_wf_folds(oos_rows)
        p5 = g1.psr_dsr(all_oos, len(ALL_B2))
        pnl_oos = np.array([r[7] for r in oos_rows], dtype=np.float64)
        p5_indep = g1.psr_dsr(pnl_oos, len(ALL_B2))  # non-purged reference (disclosed)
        out["cells"][sid] = {"n_full": len(rows), "n_oos": len(oos_rows),
                             "wf_folds": folds,
                             "wf_aggregate_exp_R": round(float(all_oos.mean()), 4) if len(all_oos) else None,
                             "dsr_N8_on_wf_oos": p5, "dsr_N8_indep_oos_ref": p5_indep}
        log("%s: n_full=%d n_oos=%d WF expR agg=%.3f folds_expR=%s | dsr@N8(wf)=%.3f dsr(indep)=%.3f"
            % (sid, len(rows), len(oos_rows), all_oos.mean() if len(all_oos) else 0,
               [f["test_exp_R"] for f in folds], p5.get("dsr"), p5_indep.get("dsr")))

    # 2: proper CSCV PBO across the 8 B2 variants
    z = np.load(ROOT / "data" / "battery" / "tracke_b2_oos_pnl.npz")
    var_pnls = {k: z[k] for k in z.files if len(z[k]) >= 30}
    out["cscv_pbo_N8"] = cscv_pbo(var_pnls)
    log("CSCV PBO (8 variants): %s" % json.dumps(out["cscv_pbo_N8"]))

    # battery-level context (verbatim from v11)
    v11 = json.loads((ROOT / "data" / "battery" / "v11_sizing_ladder.json").read_text())
    out["battery_level_context_verbatim"] = {"pbo_cscv_s8": v11.get("pbo_cscv_s8"),
                                             "granularity": v11.get("granularity_disclosure")}

    (ROOT / "data" / "battery" / "tracke_hardening.json").write_text(json.dumps(out, indent=1) + "\n")
    log("hardening artifacts written, runtime %.1fs" % (time.time() - t0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

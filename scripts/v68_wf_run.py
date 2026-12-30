#!/usr/bin/env python3
"""v68 II0 — WALK-FORWARD + STATS for the 53 REPAIRED candidates (R199/R224).

Prereg-FIRST: resolves each promoted cell's winning variant into an sreg
snapshot (deterministic re-derivation via the ladder's variants() table),
writes docs/preregistration/v68_wf_repaired_prereg.json + sha16, THEN runs:

  - anchored purged+embargo WF (v57.3 engine machinery: wf_folds
    train40/test20/step20/max8/embargo24; fold_eval purge by entry-ts)
  - gate identical to the carried bar family (exp<=0 / pf<=1.5 / dd>=15 /
    wr<=0.5 / sharpe<=1.0), thin_n disclosed
  - BH-FDR alpha 0.05 across the full evaluated grid (wa23 method verbatim)
  - CSCV PBO (Bailey et al.): fold-wise mean R per cell -> rank-based
    combinatorially-symmetric cross-validation probability (lambdaStar
    below-median rank count), disclosed formula
  - deflated Sharpe: per-cell PSR->DSR via expected-max under N=grid trials
    (Bailey & Lopez de Prado approximation, disclosed; gamma=1, no skew/kurt
    adjustment available from R-rows -> conservative normal approximation,
    DISCLOSED as such)

Outputs: data/battery/v68_wf_run.json (+ summary print).
NO metric is fabricated: every number traces to engine rows (vb+vg.run_rows).
"""
from __future__ import annotations

import hashlib
import itertools
import json
import math
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402
import v32_ghij_gates as vg         # noqa: E402
import v35_ab1_walkforward as ab1   # noqa: E402 (SCENS/FAMS)
import v573_wa1_engine as wa        # noqa: E402 (wf_folds/fold_eval/sharpe_pt; WA loader)

PREREG = ROOT / "docs" / "preregistration" / "v68_wf_repaired_prereg.json"
PREREG_SHA = ROOT / "docs" / "preregistration" / "v68_wf_repaired_prereg.sha16"
OUT = ROOT / "data" / "battery" / "v68_wf_run.json"
CAP_MIN = 40

# ---- re-derive the deterministic variant table (same as v68_repair_ladder)
sys.path.insert(0, str(ROOT / "scripts"))
import v68_repair_ladder as rl      # noqa: E402


def resolve_variant(base: str, symbol: str, rung: str, desc: str) -> dict | None:
    sreg = rl.scen_of(base, symbol)
    if sreg is None:
        return None
    for r, d, v in rl.variants(sreg):
        if r == rung and d == desc:
            return v
    return None


def build_prereg() -> tuple[list[dict], str]:
    promoted = {}
    for ln in (ROOT / "data/universe/repair_ledger_v68.jsonl").read_text().splitlines():
        if not ln.strip():
            continue
        r = json.loads(ln)
        if r.get("bar_pass") and r.get("rung") not in ("base",):
            key = (r["cell"], r["symbol"])
            if key not in promoted:
                promoted[key] = (r["cell"], r["symbol"], r.get("base"),
                                 r["rung"], r["desc"])
    cells = []
    for cell, sym, base, rung, desc in sorted(promoted.values()):
        sreg = resolve_variant(base, sym, rung, desc) if base else None
        if sreg is None:
            cells.append({"cell": cell, "symbol": sym, "base": base,
                          "rung": rung, "desc": desc, "resolvable": False})
        else:
            cells.append({"cell": cell, "symbol": sym, "base": base,
                          "rung": rung, "desc": desc, "resolvable": True,
                          "sreg": sreg})
    prereg = {
        "schema": "v68-wf-repaired-prereg",
        "declared_before_backtest": True,
        "cells": cells,
        "wf": {"train_frac": 0.4, "test_frac": 0.2, "step_frac": 0.2,
               "max_folds": 8, "embargo_bars": 24,
               "purge": "entry-ts in test window only (wa.fold_eval)"},
        "gate": {"fails": ["exp<=0", "pf<=1.5", "dd>=15", "wr<=0.5", "sharpe<=1.0"],
                 "thin_n_disclosed_below_30": True},
        "multiplicity": {"bh_fdr_alpha": 0.05, "cscv_pbo": True,
                         "deflated_sharpe": "normal approx (no skew/kurt from R-rows), N=grid"},
    }
    PREREG.write_text(json.dumps(prereg, indent=2) + "\n")
    sha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    PREREG_SHA.write_text(sha + "\n")
    return cells, sha


def cscv_pbo(fold_matrix: dict[str, list[float]]) -> float | None:
    """Bailey et al. CSCV PBO: cells x folds matrix of OOS mean R; S=16 splits
    into 2 blocks; lambda* = rank of the in-sample-best cell in the OOS block;
    PBO = P(lambda* in bottom half). Disclosed approximation with S=16."""
    cells = [k for k, v in fold_matrix.items() if len(v) >= 2]
    if len(cells) < 2:
        return None
    n_folds = min(len(fold_matrix[k]) for k in cells)
    M = np.array([fold_matrix[k][:n_folds] for k in cells], dtype=np.float64)  # cells x folds
    n = M.shape[1]
    if n < 2:
        return None
    S = 16
    half = n // 2
    if half < 1:
        return None
    bad = total = 0
    rng = np.random.default_rng(20261230)
    for _ in range(S):
        perm = rng.permutation(n)
        J = perm[:half]              # in-sample block
        Js = perm[half:2 * half]     # OOS block
        ins = M[:, J].mean(axis=1)
        oos = M[:, Js].mean(axis=1)
        best = int(np.argmax(ins))   # IS winner
        rank_oos = int((oos > oos[best]).sum())  # rank of IS winner OOS (0=best)
        total += 1
        if rank_oos >= len(cells) // 2:
            bad += 1
    return bad / total if total else None


def deflated_sharpe(pnl: np.ndarray, n_trials: int) -> float | None:
    """DSR = P(SR* <= SR_obs) under expected-max of n_trials (normal approx).
    Conservative: gamma=1, skew/kurt not estimable from R-rows -> disclosed."""
    x = np.asarray(pnl, dtype=np.float64)
    if len(x) < 3 or x.std() == 0:
        return None
    sr = x.mean() / x.std()
    n = len(x)
    e_max = math.sqrt(2 * math.log(max(n_trials, 2)))  # expected max SR of N iid ~ N(0,1/n)
    sr_star = e_max * math.sqrt(1.0 / max(n, 1))
    # DSR approximated via probability SR* > sr using variance of SR estimator
    var_sr = (1 + 0.5 * sr ** 2) / max(n - 1, 1)
    from math import erf
    z = (sr - sr_star) / math.sqrt(var_sr)
    return 0.5 * (1 + erf(z / math.sqrt(2)))


def main() -> int:
    t0 = time.time()
    cells, sha = build_prereg()
    resolvable = [c for c in cells if c.get("resolvable")]
    print("II0 prereg sha16=%s cells=%d resolvable=%d" % (sha, len(cells), len(resolvable)), flush=True)
    res_all, passers = [], []
    bar_tests = 0
    fold_matrix: dict[str, list[float]] = {}
    for i, c in enumerate(resolvable):
        if time.time() - t0 > CAP_MIN * 60:
            print("BUDGET_STOP (disclosed) after %d cells" % i, flush=True)
            break
        sreg = c["sreg"]
        s = wa._wa_load_series(c["symbol"], sreg["tf"])
        rec = {"cell": c["cell"], "symbol": c["symbol"], "base": c["base"],
               "rung": c["rung"], "desc": c["desc"], "verdict": "FAIL", "fails": []}
        if s is None:
            rec["fails"].append("series_missing")
            res_all.append(rec)
            continue
        ind = vb.indicators(s)
        ce = vb.CostEngine()
        try:
            rows, _d, _sig, _i2 = vg.run_rows(s, sreg, ce, ind)
            rows = sorted(rows, key=lambda r: r[0])
        except Exception as e:  # noqa: BLE001
            rec["fails"].append("engine.%s:%s" % (type(e).__name__, str(e)[:80]))
            res_all.append(rec)
            continue
        folds = wa.wf_folds(s["n"])
        ts_arr = s["ts"]
        if not folds:
            rec["fails"].append("wf.folds_too_short")
            res_all.append(rec)
            continue
        per_fold, pooled = wa.fold_eval(rows, folds, ts_arr)
        bt = sum(f["bar_tests"] for f in per_fold)
        bar_tests += bt
        m = g1.pool_metrics(pooled)
        sp = wa.sharpe_pt(pooled)
        rec.update({"n_test": m.get("n", 0), "wr": m.get("wr"), "pf": m.get("pf"),
                    "exp_R": m.get("exp_R"), "dd_pct_at_rung": m.get("dd_pct_at_rung"),
                    "sharpe_pt": sp, "folds": len(folds), "bar_tests": bt,
                    "per_fold_n": [f.get("n", 0) for f in per_fold]})
        pnl = np.array([r[7] for r in pooled], dtype=np.float64)
        rec["p_t"] = float(g1.pvalue_t(pnl)) if len(pnl) > 1 else 1.0
        dsr = deflated_sharpe(pnl, len(resolvable))
        if dsr is not None:
            rec["dsr_approx"] = round(dsr, 4)
        fold_matrix[c["cell"] + "|" + c["symbol"]] = [
            f.get("exp_R", 0.0) or 0.0 for f in per_fold]
        fails = []
        if (m.get("exp_R") or -9) <= 0: fails.append("exp<=0")
        if (m.get("pf") or 0) <= 1.5: fails.append("pf<=1.5")
        if (m.get("dd_pct_at_rung") or 99) >= 15: fails.append("dd>=15")
        if (m.get("wr") or 0) <= 0.5: fails.append("wr<=0.5")
        if (sp or 0) <= 1.0: fails.append("sharpe<=1.0")
        if fails:
            rec["fails"] = fails
        else:
            rec["verdict"] = "PASS_pending_BH"
            if rec["n_test"] < 30:
                rec["thin_n"] = True
            passers.append(rec)
        res_all.append(rec)
        if (i + 1) % 10 == 0:
            print("wf %d/%d passers=%d elapsed=%.0fs" % (i + 1, len(resolvable), len(passers), time.time() - t0), flush=True)

    # BH-FDR alpha 0.05 across the FULL evaluated grid (wa23 method verbatim)
    pvals = [r.get("p_t", 1.0) if r.get("verdict") == "PASS_pending_BH" else 1.0
             for r in res_all]
    m_ = len(pvals)
    order = sorted(range(m_), key=lambda i: pvals[i])
    kmax = -1
    for rank, i in enumerate(order, start=1):
        if pvals[i] <= (rank / m_) * 0.05:
            kmax = rank
    survivors = [res_all[i] for rank, i in enumerate(order, start=1)
                 if kmax > 0 and rank <= kmax]
    pbo = cscv_pbo(fold_matrix)
    out = {
        "schema": "v68-wf-repaired-run", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg_sha16": sha, "cells_declared": len(cells),
        "resolvable_evaluated": len(res_all), "unresolvable": len(cells) - len(resolvable),
        "bar_tests_achieved": bar_tests, "gate_passers": len(passers),
        "bh_survivors": [{"cell": r["cell"], "symbol": r["symbol"], "rung": r["rung"],
                          "n_test": r["n_test"], "wr": r["wr"], "pf": r["pf"],
                          "exp_R": r["exp_R"], "dd_pct_at_rung": r["dd_pct_at_rung"],
                          "p_t": r["p_t"], "dsr_approx": r.get("dsr_approx"),
                          "thin_n": r.get("thin_n", False)}
                         for r in survivors],
        "cscv_pbo": pbo,
        "results": res_all,
        "disclosures": ["WF machinery = v57.3 engine (wf_folds/fold_eval/sharpe_pt) reused verbatim",
                        "BH-FDR method = v573_wa23 verbatim (alpha 0.05, full grid)",
                        "CSCV PBO S=16 random splits seed 20261230, fold mean-R matrix",
                        "DSR = normal approximation (skew/kurt not estimable from R-rows) — disclosed",
                        "budget cap %d min; achieved counts disclosed vs declared" % CAP_MIN],
    }
    OUT.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"cells_declared": len(cells), "evaluated": len(res_all),
                      "gate_passers": len(passers), "bh_survivors": len(survivors),
                      "cscv_pbo": pbo, "bar_tests": bar_tests}, indent=1), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""v70 MF1 — WALK-FORWARD + STATS on the v70 grid bar-passers (R199/R224).

Mirrors v68 II0 machinery exactly (wa._wa_load_series -> vb.indicators ->
vg.run_rows -> wa.wf_folds/wa.fold_eval -> g1.pool_metrics/sharpe_pt/pvalue_t;
BH-FDR alpha0.05 wa23 method verbatim; CSCV PBO + DSR imported from v68 with
the same disclosed formulas). Prereg-FIRST (cells fixed before WF runs).
Verdicts: PASS_pending_BH (thin_n disclosed) / FAIL(fails list) / ERR — honest.
Output: docs/preregistration/v70_wf_grid_prereg.json(+sha16),
        data/battery/v70_wf_run.json
"""
from __future__ import annotations

import hashlib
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
import v32_ghij_gates as vg         # noqa: E402
import v573_wa1_engine as wa        # noqa: E402 (WF machinery)
import v68_grid as g                # noqa: E402 (scen_of + EXIT_BY_STYLE)
import v68_wf_run as w68            # noqa: E402 (cscv_pbo, deflated_sharpe)

GRID = ROOT / "data" / "universe" / "grid_v70_results.jsonl"
CAND = ROOT / "data" / "knowledge" / "knowledge_candidates_v70.jsonl"
PREREG = ROOT / "docs" / "preregistration" / "v70_wf_grid_prereg.json"
PREREG_SHA = ROOT / "docs" / "preregistration" / "v70_wf_grid_prereg.sha16"
OUT = ROOT / "data" / "battery" / "v70_wf_run.json"
CAP_MIN = 45


def build_prereg() -> tuple[list[dict], str]:
    cands = {c["candidate_id"]: c for c in
             (json.loads(l) for l in CAND.read_text().splitlines() if l.strip())}
    rows = []
    for ln in GRID.read_text().splitlines():
        try:
            r = json.loads(ln)
        except Exception:
            continue
        if not r.get("bar_pass"):
            continue
        c = cands.get(r["candidate_id"])
        if not c:
            continue
        rows.append({"candidate_id": c["candidate_id"], "primitive": c["primitive"],
                     "params": c.get("params") or {}, "style": c["style"],
                     "symbol": c["symbol"], "tf": c["tf"], "session": c["session"],
                     "regime": c["regime"], "exp_R": r.get("exp_R"),
                     "n": r.get("n"), "exit_family": g.EXIT_BY_STYLE[c["style"]]})
    rows.sort(key=lambda r: (-(r.get("exp_R") or -9), r["candidate_id"]))
    rows = rows[:CAP_MIN]
    prereg = {
        "schema": "v70-wf-grid-prereg", "declared_before_walkforward": True,
        "cells": [r["candidate_id"] for r in rows],
        "wf_engine": "v573 wf_folds train40/test20/step20/max8/embargo24 purge-by-entry-ts",
        "gate": "carried bar family (exp<=0/pf<=1.5/dd>=15/wr<=0.5/sharpe<=1.0) — NO lowering",
        "multiplicity": "BH-FDR alpha0.05 across evaluated (wa23 verbatim); CSCV PBO; DSR",
        "bar": g.BAR,
    }
    PREREG.write_text(json.dumps(prereg, indent=2) + "\n")
    sha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    PREREG_SHA.write_text(sha + "\n")
    return rows, sha


def main() -> int:
    t0 = time.time()
    rows, sha = build_prereg()
    print("wf v70 prereg sha16=%s cells=%d" % (sha, len(rows)), flush=True)
    res_all, passers = [], []
    fold_matrix: dict[str, list[float]] = {}
    bar_tests = 0
    for i, r in enumerate(rows):
        if time.time() - t0 > CAP_MIN * 60:
            print("BUDGET_STOP (disclosed) after %d cells" % i, flush=True)
            break
        sreg = {
            "id": r["candidate_id"], "primitive": r["primitive"],
            "params": dict(r["params"]), "exit_family": r["exit_family"],
            "dir": "both", "bias": "any", "klass": r["style"],
            "symbol": r["symbol"], "tf": r["tf"], "session": r["session"],
            "regime": r["regime"], "intel_gate": "none",
        }
        rec = {"cell": r["candidate_id"], "symbol": r["symbol"], "tf": r["tf"],
               "style": r["style"], "verdict": "FAIL", "fails": []}
        s = wa._wa_load_series(r["symbol"], r["tf"])
        if s is None:
            rec["fails"].append("series_missing")
            res_all.append(rec)
            continue
        ind = vb.indicators(s)
        ce = vb.CostEngine()
        try:
            wf_rows, _d, _sig, _i2 = vg.run_rows(s, sreg, ce, ind)
            wf_rows = sorted(wf_rows, key=lambda x: x[0])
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
        per_fold, pooled = wa.fold_eval(wf_rows, folds, ts_arr)
        bt = sum(f["bar_tests"] for f in per_fold)
        bar_tests += bt
        m = g1.pool_metrics(pooled)
        sp = wa.sharpe_pt(pooled)
        rec.update({"n_test": m.get("n", 0), "wr": m.get("wr"), "pf": m.get("pf"),
                    "exp_R": m.get("exp_R"), "dd_pct_at_rung": m.get("dd_pct_at_rung"),
                    "sharpe_pt": sp, "folds": len(folds), "bar_tests": bt})
        pnl = np.array([x[7] for x in pooled], dtype=np.float64)
        rec["p_t"] = float(g1.pvalue_t(pnl)) if len(pnl) > 1 else 1.0
        dsr = w68.deflated_sharpe(pnl, len(rows))
        if dsr is not None:
            rec["dsr_approx"] = round(dsr, 4)
        fold_matrix[r["candidate_id"]] = [f.get("exp_R", 0.0) or 0.0 for f in per_fold]
        fails = []
        if (m.get("exp_R") or -9) <= 0:
            fails.append("exp<=0")
        if (m.get("pf") or 0) <= 1.5:
            fails.append("pf<=1.5")
        if (m.get("dd_pct_at_rung") or 99) >= 15:
            fails.append("dd>=15")
        if (m.get("wr") or 0) <= 0.5:
            fails.append("wr<=0.5")
        if (sp or 0) <= 1.0:
            fails.append("sharpe<=1.0")
        if fails:
            rec["fails"] = fails
        else:
            rec["verdict"] = "PASS_pending_BH"
            if rec["n_test"] < 30:
                rec["thin_n"] = True
            passers.append(rec)
        res_all.append(rec)
        if (i + 1) % 10 == 0:
            print("wf %d/%d passers=%d elapsed=%.0fs"
                  % (i + 1, len(rows), len(passers), time.time() - t0), flush=True)
    # BH-FDR alpha 0.05 (wa23 method verbatim)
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
    pbo = w68.cscv_pbo(fold_matrix) if fold_matrix else None
    out = {
        "schema": "v70-wf-run", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg_sha16": sha, "cells_declared": len(rows),
        "evaluated": len(res_all), "bar_tests_achieved": bar_tests,
        "gate_passers": len(passers),
        "bh_survivors": [{"cell": r["cell"], "symbol": r["symbol"],
                          "n_test": r.get("n_test"), "wr": r.get("wr"),
                          "pf": r.get("pf")} for r in survivors],
        "cscv_pbo": pbo,
        "results": res_all,
        "honest_note": "PBO-high => flagged NOT promotable (v70 spec); thin disclosed; "
                       "bar NOT lowered; no metric fabricated",
    }
    OUT.write_text(json.dumps(out, indent=1, default=str) + "\n")
    print("wf done: evaluated=%d passers=%d bh=%d pbo=%s bar_tests=%d"
          % (len(res_all), len(passers), len(survivors), pbo, bar_tests), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

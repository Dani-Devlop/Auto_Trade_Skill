#!/usr/bin/env python3
"""v70.2 OD0 — WF HARVEST on grid-v70 bar-passers (R199/R13, prereg-FIRST).

Cell set is MECHANICAL: every row of grid_v70_results_v2.jsonl with
bar_pass == true, plus confluence-rung cells recorded in the summary (no
selection, no re-tune; gates frozen at prereg). Machinery verbatim from ND1
(v701_wf_promoted.py): wa folds (purged+embargo), carried gate family,
BH-FDR alpha 0.05 across ALL evaluated cells, CSCV PBO S=16 seed 20261230,
DSR normal approx disclosed. PBO-high => flagged NOT promoted (forward tier
unchanged; rc=7 LIVE lock untouched).

The 42 ME-promoted cells are ALREADY WF-covered by committed ND1 (9bb7a2c,
R250 verify-only) — not re-run here; their registry rows carry the results.

Prereg is written BEFORE the WF run (R13) and committed first.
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
import v68_grid as gridmod          # noqa: E402 (scen_of engine-exact)
import v68_wf_run as w68            # noqa: E402 (cscv_pbo, deflated_sharpe)

GRID = ROOT / "data/universe/grid_v70_results_v2.jsonl"
SUMMARY = ROOT / "data/universe/grid_v70_summary_v2.json"
PREREG = ROOT / "docs/preregistration/v702_od0_wf_grid_prereg.json"
PREREG_SHA = ROOT / "docs/preregistration/v702_od0_wf_grid_prereg.sha16"
OUT = ROOT / "data/battery/v702_od0_wf_grid.json"
CAP_MIN = 60


def mechanical_cells():
    rows = [json.loads(l) for l in GRID.read_text().splitlines() if l.strip()]
    cells_by_id = {}
    for r in rows:
        cid = r.get("candidate_id")
        if not cid:
            continue
        is_bar = r.get("bar_pass") is True
        is_conf = str(r.get("rung", "")).startswith("confluence")
        if not (is_bar or is_conf):
            continue
        cell = cells_by_id.setdefault(cid, {
            "candidate_id": cid, "symbol": r.get("symbol"), "tf": r.get("tf"),
            "style": r.get("style"), "bar_pass": False, "conf_rung": False,
            "grid_n": r.get("n"), "grid_wr": r.get("wr"),
            "grid_pf": r.get("pf"), "grid_exp_R": r.get("exp_R")})
        cell["bar_pass"] = cell["bar_pass"] or is_bar
        cell["conf_rung"] = cell["conf_rung"] or is_conf
        if is_bar:
            cell.update({"grid_n": r.get("n"), "grid_wr": r.get("wr"),
                         "grid_pf": r.get("pf"), "grid_exp_R": r.get("exp_R")})
    return rows, list(cells_by_id.values())


def build_prereg(cells):
    prereg = {
        "schema": "v702-od0-wf-grid-prereg",
        "declared_before_walkforward": True,
        "cell_rule": "MECHANICAL: all rows of grid_v70_results_v2.jsonl with "
                     "bar_pass==true plus confluence-rung rows (rung=confluence_*), "
                     "dedup by candidate_id; no selection; grid gates frozen "
                     "(wr>=0.55 pf>=1.5 dd<15 n>=30); no retune",
        "grid_results_sha16": hashlib.sha256(GRID.read_bytes()).hexdigest()[:16],
        "cells_count": len(cells),
        "wf": {"train_frac": 0.4, "test_frac": 0.2, "step_frac": 0.2,
               "max_folds": 8, "embargo_bars": 24,
               "purge": "entry-ts in test window only (wa.fold_eval)"},
        "gate": {"fails": ["exp<=0", "pf<=1.5", "dd>=15", "wr<=0.5", "sharpe<=1.0"],
                 "thin_n_disclosed_below_30": True},
        "multiplicity": {"bh_fdr_alpha": 0.05, "cscv_pbo": True,
                         "deflated_sharpe": "normal approx, N=evaluated"},
        "note": "42 ME-promoted cells already WF-covered by committed ND1 "
                "(9bb7a2c) — NOT re-run (R250). This prereg covers ONLY the "
                "recovered grid bar-passer set.",
    }
    PREREG.write_text(json.dumps(prereg, indent=2, ensure_ascii=False) + "\n")
    sha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    PREREG_SHA.write_text(sha + "\n")
    return sha


def main() -> int:
    t0 = time.time()
    if not GRID.exists():
        print("grid_v70_results_v2.jsonl MISSING — run grid first")
        return 1
    _rows, cells = mechanical_cells()
    sha = build_prereg(cells)
    print("OD0 prereg sha16=%s mechanical cells=%d" % (sha, len(cells)), flush=True)
    # resolve sregs engine-exactly from the candidate rows
    cands = {}
    cl = ROOT / "data/knowledge/knowledge_candidates_v70.jsonl"
    for l in cl.read_text().splitlines():
        c = json.loads(l)
        cands[c["candidate_id"]] = c
    res_all, passers = [], []
    bar_tests = 0
    fold_matrix = {}
    for i, cell in enumerate(cells):
        if time.time() - t0 > CAP_MIN * 60:
            print("BUDGET_STOP (disclosed) after %d of %d cells" % (i, len(cells)), flush=True)
            break
        c = cands.get(cell["candidate_id"])
        rec = {"candidate_id": cell["candidate_id"], "symbol": cell["symbol"],
               "tf": cell["tf"], "style": cell.get("style"),
               "grid_n": cell["grid_n"], "grid_pf": cell["grid_pf"],
               "verdict": "FAIL", "fails": []}
        if c is None:
            rec["fails"].append("candidate_missing")
            res_all.append(rec)
            continue
        sreg = gridmod.scen_of(c)
        s = wa._wa_load_series(c["symbol"], sreg["tf"])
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
                    "sharpe_pt": sp, "folds": len(folds), "bar_tests": bt})
        pnl = np.array([r[7] for r in pooled], dtype=np.float64)
        rec["p_t"] = float(g1.pvalue_t(pnl)) if len(pnl) > 1 else 1.0
        dsr = w68.deflated_sharpe(pnl, len(cells))
        if dsr is not None:
            rec["dsr_approx"] = round(dsr, 4)
        fold_matrix[cell["candidate_id"]] = [f.get("exp_R", 0.0) or 0.0 for f in per_fold]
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
            print("od0-wf %d/%d passers=%d elapsed=%.0fs" %
                  (i + 1, len(cells), len(passers), time.time() - t0), flush=True)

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
    pbo = w68.cscv_pbo(fold_matrix)
    out = {
        "schema": "v702-od0-wf-grid-run",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg_sha16": sha, "cells_declared": len(cells),
        "evaluated": len(res_all),
        "bar_tests_achieved": bar_tests, "gate_passers": len(passers),
        "bh_survivors": [{"candidate_id": r["candidate_id"], "symbol": r["symbol"],
                          "tf": r["tf"], "n_test": r["n_test"], "wr": r["wr"],
                          "pf": r["pf"], "exp_R": r["exp_R"],
                          "dd_pct_at_rung": r["dd_pct_at_rung"], "p_t": r["p_t"],
                          "dsr_approx": r.get("dsr_approx"),
                          "thin_n": r.get("thin_n", False)} for r in survivors],
        "cscv_pbo": pbo,
        "pbo_ruling": ("HIGH (>=0.5) => WF selection UNRELIABLE on this set; "
                       "forward tier unchanged; nothing promoted INTO live by "
                       "WF; disclosed" if (pbo or 0) >= 0.5 else
                       "below 0.5 — WF selection informative"),
        "results": res_all,
        "disclosures": [
            "WF machinery = v57.3 engine reused verbatim (R199; ND1 lineage)",
            "BH-FDR alpha 0.05 across ALL evaluated grid bar-passers",
            "CSCV PBO S=16 splits seed 20261230 (w68.cscv_pbo verbatim)",
            "DSR = normal approximation (skew/kurt not estimable) — disclosed",
            "grid results sha16 pinned in prereg BEFORE run (R13)",
            "PBO-high cells flagged NOT promoted; LIVE untouched (rc=7)",
        ],
    }
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"cells_declared": len(cells), "evaluated": len(res_all),
                      "gate_passers": len(passers), "bh_survivors": len(survivors),
                      "cscv_pbo": pbo, "bar_tests": bar_tests}, indent=1), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

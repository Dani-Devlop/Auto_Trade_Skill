#!/usr/bin/env python3
"""v70.1 ND1 — WALK-FORWARD + STATS on the 93-cell paper registry (R199/R224).

Prereg-FIRST: the registry (v70_paper_allowlist_v2.json) was fixed BEFORE any
WF — it was built for FORWARD WIRING (parity vs committed ledger rows), not
selected by WF. This runner re-derives each entry's sreg engine-exactly
(base+rung via the ladder variants table), then runs the SAME machinery as
v68 II0 (anchored purged+embargo WF; carried gate family; BH-FDR alpha 0.05
across the full evaluated grid; CSCV PBO S=16 seed 20261230; DSR normal
approx disclosed). Verdicts honest; thin_n disclosed; PBO-high cells flagged
NOT promoted by WF (forward tier unchanged — R-carry: demo=paper learning
field; LIVE untouched, rc=7).

Output: docs/preregistration/v701_wf_promoted_prereg.json(+.sha16),
        data/battery/v701_wf_promoted.json
"""
from __future__ import annotations

import hashlib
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
import v573_wa1_engine as wa        # noqa: E402 (WF machinery)
import v68_repair_ladder as rl      # noqa: E402
import v68_wf_run as w68            # noqa: E402 (cscv_pbo, deflated_sharpe)

ALLOW_V2 = ROOT / "data/universe/v70_paper_allowlist_v2.json"
PREREG = ROOT / "docs/preregistration/v701_wf_promoted_prereg.json"
PREREG_SHA = ROOT / "docs/preregistration/v701_wf_promoted_prereg.sha16"
OUT = ROOT / "data/battery/v701_wf_promoted.json"
CAP_MIN = 45


def resolve(e: dict):
    sreg = rl.scen_of(e["base"], e["symbol"])
    if sreg is None:
        return None
    rung = e.get("rung") or "base"
    if rung == "base":
        return sreg
    for r, _d, v in rl.variants(sreg):
        if r == rung:
            return v
    return None


def build_prereg():
    al = json.loads(ALLOW_V2.read_text())
    entries = al.get("entries") or []
    cells = []
    for e in sorted(entries, key=lambda x: (x["klass"], x["symbol"])):
        sreg = resolve(e)
        cells.append({"cell": e["klass"], "symbol": e["symbol"],
                      "base": e["base"], "rung": e["rung"],
                      "source": e["source"], "resolvable": sreg is not None,
                      **({"sreg": sreg} if sreg else {})})
    prereg = {
        "schema": "v701-wf-promoted-prereg",
        "declared_before_walkforward": True,
        "registry_fixed_by": "v701_allowlist_v2.py (forward wiring parity; "
                             "pre-dates any WF run)",
        "registry_sha16": hashlib.sha256(ALLOW_V2.read_bytes()).hexdigest()[:16],
        "cells": [{k: c[k] for k in c if k != "sreg"} for c in cells],
        "wf": {"train_frac": 0.4, "test_frac": 0.2, "step_frac": 0.2,
               "max_folds": 8, "embargo_bars": 24,
               "purge": "entry-ts in test window only (wa.fold_eval)"},
        "gate": {"fails": ["exp<=0", "pf<=1.5", "dd>=15", "wr<=0.5",
                           "sharpe<=1.0"],
                 "thin_n_disclosed_below_30": True},
        "multiplicity": {"bh_fdr_alpha": 0.05, "cscv_pbo": True,
                         "deflated_sharpe": "normal approx, N=evaluated"},
    }
    PREREG.write_text(json.dumps(prereg, indent=2, ensure_ascii=False) + "\n")
    sha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    PREREG_SHA.write_text(sha + "\n")
    return cells, sha


def main() -> int:
    t0 = time.time()
    cells, sha = build_prereg()
    resolvable = [c for c in cells if c.get("resolvable")]
    print("ND1 prereg sha16=%s cells=%d resolvable=%d" %
          (sha, len(cells), len(resolvable)), flush=True)
    res_all, passers = [], []
    bar_tests = 0
    fold_matrix = {}
    for i, c in enumerate(resolvable):
        if time.time() - t0 > CAP_MIN * 60:
            print("BUDGET_STOP (disclosed) after %d cells" % i, flush=True)
            break
        sreg = c["sreg"]
        s = wa._wa_load_series(c["symbol"], sreg["tf"])
        rec = {"cell": c["cell"], "symbol": c["symbol"], "base": c["base"],
               "rung": c["rung"], "source": c["source"],
               "verdict": "FAIL", "fails": []}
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
        rec.update({"n_test": m.get("n", 0), "wr": m.get("wr"),
                    "pf": m.get("pf"), "exp_R": m.get("exp_R"),
                    "dd_pct_at_rung": m.get("dd_pct_at_rung"), "sharpe_pt": sp,
                    "folds": len(folds), "bar_tests": bt,
                    "per_fold_n": [f.get("n", 0) for f in per_fold]})
        pnl = np.array([r[7] for r in pooled], dtype=np.float64)
        rec["p_t"] = float(g1.pvalue_t(pnl)) if len(pnl) > 1 else 1.0
        dsr = w68.deflated_sharpe(pnl, len(resolvable))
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
        if (i + 1) % 15 == 0:
            print("wf %d/%d passers=%d elapsed=%.0fs" %
                  (i + 1, len(resolvable), len(passers),
                   time.time() - t0), flush=True)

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
        "schema": "v701-wf-promoted-run",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg_sha16": sha, "cells_declared": len(cells),
        "resolvable_evaluated": len(res_all),
        "unresolvable": len(cells) - len(resolvable),
        "bar_tests_achieved": bar_tests, "gate_passers": len(passers),
        "bh_survivors": [{"cell": r["cell"], "symbol": r["symbol"],
                          "rung": r["rung"], "n_test": r["n_test"],
                          "wr": r["wr"], "pf": r["pf"], "exp_R": r["exp_R"],
                          "dd_pct_at_rung": r["dd_pct_at_rung"],
                          "p_t": r["p_t"], "dsr_approx": r.get("dsr_approx"),
                          "thin_n": r.get("thin_n", False)}
                         for r in survivors],
        "cscv_pbo": pbo,
        "pbo_ruling": ("HIGH (>=0.5) => WF selection UNRELIABLE on this set; "
                       "forward tier unchanged; nothing promoted INTO live by "
                       "WF; disclosed" if (pbo or 0) >= 0.5 else
                       "below 0.5 — WF selection informative"),
        "results": res_all,
        "disclosures": [
            "WF machinery = v57.3 engine reused verbatim (R199)",
            "BH-FDR = v573_wa23 verbatim (alpha 0.05, full evaluated grid)",
            "CSCV PBO S=16 splits seed 20261230 (w68.cscv_pbo verbatim)",
            "DSR = normal approximation (skew/kurt not estimable) — disclosed",
            "prereg built FROM the forward-wiring registry (fixed before WF)",
            "budget cap %d min; achieved counts disclosed vs declared" % CAP_MIN,
        ],
    }
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"cells_declared": len(cells),
                      "evaluated": len(res_all),
                      "gate_passers": len(passers),
                      "bh_survivors": len(survivors), "cscv_pbo": pbo,
                      "bar_tests": bar_tests}, indent=1), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

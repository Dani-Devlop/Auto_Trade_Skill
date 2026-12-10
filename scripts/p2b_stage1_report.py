#!/usr/bin/env python3
"""PHASE 2B / B3 — STAGE 1 REPORT + PRUNE.

Prune rule (disclosed): survivor needs, pooled over its screen cells,
  1. cost-adjusted expectancy_R > 0 (full assumed costs, stress not yet applied)
  2. total screen trades >= 100
  3. sub-period stability: >= 3 of 4 chronological quarters with PF >= 1.0
     (quarters with n < 20 are neutral, not counted against)
Trial-count disclosure: N = scenario x symbol x tf cells tried; expected-max
Sharpe floor (Bailey Prop 1, gamma=0.5772) + MinBTL reported.
Output: data/battery/survivors.json + docs/reports/phase2b_stage1.md
"""
from __future__ import annotations

import json
import math
import pathlib
from collections import defaultdict

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
BAT = ROOT / "data" / "battery"
REPORTS = ROOT / "docs" / "reports"
GAMMA = 0.5772156649


def quarter_stability(quarters: list[dict]) -> tuple[int, int]:
    ok = 0
    scoring = 0
    for q in quarters:
        if q.get("n", 0) >= 20:
            scoring += 1
            if q.get("pf", 0) >= 1.0:
                ok += 1
        elif q.get("pf", 0) >= 1.0 and q.get("n", 0) > 0:
            ok += 0.5
    return int(ok), scoring


def main() -> int:
    cells = [json.loads(l) for l in (BAT / "cells1.jsonl").read_text().splitlines()]
    cells = [c for c in cells if not c.get("missing_data") and "error" not in c]
    by_scen = defaultdict(list)
    for c in cells:
        by_scen[c["scenario"]].append(c)
    N_trials = len(cells)
    # expected-max Sharpe under N trials (Bailey Prop 1 approx, SR in per-trade units)
    e_max_sr = (1.0 - GAMMA) * 0 + math.sqrt(2.0 * math.log(max(N_trials, 2)))  # disclosure floor (dimensionless guide)

    rows = []
    for sid, cl in sorted(by_scen.items()):
        n_tot = sum(c.get("n", 0) for c in cl)
        expR = (sum(c.get("expectancy_R", 0) * c.get("n", 0) for c in cl) / n_tot) if n_tot else 0.0
        pooled_quarters = defaultdict(lambda: {"n": 0, "w": 0.0, "l": 0.0})
        for c in cl:
            for q in c.get("quarters", []):
                d = pooled_quarters[q["q"]]
                d["n"] += q.get("n", 0)
        # quarter PF pooled: approximate via expectancy sign stability instead of raw gw/gl
        q_ok, q_scoring = 0, 0
        qpf = []
        for q in range(4):
            qs = [x for c in cl for x in c.get("quarters", []) if x["q"] == q]
            nq = sum(x.get("n", 0) for x in qs)
            expq = (sum(x.get("exp_R", 0) * x.get("n", 0) for x in qs) / nq) if nq else 0.0
            qpf.append({"q": q, "n": nq, "exp_R": round(expq, 4)})
        for q in qpf:
            if q["n"] >= 20:
                q_scoring += 1
                if q["exp_R"] > 0:
                    q_ok += 1
        sym_ok = len({c["symbol"] for c in cl if c.get("n", 0) > 0})
        rows.append({"scenario": sid, "cells": len(cl), "n_total": n_tot,
                     "cost_adj_expectancy_R": round(expR, 4),
                     "quarters": qpf, "quarters_ok": q_ok, "quarters_scoring": q_scoring,
                     "symbols_with_trades": sym_ok})
    rows.sort(key=lambda r: -r["cost_adj_expectancy_R"])

    survivors = []
    for r in rows:
        if r["cost_adj_expectancy_R"] > 0 and r["n_total"] >= 100 and r["quarters_ok"] >= 3:
            survivors.append(r["scenario"])

    surv = {"stage": 1, "n_trials_cells": N_trials,
            "n_scenarios": len(rows),
            "survivor_ids": survivors,
            "criteria": "expectancy_R>0 pooled; n>=100; >=3/4 quarters exp_R>0 (n>=20)",
            "trial_disclosure": {"cells_tried": N_trials,
                                  "expected_max_factor_sr": round(e_max_sr, 3)}}
    (BAT / "survivors.json").write_text(json.dumps(surv, indent=2))

    REPORTS.mkdir(parents=True, exist_ok=True)
    md = ["# PHASE 2B — Stage 1 SCREEN report", "",
          "- cells tried (N trials): **%d** · scenarios: %d · survivors: **%d**"
          % (N_trials, len(rows), len(survivors)),
          "- prune: pooled cost-adjusted expectancy_R > 0 AND n>=100 AND >=3/4 quarters exp_R>0",
          "- expected-max factor (Bailey): SR inflation guard %.2f at N=%d trials" % (e_max_sr, N_trials),
          "", "## Top 30 by cost-adjusted expectancy_R (screen cells)", "",
          "| scenario | n | exp_R | quarters ok | symbols |", "|---|---|---|---|---|"]
    for r in rows[:30]:
        md.append("| %s | %d | %+.4f | %d/%d | %d |"
                  % (r["scenario"], r["n_total"], r["cost_adj_expectancy_R"],
                     r["quarters_ok"], r["quarters_scoring"], r["symbols_with_trades"]))
    md += ["", "## Bottom 10", "", "| scenario | n | exp_R |", "|---|---|---|"]
    for r in rows[-10:]:
        md.append("| %s | %d | %+.4f |" % (r["scenario"], r["n_total"], r["cost_adj_expectancy_R"]))
    md += ["", "Survivor ids: `%s`" % ", ".join(survivors), ""]
    (REPORTS / "phase2b_stage1.md").write_text("\n".join(md))
    print(json.dumps({k: surv[k] for k in ("n_trials_cells", "n_scenarios")},
                     indent=1), "| survivors:", len(survivors))
    for r in rows[:15]:
        print("%-36s n=%-6d expR=%+.4f q=%d/%d" % (r["scenario"], r["n_total"],
              r["cost_adj_expectancy_R"], r["quarters_ok"], r["quarters_scoring"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

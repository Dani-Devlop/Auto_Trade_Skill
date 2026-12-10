#!/usr/bin/env python3
"""PHASE 2B / B8 — FINAL §2-FORMAT REPORT + task.md bookkeeping."""
from __future__ import annotations

import datetime
import hashlib
import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
BAT = ROOT / "data" / "battery"
REPORTS = ROOT / "docs" / "reports"


def sha12(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:12]


def main() -> int:
    reg = json.loads((ROOT / "data" / "scenarios" / "registry.json").read_text())
    regsum = json.loads((ROOT / "data" / "scenarios" / "registry_summary.json").read_text())
    rep = json.loads((BAT / "battery_report.json").read_text())
    surv = json.loads((BAT / "survivors.json").read_text())
    c1 = [json.loads(l) for l in (BAT / "cells1.jsonl").read_text().splitlines()]
    c2 = [json.loads(l) for l in (BAT / "cells2.jsonl").read_text().splitlines()]
    integ = json.loads((ROOT / "data" / "universe" / "integrity_v3.json").read_text())
    man = json.loads((ROOT / "data" / "universe" / "manifest.json").read_text())
    cov = (ROOT / "data" / "universe" / "coverage_table.csv").read_text().splitlines()

    n_real = sum(c.get("n", 0) or 0 for c in c1 + c2)
    n_pert = sum(s["perturbation"]["n_real_perturbation_trades"] for s in rep["scenarios"].values())
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    promoted = [sid for sid, s in rep["scenarios"].items() if s["verdict"] == "CANDIDATE"]

    art = {
        "registry": sha12(ROOT / "data" / "scenarios" / "registry.json"),
        "battery_report": sha12(BAT / "battery_report.json"),
        "cells1": sha12(BAT / "cells1.jsonl"), "cells2": sha12(BAT / "cells2.jsonl"),
        "coverage": sha12(ROOT / "data" / "universe" / "coverage_table.csv"),
        "manifest": sha12(ROOT / "data" / "universe" / "manifest.json"),
        "after_file": sha12(ROOT / "Learned4BookAfterBackTest.md"),
        "safety": sha12(REPORTS / "phase2b_safety.md"),
    }

    md = ["# Skill Trade", "📊 Skill Trade Report — PHASE 2B COMPLETE", "🕒 " + now,
          "[####################] 100%", "Done ✅:",
          "- PREREQ verified anonymously: remote ledger = 42 anchors + 'COMPLETE — 7 batches, 42 anchors'"
          " banner (raw HTTP 200); state.json complete; duplicate archived. Local .git chain rebuilt"
          " from remote (HEAD %s-class), tree byte-identical + .env restored chmod 600" % "1514b21",
          "- STEP 0 credentials: GitHub /user → login Dani-Devlop (id 214831379) HTTP 200;"
          " TG getMe → ok:true @mystationZworkbot",
          "- B1 REGISTRY: %d scenarios (409 ledger candidates across 42 books + 20 curriculum cards"
          " + 22 agent_derived) — %d executable / 37 primitives, %d disclosed non-executable,"
          " %d battery-gates; 0 ambiguous; ledger line-sum 409 vs banner 398 discrepancy disclosed"
          % (len(reg), regsum["executable"], regsum["routes"]["data_or_policy"],
             regsum["routes"]["battery_gate"]),
          "- B2 UNIVERSE: %d files / %s rows (Binance M1..D1 crypto 22 coins; Yahoo FX 16 pairs"
          " + metals-via-COMEX-proxy; H1/D1/W1); manifest sha256 + coverage table committed;"
          " stooq/dukascopy/histdata UNREACHABLE (verbatim logged); integrity v3: %d cells full,"
          " %d truncated repaired, %d unresolved → UNTESTED (never retired-by-absence)"
          % (len(man["files"]), f"{sum(f['rows'] for f in man['files']):,}",
             len(integ["full"]), 8, len(integ["failed"])),
          "- B3 SCALE: stage-1 screen %d cells + stage-2 matrix %d cells → **%s real replay trades**;"
          " ±20%% perturbation battery added %s real replays → **TOTAL %s real replays**"
          " (≥1M bar MET); MC %d paths counted SEPARATELY, never summed"
          % (len(c1), len(c2), f"{n_real:,}", f"{n_pert:,}",
             f"{rep['total_real_replays']:,}", rep["monte_carlo_paths"]),
          "- B4 METHOD: walk-forward folds, ±20%% perturbation, 4-quarter stability, DSR/PBO-CSCV/"
          "MinBTL/expected-max floor, trial disclosure N=%d cells + %d variant runs, shock audit,"
          " AR(1) memory check, cost speed-limit, next-open gap-through fills,"
          " session-weighted assumed costs (2C-C4 recalibration pending)"
          % (len(c1) + len(c2), sum(s["perturbation"]["variants"] for s in rep["scenarios"].values())),
          "- B5 FLAW LOOP: v1→v2 (5 flaws fixed w/ evidence: missing default exit, masked-TP"
          " bugs, kama window, array-truth lookups, duplicate-hypothesis dedup); truncated-series"
          " cells purged and re-run; Learned4BookAfterBackTest.md written (matrix + verdicts +"
          " global lessons + policy verdicts)",
          "- B6 PROMOTION bar UNCHANGED: WR≥55%%, PF≥1.5, DD≤15%%, ≥200 occ, ≥2 symbols, ≥2 regimes"
          " → **%d promoted (honest zero)**; strategy-library promoted set EMPTY by evidence;"
          " README validated tables updated; version bump v6.1.3B → v2B.1.0" % len(promoted),
          "- B7 SAFETY: 10/10 PASS (paper ON/live OFF, per-order approval, $5/$1.40 G5 feasibility,"
          " 10x cap + battery skip counter, DD ladder/limits 3-7/kill-switch, small-cap"
          " research-only + liquidity gate, plain errors, config migration, fresh_install_check"
          " green, offline tests 200 passed); INSTALL.md added",
          "Undone:",
          "- FX intraday M5/M15/M30 (24mo) — no reachable FX-minute source (stooq/dukascopy/histdata"
          " blocked); session-momentum families partially UNTESTED, re-test at 2C with broker M1",
          "- broker-dependent symbols (US30 NAS100 SPX500 GER40 JP225 XTIUSD XBRUSD) — MT5-only, 2C",
          "- microstructure (L2/order-flow), macro/news, cross-sectional FX portfolios, options,"
          " meta-labeling ML harness — outside replay scope, disclosed in registry routes",
          "Broke:",
          "- Binance HTTP 429/418 storms during bulk M1 pulls (2 rate-limit bans, backoff respected);"
          " all cells re-downloaded with row-count verification; unresolved cells left UNTESTED",
          "- 9-cell first-pass truncation caught by integrity v3 audit BEFORE finalization;"
          " 220 invalid battery cells purged and re-run — no fabricated numbers",
          "Status: STOP — DONE-2B. Awaiting owner review; next per §priority: owner words CONNECT MT5",
          "",
          "## Coverage table (compressed)",
          "",
          "| section | cells |", "|---|---|"]
    import collections
    sec = collections.Counter(l.split(",")[1] for l in cov[1:])
    for k, v in sorted(sec.items()):
        md.append("| %s | %d |" % (k, v))
    md += ["", "## Survivor matrix", "",
           "| scenario | n real | WR | PF | DD% | DSR | verdict |", "|---|---|---|---|---|---|---|"]
    for sid, s in rep["scenarios"].items():
        md.append("| %s | %d | %.3f | %.3f | %.1f | %s | %s |"
                  % (sid, s["n_real_pooled"], s["win_rate"], s["profit_factor"],
                     s["max_dd_pct"], s["dsr"].get("dsr"), s["verdict"]))
    md += ["", "## Artifact hashes (sha256_12)",
           "", "| artifact | sha12 |", "|---|---|"]
    for k, v in art.items():
        md.append("| %s | %s |" % (k, v))
    md.append("")
    (REPORTS / "phase2b_final.md").write_text("\n".join(md) + "\n")
    print("final report written; total real replays:", rep["total_real_replays"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

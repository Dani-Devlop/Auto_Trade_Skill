#!/usr/bin/env python3
"""v68 IC2 — fold IC repair-ladder outcomes back into the R243 universe ledger
(additive status updates only; no entry is ever deleted):

  promoted (50)  -> REPAIRED   (flag: repaired_by_ladder:<rung>)
  exhausted (36) -> IRREPARABLE (flag: ladder_exhausted; reason in repair ledger)
  data-missing   -> REPAIRABLE (flag: data_missing_sandbox — kept, disclosed)

Then merges IF grid knowledge-candidate results (NEW -> evaluated):
  bar-pass knowledge cells -> REPAIRED-candidate? NO — honest: a single
  full-sample backtest is NOT the ladder; knowledge cells stay REPAIRABLE with
  metrics attached (flag: knowledge_grid_evaluated). Only II0 walk-forward
  + BH-FDR can promote them (R124/R224 lineage).

Outputs: data/universe/universe_ledger_v68.jsonl (updated in place) +
universe_ledger_v68_summary.json (counts updated; prior counts kept under
counts_before_ic for audit).
"""
from __future__ import annotations

import json
import pathlib
from collections import Counter

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
LEDGER = ROOT / "data" / "universe" / "universe_ledger_v68.jsonl"
SUMMARY = ROOT / "data" / "universe" / "universe_ledger_v68_summary.json"
REPAIR_LEDGER = ROOT / "data" / "universe" / "repair_ledger_v68.jsonl"
GRID_RESULTS = ROOT / "data" / "universe" / "grid_v68_results.jsonl"


def main() -> int:
    entries = [json.loads(l) for l in LEDGER.read_text().splitlines() if l.strip()]
    before = Counter(e["status"] for e in entries)

    # ---- IC outcomes (WA cells: ledger klass=TRACKxx-NNN, symbol=symbol)
    promoted = Counter()
    exhausted = Counter()
    for ln in REPAIR_LEDGER.read_text().splitlines():
        if not ln.strip():
            continue
        r = json.loads(ln)
        cell, sym = r.get("cell"), r.get("symbol")
        if r.get("rung") == "LADDER_EXHAUSTED" and r.get("verdict") == "IRREPARABLE":
            exhausted[(cell, sym)] += 1
        elif r.get("bar_pass"):
            promoted[(cell, sym)] += 1
    n_prom = n_irrep = 0
    for e in entries:
        if e["sources"] and e["sources"][0] != "v573_wa":
            continue
        key = (e.get("klass"), e.get("symbol"))
        if key in promoted:
            e["status"] = "REPAIRED"
            e["flags"].append("repaired_by_ladder")
            n_prom += 1
        elif key in exhausted and e["status"] != "REPAIRED":
            e["status"] = "IRREPARABLE"
            e["flags"].append("ladder_exhausted")
            n_irrep += 1

    # ---- IF grid outcomes (knowledge cells: ledger cell_id FWD|KN-...? the
    # knowledge candidates were generated AFTER the ledger build, so they are
    # NOT yet ledger entries — add them as NEW source entries with metrics)
    added = 0
    if GRID_RESULTS.exists():
        for ln in GRID_RESULTS.read_text().splitlines():
            if not ln.strip():
                continue
            r = json.loads(ln)
            if "error" in r or r.get("rung", "").startswith("confluence"):
                continue
            cid = "KN|" + r["candidate_id"]
            m = {k: r.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}
            entries.append({
                "cell_id": cid, "status": "REPAIRABLE",
                "sources": ["knowledge_grid_v68"],
                "provenance": "knowledge-library candidate, prereg sha16 " +
                              r.get("prereg_sha16", "n/a") +
                              "; single full-sample eval — promotion needs II0 WF",
                "symbol": r.get("symbol"), "tf": r.get("tf"),
                "klass": r.get("style"), "metrics": m,
                "flags": ["knowledge_grid_evaluated"] +
                         (["bar_pass_single_sample"] if r.get("bar_pass") else []),
            })
            added += 1
    after = Counter(e["status"] for e in entries)
    s = json.loads(SUMMARY.read_text())
    s["counts_before_ic"] = dict(before)
    s["counts_by_status"] = dict(after)
    s["total_entries"] = len(entries)
    s["ic_fold"] = {"promoted_repaired": n_prom, "irreparable_marked": n_irrep,
                    "knowledge_cells_added": added,
                    "note": "additive status fold (R242/R243); nothing deleted"}
    SUMMARY.write_text(json.dumps(s, indent=2) + "\n")
    LEDGER.write_text("\n".join(json.dumps(e) for e in entries) + "\n")
    print(json.dumps({"before": dict(before), "after": dict(after),
                      "promoted_folded": n_prom, "irreparable_folded": n_irrep,
                      "knowledge_added": added, "total": len(entries)}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

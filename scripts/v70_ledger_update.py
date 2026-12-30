#!/usr/bin/env python3
"""v70 ME2/MF ledger consolidation — build universe_ledger_v70.jsonl ADDITIVELY.

Inputs (never mutated):
  data/universe/universe_ledger_v68.jsonl   (13,866 entries)
  data/knowledge/knowledge_candidates_v70.jsonl (14,306 NEW prereg'd)
  data/universe/repair_ledger_v70.jsonl     (v70 ladder attempts + terminals)
  data/battery/v70_wf_run.json              (WF verdicts)
  data/universe/grid_v70_results.jsonl      (grid evaluations)

Rules:
  R214 additive: every v68 entry carried verbatim; v70 candidates appended NEW.
  R242/R243: PROMOTED (ladder) -> REPAIRED; LADDER_EXHAUSTED -> IRREPARABLE
  (verbatim reason carried); NEVER delete; LIVE-PASS stays 0 (live gate rc=7).
  WF gate-passers are flagged WF_PASS_PENDING_BH — promotion to LIVE still
  requires the full carried bar chain + owner word (KEEP BAR live).

Output: data/universe/universe_ledger_v70.jsonl + summary JSON.
"""
from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
U68 = ROOT / "data/universe/universe_ledger_v68.jsonl"
CAND = ROOT / "data/knowledge/knowledge_candidates_v70.jsonl"
REP = ROOT / "data/universe/repair_ledger_v70.jsonl"
WFR = ROOT / "data/battery/v70_wf_run.json"
GRID = ROOT / "data/universe/grid_v70_results.jsonl"
OUT = ROOT / "data/universe/universe_ledger_v70.jsonl"
SUM = ROOT / "data/universe/universe_ledger_v70_summary.json"


def main() -> int:
    n = 0
    with OUT.open("w") as f:
        for ln in U68.read_text().splitlines():
            if ln.strip():
                f.write(ln + "\n")
                n += 1
    base_n = n
    cand_ids = set()
    with CAND.open() as f:
        for ln in f:
            if ln.strip():
                f2 = OUT.open("a")
                f2.write(ln + "\n")
                f2.close()
                cand_ids.add(json.loads(ln)["candidate_id"])
                n += 1
    # repair ladder status updates (klass|symbol keyed)
    promoted, exhausted = {}, {}
    if REP.exists():
        for ln in REP.read_text().splitlines():
            try:
                o = json.loads(ln)
            except Exception:
                continue
            term = o.get("terminal")
            key = "%s|%s" % (o.get("cell"), o.get("symbol"))
            if term == "PROMOTED":
                promoted[key] = o
            elif term == "LADDER_EXHAUSTED":
                exhausted[key] = o.get("reason", "ladder exhausted")
    # WF verdicts
    wf_pass = []
    if WFR.exists():
        wf = json.loads(WFR.read_text())
        for r in wf.get("results", []):
            if r.get("verdict") == "PASS_pending_BH":
                wf_pass.append({"cell": r["cell"], "thin_n": r.get("thin_n", False)})
    # grid bar-passers among v70 candidates
    bar_pass = []
    if GRID.exists():
        for ln in GRID.read_text().splitlines():
            try:
                r = json.loads(ln)
            except Exception:
                continue
            if r.get("bar_pass") and r.get("candidate_id") in cand_ids:
                bar_pass.append(r["candidate_id"])
    # status deltas applied to the v70 ledger copy
    lines = OUT.read_text().splitlines()
    n_rep = n_irr = 0
    with OUT.open("w") as f:
        for ln in lines:
            try:
                o = json.loads(ln)
            except Exception:
                f.write(ln + "\n")
                continue
            key = None
            if o.get("klass") and o.get("symbol"):
                key = "%s|%s" % (o["klass"], o["symbol"])
            if o.get("status") == "REPAIRABLE" and key in promoted:
                o["status"] = "REPAIRED"
                o["repaired_in"] = "v70"
                o["repair_rung"] = promoted[key].get("rung")
                n_rep += 1
            elif o.get("status") == "REPAIRABLE" and key in exhausted:
                o["status"] = "IRREPARABLE"
                o["irreparable_in"] = "v70"
                o["irreparable_reason"] = exhausted[key]
                n_irr += 1
            f.write(json.dumps(o, sort_keys=True) + "\n")
    # summary
    import collections
    st = collections.Counter()
    for ln in OUT.read_text().splitlines():
        try:
            st[json.loads(ln).get("status", "?")] += 1
        except Exception:
            st["PARSE_ERR"] += 1
    SUM.write_text(json.dumps({
        "schema": "v70-universe-ledger-summary",
        "utc": __import__("time").strftime("%FT%TZ", __import__("time").gmtime()),
        "v68_entries_carried": base_n,
        "v70_new_candidates_added": len(cand_ids),
        "total_entries": n,
        "counts_by_status": dict(st),
        "repair_promotions_applied": n_rep,
        "irreparable_applied": n_irr,
        "wf_gate_passers": wf_pass,
        "grid_bar_passers_among_new": len(bar_pass),
        "rules": {"R214": "additive, no delete", "R242": "repair-first",
                  "R243": "broad universe; counts disclosed",
                  "live_pass": "stays 0 until full carried-bar chain + owner word"},
    }, indent=1) + "\n")
    print("ledger v70: total=%d (base %d + new %d) prom=%d irr=%d wf_pass=%d bar_pass=%d"
          % (n, base_n, len(cand_ids), n_rep, n_irr, len(wf_pass), len(bar_pass)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

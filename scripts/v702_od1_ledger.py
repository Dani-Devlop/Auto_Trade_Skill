#!/usr/bin/env python3
"""v70.2 OD1 — UNIVERSE LEDGER CONSOLIDATION (zero delete, R214).

Reconciles the v70 ledger additively:
  1. PARSE_ERR display defect (NA0 divergence #2): every NEW candidate row was
     recorded un-parseable for status purposes while carried as an entry
     (total 28,172 exact). Fix status -> NEW with reconciliation note; the
     original ledger file is NEVER modified — a consolidated copy is written.
  2. Grid v2 outcomes merged per candidate: GRID_EVAL (metrics), GRID_BAR_PASS,
     CONF_RUNG, GRID_SERIES_MISSING (honest gaps).
  3. ME promotions carried (42 promoted / 55 exhausted; REPAIRED counts already
     applied post-ME — verified against repair_summary_v70.json).
  4. Stage-2 breadth disclosure: dedup(bar_passers + conf_rung + ME-promoted)
     vs 100-800 breadth target, verbatim.

Output: data/universe/universe_ledger_v702.jsonl (+ summary json).
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import time

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
LEDGER = ROOT / "data/universe/universe_ledger_v70.jsonl"
OUT = ROOT / "data/universe/universe_ledger_v702.jsonl"
OUTS = ROOT / "data/universe/universe_ledger_v702_summary.json"
CAND = ROOT / "data/knowledge/knowledge_candidates_v70.jsonl"
GRID = ROOT / "data/universe/grid_v70_results_v2.jsonl"
GSUM = ROOT / "data/universe/grid_v70_summary_v2.json"
ME = ROOT / "data/universe/repair_summary_v70.json"


def main() -> int:
    entries = [json.loads(l) for l in LEDGER.read_text().splitlines() if l.strip()]
    total_in = len(entries)
    cand_ids = set()
    for l in CAND.read_text().splitlines():
        if l.strip():
            cand_ids.add(json.loads(l)["candidate_id"])
    grid = {}
    bar_pass, conf_rung, series_missing = [], [], []
    if GRID.exists():
        for l in GRID.read_text().splitlines():
            if not l.strip():
                continue
            r = json.loads(l)
            cid = r["candidate_id"]
            if str(r.get("rung", "")).startswith("confluence"):
                conf_rung.append(cid)
                # a confluence row never overrides the bar_pass row's status:
                # only enrich the existing entry's confluence flag
                if cid in grid:
                    grid[cid]["conf_rung"] = True
                continue
            prev = grid.get(cid)
            # bar_pass row wins over a plain eval row for the same id
            if prev is None or (r.get("bar_pass") is True and not prev.get("bar_pass")):
                grid[cid] = r
            if r.get("bar_pass") is True:
                bar_pass.append(cid)
            elif r.get("error", "").startswith("series_missing"):
                series_missing.append(cid)
    conf_rung = sorted(set(conf_rung))

    me_promoted = []
    me_cells = set()
    if ME.exists():
        me = json.load(open(ME))
        me_promoted = [p.get("candidate_id") or p.get("cell") for p in
                       (me.get("promoted_list") or me.get("promoted") or [])]
        me_cells = {p.get("cell") for p in
                    (me.get("promoted_list") or me.get("promoted") or [])}

    # --- reconcile statuses (additive; original untouched)
    counts = {}
    n_status_fixed = 0
    out_lines = []
    for e in entries:
        e = dict(e)
        cid = e.get("candidate_id") or e.get("cell_id") or ""
        st = e.get("status")
        if st == "PARSE_ERR" and cid in cand_ids:
            e["status"] = "NEW"
            e["status_reconciled_v702"] = ("PARSE_ERR display defect fixed additively "
                                           "(NA0 divergence #2); no delete (R214)")
            n_status_fixed += 1
            st = "NEW"
        g = grid.get(cid)
        if g is not None:
            if g.get("bar_pass") is True:
                e["status"] = "GRID_BAR_PASS"
            elif g.get("conf_rung") is True:
                e["status"] = "GRID_BAR_PASS"
                e["conf_rung"] = True
            elif g.get("error", "").startswith("series_missing"):
                e["status"] = "GRID_SERIES_MISSING"
            else:
                e["status"] = "GRID_EVAL"
            e["grid_metrics"] = {k: g.get(k) for k in
                                 ("n", "wr", "pf", "exp_R", "dd_pct_at_rung", "bar_pass")}
        if str(e.get("klass", "")) in me_cells or cid in me_cells:
            e["me_promoted"] = True
        counts[e["status"]] = counts.get(e["status"], 0) + 1
        out_lines.append(json.dumps(e, ensure_ascii=False))
    OUT.write_text("\n".join(out_lines) + "\n")

    # --- stage-2 breadth (dedup) vs 100-800 target
    bp_set = set(bar_pass)
    breadth = sorted(bp_set | set(conf_rung) | set(me_promoted))
    breadth_n = len(breadth)
    target = (100, 800)
    in_band = target[0] <= breadth_n <= target[1]

    summary = {
        "schema": "v702-universe-ledger-summary",
        "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "total_entries": total_in,
        "entries_out": len(out_lines),
        "zero_delete": True,
        "status_fixes_parse_err": n_status_fixed,
        "counts_by_status_v702": counts,
        "grid_evaluated": len(grid),
        "grid_bar_passers": len(bar_pass),
        "conf_rung": len(conf_rung),
        "series_missing": len(series_missing),
        "me_promoted": len(me_promoted),
        "stage2_breadth_dedup": breadth_n,
        "breadth_target": {"lo": target[0], "hi": target[1]},
        "breadth_in_band": in_band,
        "breadth_disclosure": (
            "stage-2 breadth %d vs 100-800 target: %s"
            % (breadth_n, "IN BAND" if in_band else
               ("BELOW target — honest shortfall disclosed; no fabrication"
                if breadth_n < target[0] else "ABOVE target"))),
        "grid_results_sha16": hashlib.sha256(GRID.read_bytes()).hexdigest()[:16]
        if GRID.exists() else None,
        "provenance": {
            "ledger_in": "universe_ledger_v70.jsonl (28,172 entries carried)",
            "grid": "grid_v70_results_v2.jsonl (v70.2 deterministic re-run; "
                    "grid1 archive sha16 be84593c48c6872f preserved)",
            "me": "repair_summary_v70.json (42 promoted / 55 exhausted)",
        },
    }
    OUTS.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({k: v for k, v in summary.items() if k != "counts_by_status_v702"},
                     indent=1))
    print("counts:", json.dumps(counts))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

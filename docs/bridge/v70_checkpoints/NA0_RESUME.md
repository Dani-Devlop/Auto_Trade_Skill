# v70.1-RESUME NA0 — RESUME ADJUDICATION (verify-only) 2026-12-30T11:45Z

Context: PHASE 9A-CONT (v70.1-RESUME). Platform service-update killed the sandbox
mid-MF (grid in flight). NOT a project failure. R250 resume law applied:
missions already committed = VERIFY-ONLY, never re-run.

## Origin re-adjudication

| Item | Carried | Verified | Evidence |
| --- | --- | --- | --- |
| origin HEAD | >= f68be92 | PASS | 0a248cd (v70 ME0-2) 2026-12-30T10:58:48Z; f68be92 (MA0-MA2), 98fd16e (MD0+MD1), de2928f (MC2), 31503a3 (MJ0+MI3+machinery) in history |
| universe | 13,866 + 14,306 = 28,172 | PASS | universe_ledger_v70_summary.json total_entries=28172 |
| MD prereg sha16 | 336725eda6c9d18a | PASS | recomputed sha256[:16] == pinned .sha16 file |
| MD templates | 122 (81 new) | PASS | knowledge_library_v70.json templates_total=122 |
| MC2 | 34/34 FIRE | PASS | v70_mc2_notdead.json: 34 cells, 34 FIRES, 0 DEAD, 0 NO_BASE; de2928f committed |
| ME0 | 97 att -> 42 promoted / 55 exhausted | PASS | repair_summary_v70.json attempted=97 promoted=42 ladder_exhausted=55; 0a248cd committed |
| Spot-check | n=629 wr0.6709 pf3.2000 exp_R1.1365 | PASS EXACT | repair_ledger_v70.jsonl TRACKAS-017 USDJPY exit_x2 rows byte-identical |
| Tests | 935/0 | PASS (log) | v70_pytest_full.log "935 passed, 46 warnings in 282.08s"; re-run gated to NG0 |
| MJ | 30 sources tier A-E | PASS | docs/research/external_channels_v70.md (31503a3) |
| Cost-floor table | 15 symbols | PASS | data/universe/v70_cost_floor_table.json (31503a3) |
| MA checkpoints | MA0/MA1_MA2 | PASS | docs/bridge/v70_checkpoints/{MA0,MA1_MA2}.md present from f68be92 |

## Divergences disclosed (verbatim)

1. GRID RESULTS FILE LOST WITH KILLED SANDBOX: `data/universe/grid_v70_results.jsonl`
   does not exist on the preserved filesystem. Only the nohup log survived
   (v70_grid70.log): last state `chunk 1600/14306 eval=1348 bar=9 missing=252
   elapsed=1504s`. The prior session's working copy lived outside the preserved
   area (/tmp-class); incremental results were not checkpointed to disk before the
   kill. ~1,348 evaluations (9 bar-passers among them) are LOST, never committed.
   Grid is resume-safe by design but has nothing to resume from => RESTARTS FROM 0
   with disclosed achieved-vs-target at budget-stop (ND0). No fabrication of the
   lost rows; the log is the only witness.
2. Ledger counts_by_status (post-ME, pre-ND): REPAIRED 99 / REPAIRABLE 13,654 /
   IRREPARABLE 93 / NEW 14,326 / PARSE_ERR 14,306. PARSE_ERR 14,306 equals the full
   NEW-candidate count — the merge pass recorded every NEW row as un-parseable for
   status purposes while still carrying them as entries (total 28,172 exact). This
   is a ledger-merge display defect, NOT a candidate loss: knowledge_candidates_v70
   .jsonl parses clean (14,306 rows, all prereg_sha16 == 336725eda6c9d18a). ND2 will
   reconcile statuses additively (zero delete R214).
3. Sandbox clock = UTC. Resume started 2026-12-30T11:41Z; watcher device deadline
   2026-12-31T02:28:39Z (~14.7h remaining).

## Verify-only ruling

MA0/MA1/MA2, MD0/MD1, MC2, ME0, MJ0/MI3 machinery: artifacts byte-verified against
carried truth (sha16s, counts, spot-check) — NOT re-run (redelivery ruling R250).
Grid: no checkpoint on disk => restart (disclosed above). Repair ladder: COMPLETE
(42 promoted), never re-run; ME-promoted set carried into NB/NE wiring.

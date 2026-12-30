# v70.2 OE — LEARNING LOOP LEDGER (post-mortem + WF-gated tuning) 2026-12-30T18:4xZ

## OE0 POST-MORTEM (per demo loss)

- Demo fills this cycle: **0** (DEVICE_DARK — verbatim "signal pending, order
  not placed"; R262). Post-mortems executed: **0** (none possible without
  fills; nothing invented).
- Machinery ARMED (committed, runs device-side post-deploy):
  every ORDER_CLOSED with realized R < 0 -> entry appended to
  `/root/forward_state/v70_dispatch/postmortem_ledger.jsonl` by the watcher
  digest step; anatomy fields: missed-factor candidates (session filter,
  d1-bias flip, cost edge, news window, spread blowout, regime mismatch),
  repair-ladder rung proposed (R242 order: entry-quality feedback -> mask
  variant -> TF variant -> retire), entry-quality feedback merged into
  DEMO threshold review (DEMO0.45 carried, no retune without WF gate).
- Sandbox-side counterpart: `data/battery/v702_learning_ledger.json` (this
  cycle: zero rows, disclosed).

## OE1 TF/SL/TP/timing tuning (walk-forward-gated, prereg-first)

- Rule carried: any tuning change must beat incumbent by >10% on the SAME
  WF machinery (purged+embargo wa folds) else KEEP incumbent; prereg BEFORE
  run (R13).
- This cycle: **no tuning change proposed** — the 140 bar-passers are
  SCIENCE-PASS ONLY (OD0 disposition; registry v2 UNCHANGED). Tuning
  candidates would first require: survivor dedup (26/28 d1 seasonal
  duplicates), cost-floor re-check at d1 granularity (R252: price-space
  ratios until contract-size sourced), thin-n exclusion (<30 test trades),
  and owner visibility. None of those ran => no tuning decision made =>
  incumbents kept everywhere (honest no-op, not a claim of optimality).

## Learning ledger deltas (cumulative, traceable)

| Item | Prior | This cycle | Evidence |
| --- | --- | --- | --- |
| Grid-evaluated candidates | 4,594 committed | 14,306 (100%) | grid_v70_results_v2.jsonl sha16 229e40f49223269f |
| Bar-passers (frozen bar) | 21 committed / 85 witnessed | 140 | same artifact |
| WF-evaluated bar-passers | 0 | 140 (661,316 bar_tests) | v702_od0_wf_grid.json |
| BH-FDR survivors (grid set) | 0 | 28 (26 d1-seasonal concentrated, disclosed) | same |
| ME-promoted | 42 | 42 (carried, verify-only) | repair_summary_v70.json |
| Registry v2 (forward wiring) | 93 | 93 UNCHANGED (R214) | v70_paper_allowlist_v2.json |
| Demo fills / post-mortems | 0 | 0 (DEVICE_DARK) | verbatim pending |
| Learned4BookAfterBackTest.md | v70 state | +OD0 concentration lesson appended | docs entry below |

## Lesson appended (book ledger)

LESSON (v70.2 OD0): "BH-survivor COUNT is not edge: 26/28 survivors were
duplicate session/regime variants of two d1 turn-of-month families on a
2-year window (wr 0.98, pf 147.77 = artifact-grade). PBO 0.0 reflects the
fold matrix, not tradeability. Any promotion path must pass: dedup by
(symbol, primitive, effective-rule), cost-floor at execution granularity,
n>=30 test trades per fold, and pre-registered staging." — recorded in
Learned4BookAfterBackTest.md addendum (this file is the cycle ledger copy;
the book file addendum committed alongside).

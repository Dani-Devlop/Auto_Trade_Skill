# PHASE 5A (v52) OB3 — SD4-CONFIRMATORY BIND VERIFICATION (R196; owner word BIND SD4-SURVIVOR)

## Finding: the SD4 confirmatory survivor is ALREADY BOUND (v54.1 ZC2, owner word
"BIND ALL SURVIVORS", message 2026-12-25) — this phase's word CONFIRMS the
binding stands. NO double-bind performed; composition UNCHANGED.

## Mechanical verification (all verbatim, read-only)
- Survivor lineage: SD4 confirmatory = BE1 first survivor
  `EBLd1rng_ext-V10-V10-000153` (JPXJPY, BL d1rng_ext) = **TRACKBE1-001** in
  `data/preregistration/trackbe1_cells_v53_2.json` (cells 001 V10-000153 JPXJPY /
  002 V10-000166 CHFJPY / 003 V10-000172 NZDUSD).
- Executor sha16 pin asserted fail-closed: `a29a8c8393da89fa` (line 669).
- Forward pin: TRACK_BE1_FORWARD_START_UTC = "2026-12-24T17:50:21Z" (lesson-26
  mechanical bind; trades counted ONLY from that instant, R114; never retroactive).
- SD4 confirmatory record: perm_p=0.0002, parity recompute n=251 (v48F, verbatim
  carried); BE1 round-3 prereg sha16 7299a1db3f1afdb8.
- Counters monotonic: track_be1_trades_forward = 0 (HONEST — JPXJPY d1-range
  cells trade rarely; 0 ≠ missing data).
- Kill-switch: armed (v45 kill_switch child RUNNING; pre-declared triggers +
  manual KILL file consumed halt-before-compute).
- Parity: executor comment verbatim "IDENTICAL implementation the BE1 round-3
  miner ran (parity by construction)"; OB4 test pins the on-chain analog.
- Composition recompute THIS CYCLE: **379** (mechanical read-only
  select_scenarios count 2026-12-26T10:33:14Z; retired cells excluded per
  R99 retirement log lines captured verbatim). Composition 379 carried state CONFIRMED.

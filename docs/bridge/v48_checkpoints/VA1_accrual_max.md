# VA1 ACCRUAL-MAX — v48 cycle-1 (owner words: CONTINUE ACCRUAL)

## Context-gap repair (real data, AD-017 warmup-only semantics)
- FOUND (verbatim): yah_XAGUSD_m15_context.csv.gz absent from
  /root/forward_state/data/forward/context/ while bars m15 stores were present.
  Effect: ALL XAGUSD m30 scenarios (track_e V10-024378, TRACKAJ-001..006,
  track AG/T cells on the same base) skipped replay fail-closed
  ("insufficient forward/context bars yet"). XAUUSD m15 context existed
  (created 2026-12-22T18:07:58Z) — XAGUSD was missed (probable DR-reseed
  restoration gap, disclosed as cause hypothesis, not asserted).
- REPAIR: fetch_context("yah","XAGUSD","m15",...) + 9 other MISSING context
  files (CHFJPY m15/m5, EURJPY m5, AUDJPY m5, GBPCHF m5, USDJPY m5/h1,
  SPXUSD h1, EURUSD h1) — 600/2400 bars each, warmup-only, never counted
  (AD-017). Existing context files SKIPPED verbatim (no duplicate appends; no
  bound-track input change, R10/R16). First fetch attempt wrote to repo tree
  (module-default paths) — files removed verbatim, manifest diff EMPTY, refetch
  to state tree clean (transparency disclosure).
- RESULT (counters 15:24:19Z, recomputed idempotently per design): track_e
  V10-023912=2 (was absent/insufficient), V10-024378=7 (was absent; replay
  resumed over its own bind window), V10-002209=1; track_e_trades_forward=10.
  research_trades 92 -> 116 (+24: XAGUSD m30-dependent research scenarios
  resumed replay over the full ts>=forward_start window from REAL stored bars).
  Counter jump mechanism DISCLOSED: idempotent full-replay recompute; counters
  monotonic non-decreasing; NO backfill fabrication; NO counter summation with
  historical 8,125,655.
- AJ cells: counted trades remain 0 (bind 15:05:37Z window only) — AJ counters
  unaffected by the pre-bind gap by construction (R114/R121).

## Ongoing accrual health
- collector RUNNING (cycle_s ~126s, backfills live: BTC/ETH/XRP/SOL/DOGE + T3
  PEPEUSDT admitted per heartbeat); executor cycle_s ~72s (250 scenarios);
  pusher cycle healthy; kill-switch armed; rc=7 LOCKED.

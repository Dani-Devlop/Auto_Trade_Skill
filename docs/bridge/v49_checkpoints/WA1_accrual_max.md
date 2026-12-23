# WA1 ACCRUAL-MAX — v49.1 cycle-1 (owner words: CONTINUE ACCRUAL)

## Context-gap audit (real data, AD-017 warmup-only semantics)
- All 9 Yahoo context files VERIFIED PRESENT in the state tree
  /root/forward_state/data/forward/context/ (XAUUSD m15/h1/d1, XAGUSD
  m15/h1/d1, CHFJPY h1/d1, SPXUSD h1, USDJPY h1/m5) — v48 VA1 repair intact;
  NO new gaps found this cycle (honest no-op on repair lever).
- Collector auto-gap-backfill LIVE: pause_gap_backfill rows logged verbatim
  (e.g. TRXUSDT/NEARUSDT/APTUSDT/SUIUSDT/PEPEUSDT m1 5-row gaps at
  2026-12-23T17:45Z); heartbeat backfills_this_cycle=17; t3_admitted
  PEPEUSDT. collector cycle_s ~126-133s, consecutive_failures 0.

## Engines health (accrual levers)
- executor: 279 scenarios/cycle post-AK-bind, cycle_s ~60-72s, 0 failed
  cycles across restarts (graceful-stop discipline observed verbatim
  "forward service stopped gracefully (N cycles, 0 failed cycles)").
- shadow engine: journal chain VERIFIED (engine-native
  v45_shadow_engine.journal_verify: ok=true, lines=1369); equity 2928.8102,
  n=57, max_dd 2.578%, halted=false, positions_open=0.
- pusher: healthy (commits landing; push-gate proof in WO7).

## Signals/day (honest status)
- Strict real-quote signals (quotes_label==BROKER_DEMO_M1, SIGNAL_SEEN,
  engine-verified journal): 84 in the sustain window (2026-12-22T14:00:06Z ->
  2026-12-23T17:44:10Z, ~27.7h) => ~3.0/day-equivalent intraday bursty rate;
  hourly hist last: 15:00Z=33, 17:00Z=2 (holiday-thin liquidity disclosed).
- NO throttles removed: DAILY_CAP/LOSS_PAUSE/MAX_CONCURRENT are risk-manager
  guards — relaxing them would be a bar/limit change requiring owner word
  (R10); NOT done. Signals/day raise = coverage + engine health only.
- WA2 sustain-100 progress: 84/100 (leg-24h MET carried); polling continues.

## Invariants
- No fabrication; no gap invention; backfills are REAL stored bars
  (warmup-only semantics AD-017); counters monotonic; rc=7 LOCKED; demo 0.

# v79.2 WC0 — DISPATCHER ACTIVE (R302) + LIVE-PASS PIPELINE FIX

Date: 2027-01-01 06:45-06:50Z. Executor: autonomous agent (paper/demo only).

## VERDICT: ACTIVE — dispatcher passes CLEAN against the live EA after one surgical fix

## The fix (R301-stage-5 class; first live dispatcher pass ever, fwd_demo=0 before now)

- First watcher-driven pass 06:45:59Z: ONE verbatim SKIP (G5 staleness gate WORKING:
  `{"event":"SKIP","key":"TRACKAK-020|CHFJPY|V10-022785|bias_d1|1798772400|1",
  "reason":"stale(age=9959s>9000s)"}`) then **FATAL_CYCLE: AttributeError: 'list' object
  has no attribute 'get'**.
- Root cause (verbatim): `reconcile_closes()` did
  `pos_rep.get("positions", pos_rep.get("data", {}).get("positions", []))`; the REAL EA
  replies `{"status":"OK","data":[<pos dicts>]}` with `data` a LIST and NO `key` field —
  `.get` on the list raised. Never hit before because no dispatcher had ever run against
  a real bridge (all prior passes were sandbox mocks).
- Fix (surgical, R214 additive): shape-tolerant parsing (data-as-list / data-as-dict /
  legacy `positions` key), matching by SYMBOL (EA reports only InpMagic positions;
  InpMaxOpen=1 per symbol => unambiguous) with ticket-key match kept first, and
  FAIL-CLOSED on bridge error (defer reconcile; NEVER fabricate PAPER_EXITs).
- Unit-tested offline (4 shapes incl. live/legacy/error/dict) -> repo regression pin
  `tests/test_v79_reconcile_shapes.py` (4 tests) -> deployed to device (backup
  v70_dispatcher.py.bak_v792 kept; new sha16 1164e91c00275e42).
- Post-fix live pass: `{"summary": {"seen": 0, "placed": 0, "skips": {}, "pending": 1},
  "closes": 0}` — CLEAN; watcher per-minute passes now emit verbatim
  `{"event": "signal pending"}` (06:47:59Z / 06:48:59Z / 06:49:22Z).

## ACTIVE contract evidence (R302)

- process: v70_watch.py pid 53493 (--hours 24 bounded) + v701_forward_engine.py pid 53480
  (--loop 60s --hours 24, deadline 2027-01-02T06:44:58Z); dispatcher = --once INSIDE watch
  per-minute (no separate daemon — by design).
- demo-only: G1/G2 verified at source (ACCOUNT trade_mode="0" verbatim, WA3 amendment).
- lots cap: InpMaxLots 0.01 (EA PONG verbatim) + dispatcher MAX_LOTS re-check at transport.
- safeguards: G6 daily-loss breaker 3% of day-start equity (code line ~507) / risk-$ ack
  (line ~548) / G5 staleness (live SKIP evidence above) / idempotent dispatched-keys
  (state cursor_offsets + dispatched) / G4 allowlist 14 syms (EA PONG allow_syms verbatim)
  / G9 fat-finger symbol metrics / circuit-breaker halt-flatten machinery carried.
- state: /root/forward_state/v70_dispatch/state.json
  {cursor_offsets, day_equity, dispatched, open_positions, orders_today}; day_equity
  seeds from first ACCOUNT read.

## Honest pending

- inbox backlog: 1 stale signal already SKIPped (recorded verbatim); no fresh signals while
  FX market closed (reopens ~2027-01-03T22:00Z) -> WC2 verbatim "signal pending, order not
  placed" until then.

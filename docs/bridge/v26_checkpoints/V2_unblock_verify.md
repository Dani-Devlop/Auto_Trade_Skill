# v26.1 V2 — UNBLOCK VERIFY (per-cell, honest)

Basis: device executor cycles rc0 on numpy 1.19.5 (shim) with fixed contexts; state fetched to repo at 2026-12-16T18:21:12Z (counters generated_utc); forward age 4.06 days.

## Per-cell forward state (17 Track A/B cells; Track C never counts)

| scenario | symbol | tf | fwd_bars | n | note |
| --- | --- | --- | --- | --- | --- |
| V10-017850 (A) | XAGUSD | h4 | 17 | 0 | loads, 0 signals yet |
| V10-017900 (A) | CHFJPY | h4 | 17 | 0 | loads, 0 signals yet |
| V10-017853 (A) | XAUUSD | m15 | 254 | 11 | WR 45.45% PF 0.33 (small n) |
| V10-022206 (B) | CHFJPY | m15 | 263 | 2 | unblocked by P1 |
| V10-022208 (B) | XAGUSD | m15 | 258 | 5 | unblocked by P1 |
| V10-022211 (B) | CHFJPY | h1 | 66 | 0 | |
| V10-022212 (B) | CHFJPY | h1 | 66 | 0 | |
| V10-022223 (B) | XAUUSD | m15 | 254 | 2 | |
| V10-022226 (B) | XAUUSD | h4 | 17 | 0 | loads, 0 signals yet |
| V10-022227 (B) | XAUUSD | h4 | 17 | 0 | loads, 0 signals yet |
| V10-026129 (B) | XAUUSD | h4 | 17 | 0 | loads, 0 signals yet |
| V10-026130 (B) | XAUUSD | h4 | 17 | 0 | loads, 0 signals yet |
| V10-026133 (B) | XAUUSD | h1 | 68 | 1 | |
| V10-026134 (B) | XAUUSD | h1 | 68 | 0 | |
| V10-026168 (B) | XAUUSD | h1 | 68 | 0 | |
| V10-026169 (B) | XAUUSD | h1 | 68 | 0 | |
| V10-026179 (B) | XAGUSD | m15 | 258 | 0 | unblocked by P1, 0 signals yet |

STARVED_CELLS = 0/17 (pre-fix: 9/17 returned "insufficient forward/context bars yet" with fwd_bars=0 — six h4 cells because h1 context was 1575-1692 (< 2400 required for 600 h4 warmup buckets), three m15 cells because SI=F / CHFJPY=X had no 15m feed).

## Rates and honest projection to n=200 (cell-level, post cost-gate replayed forward trades)

- Track A (K=1, pullback_ma long @0.10% rung): n=11 over 4.06d = **2.71/day** -> 200 in ~74d -> **~2027-02-28** (owner expected ~3 months — consistent).
- Track B (14 DEFAULTS cells): n=10 over 4.06d = **2.46/day** -> ~81d -> **~2027-03-07** (m15 unblock added immediate flow: 7 of the 10 arrived post-fix).
- Honest caveats: linear extrapolation is regime-dependent; window includes 1 weekend day (FX/metals low activity); h4 cells at 0 so far (h4 signal frequency per bar is low by construction — that is WHY the slow-TF track under-powered; their contribution starts accumulating only now); m15 XAGUSD/CHFJPY have <1h of post-fix signal evaluation.
- **Portfolio counter disclosure**: counters.forward_paper_trades = 0 while no cell has reached the engine's pre-registered trades-save threshold (n>=30/cell -> trades_file -> pool assembly). Cell-level n above is the honest signal flow; fwd_paper counts only pooled portfolio-accepted trades under limits 3/7 + pause-3 + kill-switch. Engine semantics UNCHANGED (R10).

## Counters (engine-written, verbatim)

forward_paper_trades=0; research_trades=51 (Track C, was 50 — new 15m stores evaluated); forward_demo_trades=0; historical_replays_total_all_phases=8,125,655 (never summed); pass-set=0; V8 rc=7 guard intact (PAPER mode, no order code).

# 3Q cycle-1 checkpoint 06 — QA5 SHADOW FILL STATS (2026-12-22)

Verdict: **FILL-PIPELINE STATS VERIFIED from the replay corpus; REAL-quote fill-rate/latency/slippage distributions NOT YET MEASURABLE — honest PENDING_REAL_QUOTES (no fabrication).**

## What is measurable today (replay corpus, sandbox-arm provenance)

| Metric | Value | Source |
| --- | --- | --- |
| Signals seen | 403 | signals_inbox.jsonl (853-line journal namespace) |
| Entry fills | 47 (100% closed) | shadow_summary/shadow_track_record |
| Skips | 356 = 329 DAILY_CAP + 21 LOSS_PAUSE + 1 MAX_CONCURRENT + 5 NO_FILL_DATA | journal skip reasons |
| Fill rate (signal→fill) | 11.66% (47/403) — dominated by pre-registered risk caps working as designed | derived, artifact-traced |
| Equity / max DD | 2954.0067 / 1.74% | shadow_summary.json |
| Kill-switch / risk-manager triggers | 0 triggers in replay; caps enforced: 7/day, 3 concurrent, pause-after-3-loss, kill 15% | engine config + journal |

## What is NOT measurable until R96 unblock (REAL broker demo quotes)

- Broker-side fill latency distribution (order→fill ms)
- Slippage distribution (request vs executed price)
- Median spreads from SYMBOLINFO (bridge wire)
- Partial-fill / requotes / session-reject behavior of the demo broker

These five distributions are the remaining production-readiness evidence for activation gates; they are queued as the FIRST deliverable after the owner completes MT5 connect + kill-switch decision (checklist in 04_QA3). Until then, UNTESTED-labeled: any claimed latency/slippage number would be fabricated — none are claimed.

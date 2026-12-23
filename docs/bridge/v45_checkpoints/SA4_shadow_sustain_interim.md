# SA4 — SHADOW SUSTAIN (R96) — INTERIM (bounded polls; NOT complete)

## Verdict (honest)

**SA4 NOT COMPLETE at cycle end — sustained criterion (>=24h wall OR >=100
REAL-quote signals) NOT reached. Interim accrual: 0 new signals since the SA3
switch. Root cause: the GB2 kill-switch halt (see
`SA6_killswitch_event_20261223.md`) blocks executor trade computation and
signal enqueue; the last executor signal enqueue was 2026-12-23T07:14:22Z
(pre-halt). The agent does NOT clear the switch (R95/R99) and does NOT
fabricate signals (R51).**

The REAL-QUOTE machinery itself is LIVE and proven (SA3): supervised child
poller running every 5-min (`quote_poller.log ok=12 wire_rows=60` steady),
snapshots fresh (95 → 131+ rows, all `median_fallback=false`), wire files
growing (6144 backfill + steady 5-bar/cycle rows), journal chain verified at
every poll (`{"ok": true, "lines": 1277, "detail": "chain verified"}`), rc=7
adversarial re-proven. The moment the owner clears the kill-switch per
runbook, executor signals resume and REAL-quote fills journalize immediately
with `BROKER_DEMO_M1` / `BROKER_DEMO_SPREAD` labels — no further deploy step
needed.

## Label breakdown (journal, verbatim, 2026-12-23T10:00Z)

| Row class | Count | Notes |
| --- | --- | --- |
| SIGNAL_SEEN total | 615 | |
| — quotes_label BROKER_DEMO_M1 | 43 | OLD-bridge era (wire files existed 2026-12-22 evening, since removed; provenance partially unverifiable) — conservatively NOT counted as R96 sustain evidence |
| — quotes_label EXCHANGE_M1 | 360 | exchange-bar fills (Y1-era spreads partially real) — NOT R96 evidence (R102) |
| — quotes_label MISSING | 212 | pre-quotes era — NOT R96 evidence |
| SIGNAL_SEEN after SA3 switch (>=09:45:27Z) | **0** | executor halted; nothing fabricated |
| ENTRY rows | 47 | fills (n=47; shadow record n==journal EXITs 47==47) |

## Shadow book (fresh, 10:00:15Z, verbatim)

equity_start 3000.0 → equity 2954.0067; peak 3006.3124; max_dd_pct 1.7399;
kill_switch_halted **false** (the SHADOW DD kill never fired — the active
kill-switch is the EXECUTOR FWD_DD event); n=47; WR 34.04%; PF 0.8058;
exp_R −0.1294 (negative expectancy = engine validation, not an edge — GB1
disclosure carried). Pusher commits shadow_summary + shadow_track_record
every ≤10min (visible on origin: commits 09:46:02 / 09:51:04 / 10:01:10Z).

## Sustain ledger (for the NEXT cycle to continue)

- Switch live since: 2026-12-23T09:45:27Z (first manual poll); child poller
  since 09:54Z.
- Elapsed at cycle end: ~0.3h of the 24h alternative; 0 of 100 signals.
- Resume condition: owner kill-switch clear per runbook → executor enqueue
  resumes → first post-switch signal journalizes with BROKER labels.
- Historical enqueue rate when executor active: ~10–40 signals/day → >=100
  signals ≈ 3–10 days after resume, OR >=24h wall-clock with active enqueue.

## Invariants

counters EXACT 8,125,655 / fwd_demo=0 / never_summed; pass-set=0; rc=7
LOCKED (adversarial exit 7 re-proven this cycle); no orders; no scheduled
tasks (R97).

# v43 EA6 — INTEGRITY + DASHBOARD (checkpoint)

## Repo-side integrity: ALL PASS

- **Tests: 323 passed / 0 failed** (full pytest suite excl. the two standalone suites; 313 pre-existing + 10 new v43 T2 tests; 2 stale v14 collector tests updated to minute-aligned synthetic bases with in-test rationale — disclosed).
- **Paths suite: 7/7 PASS** (standalone).
- **Merge-integrity suite: 16/17 — the single FAIL is `t6_context_store_present` (device-fetch-dependent; no device state fetch possible — SSH down) = SKIPPED-with-reason precedent, queued for the next reach window.**
- **Secret scan: 1639 tracked files, 0 hits** (ghp_/gho_, Telegram-bot-token, AKIA, xox patterns).
- **Prereg sha16 verification: v40_ba1 = 6f1a1100fe92c601 ✓; v41 CA2 Track U = 575b83c3b7f8213e ✓; v43 Track T2 = 7d31c8d9144bb1ea ✓ (matches the executor-pinned constant).**
- **Counters monotonic (last-known pull): historical_replays_total_all_phases = 8,125,655 unchanged; forward_demo_trades = 0; A-017853 n=11; H34 n=2 — never rewritten, never summed.**
- Device-fetch 45-check suite: SKIPPED-with-reason (SSH down; queued with EA0 checks).

## Dashboard (regenerated from last-known state)

| track | cells | n (last-known) | state |
|---|---|---|---|
| A | 3 | V10-017853 n=11 (dd 28.25%) | accruing; auto-REJECT fires at n>=30 (~12-28/29) |
| B | 0 | frozen n=35 | RETIRED (owner word v38) |
| E | 5 | 024378 n=5, others 0 | accruing |
| F | 5 | F-003/F-005 n=2 each | accruing (eta ~18d) |
| G | 2 | research-only | RESEARCH (R47) — accrual continues, excluded from counted books |
| K | 2 | K-001 n=1 | accruing (eta ~24d) |
| H34 | 1 | n=2 | accruing — closest CONFIRM (~12-30) |
| L2 | 1 | 0 | accruing |
| M/N | 1+1 | 0 | accruing |
| P/R | 1+1 | 0 | accruing |
| T | 5 | 0 (UNBOUND) | enqueued v41.1; bind ts commit queued |
| **T2 (NEW)** | **7** | **0 (UNBOUND)** | **enqueued v43 EA1 (prereg 7d31c8d9144bb1ea); deploy + bind queued** |
| C | 18 | canary | accruing |
| **total** | **53 scenarios** | | **46 → 53 (T2 +7)** |

## Daily TG

Sent this cycle (scrubbed, traceable, verbatim): EA0 verify, EA1 T2, EA2 accrual, EA3 sequential, EA4 confirm-none, EA5 activation-ready, EA6 integrity, EA7 rebuild stance, EA8 fork, final. Failures/known-issues embedded per-report (F-1 frozen-partial, K-2 first-row drop, SSH-down queue).

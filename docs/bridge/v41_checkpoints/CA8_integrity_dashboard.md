# v41.1 CA8 — CONTINUE ACCRUAL: integrity + sequential + dashboard (checkpoint)

- Owner word: **CONTINUE ACCRUAL** (v41.1). Device SSH down all phase (CA0) — accrual mechanics shipped via GitHub (CA1/CA7/CA9 patches); this checkpoint records the integrity state and the honest WAITING_FOR_EA-style device queue.

## Repo-side integrity (all PASS)

| check | result |
|---|---|
| full test suite | **313 passed / 0 failed** (post-CA1..CA9 patches; excludes 2 standalone scripts which pass standalone: paths 7/7; merge-integrity = device-fetch-dependent, documented SKIP) |
| secret scan | clean (1637 tracked files) |
| prereg sha pinning | v40_ba1_prereg `6f1a1100fe92c601` OK; v40_track_st_queue `069e7230cf32f34b` OK; v39_mining_prereg `ab0661bac577e3e2` OK; v41_ca2_track_u_prereg `575b83c3b7f8213e` OK (all committed BEFORE eval, unchanged since) |
| counters sanity | rehearsal recompute matches the 2026-12-18T10:29:30Z device pull on A (11=11, monotonic); E/F/K/H34 fixture rows reflect the same pull; `historical_replays_total_all_phases` 8,125,655 untouched; `forward_demo_trades` locked 0 |
| rehearsal pollution check | `git status data/forward` EMPTY after all rehearsal runs (--root isolation verified; COT merge byte-identical "+0 forward weeks") |
| pass-set | **0 — preserved** (test_validated 5/5 after the CA4 PROPOSED-dossiers append) |

## Device-fetch-dependent suite

- v39 integrity 45-check suite (needs /tmp/v37fetch) → **SKIPPED WITH REASON** (SSH down, banner reset, CA0; R19 no hammering) — queued for SSH recovery together with: broker-vs-yahoo cross-feed (v40 BA8 residual), monitor reconcile vs counters 10:29:30Z, and the Track T bind-ts commit (lesson-26 deploy 2).

## Sequential state (R24/R5)

- Auto-fire artifact (CA9): counted cells 28, at/above n=30: **0**, confirm-candidates: []. No SPRT boundary events anywhere (no CONFIRM, no REJECT fired).
- A-017853 DD 28.25% at n=11: the pre-declared v39.1 DD-breach auto-REJECT remains PENDING its n>=30 checkpoint (~2026-12-28 on resumed cadence) — NOT fired early, no retroactive action (sequential discipline).
- No bar was lowered, relaxed, or re-interpreted anywhere in v41.1 (R10/R24).

## Dashboard

- Regenerated `docs/dashboard/index.html` from the last-known device pull state (2026-12-18T10:29:30Z): A 11 / E 5 / F 4 / K 1 / H34 2 / L2 2 / M 1 / N 1 / P 0 / R 0 / B frozen 35 / C research pool. Track T cells appear on the dashboard after the device refresh (UNBOUND — count 0; counters keys ship with the CA1 patch).

## Accrual continue (device queue, verbatim)

1. Owner Restart + `sh /root/boot_restore.sh` (or agent SSH window) → git refresh applies CA1/CA7/CA9 patches → pipeline restarts by exact PID files.
2. First cycle: 46 scenarios logged (`... T 5 ... t_bound=UNBOUND`) → bind ts committed (deploy 2) → T cells accrue (~1.5/d EST on T-001).
3. Collector `--resume` backfills the ~4h+ ingestion gap; autofire child (hourly) starts checking n>=30.

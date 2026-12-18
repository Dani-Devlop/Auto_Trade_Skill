# v44 FA2 — ACCRUAL-MAX (checkpoint)

Owner word: CONTINUE ACCRUAL. R46 carried (backfill + no bar lowering).

## Posture this cycle

- The device was restored 2026-12-18T15:44:56Z (owner-attested) and the
  pipeline relaunched; accrual resumed on-device from that moment. The last
  device push mirrored into GitHub is 2026-12-18T10:37Z (pre-restore), so
  this cycle computes NO new device-side accrual numbers — honest disclosure
  instead of invented ones.
- Backfill machinery is on-device and idempotent (v41.1 CA3 design):
  ingestion auto-backfills gaps >= forward_start on resume (rows logged to
  `data/forward/backfill_log.jsonl` — last entries pre-outage
  pause_gap_backfill rows, e.g. SUIUSDT/FLOKIUSDT/PEPEUSDT m1 5-row fills at
  2026-12-18T10:29Z). Post-restore gaps will backfill the same way; the
  pusher commits the log entries back.
- Cadence posture (carried, unchanged — v43 EA2 committed artifact
  `scripts/v43_ea2_cadence_est.json`): base A-017853 ~1.03/d (OOS engine-exact
  spans), T2 additions est +~4.0/d aggregate ESTIMATE (per-cell T-002 0.73,
  T-003 0.76, ... from committed hist / engine-exact OOS spans); T/T2 cells
  remain UNBOUND (count 0) until their first observed post-patch cycle pins
  the bind ts (lesson-26; device-side v44_fa0_verify report will surface it).

## What accrual-max means operationally now

1. The biggest accrual enemy is DOWNTIME (v41 outage + v43 restore). The FA1
   rebuild directly serves accrual-max: supervised children + GitHub-at-boot
   refresh remove the two outage sources observed so far (unsupervised sshd
   strandings, manual restore latency).
2. signals/day is NOT raised by code changes this cycle — R45/R48 stay
   binding: only gate-passing + computable cells accrue, and the v43 EA1
   extension already maxed the computable surface (53 scenarios). No new
   feature sources were authorized beyond the v43 collector extension.
3. Gap windows: forward_start 2026-12-12T16:53:54Z; v41 outage and the
   2026-12-18 pre-restore window are the two logged gap classes; both
   backfill idempotently on resume (rows that are still forward rows count
   once; counters recompute deterministically; historical replay total stays
   EXACTLY 8,125,655 and is never summed with forward counters).

## Honest zero-width statement

No fabricated signals/orders. If a future verify report shows a residual gap
that cannot backfill (source had no data for the window), the gap is
DISCLOSED in the report verbatim rather than interpolated.

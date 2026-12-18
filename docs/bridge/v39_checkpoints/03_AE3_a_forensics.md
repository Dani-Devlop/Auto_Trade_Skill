# v39.1 Checkpoint 03 — AE3 A FORWARD ROOT-CAUSE (A-017853 autopsy, owner word DIAGNOSE G/A FORWARD)

Generated: 2026-12-18. Evidence: engine-exact offline replay per-trade dump
(`/root/forward_state/data/forward/reports/v39_ae3_a017853_trades.json`; executor cycle path
mirrored with module import, read-only, NO orders). Per-trade R computed with the engine's own
metrics_and_save cost convention (net_r after cost / risk_ret).

## Trade-by-trade (all 11 forward trades, n=11 ledger matches exactly)

| # | entry (UTC) | side | entry | exit | net R | hold |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2026-12-14T12:15Z | long | 3719.4 | 3689.3 | **-2.4594** | 24 |
| 2 | 2026-12-14T12:30Z | long | 3724.6 | 3693.6 | **-4.635** | 24 |
| 3 | 2026-12-14T12:45Z | long | 3727.5 | 3689.5 | **-6.3275** | 24 |
| 4 | 2026-12-14T13:00Z | long | 3732.4 | 3685.7 | **-7.1295** | 24 |
| 5 | 2026-12-14T13:30Z | long | 3726.6 | 3684.9 | **-3.5901** | 24 |
| 6 | 2026-12-14T14:00Z | long | 3729.7 | 3684.3 | **-8.028** | 24 |
| 7 | 2026-12-15T12:15Z | long | 3721.0 | 3737.6 | +4.309 | 24 |
| 8 | 2026-12-15T12:30Z | long | 3725.0 | 3738.0 | +2.6068 | 24 |
| 9 | 2026-12-15T12:45Z | long | 3727.9 | 3739.0 | +2.4093 | 24 |
| 10 | 2026-12-15T13:15Z | long | 3730.3 | 3734.5 | +0.5095 | 24 |
| 11 | 2026-12-15T15:00Z | long | 3716.4 | 3727.5 | +0.7746 | 24 |

Aggregate: sum -21.5603R; W/L 5/6; WR 45.45%; PF 0.3298; expectancy -1.96R; DD@rung 28.25% (ledger-identical).

## Root cause (measured anatomy)

1. **Signal clustering into a crash leg**: 6 long entries inside 1h45m (12-14 12:15..14:00Z) during
   a sharp XAU markdown; pullback_ma p1 long kept re-arming as price bounced into the MA and rolled.
2. **Tight stops + same-floor exits**: all 6 losses exited into the SAME 3684-3693 support zone;
   per-trade risk_ret (stop distance) shrank each re-entry, so mechanical stops produced R losses
   of -2.5..-8.0R (loss R = points-lost / shrinking stop-distance), NOT capped -1R losses.
3. **Realized tail EXCEEDED the pre-registered tail**: family tail evidence was p5 -6.32R
   (v36 D1 be1r_t REAL-tail disclosure); forward realized worst = **-8.03R**. Any ruin/sizing math
   for this family must now use the realized forward tail (-8.03R) as minimum tail input (R17 discipline).
4. **Regime-dependence, not WR collapse**: WR 45.45% (5/11) is within binomial noise of the
   historical OOS 51.34% (n=187; P(<=5 wins | n=11, p=.5134) ~= 0.40 — NOT anomalous). The damage
   came from loss ASYMMETRY in one crash session, exactly the regime G's meta-label is designed
   to filter (and G had no entries post-bind to demonstrate it — checkpoint 02).
5. **Drought after the cluster**: 0 trades since 2026-12-17T13:13Z (227 bars) — forward accrual is
   bursty; ETAs based on the burst window are optimistic (monitor uses mechanical bars/day instead).

## Sequential verdict status (P1, from per-trade series)

- LLR_WR = -0.156 (dist to reject bound 1.429), LLR_expR = -0.246; DD@rung 28.25% ALREADY ABOVE
  the 15% DD bar, but action=HOLD by min-n floor (n=11 < 30) — standing rule, no bar change.
- DD-breach REJECT is now PRE-DECLARED in writing: **at the first n>=30 checkpoint, if DD@rung
  > 15% (currently 28.25%) the cell REJECTS automatically (P1 DD-breach=reject) — given the
  logged 28.25% and equity arithmetic, REJECT at n>=30 is the EXPECTED verdict unless DD recovers
  below the bar before n=30; no owner word can be inferred from this document, and the default
  remains KEEP ACCRUING until n=30.** (Stricter rule, R24-compliant: pre-declaration TIGHTENS, never relaxes.)

## Owner fork (NO auto-decision; default = keep accruing to n=30)

1. **CONTINUE** (default): accrue to n>=30; auto-REJECT fires at n>=30 per the pre-declaration above.
2. **RETIRE A-017853 EARLY** (owner word): freeze now with honest n=11 DD-breach note (below the
   confirm bar, verdict would be recorded as FAIL-NOT-CONFIRMED, not CONFIRM).
3. **RAISE FORWARD N**: not applicable to a DD-breached cell (raise-N applies to confirm candidates).
4. **SIZING/ruin update** (bookkeeping, no behavior change): family tail input for ruin math updated
   to realized -8.03R (R17), affecting hypothetical sizing tables only; PASS SET=0 unchanged.

Honesty: no bar lowered; the 28.25% DD is the ledger's own number; the per-trade table above is
reproducible from the artifact JSON; PASS SET=0; no orders.

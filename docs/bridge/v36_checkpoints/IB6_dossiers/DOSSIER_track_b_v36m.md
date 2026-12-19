# DOSSIER — Track B (squeeze_break + vol_breakout, DEFAULTS) — v36m IB6 — RETIRED

generated_utc: 2026-12-19T12:00:00Z. Status: **RETIRED — FROZEN (frozen35).**
Carries the v38 AD1 retirement verbatim. Scrubbed; no secrets.

## Identity

- Family: squeeze_break + vol_breakout (DEFAULTS), Track B pre-registration lineage
  (docs/preregistration_2H_v13.md Track B; 2B honest-zero battery).
- Frozen forward trades: track_b_frozen_trades_forward counter (counters.json) — frozen
  at retirement; never summed with anything.

## Retirement (verbatim from v38 AD1, commit 01_AD1_retire_b.md)

- RETIRED with frozen forward state; retirement committed and enforced by tests
  (PASS SET=0 universe stays empty; the retired track cannot re-enter the surface).
- Honest-negative ledger entry exists; no metrics were re-written post-retirement.

## No revival path (policy, verbatim discipline)

- There is NO re-activation word for a RETIRED track. Revival would require a NEW
  pre-registered family with a structurally different grid (prereg-first, R13), passing
  the full gate ladder (G1-G5 + forward gates), and even then it would be a NEW track —
  not "B un-retired" (R10/R25).
- The IB1 CL family (vol-percentile squeeze) is the closest NEW relative: it ran the
  committed prereg grid this cycle and produced HONEST ZERO (single-symbol base-passes
  only, enqueue 0). This is disclosed as lineage context, not as a revival.

## Current state

- No accrual (retired). No gates can fire (R50 — pre-staged gates exist only for live
  tracks). No dossier-driven action is possible or needed.
- Any mention of B in dashboards is labeled RETIRED frozen35.

## Activation requirements

- None. Irrevocable absent a NEW pre-registration (see above).

## Risks / honest caveats

- The B retirement remains the canonical example of the campaign's honest-negative
  discipline: a pre-registered track that failed, was retired verbatim, and was not
  quietly resurrected.
- No REAL orders have ever been placed (R1). fwd_demo=0.

# v28.1 C3 — PBO-AWARE PROMOTION GATE (owner words: KEEP BAR ; PBO-AWARE PROMOTION GATE)

## Rule (RAISING rigor — no bar lowering anywhere, R10)

A candidate may only be written into `StrategyAfterPassedBackTest.md` (C9/D10 promotion)
if it passes the FULL B6 forward bar AND, additionally, one of:

- **Standard bar** — its selection FAMILY/SET has set-level CSCV PBO <= 0.5, OR
- **PBO-aware strict bar** — its family/set has PBO > 0.5, in which case the candidate
  must additionally clear ALL of:
  1. **n >= 300 forward occurrences** per cell (vs standard >= 200),
  2. **Forward deflated confidence**: PSR >= 0.95 at N=1 on FORWARD returns (AD-017
     convention) AND positive set-level forward DSR across the family's registered cells,
  3. **OOS sub-period stability**: forward window split into >= 3 non-overlapping
     sub-periods; expectancy_R positive in EVERY sub-period (no sub-period below 0),
  4. **Stress suite pass** (D6): metrics hold at cost 3x, slippage injection, gap
     simulation, latency shift, regime-shift split.

## Why (measured, no fabrication)

- Track E set-level CSCV PBO = **0.705** (v27.1 B4, 8 variants, committed) — high
  selection-overfitting risk. **Every Track E cell therefore faces the strict bar.**
- Track A/B registered set: v11 battery-set PBO = 0.114 (different convention, disclosed
  verbatim in v27.1) — standard bar applies.
- Set-level PBO of any future selection set (Track F, exit-engine variants, regime
  variants) is computed at pre-registration time and recorded in the pre-reg doc.

## Application TODAY (v28.1)

- Track E (5 cells): strict bar active from pre-registration. Consequence disclosed:
  with current cadences (6-30 months to n=200, none reaching n=300 in the 3-month
  campaign), a Track E promotion cannot occur inside the current campaign window even if
  the family passes everything else. This is the price of honest rigor at PBO 0.705 —
  the alternative (promoting from an overfit-prone selection set at the standard bar) is
  refused under KEEP BAR + PBO-AWARE PROMOTION GATE.
- Track A (pullback_ma family): standard bar unchanged (n>=200, WR>=55%, PF>=1.5,
  DD<=15% @0.10% rung, >=2 symbols, >=2 regimes, costs incl @2x, N_confirm=1 PSR
  forward-only).
- No candidate is currently eligible for promotion (PASS SET=0); this gate changes
  NOTHING about today's accrual — it hardens the FUTURE promotion decision.

## Threshold provenance

- PBO 0.5 cutoff: convention from the CSCV literature used in B4; recorded in
  Learned4BookAfterBackTest.md lesson 24 (set-level PBO/deflation for selection sets).
- n>=300 and >=3 sub-periods: chosen to dominate the strictest bar used anywhere in this
  project's history (no lowering vs any prior rule; verified against v14/v25/v27 bars).
- Stress suite (D6) thresholds inherit the FULL B6 bar (PF>=1.5@2x, WR>=55%, DD<=15%)
  re-measured under each stress condition.

Status: rule committed before any Track E/F candidate approaches promotion. TG notified.

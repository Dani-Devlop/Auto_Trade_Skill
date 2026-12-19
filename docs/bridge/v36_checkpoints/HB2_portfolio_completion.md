# HB2 PORTFOLIO COMPLETION — cycle-1 final pass

Phase 3K (v36) · 2026-12-19 · R56 full-ledgers-or-honest-refuse · R53/R58 LOCKED

## Verdict: HONEST REFUSE stands — full per-trade ledgers from device PENDING_DEVICE

The mission asks to pull FULL per-trade ledgers from the device and recompute
correlation clusters + weights + ruin bootstrap on full data. The device is
down (HB0: last seen 2026-12-18T10:29:30Z, 23h+ stale) — no fresher ledgers
exist to pull. Computed on the LATEST COMMITTED ledgers instead (same data the
v36k HB4 build used): **15 forward per-track ledgers carry 0-2 trades each →
`insufficient_days` for every forward track** (gate verdict recomputed live
today, identical to the committed run). A portfolio cannot be sized on 0-2
trades — this is the pre-registered honest refuse, not a failure of the
optimizer.

## Recompute executed today (deterministic, seed 20261219)

- `scripts/v36k_portfolio_optimize.py` re-run at HEAD →
  `data/battery/v36k_portfolio_results.json` regenerated.
- Diff vs committed v36k HB4 build: **verdict-identical** (only elapsed_s
  changed). 21 clusters (union-find |rho|>=0.50, >=20-overlap rule verbatim
  v45), 4 weight schemes (equal-risk / risk-parity / MV λ=2 cap0.5 /
  quarter-Kelly), 19/21 clusters NOT_LIVEABLE at the 0.5% floor,
  2 small clusters DEMONSTRATION-ONLY (members FAILED HB1 gates — acceptance
  does NOT promote, R25/R45), forward_ledger_gate = insufficient_days ×15.
- LOCKED panel unchanged: `locked=true`, reason R53/R58 — applies only after
  owner word CONNECT MT5 AND pass-set>0; today pass-set=0, investable universe
  EMPTY.
- The new HB1 sandbox shadow extension journal is a separate MOCK record; the
  committed optimizer reads the primary validation journal (R16: methodology
  unchanged). Both are MOCK — no material effect on any verdict.

## What completes GB4 (single blocking item)

Owner deploy (HB0) → device accrues per-trade ledgers → at sufficient days the
SAME pre-registered pipeline (prereg a785bc7, committed-before-run) recomputes
on FULL data; if the ruin gate passes → pre-registered portfolio goes to
PROPOSE (never auto-promote, R25); if it fails → honest refuse again.

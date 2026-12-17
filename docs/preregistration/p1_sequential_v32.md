# PRE-REGISTRATION — Sequential / Always-Valid Confirmation (v32.1 P1)

Owner word: AUTHORIZE SEQUENTIAL CONFIRMATION PREREG. Registered: 2026-12-17, before any
evaluation on n>=30 forward data. Bound cells begin at their own track binds (A/B
2026-12-12T16:53:54Z; E 2026-12-16T21:29:11Z; F 2026-12-17T09:32:37Z; G/H/I/J at enqueue).
R10: no retroactive edits to this file.

## Method

Two pre-registered Wald SPRT legs per counted cell, forward trades only, evaluated each
auditor fetch from aggregates (n, wins, mean R — exact, no simulation):

- **Leg WR** (Bernoulli): H0 p=0.50 vs H1 p=0.55 (min-effect = the WR bar 55%).
  LLR_WR = w*ln(p1/p0) + (n-w)*ln((1-p1)/(1-p0)); bounds ln(A)=ln((1-beta)/alpha), ln(B)=ln(beta/(1-alpha)).
- **Leg expR** (Gaussian SPRT approximation, pre-registered): H0 mu=0 vs H1 mu=Delta=+0.10R
  (conservative min-effect proxy for the PF>=1.5 bar; mapping documented: battery OOS at
  PF>=1.5 shows mean R +0.10..+0.25R at sigma 1.3-1.8R; Delta=0.10R is the low edge).
  LLR_R = (Delta/sigma^2)*(n*meanR) - n*Delta^2/(2*sigma^2). sigma per cell pre-registered
  below from battery OOS per-trade R arrays (exact artifacts); default 3.0R when absent.

- alpha=0.025 per leg, beta=0.20 per leg -> bounds A=ln(32)=3.4657, B=ln(0.20513)=-1.5847.
- Familywise error per cell: false-CONFIRM requires BOTH legs -> <= 0.05; false-REJECT on
  either leg -> <= 0.05 (Bonferroni). Total type-I budget <= 0.05 per cell per direction.

## Decision rules (NEVER relax the effect bar; R24)

- **CONFIRM** = both legs >= ln(A) AND n >= 30 AND max forward DD <= 15% (DD checked at every
  evaluation; ANY breach = REJECT regardless of n). Confirmation ACCELERATES the wait only:
  the candidate then faces the UNCHANGED FULL B6 bar + C3 PBO-aware gate on the full forward
  sample measured at stop time (WR>=55, PF>=1.5, DD<=15, costs incl).
- **REJECT** = either leg <= ln(B) AND n >= 30 (early honest rejection; retire verbatim, ledger
  anatomy auto-appended). Below n=30 no action (variance floor = fwd_paper gate).
- No early action is taken on F cells while UNDERPOWERED-RESEARCH holds (R22 owner fork).

## Pre-registered sigma table (battery OOS per-trade R; artifact in parentheses)

| cell | sigma_R | source |
| --- | --- | --- |
| V10-023912 | std(tracke_b2_oos_pnl) | computed at registration |
| V10-024378 | std(tracke_b2_oos_pnl) | computed at registration |
| V10-005713 | std(tracke_b2_oos_pnl) | computed at registration |
| V10-016567 | std(tracke_b2_oos_pnl) | computed at registration |
| V10-002209 | std(tracke_b2_oos_pnl) | computed at registration |
| V10-017850/017853/017900 (A) | 3.0 (default; no per-trade battery array in repo) | default |
| Track B cells | 3.0 (default) | default |
| Track F cells | 3.0 (default) | default |
| G/H/I/J | fixed at enqueue from their own pre-reg | each |

The engine writes `data/forward/reports/v32_p1_sequential_status.json` (per-track boundary
status) and exposes ETA-to-boundary for the dashboard (P5) as a DISPLAY estimate only:
ETA_leg = (bound - LLR) / slope_per_trade / trades_per_day; slope uses the same aggregates.

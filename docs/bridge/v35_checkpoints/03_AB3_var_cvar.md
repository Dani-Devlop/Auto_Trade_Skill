# v35.1 (2Z.1) — AB3 ADVANCED RISK (VaR/CVaR) (results — CORRECTED E SET)

- generated_utc: 2026-12-17T21:16Z. Artifacts: data/battery/v35_ab3_var.json +
  docs/risk_var_cvar_v35.md (extension of risk_framework_v34.md, v34 doc untouched R16).
- CORRECTION (R12/R4): first commit (d6bef64) used a WRONG Track E set (v27 audit candidates;
  see 01_AB1 correction). E rows rebuilt with the AUTHORITATIVE forward set. kept-4 portfolio
  and A/B/G/K/H34 pools unchanged.
- Method: empirical per-trade R quantiles (VaR95/99, CVaR95/99, worst, skew, ex-kurtosis) on
  REAL battery bar-OOS distributions, engine-exact rebuilds of the 24 counted cells.
- Reproduction anchors: rebuilt tails match D1 exit-engine artifact verbatim
  (017853 p5 -4.89/worst -10.238; 017850 p5 -6.843/worst -16.6).

## Headline results

| Pool | n | CVaR95 | CVaR99 | worst R |
| --- | --- | --- | --- | --- |
| A | 334 | -9.53 | -14.03 | -16.60 |
| B | 505 | -1.32 | -1.52 | -1.62 |
| E | 632 | -1.73 | -3.71 | -6.08 |
| G | 976 | -7.74 | -13.17 | -17.85 |
| K | 1615 | -7.32 | -11.95 | -20.38 |
| H34 | 75 | -3.49 | -5.00 | -5.00 |
| kept-4 portfolio | 1595 | -7.66 | -12.76 | -17.85 |

- Fat tails CONFIRMED on metals/FX be1r_t family (A/G/K pools + 002209): multi-R losers beyond
  the 1R stop intuition (hold drift/gaps). Corrected-E tails are ~1R-ish (R3/mm hard exits on
  4/5 cells; only be1r_t cell 002209 shows the multi-R tail, worst -6.08). B ~1R too.
- Stress shorthand (5-loss cluster <=1% equity, pre-declared in script): B and E pass at
  0.10% rung. Explicitly labeled STRESS SHORTHAND — NOT the ruin gate; the authoritative gate
  remains the Z3/Z7 day-block bootstrap with REAL tails (P(DD>=15)<1% AND P(eq<=90)<1%),
  which passed for kept-4 at 0.10/0.16% and borderline-equal-risk at 0.25% (0.01).
- Sizing ladder 0.10/0.16/0.25 unchanged; VaR/CVaR becomes an INPUT column of the Z7 pack;
  forward npz tails replace battery tails when a cell crosses n>=30 (AB8 path).

## Lessons (verbatim)

- LESSON: AB3 first run crashed on n=0 cells (022227/026134 have no bar-OOS rows) —
  ladder() KeyError 'cvar95_R'; fixed with an n==0 guard + explicit note. Disclosed (R4).
- LESSON (correction): E set authority error (see 01_AB1) — E pool tails recomputed:
  CVaR95 -1.73 (was -5.52 on the wrong set); the wrong-set E-022475 SPXUSD h4 tail (-18.23)
  belonged to a cell that is NOT in any counted track.

## Scope

- Descriptive only; no gate change; no promotion; forward untouched; historical never summed.

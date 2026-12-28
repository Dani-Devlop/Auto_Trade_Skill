# VB1 MINING RUN N=10000 (R215) — results

Generated: cycle-1 sandbox. Prereg sha16 `c1354243ca180f4d` verified BEFORE
evaluation (AMEND-1: WA..WJ -> FA..FJ pre-run after collision-proof assert;
documented in prereg). Module sha16 `741d587732e15e32`. Gates VERBATIM frozen
tuple incl. base-relative leg `filt.pf>=1.2*base`; BH-FDR alpha 0.05 across ALL
10000; shuffle seed 1234.

## Result

- variants evaluated: **10000 / 10000** (0 errors; 250/250 bases loaded)
- grid: 10 NEW F-series predicates (FA..FJ) x 4 mechanical ks x 250 data-tested bases
- tag scan: 16 prior families modules / 277 prior tags, ZERO clash (runner assert)
- bases zero-overlap: 565 used sids (78 prior preregs) excluded; first-250-unused
  in registry order, NO performance selection
- frozen-tuple gate-passers: **23**
- **BH-FDR survivors: 5** (first FDR-level survivors of the campaign at this N)

## Survivors (verbatim from artifact; INERT staged)

| id | base | symbol | tf | n | wr | pf | p_t |
|---|---|---|---|---|---|---|---|
| FFvollevel_midlo-V10-V10-000086 | V10-000086 | NSXUSD | m30 | 195 | 0.4359 | 2.2249 | 0.00e+00 |
| FHskew_neg-V10-V10-000086 | V10-000086 | NSXUSD | m30 | 188 | 0.4043 | 1.9573 | 2.00e-05 |
| FDupfrac_midlo-V10-V10-000526 | V10-000526 | USDJPY | m15 | 58 | 0.6207 | 4.5961 | 0.00e+00 |
| FHskew_flatneg-V10-V10-000526 | V10-000526 | USDJPY | m15 | 164 | 0.4390 | 2.1813 | 3.00e-06 |
| FIacc_hot-V10-V10-000526 | V10-000526 | USDJPY | m15 | 52 | 0.6154 | 4.5197 | 0.00e+00 |

Bases: V10-000086 = NSXUSD m30 `atr_trail_trend__p0__R3__long__D1BIAS`;
V10-000526 = USDJPY m15 `atr_trail_trend__p1__R3__long__D1BIAS` (engine-VALIDATED
tfs — m15/m30 — unlike the VA d1 findings; registry-native D1BIAS families).

## Fail-leg histogram (first-fail, N=10000)

filt.n<50=8756 (occurrence floor dominant — KEEP BAR), base.n_oos_0=600,
filt.pf<1.5=599, filt.pf<1.2*base=15, cost2x.pf<1.5=5, shuffle>=filt=2.

## Disclosures

- p_t=0.00e+00 entries are t-test underflow (very strong), recorded verbatim.
- CONCENTRATION: all 5 survivors on 2 bases / 2 symbols — no diversification claim.
- Target ">=100 new survivors" NOT met (5) — disclosed verbatim; NO target-chasing
  bar change (R215 target was aspirational, gates frozen).
- counters namespace untouched: hist 8,125,655 never_summed; no orders; rc=7 LOCKED.

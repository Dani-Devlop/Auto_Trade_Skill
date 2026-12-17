# v35.1 (2Z.1) — AB4 SCENARIO / REGIME ANALYSIS (results — CORRECTED E SET)

- generated_utc: 2026-12-17T21:16Z. Artifact: data/battery/v35_ab4_regimes.json.
- CORRECTION (R12/R4): first commit (9ec5e98) used a WRONG Track E set (v27 audit candidates;
  see 01_AB1 correction). E pool below rebuilt with the AUTHORITATIVE forward set. All other
  track pools unchanged.
- Classification (frozen in script): bull = ADX>=25 & EMA20 rising; bear = ADX>=25 & EMA20
  falling; range = ADX<20; mid = 20<=ADX<25 (engine ADX14 + ind["ema20"], engine fields only).
- Flags (frozen): robust = expR>0 in >=2 of bull/bear/range with n>=15; regime-specific = one
  class >80% of pooled net R; insufficient = <2 classes with n>=15.

## Track pools (bar-OOS, engine-exact rebuilds)

| Track | n | net R | bull n/expR | bear n/expR | range n/expR | mid n/expR | FLAG |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 334 | +496.6 | 86 / +1.80 | 13 / +1.02 | 150 / +1.33 | 85 / +1.51 | **ROBUST** |
| B | 505 | +196.8 | 197 / +0.31 | 0 | 218 / +0.48 | 90 / +0.33 | **ROBUST** |
| E | 632 | +886.6 | 459 / +1.38 | 0 | 143 / +1.56 | 30 / +1.07 | **ROBUST** (bull+range; mid positive too) |
| G | 976 | +1067.9 | 365 / +0.82 | 0 | 397 / +1.35 | 214 / +1.08 | **ROBUST** |
| K | 1615 | +1302.3 | 328 / +0.32 | 281 / +0.64 | 718 / +0.96 | 288 / +1.15 | **ROBUST** (only pool trading bear side) |
| H34 | 75 | +34.9 | 0 | 0 | 40 / +0.58 | 35 / +0.33 | insufficient-by-design (see note) |

## Notes (verbatim interpretations)

- H34 is a regime-ALLOCATION track by construction (TRACKH34-001-REGDIV keeps regs {0,2} =
  range+mid only); its flag "insufficient" under the bull/bear/range flag is EXPECTED and does
  not contradict its gate: the regime restriction IS the hypothesis (v34.1 Z2 survivor,
  cond PF 2.2489 vs uncond 1.7724). Range-side expR +0.58 (n=40), mid +0.33 (n=35) — both
  positive in its own two design regimes.
- No track is regime-specific under the >80% concentration flag (max single-class share:
  K range 52.8%, G range 50.4%, B range 53.5% — none >80%).
- E is trend-heavy (trend_3rules/ewmac/profile_balance/breakout_pullback longs): bull expR
  +1.38 (n=459), range +1.56 (n=143), mid +1.07 (n=30); bear side structural n=0 (long-only
  trend families). No single-class concentration >80% (bull share ~74% of net R but the flag
  is positive-expR-based; concentration flag computes on classes with n>=15: bull+range+mid
  all positive => robust).
- B is long-breakout: bull/range/mid positive, bear side never triggers (n=0 structural).
- G longs never fire in bear-trend (structural; pullback_ma longs in falling-EMA20 trends
  are filtered by the family's own trend EMA).
- K pools (K1 short + K3 long) cover both sides: bear expR +0.64 (n=281) — the only bear-side
  exposure in the counted set.

## Scope

- Descriptive only; feeds dossier evidence (AB9) and the AB5 allocation correlation context.
- No gate change; no promotion; forward untouched; historical never summed with forward.

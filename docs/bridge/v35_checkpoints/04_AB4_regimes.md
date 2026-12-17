# v35.1 (2Z.1) — AB4 SCENARIO / REGIME ANALYSIS (results)

- generated_utc: 2026-12-17T21:10Z. Artifact: data/battery/v35_ab4_regimes.json.
- Classification (frozen in script): bull = ADX>=25 & EMA20 rising; bear = ADX>=25 & EMA20
  falling; range = ADX<20; mid = 20<=ADX<25 (engine ADX14 + ind["ema20"], engine fields only).
- Flags (frozen): robust = expR>0 in >=2 of bull/bear/range with n>=15; regime-specific = one
  class >80% of pooled net R; insufficient = <2 classes with n>=15.

## Track pools (bar-OOS, engine-exact rebuilds)

| Track | n | net R | bull n/expR | bear n/expR | range n/expR | mid n/expR | FLAG |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 334 | +496.6 | 86 / +1.80 | 13 / +1.02 | 150 / +1.33 | 85 / +1.51 | **ROBUST** |
| B | 505 | +196.8 | 197 / +0.31 | 0 | 218 / +0.48 | 90 / +0.33 | **ROBUST** |
| E | 792 | +440.2 | 226 / +0.31 | 214 / +0.69 | 230 / +0.73 | 122 / +0.45 | **ROBUST** (most balanced) |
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
- B is long-breakout: bull/range/mid positive, bear side never triggers (n=0 structural).
- G longs never fire in bear-trend (structural; pullback_ma longs in falling-EMA20 trends
  are filtered by the family's own trend EMA).
- K pools (K1 short + K3 long) cover both sides: bear expR +0.64 (n=281) — the only bear-side
  exposure in the counted set.
- E is the most regime-balanced pool (all four classes n>=70, expR +0.31..+0.73).

## Scope

- Descriptive only; feeds dossier evidence (AB9) and the AB5 allocation correlation context.
- No gate change; no promotion; forward untouched; historical never summed with forward.

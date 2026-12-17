# Pre-registration — Track H34 (v34): klass-regime ALLOCATION (revisited; not v32-H)

Status: PRE-REGISTERED BEFORE EVALUATION (R10/R13). The v32 Track H (keep-regimes by train
sign on the 8 registered cells) FAILED (cond ~= uncond). This is a DIFFERENT hypothesis on
NEW data: allocate by family KLASS vs ADX regime (trend klass fires only in trend regime,
meanrev klass fires only outside it) on metals m15 bases that were never regime-tested.

## Hypothesis (mechanism)

Trend-following entries should carry positive expectancy in trending regimes (ADX14 >= 25)
and lose their edge in chop; mean-reversion entries should do the opposite. If klass-regime
match is real, conditioning entries on the ADX regime at entry bar lifts PF >= 1.1x uncond.

## Trials (N=8, disclosed; metals m15; battery-faithful engine v10 + CostEngine)

| id | family | klass | kept regime (entry-bar ADX) | symbols |
|---|---|---|---|---|
| H34-1/2 | atr_trail_trend__p0__R3__long | trend | keep r1 (ADX>=25) | XAUUSD, XAGUSD |
| H34-3/4 | atr_trail_trend__p0__R3__short | trend | keep r1 | XAUUSD, XAGUSD |
| H34-5/6 | belt_hold__p0__be1r_t__long | meanrev | keep r0+r2 (ADX<25) | XAUUSD, XAGUSD |
| H34-7/8 | divergence__p0__be1r_t__long | meanrev | keep r0+r2 | XAUUSD, XAGUSD |

Regime definition = engine field (r[12]: 1 if ADX>=25, 2 if ADX<20, 0 else) — unchanged.

## Trial gate (ALL required)

cond PF >= 1.1 x uncond PF AND cond PF >= 1.5 AND cond n >= 30 AND cond DD(rung 0.10%) <= 15
AND cost-2x leg PF >= 1.5 AND cost-2x expR > 0 AND shuffle PF < cond PF AND
p_t(cond OOS) <= 0.05 AND BH-FDR reject within H34's valid tests (alpha 0.05).

## Enqueue / promotion discipline

Same as Track K/L (pinned constants; own forward_start; n>=30/cell + FULL B6 + C3 PBO +
R14; PASS SET=0). Honest negative (0 survivors) valid, recorded verbatim.

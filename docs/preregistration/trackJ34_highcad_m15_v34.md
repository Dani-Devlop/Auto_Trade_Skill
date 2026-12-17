# Pre-registration — Track J34 (v34): high-cadence m15 crypto (revisited; not v32-J)

Status: PRE-REGISTERED BEFORE EVALUATION (R10/R13). v32 Track J tested m5 crypto (24
trials, all cost-dominated PF 0.35-0.53). New hypothesis: m15 (half the signal rate, same
per-trade cost model) restores positive after-cost expectancy for high-cadence crypto
entries while keeping cadence >= 5/day.

## Trials (N=24, disclosed; m15; battery-faithful engine v10 + CostEngine incl funding costs)

Symbols: BTCUSDT, ETHUSDT, SOLUSDT, XRPUSDT, DOGEUSDT, BNBUSDT
Families: ewmac_set__p0__R3__long, squeeze_break__p0__R3__long,
pullback_ma__p1__be1r_t__long, vol_breakout_lowvol__p0__R3__long
=> 6 x 4 = 24 trials. Source series: data/historical/%s_m15.csv.gz (bounded local store).

## Trial gate (FULL bar + cadence, ALL required)

cadence >= 5.0 trades/day (OOS span) AND n >= 30 AND WR >= 55% AND PF >= 1.5 AND
DD(rung 0.10%) <= 15% AND expR > 0 AND cost-2x PF >= 1.5 AND cost-2x expR > 0 AND
shift1 expR > 0 AND shuffle PF < base PF AND shuffle expR < 0.5 x base expR AND
p_t <= 0.05 AND BH-FDR reject within J34's valid tests (alpha 0.05).

## Enqueue / promotion discipline

Survivors => pinned params + enqueue (device crypto m15 feed availability checked first;
UNTESTED-DEFERRED if the feed cannot be reproduced on device). n>=30/cell + FULL B6 + C3
PBO + R14 unchanged. PASS SET=0. Honest negative (0 survivors) valid, recorded verbatim.

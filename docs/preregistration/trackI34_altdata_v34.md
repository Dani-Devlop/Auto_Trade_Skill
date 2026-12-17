# Pre-registration — Track I34 (v34): alt-data filters REVISITED (funding EXTREMES + taker ratio)

Status: PRE-REGISTERED BEFORE EVALUATION (R10/R13). The v32 Track I (funding > fixed 1e-4
constant) FAILED because the constant never bound. New hypotheses use DATA-DRIVEN thresholds
computed from the TRAIN span only, plus a NEW alt-data source (spot taker-buy ratio), with
bounded fetch + sha manifest.

## Hypotheses (mechanism)

- I34a: when perpetual funding is at a crowded extreme (longs pay), trend-continuation long
  entries underperform; blocking long entries at funding extremes lifts PF >= 1.3x.
- I34b: pullback entries filled while aggressive buyers are saturated (taker buy ratio high)
  are lower quality; requiring a cooled tape lifts PF >= 1.3x.

## Data (bounded, sha-manifested)

- Funding: existing CostEngine funding series (2400 obs/symbol, 8h) — no new fetch.
- Taker: Binance Vision monthly spot klines BTCUSDT/ETHUSDT 5m, 2024-01..2025-12, columns
  reduced to (ts, taker_buy_base, volume); sha256 manifest committed; ratio = rolling 12-bar
  taker_buy_base / volume (same-session tape, 1 hour). Fetch bounded to 48 monthly files;
  no order-book data (OBI remains UNTESTED-DEFERRED — no historical store exists).

## Trials (N=10, disclosed; crypto m5; battery-faithful engine v10 + CostEngine incl funding costs)

| id | family | filter | symbol |
|---|---|---|---|
| I34-1..3 | ewmac_set__p0__R3__long / squeeze_break__p0__R3__long / pullback_ma__p1__be1r_t__long | funding-extreme block | BTCUSDT |
| I34-4..6 | same three families | funding-extreme block | ETHUSDT |
| I34-7/8 | pullback_ma__p1__be1r_t__long | taker-ratio cooldown | BTCUSDT / ETHUSDT |
| I34-9/10 | pullback_ma__p1__be1r_t__short | taker-ratio cooldown (mirrored) | BTCUSDT / ETHUSDT |

- Funding-extreme rule (longs): block entry when funding last-8h mean > theta_f, where
  theta_f = 90th percentile of |funding| over the TRAIN span (per symbol, computed on train
  only, pinned in artifact before OOS evaluation). Shorts: mirrored (funding < -theta_f).
- Taker rule (longs): require rolling-12-bar taker ratio < 0.55 at entry; shorts: > 0.45.
  Constants fixed here; computed from spot klines aligned to entry ts.

## Trial gate (ALL required)

filt PF >= 1.3 x unfiltered PF AND filt PF >= 1.5 AND filt n >= 100 AND filt DD <= 15% AND
cost-2x PF >= 1.5 AND cost-2x expR > 0 AND shift1 expR > 0 AND shuffle PF < filt PF AND
p_t <= 0.05 AND BH-FDR reject within I34's valid tests (alpha 0.05).

## Enqueue / promotion discipline

Survivors => pinned constants + enqueue (crypto feed must exist on device; if the m5 taker
feed cannot be reproduced on device, the survivor is recorded and marked
UNTESTED-DEFERRED rather than enqueued with substituted data). n>=30/cell + FULL B6 + C3
PBO + R14 unchanged. PASS SET=0. Honest negative (0 survivors) valid, recorded verbatim.

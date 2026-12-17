# Pre-registration — Track L (v34): HTF-alignment + entry-quality RULE filter (non-learned)

Status: PRE-REGISTERED BEFORE EVALUATION (R10/R13). New track letter L. Rule-based (NO
learning, NO theta): converts the Z1 attribution finding (rsi_gap + htf_slope are the
working core) into a fixed entry filter with constants frozen here.

## Hypothesis

A pullback entry is higher quality when (i) the h1 ema50 slope agrees with the trade
direction and (ii) the m15 RSI has not already run (longs: RSI not yet overbought; shorts:
mirror). If Z1's mechanism is real, a non-learned filter with these frozen constants should
lift PF >= 1.2x on battery-faithful bases.

## Filter rule (constants FIXED, direction-mirrored, applied at entry bar)

- LONGS: sign(h1 ema50 slope at entry ts) > 0 AND rsi14(m15) < 55
- SHORTS: sign(h1 ema50 slope at entry ts) < 0 AND rsi14(m15) > 45

## Trials (N=16, disclosed; m15; battery-faithful engine v10 + CostEngine)

Families: pullback_ma__p1__be1r_t__long / pullback_ma__p1__be1r_t__short /
atr_trail_trend__p0__R3__long / atr_trail_trend__p0__R3__short
Symbols: XAUUSD, XAGUSD, CHFJPY, EURUSD
=> 4 families x 4 symbols = 16 trials (long families use long rule; short families use
short rule; atr_trail_trend shorts use short rule).

## Trial gate (ALL required)

filt PF >= 1.2 x base PF AND filt PF >= 1.5 AND filt n >= 100 AND filt DD(rung 0.10%) <= 15%
AND cost-2x leg PF >= 1.5 AND cost-2x expR > 0 AND shuffle PF < filt PF AND
p_t(filtered OOS) <= 0.05 AND BH-FDR reject within L's valid tests (alpha 0.05).

## Enqueue / promotion discipline

Same as Track K: survivors pre-registered + enqueued (rule constants pinned, trivially
implementable on device); own forward_start UNBOUND until observed; n>=30/cell + FULL B6 +
C3 PBO + R14 unchanged. PASS SET=0 until promotion.

## Honest-negative clause

0 survivors valid, recorded verbatim. N=16 disclosed; no post-hoc additions.

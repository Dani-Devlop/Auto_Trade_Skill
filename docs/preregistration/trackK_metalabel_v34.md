# Pre-registration — Track K (v34): Meta-label variants on NEW base signals (metals m15)

Status: PRE-REGISTERED BEFORE EVALUATION (R10/R13). Supersedes nothing; new track letter K
(Track G architecture re-used, NEW base families/sides — never tested before).

## Hypothesis (mechanism, from Z1 attribution)

Z1 found the Track G filter core = entry-quality (rsi_gap) + HTF alignment (h1 ema50 slope),
robust across sessions/regimes/symbols. If that mechanism is real, it should transfer to OTHER
battery-faithful base signals on the same symbols/timeframe, including the mirrored (short) side.

## Trials (N=8, disclosed, metals m15, battery-faithful engine v10 + CostEngine)

| id | base family | side | symbol |
|---|---|---|---|
| K1 | pullback_ma__p1__be1r_t__short | short | XAUUSD |
| K2 | pullback_ma__p1__be1r_t__short | short | XAGUSD |
| K3 | pullback_ma__p0__be1r_t__long | long | XAUUSD |
| K4 | pullback_ma__p0__be1r_t__long | long | XAGUSD |
| K5 | belt_hold__p0__be1r_t__long | long | XAUUSD |
| K6 | belt_hold__p0__be1r_t__long | long | XAGUSD |
| K7 | impulse_pullback__p0__be1r_t__long | long | XAUUSD |
| K8 | impulse_pullback__p0__be1r_t__long | long | XAGUSD |

## Meta-model architecture (IDENTICAL to Track G v32 pre-reg — no new fitting freedom)

- Features per entry (bar-exact G code path): f1 regime_adx (r1->1.0, r2->0.0, mid->0.5);
  f2 session/3; f3 atr14/atr100; f4 htf_slope = sign(h1 ema50 slope) ALIGNED to trade
  direction (for SHORT trials f4 = -sign(slope); longs unchanged); f5 rsi entry-quality gap
  (longs: clip((rsi14-30)/20,0,3)/3; SHORTS mirrored: clip((70-rsi14)/20,0,3)/3).
- Label y = 1 if net R > 0. Battery bar-OOS split (last 25% by entry ts), train purge 64.
- Purged 5-fold CV on train; theta grid {0.45, 0.50, 0.55} selected on train fold-mean expR.
- Final filter: pooled-train logistic, pv >= theta on OOS.

## Trial gate (ALL required, no bar relaxation)

filt PF >= 1.2 x base PF AND filt PF >= 1.5 AND filt n >= 100 AND filt DD(rung 0.10%) <= 15%
AND cost-2x leg PF >= 1.5 AND cost-2x expR > 0 AND shift1 base expR > 0
AND shuffle PF < filt PF AND p_t(filtered OOS pnl) <= 0.05 AND BH-FDR reject within K's
valid tests (alpha 0.05).

## Enqueue / promotion discipline

Survivors => pre-reg row + pinned params (weights/mu/sd/theta, NO on-device fit) + enqueue
Track K cells with own forward_start (UNBOUND until first post-patch cycle observed verbatim).
Forward verdict gate unchanged: n>=30/cell, FULL B6 bar (WR>=55, PF>=1.5, DD<=15), C3 PBO;
R14 applies (B4 PBO 0.705 => n>=300 + deflated for promotion). PASS SET=0 until then.

## Honest-negative clause

0 survivors is a valid outcome and will be recorded verbatim (cost-domination expected for
some families). N=8 disclosed; no post-hoc test additions.

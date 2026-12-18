# v40 BA2 — REGIME ATLAS (checkpoint)

- Run: 2026-12-18 (sandbox-first R38; device SSH down). Script `scripts/v40_ba2_atlas.py`; artifact `data/battery/v40_ba2_atlas.json`.
- Design (frozen in script header before run): features causal (ret_24h, realized vol 24-bar, Wilder ADX14, ATR h1/d1 ratio); GMM(3) fit on FIRST 60% of window, causal pointwise scoring; HMM(4) hmmlearn GaussianHMM fit on FIRST 60%, scored with forward-backward smoothing (NON-CAUSAL scoring, disclosed — research-only artifact); seed 1234. Window: histdata h1 2024-01-02..2025-12-31 (XAU 11,811 bars / XAG 11,804).

## Atlas structure (XAUUSD)
- reg0 QUIET: occupancy 50.5%, vol .00164, ADX 19.0, dwell mean 20.5 bars; self-stay 0.9512
- reg1 TREND: occupancy 33.6%, vol .00208, ADX 29.8, dwell mean 9.5; stays 0.8947
- reg2 STRONG-TREND/HIGH-VOL: occupancy 15.9%, vol .00242, ADX 46.1, dwell mean 14.8; stays 0.9323
- XAGUSD: reg0 45.9% (ADX 18.1), reg1 39.8% (ADX 31.7), reg2 14.2% (ADX 38.8, vol .00551); dwell 18.5/12.2/11.8 bars

## Regime-conditional expectancy surface (engine-exact historical rows; IS+OOS; NEVER summed with forward counters)
| base | family | regime | n | n_oos | PF | expR | WR |
|---|---|---|---|---|---|---|---|
| V10-017853 XAU m15 | A_pullback_ma | 0 quiet | 317 | 70 | **0.7803** | -0.3055 | 0.486 |
| V10-017853 | A_pullback_ma | 1 trend | 265 | 81 | **2.3415** | 0.8153 | 0.566 |
| V10-017853 | A_pullback_ma | 2 strong | 131 | 36 | **3.3080** | 1.6842 | 0.595 |
| V10-017850 XAG h4 | A_pullback_ma | 0 quiet | 338 | 72 | **2.7944** | 2.7562 | 0.630 |
| V10-017850 | A_pullback_ma | 1 trend | 172 | 42 | **1.4128** | 0.6568 | 0.611 |
| V10-024378 XAG m30 | E_trend_3rules | 0 quiet | 131 | 43 | **1.4129** | 0.2782 | 0.359 |
| V10-024378 | E_trend_3rules | 1 trend | 427 | 164 | **2.7074** | 0.7767 | 0.527 |
| V10-024378 | E_trend_3rules | 2 strong | 226 | 94 | **2.8941** | 0.6741 | 0.602 |
| V10-002209 XAU m30 | breakout_pullback | 0 quiet | 195 | 46 | **2.4370** | 1.0299 | 0.621 |
| V10-002209 | breakout_pullback | 1 trend | 58 | 16 | **1.7089** | 0.5508 | 0.672 |
| V10-005713 XAU h4 | ewmac D1BIAS | 0 quiet | 357 | 74 | **2.2304** | 0.7097 | 0.431 |
| V10-005713 | ewmac D1BIAS | 1 trend | 109 | 23 | **3.2250** | 1.0759 | 0.523 |
| V10-016567 XAU m15 | profile_balance | 0 quiet | 59 | 12 | **2.5665** | 0.8149 | 0.492 |
| V10-016567 | profile_balance | 1 trend | 83 | 26 | **2.5444** | 0.8162 | 0.482 |
| V10-016567 | profile_balance | 2 strong | 32 | 11 | **1.4232** | 0.2730 | 0.344 |

## Reading (research; NO executor change — R16 ops locked)
1. **Family-regime interaction is the largest structure seen in this campaign**: XAU pullback (A) LOSES money in quiet regime (PF 0.78, n=317) and triples PF in trend regimes. The SAME family on XAG prefers the quiet regime (PF 2.79). Symmetric, sign-consistent across IS and OOS (OOS subsample n=70/81/36 preserves ordering).
2. E_trend_3rules is trend-conditional as designed (quiet-regime PF 1.41 vs 2.71-2.89 in trend).
3. This informs future REGIME-CONDITIONAL ALLOCATION (owner fork at BA9/BA10) but changes nothing today: entry-side regime filters would be NEW hypotheses requiring NEW pre-reg + owner word (R13/R25).
4. Forward counted trades (A n=11, E n=5, F n=4, K n=1, H34 n=2) are NEVER summed with these historical surfaces; forward regime-conditioning is underpowered — see BA5 power table.

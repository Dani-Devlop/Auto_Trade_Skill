# Recall audit S8: moreira_vol

Book: *Volatility-Managed Portfolios* (Alan Moreira & Tyler Muir). Method: per-chunk closed-book summaries (drafted from memory, then diffed against the committed digest slice); sections below are the committed per-chunk audits.

### chunk_1.md
## Recall audit
- 20 closed-book summaries written FROM MEMORY first, one line each with recalled page cites:
  1. Scaling rule f_sigma_{t+1} = c/sigma_hat^2_t * f_{t+1}; c set so managed vol equals buy-and-hold vol; c does not affect Sharpe (p.9). -- VERIFIED (lines 414-428, 460-462).
  2. Vol proxy = previous month's realized variance: equal-weighted variance of daily returns over past 22 trading days; no estimation, real-time (p.9). -- VERIFIED (eq. 2, lines 447-459).
  3. Market headline: annualized alpha 4.86%, beta ~0.6, appraisal ratio 0.33 (p.2) / 0.34 annualized (p.13), ~25% Sharpe increase (p.2, p.11). -- VERIFIED (lines 81-84, 553-556, 633).
  4. Momentum largest alpha 12.51 annualized, beta 0.47 (p.11, p.43). -- VERIFIED (lines 555, 2203-2204, 2217).
  5. Utility gain formula Delta_U = (SR_new^2-SR_old^2)/SR_old^2; market +65% lifetime utility vs 35% for return timing (Campbell-Thompson) (p.13). -- VERIFIED (lines 641-666, 252).
  6. Annualized appraisal ratios: Mkt 0.34, Mom 0.875, HML 0.20, RMW 0.41, Carry 0.44, ROE 0.80, CMA 0.32, BAB 0.66 (p.13). -- VERIFIED (lines 633-639).
  7. MVE = static max-in-sample-Sharpe weights b'F; vol-managed version scales total exposure only, relative weights fixed (p.14). -- VERIFIED (lines 700-727).
  8. MVE appraisal ratios 0.33-0.91 across all combos; subsample alphas weakest 1956-1985, all point estimates positive (p.14-15, p.44). -- VERIFIED (lines 735-737, 750-771, 2256-2278).
  9. Recession betas: Mkt 0.83 non-recession, interaction -0.51 -> 0.32 in recession; all factors lower beta in recessions (p.16, p.45). -- VERIFIED (lines 812-820, 2297-2332).
  10. Transaction-cost design: 1/RV variant, AR(1) expected variance, caps 1 and 1.5; costs 1bp/10bp/10+4bps high-VIX; baseline break-even 56bps (p.17, p.46). -- VERIFIED (lines 841-883, 2365-2384).
  11. Baseline weight distribution P50 0.93, P75 1.59, P90 2.64, P99 6.39; inverse-vol variant P99 3.36; expected-variance P99 4.58 (p.18, p.47). -- VERIFIED (lines 912-938, 2423-2433). CORRECTION: my memory first said P75/P90 = "1.6/2.6"; table precision is 1.59/2.64 -- fixed.
  12. Utility under constraints: ~60% unconstrained regardless of gamma; gamma~2.2 (100% stock target) with 1.5 cap -> ~45%; 60/40 investor with no-leverage cap -> ~50%; risk-neutral investor does zero vol timing (p.19-20, p.52). -- VERIFIED (lines 956-1017, 2694-2711). CORRECTION: initially wrote "risk-neutral does zero timing" at p.18; it is p.19 -- fixed.
  13. Options: Constantinides-Jackwerth-Savov ITM calls, 60/90-day, beta ~7; Panel B sample Apr 1986-Jan 2012; calls alpha 5.90, calls+puts 6.67, vol-timing 4.03, buy-and-hold Sharpe 0.39 (p.20, p.47). -- VERIFIED (lines 1023-1044, 2401-2443).
  14. Risk parity weights b_i proportional to 1/rolling-3-year-vol; RP control leaves alphas basically unchanged (Mkt 4.86, FF3 5.00, FF3Mom 4.09, FF5 1.32, FF5Mom 1.97, HXZ 2.03, HXZMom 2.38) (p.21-22, p.48). -- VERIFIED (lines 1090-1125, 2449-2480).
  15. Vol-managed BAB alpha 5.67 vs buy-and-hold BAB; BAB control does not dent alphas; anomalies stack (p.22, p.48). -- VERIFIED (lines 1133-1159, 2461-2476).
  16. Common-vol normalization by first PC of realized variance: slightly weaker, carry alpha disappears (-1.28); EW average of vols or market vol alone similar (p.23, p.48). -- VERIFIED (lines 1170-1203, 2484-2498).
  17. VAR on log RV, returns, CAPE; 1-sd variance shock cuts optimal exposure ~50% on impact, below 1 for ~12 months; E[R] rises less but persists (p.4, p.24-25, p.53). -- VERIFIED (lines 175-186, 1240-1268, 2760-2767). CORRECTION: text p.24 says one lag, Fig 5 caption says two lags -- noted both, kept caption detail.
  18. Horizon test: T-month non-overlapping holds scaled by lagged monthly RV; alphas significant at 10% up to 18 months, decaying (p.25-26, p.54). -- VERIFIED (lines 1299-1332, 2815-2821).
  19. Alpha identity alpha = -(c/E[sigma^2]) cov(mu/sigma^2, sigma^2); mu = gamma*sigma^2 -> alpha 0; constant mu -> alpha = c(E[mu]/E[sigma^2])J_sigma, J_sigma = E[sigma^2]E[1/sigma^2]-1 > 0 (p.27-28). -- VERIFIED (lines 1403-1471, 1437-1442).
  20. Model challenge: habits (CC 1999), LRR (BKY 2012/BY 2004), rare disasters (Wachter 2013), intermediaries (HK 2013); sims match weak risk-return regressions but not alphas; BY matches alpha in only 0.2% of samples; implies cov(effective risk aversion, variance) < 0 in data (p.34-35, p.55). -- VERIFIED (lines 1767-1837, 2859-2870).
- Diff results: all 20 matched the digest on re-open; 3 minor corrections applied (P75/P90 precision, page location of risk-neutral case, VAR lag-count discrepancy noted). drift=0 after 3 corrections over 20 summaries.

**Book-level audit result: 20 closed-book summaries total, drift=0 after 3 corrections.**

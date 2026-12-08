# chunk_1 pages 1-23

## Coverage
- actionable: 23 pages (p.1-23)
- skipped: 0 pages (none; every page has a text layer — p.23 mixes Appendix A data specs with the reference list)

## Distilled notes

### p.1 (actionable)
- [definition/analysis] Paper coins "time series momentum" (TSMOM): a security's OWN past return predicts its own future return — significant in equity index, currency, commodity and bond futures for each of the 58 liquid instruments studied (JFE 104 (2012) 228-250; Moskowitz, Ooi & Pedersen; Chicago Booth + AQR).
- [principle/entry] Returns persist for 1-12 months and then partially reverse over longer horizons — the signature pattern consistent with sentiment theories of initial under-reaction and delayed over-reaction; robust across subsamples, look-back and holding periods.
- [analysis/risk] A diversified TSMOM portfolio across all asset classes earns substantial abnormal returns with little exposure to standard asset-pricing factors and performs best during extreme markets; speculators profit from TSMOM at the expense of hedgers (CFTC position evidence).
- [parameter/entry] Universe = 58 liquid futures/forward instruments; note Table 1 actually lists 55 contracts (24 commodities + 9 equity indexes + 13 bonds + 9 currency forwards).

### p.2 (actionable)
- [definition/analysis] TSMOM vs cross-sectional momentum (XSMOM): XSMOM bets on relative performance vs peers (3-12 month winners keep outperforming next month); TSMOM uses purely a security's own past return, no cross-section.
- [principle/psychology] Behavioral theories (Barberis-Shleifer-Vishny 1998, Daniel-Hirshleifer-Subrahmanyam 1998, Hong-Stein 1999) and rational theories (Berk-Green-Naik 1999, Johnson 2002, etc.) are all single-risky-asset theories, so they directly predict time-series (not cross-sectional) predictability.
- [analysis/risk] Puzzle for existing models: TSMOM strategy correlations across asset classes are LARGER than correlations of the asset classes themselves — a common TSMOM component absent from the underlying assets; different investor types in different markets produce the same patterns; no link to Baker-Wurgler 2006 or Qiu-Welch 2006 sentiment measures.
- [analysis/analysis] Positive TSMOM + long-horizon partial reversal = initial under-reaction then delayed over-reaction (under-reaction from slow news diffusion, anchoring, disposition effect; over-reaction from feedback trading, over-confidence, herding).
- [analysis/analysis] Lo-Mackinlay (1990)/Lewellen (2002) style decomposition: positive auto-covariance drives most TSMOM AND XSMOM profits; serial cross-correlations (lead-lag) are negligible and of the "wrong" sign; variation in mean returns contributes little (contrast: Lewellen found lead-lag dominant for equity portfolios).
- [analysis/entry] TSMOM (built entirely from futures) captures individual-stock momentum returns — significant positive loading on Fama-French UMD — implying a strong link between the two phenomena across different asset sets.
- [process/operations] CFTC weekly position data: speculators trade WITH the trend (positioned for the positive trend for the first 12 months, cutting back as it starts to reverse); hedgers take the other side; VAR confirms speculators move in the direction of a return shock and unwind as it dissipates → speculators profit at hedgers' expense.
- [analysis/analysis] TSMOM decomposed into spot-price predictability vs "roll yield" from futures-curve shape: spot changes are mostly information shocks; roll yield can be liquidity/price pressure. Both contribute, but only spot price changes show long-term reversals → hedging pressure is longer-lived and unaffected by over-reaction.

### p.3 (actionable)
- [principle/risk] Direct challenge to the random walk hypothesis (past sign informative about future sign); diversified TSMOM across all assets: annualized Sharpe ratio > 1, roughly 2.5x the equity market portfolio's Sharpe, with little correlation to passive benchmarks or standard factors.
- [principle/risk] Abnormal returns are NOT crash-risk compensation: TSMOM returns are largest when the stock market has its most extreme up AND down moves — it hedges extreme events, making the large premium even more puzzling for risk-based stories.
- [condition/validation] Robust for very different asset classes/markets (unlikely spurious); predictability duration < 1 year and large premium challenge random walk and perhaps EMH, though a rational time-varying-risk-premium story cannot be fully ruled out.
- [analysis/analysis] Vs autocorrelation/variance-ratio literature (Fama-French 1988, Lo-Mackinlay 1988, Poterba-Summers 1988, Cutler-Poterba-Summers 1991): those force look-back = holding period, masking predictability — past 12 months predicting next 1 month is invisible to 1-year autocorrelation; positive autocorrelation at daily-weekly-monthly horizons, negative at annual+.
- [condition/microstructure] Using liquid futures (not individual stocks) at monthly frequency avoids stale-price/microstructure contamination of higher-frequency equity results (Richardson 1993; Ahn et al 2002); Garleanu-Pedersen 2009 (optimal momentum trading with costs) and DeMiguel et al 2010 (serial-dependence portfolios) related.
- [analysis/entry] Hedging-pressure literature tie-in (Keynes 1923; Fama-French 1987; Bessembinder 1992; de Roon-Nijman-Veld 2000; Gorton-Hayashi-Rouwenhorst 2008): speculator positions load POSITIVELY on TSMOM, hedger positions negatively — across all asset classes, not just commodities.
- [parameter/entry] Data universe: futures prices for 24 commodities, 12 cross-currency pairs (from 9 underlying currencies), 9 developed equity indexes, 13 developed government bond futures; January 1965 - December 2009; sources Datastream/Bloomberg/exchanges.
- [parameter/validation] Footnote robustness: TSMOM also holds in illiquid instruments — feeder cattle, Kansas wheat, lumber, orange juice, rubber, tin, EM currencies/equities, illiquid fixed-income futures (not reported).

### p.4 (actionable)
- [process/operations] Return construction: daily excess return of the most liquid contract (nearest or next-nearest to delivery) compounded to a cumulative return index, from which any-horizon returns are computed; equity-index futures returns almost perfectly correlated with cash index returns in excess of T-bills.
- [parameter/validation] Far-contract check (next maturity after most liquid): commodity TSMOM profits slightly STRONGER with far contracts; financial futures TSMOM essentially unchanged.
- [table/analysis] Table 1 preview: equity index, bond and currency excess returns predominantly positive; commodities mixed (positive/zero/negative); only equity and bond futures show statistically significant, consistently positive excess returns.
- [analysis/risk] Vol dispersion is extreme (natural gas ~50x the volatility of 2-year US bond futures) → raw comparisons/portfolio combination are meaningless without vol scaling (motivates the 2.4 vol model).
- [definition/operations] CFTC classification: large traders self-identify commercial (=hedgers) vs non-commercial (=speculators, per Bessembinder 1992/de Roon et al 2000 convention); Net speculator position = (speculator long − speculator short) / open interest, reported weekly (Tuesday positions); net hedger position ≈ −(net speculator) modulo small non-reporting traders.
- [analysis/microstructure] Speculators are net long on average (hedgers net short), consistent with Keynes' producer-hedging story; all commodities except natural gas and cotton have net-long speculators (silver largest); outside commodities the exceptions are S&P 500, 30-year US Treasury, USD/JPY and USD/CHF.
- [analysis/microstructure] Std-dev of net speculator positions rises with contract volatility; some commercials may actually speculate (attenuation bias that can only weaken results, not create them).
- [parameter/entry] Benchmarks: MSCI World, Barclays Aggregate Bond, S&P GSCI (Datastream); SMB/HML/UMD from Ken French's website; cross-asset value & momentum factors from Asness-Moskowitz-Pedersen (2010).
- [parameter/entry] Footnote 5: futures returns highly correlated with spot returns on the same underlying (consistent with Bessembinder 1992, de Roon et al 2000 methodology).

### p.5 (actionable)
- [table/analysis] Table 1 (means/vols annualized 1965-2009; CFTC position stats Jan 1986-Dec 2009): commodity vols 17-53% (NATGAS 53.30% highest, UNLEADED 37.36%, CRUDE 34.72%); bond vols 1.53-18.56% (2yr EURO 1.53% lowest, 30yr US 18.56%); equity vols 15.45-24.59%; currency vols 6.29-12.33%.
- [table/entry] Data-start dates: Jan-65 legacies (CATTLE, COCOA, CORN, COTTON, SILVER, SOYBEANS, SUGAR, WHEAT; S&P 500 Jan-65; GOLD Dec-69); CRUDE Mar-83, NATGAS Apr-90, NICKEL Jan-93, PLATINUM Jan-92; equities Jan-75 to Jan-80; bonds Dec-79 (10yr EURO, 10yr UK, 10yr US) to Mar-97 (2yr EURO); currencies Sep-71 (EUR/USD, JPY/USD, CHF/USD, GBP/USD), Mar-72 (AUD, CAD), Feb-78 (NOK, NZD, SEK).
- [table/entry] Mean excess returns: best commodities UNLEADED 15.92%, BRENTOIL 13.87%, PLATINUM 13.15%, NICKEL 12.69%, GASOIL 11.95%, CRUDE 11.61%; negative/weak commodity means (minus signs lost in OCR; p.4 text confirms some are negative): CORN 3.19% (≈ −3.19%), WHEAT 1.84% (≈ −1.84%), NATGAS 9.74% (≈ −9.74% with 53.30% vol); SEK/USD −0.05%; 30yr US bond 9.50% mean / 18.56% vol.
- [table/microstructure] Average net speculator long positions (% of OI): NZD/USD 38.8%, silver 20.6%, AUD/USD 12.4%, EUR/USD 12.1%; negative: S&P 500 −4.6%, JPY/USD −6.0%, CHF/USD −5.2%, 30yr US −1.4%, cotton −0.1%; position std devs 5.4-33.8% (widest in FX).

### p.6 (actionable)
- [parameter/risk] Ex ante vol model: sigma_s,t^2 = 261 * sum_{i>=0} (1−d) d^i (r_{t−1−i} − r_t)^2 — exponentially weighted lagged squared DAILY returns (simple univariate GARCH analog); 261 annualizes, weights sum to 1, decay d set so the center of mass d/(1−d) = 60 days; identical model for all assets/times, chosen for simplicity and zero look-ahead (vol estimate at t−1 applied to time-t returns throughout).
- [process/analysis] Predictability regression (Eq 2): r_s,t/s_s,t−1 = a + beta_h * r_s,t−h/s_s,t−h−1 + e — all returns scaled by ex ante vol (GLS-like, comparable across instruments); pooled panel t-stats clustered by time (month); lags h = 1..60 months.
- [figure/analysis] Fig 1 Panel A: positive t-stats for lags 1-12 (continuation), negative at longer lags; the most significant reversals occur in the year immediately after the positive trend.
- [process/entry] Sign regression (Eq 3): r_s,t/s_s,t−1 = a + beta_h * sign(r_s,t−h) + e; pooled panel: all 12 most-recent monthly lags positive (9 statistically significant), majority of longer lags negative; per asset class (Panel C) same shape — 1-12 month momentum then smaller reversals over the next 4 years.
- [rule/exit] Horizon rule: the edge lives at 1-12 month horizons and partially reverses beyond ~1 year — momentum profits should not be extrapolated past about 12 months.
- [rule/entry] Strategy: for each instrument s and month t, go LONG if the past k-month excess return is positive, SHORT if negative, hold h months; position size ∝ 1/sigma_s,t−1 (constant ex ante vol per position).
- [principle/entry] Why vol-target sizing: (1) makes strategies comparable/aggregable across instruments with wildly different volatilities; (2) keeps the strategy return series econometrically stable so it is not dominated by a few volatile episodes.
- [process/entry] Portfolio assembly (Jegadeesh-Titman 1993 style): for each (k,h) a SINGLE non-overlapping monthly return series = average across the h currently "active" portfolios (signals formed over t−k−1→t−1, t−k−2→t−2, ..., t−k−h→t−h).

### p.7 (actionable)
- [figure/analysis] Fig 1 (sample Jan 1985-Dec 2009): pooled t-stat curves by month lag — Panel A (scaled return predictor), Panel B (sign predictor), Panel C (by class: commodities, equity indexes, bonds, currencies); all show continuation through ~12 months then reversal.
- [process/entry] Completes the (k,h) strategy mechanics: time-t instrument return from the sign of each still-active past-k-month window, averaged over active portfolios → r_TSMOM(k,h)_t.

### p.8 (actionable)
- [process/analysis] Alpha regression (Eq 4): r_TSMOM(k,h) = a + b1*MKT (MSCI World excess) + b2*BOND (Barclays Aggregate) + b3*GSCI (S&P GSCI) + s*SMB + h*HML + m*UMD + e; evaluation sample starts Jan 1985 (needs comprehensive instruments + liquidity); going back to 1965 gives similar and generally MORE significant results but with limited breadth/liquidity.
- [table/entry] Table 2, all assets (t-stats of alphas over lookback k × holding h, each 1/3/6/9/12/24/36/48 months): best cells k=12,h=1 t=6.61; k=9,h=3 t=6.13; k=9,h=1 t=6.06; k=1,h=12 t=5.12; k=6,h=9 t=5.32; significance across essentially all k,h ≤ 12; decays to ~0/negative at 24-48 (k=48,h=48 t=0.74; k=24,h=48 t=−0.33).
- [table/entry] Table 2 by class: commodities k=12,h=1 t=4.66 (k=3,h=1 4.54); equity indexes k=9,h=1 t=4.21, k=6,h=1 3.50; bonds k=12,h=1 t=3.53 (k=1,h=1 3.31); currencies k=3,h=1 t=3.90, k=12,h=1 3.41; currency cells turn NEGATIVE at long lookback+holding (k=48,h=48 t=−2.32, k=36,h=36 −2.04) — currency reversal at long horizons.
- [principle/entry] TSMOM is significant across horizons and asset classes, particularly for look-back and holding ≤ 12 months; results almost identical using cash equity indexes instead of futures (other asset classes lack cash indexes).

### p.9 (actionable)
- [setup/entry] Benchmark TSMOM factor = 12-month lookback, 1-month holding (k=12, h=1), following cross-sectional momentum convention and the Fig 1/Table 2 evidence.
- [parameter/sizing] Per-position sizing: each instrument scaled to 40% ex ante ANNUALIZED vol — position = 40%/sigma_s,t−1; the 40% is inconsequential (≈ average individual stock risk) and makes comparison to other factors natural; margin use implied ≈ 5-20%, feasible in practice.
- [rule/entry] Eq (5): r_TSMOM,s,t+1 = sign(r_s,t−12,t) * (40%/sigma_s,t) * r_s,t,t+1; the equal-weighted diversified factor (all available instruments) then runs ~12% annualized vol over 1985-2009 — comparable to Fama-French factors and AMP (2010) everywhere factors.
- [figure/entry] Fig 2 top (gross annualized Sharpe of the 12-month trend strategy per contract, Jan 1985-Dec 2009): EVERY one of the 58 futures contracts shows positive TSMOM returns; 52 of 58 statistically > 0 at the 5% level.
- [analysis/entry] Vs always-long: regressing each contract's TSMOM on the passive long strategy (replace sign with 1 in Eq 5) gives positive alpha in 90% of contracts (26% significant; none of the few negative ones significant) → TSMOM adds value over buy-and-hold for most instruments.
- [process/entry] Diversified factor formula: r_TSMOM,t+1 = (1/S_t) * sum_s sign(r_s,t−12,t) * (40%/sigma_s,t) * r_s,t,t+1, equal-weighted across all available instruments S_t; per-asset-class factors built analogously.

### p.10 (actionable)
- [figure/validation] Fig 2 bottom: per-contract TSMOM Sharpe vs illiquidity (normalized rank of daily trading volume within asset class): correlation −0.16 → if anything MORE liquid contracts have stronger TSMOM; not an illiquidity premium.
- [table/analysis] Table 3 Panel A (TSMOM vs MSCI World, SMB, HML, UMD): alpha 1.58%/month (t=7.99), 4.75%/quarter (t=7.73); betas: MSCI 0.09 (t=1.89), SMB −0.05 (−0.84), HML −0.01 (−0.21), UMD +0.28 (t=6.78); R2 14% monthly / 23% quarterly → big alpha, no meaningful market/size/value exposure, significant positive cross-sectional momentum loading.
- [table/analysis] Table 3 Panel B (AMP everywhere factors): alpha 1.09%/month (t=5.40), 2.93%/quarter (t=4.12); betas MSCI 0.11 (2.67), VAL-everywhere 0.14 (2.02), MOM-everywhere 0.66 (9.74); R2 30% → TSMOM not fully captured even by cross-asset XSMOM.
- [figure/analysis] Fig 3 (log-scale wealth curves, Jan 1985-Dec 2009): diversified TSMOM gives a steady stream of positive returns and outperforms a diversified equal-risk passive long portfolio in all futures contracts.

### p.11 (actionable)
- [analysis/validation] Pre-1985 out-of-sample (1966-1985, limited instrument set): TSMOM return statistically significant with annualized Sharpe 1.1.
- [table/risk] Table 3 Panel C (quarterly): TSMOM on market + market SQUARED — linear MSCI beta −0.01 (t=−0.17) insignificant, market-squared coefficient +1.99 (t=3.88) significantly positive → TSMOM earns most in extreme market moves, straddle-like payoff (Fung-Hsieh 2001 trend-follower payoffs): long when market major upswing, short in crashes.
- [table/analysis] No significant relation to funding-liquidity or vol states: TED spread −0.001 (t=−0.06), TED top-20% −0.008 (−0.29), VIX 0.001 (0.92), VIX top-20% −0.003 (−0.10).
- [table/analysis] No significant relation to Baker-Wurgler sentiment: level 0.03 (0.73), top-20% −0.01, bottom-20% −0.01, change −0.01 (−1.08), change top-20% 0.02 (1.25), change bottom-20% 0.01 (0.66) — sentiment fails to explain TSMOM even at extremes.
- [analysis/psychology] 2008 crisis choreography: TSMOM loses in Q3 2008 as positions flip short, then posts huge profits Oct-Dec 2008 when equities/commodities fall further and bonds rally; sharp losses Mar-May 2009 when the crisis ends and trends violently reverse → trend systems bleed at inflection points.
- [figure/analysis] Fig 4 "TSMOM smile": quarterly diversified TSMOM returns plotted vs contemporaneous S&P 500 returns — biggest gains at biggest up AND down market moves; crashes are profitable because the economy goes normal→bad (TSMOM already short risky assets) then bad→worse.

### p.12 (actionable)
- [figure/analysis] Fig 3 plot detail: growth of $100, log scale, 1985-2009, TSMOM vs passive long.
- [figure/analysis] Fig 4 plot detail: TSMOM smile over S&P 500 quarterly return range ≈ −25%..+25%.
- [parameter/validation] Cross-sectional liquidity test mechanics: daily dollar volume from Reuters/broker feeds (June 2010 snapshot — no historical volume series available); contracts ranked within asset class, standardized (rank − mean)/std; result corr(illiquidity, TSMOM Sharpe) = −0.16.

### p.13 (actionable)
- [table/analysis] Table 4 Panel A, average pairwise correlations of 12-month TSMOM strategies WITHIN an asset class: commodities 0.07, equities 0.37, fixed income 0.38, currencies 0.10; passive long: commodities 0.19, equities 0.60, FI 0.63, currencies −0.04 → TSMOM positively correlated within class but BELOW passive-long correlations, except currencies where TSMOM (0.10) beats passive long (−0.04).
- [table/analysis] Table 4 Panel B, correlations ACROSS asset classes: TSMOM all positive 0.05-0.21 (COM-EQ 0.20, COM-FI 0.07, COM-FX 0.13, EQ-FI 0.21, EQ-FX 0.20, FI-FX 0.05); passive long mostly zero/negative (COM-FI −0.12, COM-FX −0.12, EQ-FX −0.20, EQ-FI −0.03, FI-FX 0.02; only COM-EQ +0.17).
- [principle/analysis] Interpretation: a common component drives TSMOM strategies across asset classes SIMULTANEOUSLY that is not present in the underlying assets themselves (parallel to AMP 2010's common structure in cross-sectional momentum) — hard for behavioral models.
- [analysis/operations] Time-series checks: TSMOM profitability shows no significant link to TED spread (funding liquidity, Brunnermeier-Pedersen 2009), VIX, or Baker-Wurgler sentiment levels/changes, even at top/bottom 20% extremes.

### p.14 (actionable)
- [process/analysis] XSMOM on the same assets (AMP 2010 style): rank past 12-month returns, weight long/short proportional to rank distance from the median; footnote: AMP exclude the most recent month from the 12-month XSMOM signal — adopted here for consistency, though results don't depend on it.
- [table/analysis] Table 5 Panel A: TSMOM ALL on XSMOM ALL — beta 0.66 (t=15.17), alpha +0.76%/month (t=5.90), R2 44% → strongly related but TSMOM is NOT captured by XSMOM.
- [table/analysis] TSMOM ALL on all five class XSMOMs (COM/EQ/FI/FX/US stocks): betas 0.31 (7.09), 0.20 (4.25), 0.17 (3.84), 0.37 (8.11), 0.12 (2.66); alpha 0.73% (5.74), R2 46% → TSMOM ties to XSMOM in every class, including individual equities that share no assets with TSMOM.
- [table/analysis] Per-class TSMOM on same-class XSMOM: COM beta 0.65 (14.61), alpha 0.57% (4.43), R2 42%; EQ 0.39 (7.32), alpha 0.47% (3.00), R2 15%; FI 0.37 (6.83), alpha 0.59% (3.77), R2 14%; FX 0.75 (19.52), alpha 0.42% (3.75), R2 56% → R2 spans 14% (FI) to 56% (FX); every alpha significantly positive.
- [analysis/analysis] Cross-asset links: commodity TSMOM also correlates with currency XSMOM; equity-index TSMOM with individual-stock XSMOM (multivariate beta 0.24, t=4.26); FI TSMOM with FI and equity-index XSMOM → shared correlation structure across asset classes.
- [process/analysis] Formal decomposition (Lo-Mackinlay 1990, Lewellen 2002): XSMOM weights w_XS,i = (1/N)(r_i,t−12,t − r_EW,t−12,t); TSMOM weights w_TS,i = (1/N) r_i,t−12,t. Eq (6): XSMOM profit = auto-covariance (diagonal of Omega) + cross-covariance lead-lag (off-diagonal) + cross-sectional variance of mean returns. Eq (7): TSMOM profit = tr(Omega)/N + 12*m'm/N = auto-covariance + average squared mean returns → TSMOM is primarily positive auto-covariance when squared mean returns are small.

### p.15 (actionable)
- [table/analysis] Table 5 Panel A multivariate rows: TSMOM COM betas 0.62 COM (13.84), 0.14 FX (3.08), 0.05 US stocks, 0.05 EQ, 0.02 FI; alpha 0.51% (3.96), R2 45%. TSMOM EQ 0.28 EQ (5.07), 0.24 US stocks (4.26); alpha 0.43% (2.79), R2 22%. TSMOM FI 0.34 FI (6.19), 0.18 EQ (3.05); alpha 0.50% (3.15), R2 17%. TSMOM FX 0.75 FX (18.89), all else ~0; alpha 0.40% (3.49), R2 56%.
- [table/analysis] Table 5 Panel B decomposition (monthly %): XSMOM = Auto + Cross(lead-lag) + Mean → ALL 0.53/−0.03/0.12 (Total 0.61); COM 0.41/−0.13/0.11 (0.39); EQ 0.74/−0.62/0.02 (0.14); FI 0.32/−0.10/0.05 (0.27); FX 0.71/−0.55/0.02 (0.18). TSMOM = Auto + Mean-squared → ALL 0.54+0.29 (Total 0.83); COM 0.43+0.17 (0.59); EQ 0.83+0.17 (1.00); FI 0.35+0.70 (1.05); FX 0.80+0.17 (0.96).
- [principle/analysis] Auto-covariance accounts for essentially ALL cross-sectional momentum profit; the lead-lag component is NEGATIVE and the mean-return component small — supports auto-covariance (not Lewellen's lead-lag) as the driver of stock momentum (cf. Chen-Hong 2002 reinterpretation).
- [principle/analysis] TSMOM's main engine is return auto-covariance; squared mean returns secondary EXCEPT fixed income (0.70% mean-squared vs 0.35% auto). TSMOM out-earns XSMOM because negative cross-serial correlations drag XSMOM while TSMOM ignores them.

### p.16 (actionable)
- [table/analysis] Table 5 Panel C reverse regressions (XSMOM on TSMOM): XSMOM ALL beta 0.66 (15.17), alpha −0.16% (t=−1.17 n.s.), R2 44%; COM 0.65 (14.61), alpha −0.09% n.s.; FI 0.37 (6.83), −0.14% n.s.; FX 0.75 (19.52), −0.19% n.s. → TSMOM FULLY explains XSMOM in all classes; only XSMOM EQ keeps a marginal alpha 0.29% (t=1.86), R2 15%.
- [table/analysis] UMD (US individual-stock momentum, zero asset overlap with TSMOM) on TSMOM: beta 0.49 (t=6.56), alpha −0.28% (t=−0.93 n.s.), R2 13% → TSMOM captures the entire UMD premium. HML beta −0.07 (−1.46) with alpha +0.43% (t=2.08) → TSMOM cannot explain value; SMB beta −0.01 (−0.26), alpha 0.10% (0.49).
- [table/money] Hedge fund indexes (Dow Jones/Credit Suisse, 1994-2009) on TSMOM: DJCS Managed Futures beta 0.55 (t=9.60), alpha −0.30% (n.s.), R2 33% → TSMOM captures managed-futures average return entirely; DJCS Global Macro beta 0.32 (5.64), alpha +0.52% (t=2.38), R2 14% → only partly captured.
- [principle/operations] TSMOM is a simple implementable proxy for the Fung-Hsieh (2001) trend-following hedge-fund return metric (cf. Lequeux-Acar 1998 currency timing index).

### p.17 (actionable)
- [analysis/analysis] Asymmetry settled: TSMOM explains XSMOM (XSMOM alphas ≈ 0 on TSMOM) but XSMOM cannot explain TSMOM (TSMOM alphas ≈ 0.4-0.8%/month); HML/SMB remain unexplained.
- [figure/analysis] Fig 5: de-meaned Net speculator position split by sign of past 12-month return — speculators run longer-than-average positions after positive 12-month returns and smaller after negative ones (hedgers opposite by definition); pattern holds for every contract except S&P 500 (opposite sign but near zero).
- [principle/money] Because TSMOM is itself profitable, these position patterns imply speculators profit from trends at hedgers' expense.
- [process/analysis] Event-study design (Section 6.1): flag each instrument-month by sign of past 12-month excess return; average standardized returns from 12 months before the formation ("event") date to 36 months after; cumulative returns normalized to 1 at the event date — lets you separate the under-reaction component (should persist) from the over-reaction component (should reverse).

### p.18 (actionable)
- [figure/analysis] Fig 5 plot detail: de-meaned speculator positions for Positive vs Negative TSMOM cohorts span roughly +20% to −25% of open interest.
- [figure/analysis] Fig 6 Panel A: the pre-formation 12-month trend CONTINUES for about a year after formation, then partially reverses (both positive and negative cohorts) → consistent with initial under-reaction AND delayed over-reaction (DHS 1998; BSV 1998); only part of the post-formation trend reverses, so under-reaction is part of the story too.
- [figure/analysis] Fig 6 Panel B: speculator positions build steadily from month −12 to 0 into positive TSMOM events (drain into negative events) — not mechanical, since cohorts are split on returns, not positions; after formation positions mean-revert toward their average and plateau at ~1 year, exactly when the return trend starts reversing.
- [analysis/psychology] Speculators do NOT pile in with a lag — they scale down trend-chasing until TSMOM profits vanish; hedgers keep adding in the trend direction, so if over-reaction trading drives reversals it comes from hedgers, not speculators.

### p.19 (actionable)
- [figure/analysis] Fig 6 plot detail: cumulative returns (A) and net speculator positions (B) in event time −12 to +36 months.
- [process/analysis] VAR design (Section 6.2): monthly bivariate VAR of returns and CHANGES in net speculator positions with 24 months of lags (>12 needed to capture delayed reversal; robust for 12-24 lags); Cholesky ordering with return first; impulse responses qualitatively invariant to ordering (limited feedback between returns and positions).
- [figure/analysis] Response to a 1-SD return shock: returns keep rising ~1 year then partially reverse; net speculator positions jump contemporaneously and mean-revert to zero at ~1 year → speculators ride TSMOM for about a year and exit as the effect ends, at hedgers' expense.
- [principle/money] Interpretation: speculators earn a liquidity-provision premium from hedgers via TSMOM.

### p.20 (actionable)
- [figure/analysis] Fig 7 impulse responses (1-SD shocks; VAR with 24 lags, coefficients pooled across all contracts; cumulative-return axis ±~4%, spec-position axis ±~30%): Panel A futures returns, Panel B spot returns, Panel C roll returns.
- [definition/operations] Return decomposition: Price change_{t−12,t} = (Price_t − Price_{t−12})/Price_{t−12} − r_f,t−12,t (spot proxied by the nearest-to-expiration futures price); Futures return_{t−12,t} = Price change + Roll return. Financial futures (little storage cost/convenience yield) → roll return ≈ 0; commodity roll returns can be substantial; contract maturity month may mismatch the spot-return month (nearest vs next-nearest contract).
- [principle/analysis] Working hypothesis: hedgers' price pressure shows up in ROLL returns (hedging happens in futures → curve shape → roll yield; Keynes normal backwardation when producers short), while information diffusion shows up in SPOT price changes (behavioral theories).

### p.21 (actionable)
- [table/entry] Table 6 univariate 12-month predictors of next-month futures return (all significant): Full TSMOM coef 0.019 (t=3.57, R2 0.6%); Spot price MOM 0.014 (2.29); Roll MOM 0.024 (3.22); change in net speculator position 0.007 (2.67); net speculator position LEVEL 0.007 (2.33).
- [table/analysis] Multivariate: Full TSMOM 0.017 (3.13) + chg spec position 0.004 (1.65 n.s.); Full TSMOM 0.018 (3.31) + spec level 0.002 (0.76 n.s.) → positions lose significance once past returns are controlled → both are imperfect proxies of hedging pressure. Spot 0.017 (2.74) + Roll 0.030 (3.90) jointly; + chg spec 0.005 (1.89); interaction terms all positive but insignificant (spec level 0.023 t=1.38; Spot MOM × chg spec 0.015 t=0.49) → TSMOM is not driven by a single return component; spot+roll joint predictive power ≈ univariate power of their sum (total return).
- [figure/analysis] Fig 7 Panel B (spot shock): same shape as total-return shock — trends ~1 year then reversal, spec positions mirror it → under-/over-reaction comes from information diffusion (spot), not hedging pressure (only spot shocks reverse).
- [figure/analysis] Fig 7 Panel C (roll shock): a roll-return shock produces a CONTINUED upward roll-return trend with only a small spec-position response → hedgers hold stable directional positions for long stretches, ceding roll yield for hedging benefits; speculators collect it as the liquidity premium.

### p.22 (actionable)
- [principle/analysis] Conclusion: TSMOM is significant and remarkably consistent across nearly five dozen contracts and major asset classes over 25 years; distinct from but related to XSMOM; the dominant force in BOTH is positive auto-covariance between next month's excess return and the lagged 1-year return.
- [principle/psychology] Initial under-reaction explains persistence; partial reversal after one year fits delayed over-reaction.
- [principle/risk] Small loadings on standard risk factors + best performance in extreme periods challenge the random walk hypothesis and standard rational pricing; identical, highly correlated patterns across markets with totally different investor types challenge current behavioral theories.
- [principle/analysis] Correlation among TSMOM returns across asset classes exceeds correlation of passive long positions in the same classes → a common TSMOM component exists that is absent from the underlying assets.
- [principle/money] Speculators profit from TSMOM at hedgers' expense — consistent with a premium for providing liquidity to hedgers.
- [analysis/analysis] Sharp decomposition result: only PRICE-CHANGE (spot) shocks partially reverse; roll-return (hedging pressure) shocks do not reverse → delayed over-reaction to information, not to hedging pressure.
- [parameter/entry] Appendix A.1: 9 equity index futures — SPI 200 (AUS), CAC 40 (FR), DAX (GER), FTSE/MIB (IT), TOPIX (JP), AEX (NL), IBEX 35 (ESP), FTSE 100 (UK), S&P 500 (US); Datastream returns, spliced with MSCI country index returns before futures existed.

### p.23 (actionable)
- [parameter/entry] Appendix A.2: 13 bond futures — Australia 3yr, Australia 10yr, Euro Schatz (2yr), Euro Bobl (5yr), Euro Bund (10yr), Euro Buxl (30yr), Canada 10yr, Japan 10yr (TSE), Long Gilt (UK), US 2yr Note, US 5yr Note, US 10yr Note, US Long Bond; Datastream returns spliced with JP Morgan bond indexes pre-futures; daily returns scaled to constant duration: 2yr for 2-3yr futures, 4yr for 5yr, 7yr for 10yr, 20yr for 30yr.
- [parameter/entry] Appendix A.3: currency forwards for 10 rates (AUD, CAD, EUR spliced with DEM, JPY, NZD, NOK, SEK, CHF, GBP, USD): Citigroup spot+forward interest rates from 1989 (CAD from 1992, NZD from 1996); earlier data = Datastream spot rates + Bloomberg IBOR short rates.
- [parameter/entry] Appendix A.4: 24 commodity futures by exchange — LME (Aluminum, Copper, Nickel, Zinc), ICE (Brent Crude, Gas Oil, Cotton, Coffee, Cocoa, Sugar), CME (Live Cattle, Lean Hogs), CBOT (Corn, Soybeans, Soy Meal, Soy Oil, Wheat), NYMEX (WTI Crude, RBOB Gasoline spliced with Unleaded Gasoline, Heating Oil, Natural Gas), COMEX (Gold, Silver), TOCOM (Platinum).
- [parameter/entry] Appendix A.5: CFTC Commitments of Traders speculator net length + open interest, Jan 1986-Dec 2009, for CBOT (Corn, Soybeans, Soy Meal, Soy Oil, Wheat), CME (Live Cattle, Lean Hogs, AUD, CAD, CHF, GBP, JPY, Euro FX, NZD, S&P 500), ICE (Cotton, Coffee, Cocoa, Sugar), NYMEX (WTI, RBOB/Unleaded, Heating Oil, NatGas), COMEX (Gold, Silver); CFTC coverage misses non-US contracts (commodities/FX mostly covered; only US stock and bond futures covered).
- [analysis/operations] Reference list (p.23) confirms key antecedents cited in-text: Jegadeesh-Titman 1993, Lo-Mackinlay 1988/1990, Lewellen 2002, Fung-Hsieh 2001, AMP 2010, Gorton-Hayashi-Rouwenhorst 2008, Keynes 1923, Bessembinder 1992, de Roon et al 2000.

## Recall audit
- 20 closed-book summaries written FROM MEMORY first, one line each with recalled page cites, then diffed against the digest:
1. Abstract claims TSMOM in 58 liquid instruments with 1-12 month persistence and partial reversal (p.1) — OK, matches digest.
2. Speculators profit from TSMOM at hedgers' expense using weekly CFTC data; VAR confirms they trade with return shocks (p.2) — OK, matches.
3. TSMOM strategy correlations across asset classes exceed the asset classes' own correlations (p.2) — OK, matches.
4. Diversified TSMOM Sharpe > 1, ~2.5x equity market Sharpe (p.3) — OK, matches.
5. Universe: 24 commodities, 12 currency pairs from 9 currencies, 9 equity indexes, 13 bond futures, Jan 1965-Dec 2009 (p.3) — OK, matches.
6. Net speculator position = (long − short)/open interest, weekly Tuesday CFTC report (p.4) — OK, matches.
7. All commodities except natural gas and cotton net-long speculators; silver largest (p.4) — OK, matches.
8. NATGAS vol 53.30%; silver avg net spec position 20.6%; NZD/USD 38.8% (p.5) — OK, matches.
9. Vol model: EWMA of squared daily returns, annualized by 261, center of mass 60 days, t−1 estimate applied at t (p.6) — OK, matches.
10. Pooled regressions use lags h=1..60 months, standard errors clustered by month (p.6) — OK, matches.
11. Position size 1/sigma; Jegadeesh-Titman averaging over h active portfolios (p.6) — OK, matches.
12. Table 2 best all-asset cell k=12, h=1, t=6.61 (p.8) — OK, matches.
13. Per-position 40% vol target; diversified factor ~12% vol; margin 5-20% (p.9) — OK, matches.
14. 58/58 contracts positive TSMOM, 52 significant at 5%; 90% positive alpha vs always-long with 26% significant (p.9) — OK, matches.
15. Alpha 1.58%/month (t=7.99); UMD beta 0.28 (t=6.78); R2 14% (p.10) — OK, matches.
16. Market-squared coefficient 1.99 (t=3.88) → straddle-like payoffs; Q3 2008 losses, Oct-Dec 2008 profits, Mar-May 2009 losses (p.11) — OK, matches.
17. Within-class TSMOM correlations 0.07/0.37/0.38/0.10 and passive long currencies −0.04, currencies the EXCEPTION to passive-long dominance (p.13) — CORRECTED: first recalled the clipped digest sentence as "passive long higher for currencies"; table numbers (TSMOM FX 0.10 > passive FX −0.04) and the sentence "and, except for currencies..." show currencies is the exception — fixed to match.
18. TSMOM ALL on XSMOM ALL: beta 0.66 (t=15.17), alpha 0.76% (t=5.90), R2 44% (p.14) — OK, matches.
19. UMD on TSMOM beta 0.49, alpha −0.28% n.s.; DJCS Managed Futures beta 0.55, alpha −0.30% n.s., R2 33% (p.16) — OK, matches.
20. Table 6: Full TSMOM 0.019 (t=3.57), Spot MOM 0.014 (2.29), Roll MOM 0.024 (3.22), chg spec position 0.007 (2.67), spec level 0.007 (2.33) (p.21) — OK, matches.
- drift=0 after 1 correction over 20 summaries.

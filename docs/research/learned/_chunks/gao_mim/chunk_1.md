# chunk_1 pages 1-57

Source: Lei Gao, Yufeng Han, Sophia Zhengzi Li, Guofu Zhou, "Market Intraday Momentum", Journal of Financial Economics (accepted manuscript, to appear 2018; DOI 10.1016/j.jfineco.2018.05.009; JEL G11, G14, G17), pdf pages 1-57. Page cites below are pdf pages.

## Coverage
- actionable: 50 pages (pp.3-33 abstract/intro/data/results/robustness/conclusion, pp.39-41 figures, pp.42-57 tables 1-16)
- skipped: 7 pages (pp.1-2 accepted-manuscript cover and title/acknowledgment pages; pp.34-38 references)

## Distilled notes

### p.3 (actionable)
- [finding/momentum] Core claim: on high-frequency SPY data 1993-2013, the first half-hour market return (measured from previous day's close) predicts the last half-hour return, both statistically and economically significant; effect is stronger on more volatile days, higher-volume days, recession days, and major macro-news release days (p.3)
- [analysis/momentum] Same intraday momentum pattern holds for ten other most actively traded domestic and international ETFs; theoretically consistent with Bogousslavsky (2016) infrequent-rebalancing model and with a late-informed-trading-near-the-close model (p.3)

### p.4 (actionable)
- [analysis/momentum] Novelty vs literature: existing momentum work sits at monthly/weekly frequencies (cross-sectional Jegadeesh-Titman 1993; time-series Moskowitz-Ooi-Pedersen 2012, Asness et al. 2013, Huang et al. 2018); this is the first study of intraday time-series momentum, key to intraday market efficiency and the role of high-frequency traders (p.4)
- [rule/session] Why the day's edges are special: almost all earnings and most major economic news are released pre-open, so the market opens at a new level; digesting news takes about 30 minutes (high volume and volatility in the first half hour), then the market cools until the last half hour; intraday volume and volatility are U-shaped (p.4)
- [condition/session] Footnote: results similar using the return from prior close to any time up to the first half hour; the overnight return alone (all pre-open news) also works as the predictor (p.4)
- [condition/momentum] Distinguishes from intraday cross-sectional momentum studies (Heston-Korajczyk-Sadka 2010; Murphy-Thirumalai 2013, 2016; Lou-Polk-Skouras 2015): those find individual-stock returns persistent at the same half-hour interval across days; this paper predicts the market's last half hour from its first half hour the same day (p.4)

### p.5 (actionable)
- [principle/system_design] Closing prices carry institutional weight (Cushing-Madhavan 2000; Foucault-Kadan-Kandel 2005): used for portfolio returns, mutual-fund NAVs, mark-to-market of contracts, while market makers unload inventory to avoid overnight risk — making the first and last half hours the day's most important windows (p.5)
- [parameter/momentum] Predictability magnitudes (SPY): predictive R2 1.6% for r1→r13; adding r12 (the half hour before the last) lifts R2 to 2.6% — matches or exceeds typical monthly-frequency predictive R2s (Rapach-Zhou 2013); a given R2 is worth more at higher frequency since more trades can exploit it (p.5)
- [parameter/validation] Out-of-sample R2OS: 1.4% with r1 alone, 2.0% with r1+r12; predictability rises with volatility (R2 3.3% with both predictors on high first-half-hour-volatility days), is stronger throughout the recent financial crisis; r1's power similar across liquidity and institutional-holdings splits while r12's varies; overall predictability greater on low-trade-size days, recession days, and macro-news days (p.5)
- [parameter/sizing] Economic significance: mean-variance investor with risk aversion 5 gains certainty-equivalent 6.02%/yr trading on r1 vs ignoring it, 6.18%/yr adding r12; sign-of-r1 market timing averages 6.67%/yr with 6.19% sd → Sharpe 1.08 vs 0.29 for daily buy-and-hold (6.04%/yr, 20.57% sd); outperformance survives transaction costs, which fell after 2001 quote decimalization and trading-technology advances (p.5)
- [condition/entry] Footnote: results similar using S&P 500 futures or the index itself (online Internet Appendix) (p.5)

### p.6 (actionable)
- [principle/momentum] Explanation 1 — infrequent portfolio rebalancing: slow capital movement and institutional frictions mean some investors rebalance in the first half hour, others (or the same ones) in the last; last-half-hour trades in the same direction as the first generate the momentum; Murphy-Thirumalai (2013, 2016) give brokerage-account evidence of repetitive institutional order activity (p.6)
- [principle/momentum] Explanation 2 — late-informed investors: investors who receive or process news late trade the early-morning information in the last half hour, chosen to avoid overnight risk and exploit high liquidity; their trades run in the same direction as the first half hour, creating the positive return correlation (p.6)

### p.7 (actionable)
- [parameter/momentum] Breadth: pattern strong and significant for ten other most-traded US ETFs covering alternative stock indices (Dow, Nasdaq, Russell 2000), financial, real estate, bond, and certain international equity indices; likely due to lower liquidity, their out-of-sample predictability and certainty-equivalent gains often exceed SPY's (p.7)
- [condition/validation] Footnotes: Bogousslavsky reports the pattern also holds for portfolios of micro, small, and large stocks; the online appendix shows robustness to market microstructure noises and significant economic value across risk-aversion parameters and leverage constraints (p.7)
- [analysis/momentum] Closest related work: HKS (2010) and Murphy-Thirumalai find intraday cross-sectional persistence per half-hour slot across days; Bogousslavsky (2016) explains it via infrequent rebalancing; this paper instead studies same-day market-level predictability of the close from the open (p.7)

### p.8 (actionable)
- [parameter/backtest] Sample: half-hour returns from SPY intraday trading prices in TAQ, February 1, 1993–December 31, 2013; trading days with fewer than 500 trades excluded (footnote 6: 100/250-trade thresholds barely change results; SPY first passed 500 daily trades July 16, 1996, and 10,000 on September 17, 2001; 2013 daily average was 278,017 trades) (p.8)
- [definition/session] Return construction: 13 half-hour returns per day r_j,t = p_j,t/p_{j-1,t} − 1, j=1..13, from 9:30am to 4:00pm ET in 30-minute steps; p_0,t is the previous day's 4:00pm price (p_0,t = p_13,t−1), so r1 runs from prior close to 10:00am and captures information released after the prior close (p.8)
- [parameter/analysis] Macro-event calendars: MCSI release dates from University of Michigan; GDP estimate dates from Bureau of Economic Analysis; CPI dates from Bureau of Labor Statistics; FOMC minutes dates from the Federal Reserve (archive URLs in footnote 7) (p.8)

### p.9 (actionable)
- [definition/analysis] First-half-hour volatility estimated in two steps: compute minute-by-minute returns inside the first half hour, then realized volatility from those one-minute returns (p.9)
- [table/momentum] Main predictive regression r13 = α + β·r1 (eq 2): slope 6.94 (slopes scaled by 100), significant at 1%, R2 1.6% — impressively high since almost all typical predictors have lower R2; a given R2 is more valuable at higher frequency because more trades can be carried out on it (p.9)
- [table/momentum] r12 (second-to-last half hour) alone predicts r13 at 1% significance with R2 1.1%; this r12 predictability appears mainly during the recent financial crisis, while r1's is always significant, crisis or not (p.9)

### p.10 (actionable)
- [table/momentum] Joint regression (eq 3) of r13 on r1 and r12: slopes barely change from univariate values and joint R2 2.6% ≈ sum of individual R2s — evidence that r1 and r12 are independent, complementary forecasters of the close (p.10)
- [rule/backtest] OS design: recursive regressions forecasting day t using only data through t−1; estimation starts with returns before January 3, 1998, then one month of returns added at a time; motivated by Welch-Goyal (2008) showing monthly macro-predictors' predictability largely vanishes out of sample due to instability (p.10)
- [definition/validation] OS metric (eq 4): R2_OS = 1 − Σ(r13 − r̂13)²/Σ(r13 − r̄13)², comparing regression forecasts vs recursive historical-average forecasts; positive R2_OS means the regression beats the historical average, a hard benchmark (Welch-Goyal 2008) (p.10)

### p.11 (actionable)
- [table/validation] OS results (Table 1 Panel B): R2_OS 1.4% (r1 alone), 0.9% (r12 alone), 2.0% (both) — matching or exceeding monthly-frequency OS levels; per Campbell-Thompson (2008) such R2OS levels carry substantial economic significance (p.11)
- [table/momentum] Crisis window (December 2007–June 30, 2009): r1's slope grows to 13.6 with R2 4.1%; the two predictors combined yield an incredibly high R2 of 6.9%, rarely seen anywhere; r1 and r12 remain complementary during the crisis (p.11)

### p.12 (actionable)
- [table/momentum] Excluding crisis days: predictability much weaker but real — r1 R2 0.8% (comparable to strong monthly predictors), combined 1.1%; r12 less significant (slopes 6.32/6.13) while r1 stays powerful; intraday momentum exists over the whole sample despite the crisis (p.12)
- [table/momentum] Pre/post-crisis panels (Table 2 C/D): r1 slope roughly unchanged (4.22 pre vs 4.41 post) but r12's is greater post-crisis (12.49), albeit insignificant in either subperiod — insignificance partly a small-sample issue, since the larger ex-crisis sample makes r12 significant (p.12)
- [figure/momentum] Fig. 1 rationale: recursive slope estimates (all data up to each day, as investors would do in practice) show r1 fairly stable before the crisis, rising under the crisis's influence; r12's slope is more volatile and rises much more after the crisis; r1 is the fairly stable driver of intraday momentum (p.12)

### p.13 (actionable)
- [table/regime] Volatility terciles by first-half-hour volatility (Table 3 Panel A, both predictors): low-vol days R2 0.6% with insignificant r1 (2.34, t 1.03); medium R2 1.0% (r1 5.40***, t 2.93); high R2 3.3% (r1 7.20***, t 3.76) — more than five times the low-vol case; predictability is an increasing function of volatility (p.13)
- [analysis/regime] Interpretation: consistent with Zhang (2006) that greater uncertainty strengthens trend persistence; higher volatility raises the likelihood the first-half-hour trend carries over to the last half hour (p.13)
- [table/regime] Volume terciles sorted within each year then pooled across years (Table 3 Panel B): R2 1.1% (low first-half-hour volume), 2.3% (medium), 3.1% (high) — R2 increases with first-half-hour trading volume, mirroring the volatility result (p.13)

### p.14 (actionable)
- [definition/backtest] Trade-size proxy: last-half-hour volume divided by number of trades; because trade size trends downward, days are sorted small/large within each year, then pooled across years into small- and large-trade-size day groups (p.14)
- [table/microstructure] Trade-size results (Table 4 Panel A): r1 barely affected (small-trade days 6.61***, t 2.75, R2 1.4%; large-trade days 6.09***, t 4.05, R2 1.3%); r12 more significant on large-trade-size days (10.48**, t 2.53 vs 11.13*, t 1.69) — presumably institutions trade actively all day, including the final hour and the one before it (p.14)
- [definition/analysis] Liquidity split: Amihud (2002) daily illiquidity per stock = average daily ratio |stock return|/dollar trading volume over the previous five-day window; S&P 500 stocks grouped daily into value-weighted low- and high-Amihud portfolios, regressions run separately (p.14)
- [table/microstructure] Amihud results (Table 4 Panel B): r1 similar on both sides (low 7.29***, t 4.70, R2 1.8%; high 7.74***, t 4.62, R2 2.3%); r12 much stronger for illiquid (high-Amihud) stocks (27.00***, t 5.40 vs 12.32***, t 2.59; combined R2 8.1% vs 2.9%) — predictability is more difficult to exploit away when liquidity is low (p.14)

### p.15 (actionable)
- [table/microstructure] Institutional-holdings split (Table 5 Panel A; quarterly value-weighted S&P 500 portfolios by prior-quarter institutional share ownership): r1 significant for both, slightly larger for low-holdings (9.68***, t 4.52, R2 3.3% vs 6.31***, t 4.43, R2 2.0%); r12 slope larger for high-holdings (19.06***, t 3.74 vs 11.62**, t 2.23); combined R2 only slightly higher for high-holdings (5.1% vs 4.2%) — institutions contribute more to r12's power but the overall impact is small (p.15)
- [definition/analysis] Ancerno order-imbalance measure for SPY: (buy volume − sell volume)/(buy volume + sell volume), aggregated daily across all Ancerno institutions; only a proxy since Ancerno tracks about 10% of institutions (p.15)
- [warning/backtest] Ancerno timestamps unreliable (footnote 9): 61% of SPY Ancerno trades show placement at exactly 9:30am and 51% execution at exactly 4:20pm (clients default-fill these fields); only 5% (3%) of SPY trades placed (executed) within the first (last) half hour — intraday institutional analysis impossible with these stamps (p.15)

### p.16 (actionable)
- [table/microstructure] Order-imbalance results (Table 5 Panel B, October 1, 1998–December 31, 2013): r1 roughly unchanged (low-imbalance 6.91***, t 2.77, R2 1.5%; high-imbalance 7.91***, t 3.41, R2 2.4%); r12 only significant on high-imbalance days (15.02***, t 2.60 vs 10.09, t 1.31); combined R2 4.1% vs 2.3% — institutions making more trades near the close strengthen both slopes and R2s (p.16)
- [condition/regime] Month-end effect: institutions trade less near month-end (Etula et al. 2016: the market risk premium is earned predictably only in the seven days T−3 to T+3); intraday momentum exists on both month-end and other days but is weaker near month-end; average volume over those seven days is about 5.9% lower than on remaining days (p.16)

### p.17 (actionable)
- [figure/session] Intraday activity profile (Fig. 2A): SPY average half-hour volume reaches close to 15 million shares in both the first and last half hours vs about 5 million mid-day — a perfect U-shape (consistent with Jain-Joh 1988); Fig. 2B shows U-shaped volatility too, stronger on high-volatility days, implying stronger informed-trading impact as volatility rises — consistent with momentum being greater under higher volatility; economically the U reflects morning news digestion and end-of-day settlement/overnight-risk motives (p.17)
- [principle/momentum] Explanation 1 formalized: Bogousslavsky (2016) — infrequent portfolio rebalancing (in the spirit of Duffie 2010's slow-moving capital and infrequent decisions) drives intraday momentum when investors delay rebalancing trades to near the close instead of the open; last-half-hour trades then echo the first half hour's direction, creating positive correlation (p.17)

### p.18 (actionable)
- [principle/momentum] Explanation 2 formalized: late-informed investors — on good-news days some buy immediately while others learn or process too slowly; information diffusion can take up to a month (Baker-Wurgler 2006: reaction to month-old sentiment; Hong-Torous-Valkanov 2007 and Cohen-Frazzini 2008: industry information transmission up to a month), so a full day's lag is easy; late traders chase in the last half hour, the most liquid period after the first half hour, yielding the positive correlation (p.18)
- [condition/system_design] Footnote: the online appendix provides a simple late-informed trading model built on Hirshleifer-Subrahmanyam-Titman (1994) and Cespa-Vives (2015) (p.18)

### p.19 (actionable)
- [rule/psychology] Mutual funds also behave as "late-informed": they prefer trading near the closing price (end-of-day settlement, closing-price-based factor models), and fund investors can only transact at closing prices, so rationally they delay orders to retain the option value of waiting (p.19)
- [rule/entry] Timing strategy η(r1) (eq 5): go long the market at the beginning of the last half hour if the signal r1 is positive, short otherwise; return = +r13 if r1 > 0, −r13 if r1 ≤ 0; position closed at the market close each trading day (p.19)
- [rule/entry] Joint timing η(r1, r12) (eq 6): long only when both r1 > 0 and r12 > 0, short only when both are non-positive, stay flat (return 0) otherwise — trades only on sign agreement (p.19)

### p.20 (actionable)
- [table/entry] Timing performance η(r1): average return 6.67%/yr (t 4.36), despite being in the market only a half hour per day (annualization ×252, footnote 11); benchmarks: Always long (long every last half hour) −1.11%/yr and statistically insignificant; daily Buy-and-hold 6.04%/yr, better than Always long but still below the timing strategy and insignificant — 6.67% is remarkable given the half-hour exposure vs six-and-a-half hours (p.20)

### p.21 (actionable)
- [parameter/entry] Risk-adjusted comparison: η(r1) sd 6.19%/yr → Sharpe 1.08; Always long sd 6.21%, Sharpe −0.18; Buy-and-hold sd 20.57%, Sharpe 0.29; η(r1) skewness +0.90 (vs −0.46 and −0.16) and kurtosis 15.65 — it often delivers high positive returns (p.21)
- [parameter/entry] Success rate (fraction of trading days with zero or positive return): Always long 50.42% (so the unconditional probability of a positive last half hour is roughly 50%); η(r1) 54.37% (p.21)
- [table/entry] η(r12) alone: average 1.77%/yr (above Always long, below Buy-and-hold), Sharpe 0.29, skewness 0.38, kurtosis 15.73, success rate 50.93% — weak but its Sharpe still exceeds both benchmarks (p.21)
- [table/entry] η(r1, r12): average 4.39%/yr (vs 6.67% for r1-only) but success rate jumps to an impressive 77.05% — higher hit rate, lower return because both signals must agree, cutting the number of in-market days; footnote 12: excluding zero-return nontrading days this strategy is best: 8.85%/yr average, 6.36% sd, Sharpe 1.39, skewness 1.19, kurtosis 18.30 (p.21)

### p.22 (actionable)
- [formula/sizing] Mean-variance allocation (eq 7): optimal weight w_t = (1/γ)·r̂13,t+1/σ̂²13,t+1, with the return forecast and forecast sd estimated from recursive regressions (info through day t plus day t+1 predictors); γ = 5 (relative risk aversion); weight constrained to [−0.5, 1.5] (borrow/short ≤ 50% margin), deliberately limiting measured gains — unrestricted weights perform much stronger per the appendix (p.22)
- [formula/sizing] Realized utility (eq 8) U = μ̂p − (γ/2)·σ̂p² computed on out-of-sample portfolio returns; CER = U2 − U1 (eq 9), the utility difference between forecast-based and historical-mean-based allocation — interpretable as the gain from switching belief from a random-walk model of intraday prices to intraday momentum (p.22)

### p.23 (actionable)
- [table/sizing] Utility results (Table 7): r1-based portfolio 6.51%/yr (t 4.33), sd 5.62% → Sharpe 1.16, large positive skewness, vs the historical-average benchmark 0.46%/yr, sd 3.06%, Sharpe 0.15 → CER(r1) = 6.02%/yr — sizable gain from abandoning the random-walk model (p.23)
- [table/sizing] Both predictors: best portfolio results — 6.68%/yr average, Sharpe 1.07, CER 6.18%/yr; unlike market timing, using both slightly beats r1 alone here because the investor is always in the market (with varying daily allocations) instead of sitting out mixed-signal days (p.23)

### p.24 (actionable)
- [table/regime] Business cycles (NBER expansion/recession day split, Table 8): expansions — only r1 predicts the last half hour (R2 0.9% with r1 alone, 1.0% with both), significant but weak; recessions — both r1 and r12 highly significant and R2 rises more than six times to 6.6% with both predictors (p.23)
- [analysis/regime] Business-cycle interpretation: consistent with the volatility-regime result (volatility is much higher in recessions than expansions) and with liquidity: the market is less liquid during recessions, so intraday momentum is stronger because arbitrage is harder (p.23)
- [condition/session] News-release setup (Section 5.2): four major releases studied — MCSI (monthly, 10:00am), GDP and CPI (monthly on prespecified dates, 8:30am pre-open like most macro news), FOMC minutes (2:15pm, roughly every six weeks); trading days split into release vs nonrelease groups (p.24)

### p.25 (actionable)
- [table/regime] News-day R2s (Table 9 Panel A): without MCSI news R2 2.6%, with MCSI releases R2 more than doubles to 5.5%; same pattern comparing release vs nonrelease days for GDP and CPI — suggests an information carryover effect of news on prices through the whole trading day (p.24)
- [finding/regime] FOMC-minutes result is the most astonishing: R2 rises from 2.5% on nonrelease days to 11.0% on release days — high by any standard, exceeding almost all monthly-frequency predictors; implies participants can anticipate in the first half hour the message the Fed sends that afternoon; the market tends to continue moving in the first-half-hour direction even after the release; contrasts with Lucca-Moench (2015) pre-announcement drift and Bernile-Hu-Tang (2016) pre-release activity studies (p.24)
- [parameter/entry] News-day timing gains (η(r1), Table 9 Panel B): MCSI and CPI release-day gains are about three times nonrelease-day gains; GDP release-day profits about twice as much; greatest gains on FOMC-minutes release days — annualized average return reaches 20.04%, close to four times the no-news level; economic performance of intraday momentum is much stronger on all four release types (p.24)

### p.26 (actionable)
- [table/momentum] Conditional predictability (Table 10, inspired by Murphy-Thirumalai 2013): when r1 > 0 the three regression R2s are 2.3%, 2.6%, 4.5%; when r1 < 0 only 0.5%, 0.3%, 0.9% (r1 marginally significant, r12 insignificant) — intraday momentum is stronger on up-morning days, presumably good-economic-news days (p.25)
- [warning/psychology] Why down-mornings predict less: (1) investors are net stock holders and the disposition effect (Shefrin-Statman 1985; Odean 1998; Locke-Mann 2000; Coval-Shumway 2005; Haigh-List 2005) makes many reluctant to sell in the last half hour on a bad-news day even when they should; (2) arbitrage is costlier in down markets (Abreu-Brunnermeier 2002: shorting an overpriced asset costs more), while Cushing-Madhavan (2000) show shorts cover at the close regardless of cost — both behaviors produce less closing sell pressure on r1 < 0 days (p.25)
- [analysis/momentum] Contrast with Murphy-Thirumalai (2013), who find cross-sectional momentum stronger after negative past returns: two reconciling reasons — cross-sectional and time-series predictability can have different signs (Section 6.5 decomposition), and they study how a given half-hour predicts the same half-hour on later days whereas this paper predicts r13 from r1 the same day (p.26)

### p.27 (actionable)
- [rule/entry] Transaction-cost methodology: TAQ median bid/ask at exactly 3:30pm each day (nearest previous second if missing); longs buy at the ask, shorts sell at the bid; the 4:00pm exit needs no spread adjustment since SPY closes at the market-clearing auction price; tests restricted to post-decimalization (after July 1, 2001) because pre-decimalization TAQ autoquotes mechanically inflate spreads; also computes break-even implementation shortfall (Perold 1988) (p.26)
- [parameter/entry] Implementation-shortfall setup: IS = theoretical no-cost portfolio return minus realized return including bid/ask plus real commissions/fees; test order of 1,000 SPY shares (quoted sizes typically over 10,000, so no market impact); TradStation Brokerage commission schedule: $10 high-cost (casual traders) and $2 low-cost (active traders) per side (p.27)
- [table/entry] Costs after July 1, 2001 (Table 11 Panel A): η(r1) average falls to 4.46%/yr after spreads (2.47 points below gross) with sd 6.10% unchanged; adding commissions, HC IS 2.72%/yr and LC IS 2.57%/yr — still economically significant; better results using both signals; Always long yields −0.74%/yr; Buy-and-hold 4.90%/yr over the same period (but invests six-and-a-half hours, so Always long is the fairer benchmark) (p.27)

### p.28 (actionable)
- [figure/microstructure] Fig. 3 finding: SPY proportional spread ((ask − bid)/midquote at 3:30pm) narrowed after decimalization and stabilized at around 1.2 basis points after 2005; hence Panel B of Table 11 evaluates post-January 1, 2005: η(r1) earns 6.52%/yr after spreads vs 7.96%/yr before (p.27)
- [table/entry] Post-2005 cost accounting: HC IS 1.64% and LC IS 1.49%/yr for η(r1) — lower than the 2001-onward panel; using both signals: 4.74%/yr after spreads (vs 5.50% before), HC IS 0.93% and LC IS 0.80%/yr; conclusion: intraday momentum profit remains after accounting for all transaction costs (p.28)
- [parameter/momentum] Other ETFs (Section 6.3): the ten ETFs with highest average daily trading volume from inception to December 31, 2013; a couple of heavily traded post-2005-inception ETFs (similar results) plus a few others excluded for diversity/manageability, and early-year days with <100 trades deleted (footnote 16); roster spans domestic indices DIA/QQQ/IWM, international EEM/FXI/EFA/VWO, sectors XLF/IYR, and bond TLT (Table 12) (p.28)
- [table/momentum] ETF results (Table 13 Panel A, predictor r1): in-sample R2 ranges 1.16% (DIA) to 8.54% (EEM); out-of-sample R2 ranges 0.70% (QQQ) to 6.53% (EEM) — first half-hour returns strongly predict last half-hour returns across all ten (p.28)

### p.29 (actionable)
- [condition/session] The ten ETFs show the same U-shaped intraday volume/volatility patterns as SPY (unreported), so the first and last half hours are their key windows too; both explanations (infrequent rebalancing, late-informed trading) apply to them (p.29)
- [parameter/sizing] ETF economic value: CER reaches 17.71%/yr (FXI) and exceeds 10.0%/yr for many others — generally above SPY's; explanation: these ETFs are less liquid, so last-half-hour trading has greater price impact (p.29)
- [table/momentum] Adding r12 to r1 (Table 13 Panel B) improves slightly but not uniformly across ETFs; overall, results across the ten ETFs indicate a pervasive intraday momentum pattern in US markets (p.29)

### p.30 (actionable)
- [warning/validation] Data-snooping defense (Lo-MacKinlay 1990 bias concern): r1's robust t-statistic of 4.08 far exceeds the usual 1–3 range of return-predictive regressions, and the 1.6% R2 is exceedingly high for short-horizon prediction — such significance warrants a smaller multiple-testing discount/haircut (Harvey-Liu-Zhu 2016; Harvey-Liu 2015) (p.29)
- [principle/validation] Two further anti-snooping arguments: performance persists across vastly different conditions (crisis, volatility levels, volume, institutional trading, business cycles, macro news — Tables 1–9), and the pattern is pervasive across alternative datasets (Schwert 2003's remedy): it holds in SPY and the other actively traded ETFs; footnote 17: the ETF results were found much later in response to referee comments; with plausible mechanisms plus strong statistics, intraday momentum is likely genuine (p.30)

### p.31 (actionable)
- [table/momentum] Previous-day close predictor (Table 14): r13_lag clearly predicts r13 but with a negative relationship, holding across all ETFs; r1 stays highly significant controlling for r13_lag and r12, and r1's predictive power is stronger than r13_lag's; contrast: HKS/Murphy-Thirumalai find positive cross-sectional persistence, here negative market time-series predictability — market time-series predictability only partially depends on cross-sectional predictability (p.30)
- [formula/analysis] Decomposition (Lo-MacKinlay 1990; Lewellen 2002): market autocovariance = Σ w_i²·(own-lag covariances) + cross-stock term ΣΣ w_i·w_j·(r_i,t − μ_i)(r_j,t−1 − μ_j); for an equal-weighted portfolio standardized to Var(r_i)=1 the time-series slope is θTS = (1/N²)(1/σm²)·θXS + (1/2N²)(1/σm²)·[1N'Ω1N − tr(Ω)], where θXS is the cross-sectional slope and Ω the stock-lag covariance matrix; measured cross-sectional slope for all S&P 500 stocks is positive at 2.76 (1% significant, robust to small/medium/large subsets), but the second (cross-stock) term is negative and larger — explaining why r13_lag negatively predicts r13 (p.31)

### p.32 (actionable)
- [table/session] r1 decomposed (Table 15 Panel A): predictability comes largely from the prior-close-to-open (overnight) leg rather than open-to-10:00am — expected since most news and all earnings are announced by 8:30am, so the first 30 minutes merely digests already-released information (p.31)
- [table/session] Alternative r1 endpoints (Table 15 Panel B): measuring r1 from prior close to every five-minute increment up to 10:00am barely changes results — open-to-10am fluctuations have no impact on the momentum (p.32)
- [table/momentum] Which half hours matter (Table 16): multiple regression of r13 on all other half-hour returns shows that at the 5% level only r1 and r12 matter, generally true across the other ETFs too — tied to investors' preference for trading the day's edges, as evidenced by the U-shaped volume and volatility (p.32)

### p.33 (actionable)
- [finding/momentum] Conclusion: the market's first half-hour return predicts its last half-hour return, statistically significant in and out of sample; intraday-momentum trading yields substantial economic gains in market timing and asset allocation; momentum is stronger on high-volatility days, high-volume days, recession days, and MCSI/GDP/CPI/FOMC news days; it exists for SPY and ten other actively traded ETFs; consistent with infrequent rebalancing or delayed information response (p.32)
- [analysis/system_design] Open issues flagged: (1) new theoretical models of intraday trading to pin down the risk premium of intraday predictability; (2) asset-pricing and portfolio-management implications as trading costs fall and execution automates; (3) unknown link between intraday predictability and the large monthly-frequency predictability literature (p.33)

### p.39 (actionable)
- [figure/momentum] Fig. 1 (no page render available; read from text layer): two stacked panels, "Time series of r1 coefficient" and "Time series of r12 coefficient"; y-axis −10 to 40 (coefficient ×100 scale, gridlines every 5), x-axis 1998–2012 (2-year ticks); coefficients estimated recursively from predictive regression (3) with an initial five-year sample, extended over time. Lesson: r1's slope holds a fairly stable band pre-crisis then jumps up around the crisis, while r12's slope is noisier and climbs far more post-crisis — r1 is the stable core predictor, r12 is regime-dependent (p.39)

### p.40 (actionable)
- [figure/session] Fig. 2 (no page render available; read from text layer): Panel A, "Average 30-minute trading volume" — bar series over periods 1–13 (the thirteen 30-minute slots 9:30am–4:00pm ET, SPY, Feb 1, 1993–Dec 31, 2013), y-axis 0 to 1.5×10^7 shares (ticks 0, 5.0e6, 1.0e7, 1.5e7): clean U-shape with roughly 15 million shares in slots 1 and 13 vs about 5 million mid-day. Panel B repeats the profile separately for high-volatility (top tercile) and low-volatility (bottom tercile) days, each slot labeled High/Low by which curve is higher: both U-shaped, high-vol days trading more, especially at the edges. Lesson: order flow concentrates at the open and the close, the two windows the momentum trades (p.40)

### p.41 (actionable)
- [figure/microstructure] Fig. 3 (no page render available; read from text layer): "Time series of SPY proportional spread at 3:30pm" — daily dots/line of proportional spread = (ask − bid)/midquote after decimalization (from 07/01/2001), y-axis 0–40 bp, x-axis 07/01/2001 to 07/01/2013 (3-year ticks). Lesson: spreads compressed sharply post-decimalization and stabilize around 1.2 bp after 2005 — the per-trade friction of a daily last-half-hour round trip became roughly one basis point, which underpins the strategy's post-cost viability (p.41)

### p.42 (actionable)
- [table/momentum] Table 1 Panel A (in-sample, SPY 1993–2013, slopes ×100, NW t-stats): r1 spec: intercept −1.63 (−1.16), βr1 6.94*** (4.08), R2 1.6%; r12 spec: intercept −1.33 (−0.94), βr12 11.8*** (2.62), R2 1.1%; joint spec: intercept −1.82 (−1.28), βr1 6.81*** (4.14), βr12 11.4*** (2.60), R2 2.6% (p.42)
- [table/validation] Table 1 Panel B (out-of-sample recursive, initial window ends December 31, 1997, extended monthly): intercepts −0.40***/−0.28***/−0.41*** (t −11.4/−10.4/−10.8); βr1 3.43*** (8.47) alone and 3.34*** (8.35) joint; βr12 5.92*** (9.37) alone and 5.74*** (9.34) joint; R2OS 1.4% / 0.9% / 2.0% (p.42)

### p.43 (actionable)
- [table/momentum] Table 2 Panel A (financial crisis, December 3, 2007–June 30, 2009): r1 spec: intercept 2.29 (0.29), βr1 13.6*** (2.76), R2 4.1%; r12 spec: βr12 21.1* (1.95), R2 3.1%; joint: βr1 13.2*** (2.88), βr12 20.2** (1.99), R2 6.9% (p.43)
- [table/momentum] Table 2 Panels B–D: excluding crisis: r1 4.45*** (3.38) R2 0.8%; r12 6.32* (1.88) R2 0.3%; joint 4.40***/6.13*, R2 1.1%. Before crisis: r1 4.22** (2.69) R2 0.6%; r12 5.00 (1.45) R2 0.2%; joint 4.16**/4.80, R2 0.8%. After crisis: r1 4.41** (2.05) R2 1.2%; r12 12.49 (1.16) R2 1.0%; joint 4.39**/12.41, R2 2.1% (p.43)

### p.44 (actionable)
- [table/regime] Table 3 Panel A (first-half-hour volatility terciles, joint spec unless noted): low: r1 2.34 (1.03), r12 8.81** (2.07), R2 0.6%; medium: r1 5.40*** (2.93), r12 8.39** (2.29), R2 1.0%; high: r1 7.20*** (3.76), r12 12.7** (2.05), R2 3.3% (p.44)
- [table/regime] Table 3 Panel B (first-half-hour volume terciles, year-by-year sort then pooled): low: r1 4.32** (2.31), r12 10.1** (2.11), R2 1.1%; medium: r1 7.22*** (3.32), r12 6.16 (1.39), R2 2.3%; high: r1 7.08*** (3.01), r12 13.7** (2.05), R2 3.1% (p.44)

### p.45 (actionable)
- [table/microstructure] Table 4 Panel A (trade size, small vs large days): small: r1 6.61*** (2.75) R2 1.4%, r12 11.13* (1.69) R2 1.0%, joint 6.42***/10.66*, R2 2.2%; large: r1 6.09*** (4.05) R2 1.3%, r12 10.48** (2.53) R2 0.9%, joint 6.05***/10.38**, R2 2.2% (p.45)
- [table/microstructure] Table 4 Panel B (Amihud illiquidity portfolios): low-Amihud: r1 7.29*** (4.70) R2 1.8%, r12 12.32*** (2.59) R2 1.2%, joint 7.15***/11.96***, R2 2.9%; high-Amihud: r1 7.74*** (4.62) R2 2.3%, r12 27.00*** (5.40) R2 5.9%, joint 7.56***/26.77***, R2 8.1% (p.45)

### p.46 (actionable)
- [table/microstructure] Table 5 Panel A (institutional holdings, low vs high): low-holdings: r1 9.68*** (4.52) R2 3.3%, r12 11.62** (2.23) R2 1.0%, joint 9.59***/11.24**, R2 4.2%; high-holdings: r1 6.31*** (4.43) R2 2.0%, r12 19.06*** (3.74) R2 3.2%, joint 6.17***/18.79***, R2 5.1% (p.46)
- [table/microstructure] Table 5 Panel B (Ancerno order imbalance, Oct 1, 1998–Dec 31, 2013; imbalance = (buy−sell)/(buy+sell)): low-imbalance: r1 6.91*** (2.77) R2 1.5%, r12 10.09 (1.31) R2 0.8%, joint 6.93***/10.15, R2 2.3%; high-imbalance: r1 7.91*** (3.41) R2 2.4%, r12 15.02*** (2.60) R2 1.9%, joint 7.68***/14.46**, R2 4.1% (p.46)

### p.47 (actionable)
- [table/entry] Table 6 Panel A (timing strategies, annualized %): η(r1) 6.67*** (4.36), sd 6.19, Sharpe 1.08, skew 0.90, kurt 15.65, success 54.37%; η(r12) 1.77 (1.16), sd 6.20, Sharpe 0.29, skew 0.38, kurt 15.73, success 50.93%; η(r1,r12) 4.39*** (3.96), sd 4.49, Sharpe 0.98, skew 1.87, kurt 34.10, success 77.05% (p.47)
- [table/entry] Table 6 Panel B (benchmarks): Always long −1.11 (−0.73), sd 6.21, Sharpe −0.18, skew −0.46, kurt 15.73, success 50.42%; Buy-and-hold 6.04 (1.19), sd 20.57, Sharpe 0.29, skew −0.16, kurt 6.61 (p.47)

### p.48 (actionable)
- [table/sizing] Table 7 (utility gains, γ=5, weights in [−0.5, 1.5]): historical-mean benchmark r̄13: 0.46% (0.57), sd 3.06, Sharpe 0.15, skew 0.48, kurt 18.05; r1 predictor: 6.51%*** (4.33), sd 5.62, Sharpe 1.16, skew 1.78, kurt 49.54, CER 6.02%; r1+r12: 6.68%*** (4.00), sd 6.24, Sharpe 1.07, skew 0.27, kurt 58.87, CER 6.18% (p.48)

### p.49 (actionable)
- [table/regime] Table 8 (business cycles): expansion: r1 4.83*** (3.39) R2 0.9%, r12 4.50 (1.31) R2 0.1%, joint 4.80*** (3.39)/4.32 (1.26), R2 1.0%; recession: r1 11.4*** (2.76) R2 3.2%, r12 22.4** (2.25) R2 3.6%, joint 11.0*** (2.87)/21.6** (2.30), R2 6.6% (p.49)

### p.50 (actionable)
- [table/regime] Table 9 Panel A (news days, R2 % nonrelease→release): MCSI 2.6→5.5 (r1 6.61*** t 3.90 vs 14.4*** t 3.40; r12 flips to −5.51, t −0.48 on release days); GDP 2.7→3.0 (6.60*** vs 11.7** t 2.37; r12 −3.03); CPI 2.5→5.0 (6.63*** vs 10.4* t 1.95; r12 11.7, t 0.78); FOMC 2.5→11.0 (6.68*** t 3.98 vs 14.4** t 2.35; r12 34.1* t 1.69) (p.50)
- [table/entry] Table 9 Panel B (η(r1) timing by news): nonrelease averages 6.05*** (MCSI), 6.28*** (GDP), 6.10*** (CPI), 6.24*** (FOMC) with Sharpe 0.97–1.01; release days: MCSI 19.09*** (sd 4.94, Sharpe 3.86), GDP 14.40** (Sharpe 2.35), CPI 18.03*** (Sharpe 3.11), FOMC 20.04** (sd 5.84, Sharpe 3.43); release-day kurtosis collapses (2.28–7.22 vs ~16) (p.50)

### p.51 (actionable)
- [table/momentum] Table 10 (conditioned on sign of r1): when r1 > 0: r1 11.3*** (3.63) R2 2.3%; r12 18.4*** (2.97) R2 2.6%; joint 10.5*** (3.58)/17.2*** (2.85), R2 4.5%; when r1 < 0: r1 5.72* (1.73) R2 0.5%; r12 6.60 (1.06) R2 0.3%; joint 5.90* (1.78)/6.93 (1.11), R2 0.9% (p.51)

### p.52 (actionable)
- [table/entry] Table 11 Panel A (after July 1, 2001): η(r1) 4.46*** (2.58) after spreads, sd 6.10, Sharpe 0.73, HC IS 2.72%, LC IS 2.57%; η(r1,r12) 4.30*** (3.44), sd 4.40, Sharpe 0.98, HC IS 1.40%, LC IS 1.28%; Always long −0.74 (−0.42), sd 6.12, Sharpe −0.12; Buy-and-hold 4.90 (0.85), sd 20.34, Sharpe 0.24 (p.52)
- [table/entry] Table 11 Panel B (after January 1, 2005): η(r1) 6.52*** (3.00), sd 6.51, Sharpe 1.00, HC IS 1.64%, LC IS 1.49%; η(r1,r12) 4.74*** (3.01), sd 4.72, Sharpe 1.00, HC IS 0.93%, LC IS 0.80%; Always long −1.03 (−0.47), Sharpe −0.16; Buy-and-hold 6.75 (0.98), sd 20.72, Sharpe 0.33 (p.52)

### p.53 (actionable)
- [table/analysis] Table 12 (ETF roster with inception dates): QQQ Powershare NASDAQ 100 03/10/1999; XLF Financial Select Sector SPDR 12/22/1998; IWM iShares Russell 2000 05/26/2000; DIA Dow Jones Industrial Average 01/20/1998; EEM iShares MSCI Emerging Markets 04/11/2003; FXI iShares China Large-Cap 10/8/2004; EFA iShares MSCI EAFE 08/17/2001; VWO Emerging Markets 03/10/2005; IYR iShares US Real Estate 06/19/2000; TLT 20+ Year Treasury Bond 07/26/2002 — the ten most heavily traded ETFs by average daily volume from inception through 12/31/2013 (p.53)

### p.54 (actionable)
- [table/momentum] Table 13 Panel A (predictor r1; per ETF: avg ret % (t), sd %, R2 %, R2OS %, CER %): QQQ 7.75 (3.65), 7.89, 1.43, 0.70, 7.38; XLF 12.04 (4.36), 9.95, 3.64, 3.55, 12.44; IWM 11.72 (5.18), 7.70, 2.51, 2.43, 11.72; DIA 3.46 (2.35), 5.69, 1.16, 1.03, 4.16; EEM 14.76 (4.91), 9.01, 8.54, 6.53, 14.69; FXI 18.42 (5.20), 10.17, 7.80, 5.90, 17.71; EFA 7.45 (4.16), 5.82, 3.53, 1.90, 7.18; VWO 12.18 (3.76), 8.72, 5.72, 4.39, 12.12; IYR 24.22 (5.86), 12.29, 5.29, 4.60, 14.98; TLT 4.03 (4.32), 2.89, 1.77, 1.65, 2.26 (p.54)
- [table/momentum] Table 13 Panel B (predictors r1+r12): QQQ 8.34 (3.83), 8.08, 2.26, 0.50, 7.96; XLF 8.73 (3.24), 9.70, 4.37, 2.19, 9.13; IWM 12.12 (4.45), 9.26, 4.53, 3.81, 12.09; DIA 4.63 (2.79), 6.40, 2.25, 1.81, 5.31; EEM 18.46 (6.01), 9.20, 13.27, 10.43, 18.38; FXI 15.98 (4.35), 10.54, 10.42, 7.52, 15.26; EFA 6.53 (3.69), 5.76, 4.79, 1.43, 6.27; VWO 13.61 (4.15), 8.83, 8.45, 6.29, 13.55; IYR 29.80 (6.43), 13.78, 11.77, 9.82, 20.52; TLT 4.50 (5.14), 2.71, 1.81, 1.51, 2.73 (p.54)

### p.55 (actionable)
- [table/momentum] Table 14 (r13 on r13_lag + r1 + r12, all ETFs): βr13lag negative everywhere: SPY −9.12** (−2.11), QQQ −9.60*** (−2.69), XLF −14.62*** (−3.32), IWM −11.30** (−2.57), DIA −10.04** (−2.13), EEM −9.32 (−1.46), FXI −15.13** (−2.18), EFA −12.27** (−2.19), VWO −7.78 (−1.42), IYR −16.39*** (−3.22), TLT −11.11*** (−3.31); βr1 stays 2.98***–10.99*** (SPY 6.68***, t 4.40); βr12 9.43**–35.52*** except TLT −3.61 (−1.07); R2 3.0% (TLT) to 13.4% (IYR), SPY 3.5% (p.55)

### p.56 (actionable)
- [table/session] Table 15 Panel A (r1 split): overnight leg r4:00pm−9:30am significant *** for all 11 assets — SPY 7.78*** (4.66), QQQ 6.86***, XLF 10.03***, IWM 11.04*** (6.22), DIA 6.99***, EEM 12.23***, FXI 11.09*** (6.24), EFA 6.33***, VWO 8.49***, IYR 17.60***, TLT 3.34*** — vs open-to-10am leg mostly insignificant: SPY 2.36 (0.63), QQQ 5.11* (1.68), XLF 8.81*** (2.65), IWM 4.17 (1.36), DIA 1.64 (0.45), EEM −0.82 (−0.21), FXI −7.19** (−2.03), EFA 0.97 (0.26), VWO 4.24 (1.17), IYR 9.41* (1.95), TLT 0.79 (0.49); R2 1.4–9.9% (p.56)
- [table/session] Table 15 Panel B (r1 endpoint at 5-minute steps 9:30→10:00): SPY slopes 7.00–7.53*** with R2 1.4–1.8%; EEM 10.85–12.23*** (R2 7.9–8.9%); IYR 15.74–18.11*** (R2 3.8–6.2%); TLT 3.00–3.34*** (R2 1.6–1.7%); all significant across every endpoint choice — endpoint timing within the first half hour is immaterial (p.56)

### p.57 (actionable)
- [table/momentum] Table 16 (r13 on all 12 half-hour returns, multiple regression): SPY — only r1 6.51*** (4.35) and r12 11.06** (2.53) significant at 5%, plus marginal r2 6.58* and r5 8.67* at 10%; R2 4.10%; same pattern across ETFs: QQQ r1 5.67***, r12 9.76*** (R2 3.90%); XLF r1 8.48***, r12 10.61* (R2 6.70%); IWM r1 8.38*** (6.06), r12 18.83*** (4.03) (R2 6.80%); DIA r1 6.01***, r12 11.47** (R2 3.90%); EEM r1 9.59*** (5.71), r12 26.73*** (4.08) (R2 15.60%); FXI r1 8.55***, r12 21.98*** (R2 12.20%); EFA r1 5.46***, r12 12.21* (R2 6.90%); VWO r1 7.29***, r12 18.60*** (R2 10.20%); IYR intercept 12.93***, r1 13.94***, r12 35.01*** (R2 14.30%); TLT r1 2.96*** but r12 −3.72 (R2 2.20%) (p.57)

## Figures
- p.39: Fig. 1 — two panels of recursive predictive-regression coefficients (r1 top, r12 bottom), y-axis −10 to 40 (×100), x-axis 1998–2012, initial window 5 years. Lesson: r1's slope is fairly stable pre-crisis and steps up with the crisis; r12's slope is more volatile and rises much more post-crisis, so r1 is the stable momentum driver. NOTE: no PNG render exists for this page; description from the text layer (captions + axis ticks).
- p.40: Fig. 2 — Panel A bar chart of SPY average 30-minute volume for slots 1–13 (y-axis 0–1.5e7 shares): U-shape, ~15M shares in first and last half hours vs ~5M mid-day; Panel B splits by high- vs low-volatility tercile days, both U-shaped with high-vol days heavier. Lesson: volume (and volatility) concentrate at the open and close — the two windows intraday momentum exploits. NOTE: no PNG render exists for this page; description from the text layer.
- p.41: Fig. 3 — SPY proportional spread at 3:30pm daily from 07/01/2001, y-axis 0–40 bp, defined as (ask − bid)/midquote; narrows sharply post-decimalization and stabilizes near 1.2 bp after 2005. Lesson: the daily round-trip friction fell to ~1 bp, making last-half-hour trading economically viable. NOTE: no PNG render exists for this page; description from the text layer.
- p.42-57: Tables 1–16 render pages were checked against the text layer (Tables 1, 2, 9, 13 verified cell-by-cell via vision model on the PNGs) — table entries above transcribe the key rows with exact values.
- Note on provided renders: pages 0023, 0028, 0030 have PNGs but are plain text pages (business cycles/news, transaction costs/other ETFs, data snooping/r13_lag — verified via vision model), not figure pages; the true figure pages 39–41 have no renders.

## Chunk summary stats
- entries: 115; figures/tables noted: 19 (Figs. 1-3, Tables 1-16); pages actionable 50/57; skipped listed above

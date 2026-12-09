# Synthesis: Market Intraday Momentum (Gao et al.)

Source: committed distillation (chunk 1, pdf p.1-57 = 100% accounting, 50 actionable, 115 entries). Native frame: same-day market-level intraday momentum — the first half-hour return forecasts the last half-hour return; cites are [pdf-page]. This is the SESSION-MOMENTUM source for the doctrine and the template for backtest-ready intraday session rules in the R4 battery. Book-level record: docs/research/learned/gao_mim.md.

## Book thesis (own words)
The market's first half-hour return — dominated by the overnight leg from the prior close, i.e. by news released before the open — predicts the last half-hour return the same day, with predictive R2 of 1.6% (2.6% adding the second-to-last half hour) that matches or beats typical monthly predictors and, at a frequency tradeable 252 times a year, is genuinely exploitable (pp.5, 8-10). The effect holds out of sample (R2_OS 1.4-2.0% against the historical-average benchmark, from recursive estimation extended monthly), survives transaction costs in the post-decimalization ~1.2 bp spread regime, and pays a sign timer 6.67%/yr (Sharpe 1.08) for a half hour of daily exposure versus Sharpe 0.29 for buy-and-hold, with certainty-equivalent gains of 6.02-6.18%/yr for a risk-aversion-5 allocator (pp.10-11, 19-23, 27-28). Predictability concentrates exactly where institutional trading does: high-volatility and high-volume days (R2 3.1-3.3% vs 0.6-1.1%), recessions (R2 6.6% vs 1.0%), and macro-news release days — FOMC minutes lift R2 from 2.5% to 11.0% (pp.13, 23-25). Two mechanisms rationalize the echo — infrequent portfolio rebalancing and late-informed traders chasing morning news into the liquid close — and the pattern replicates in ten other heavily traded ETFs spanning domestic, international, sector, and bond exposures, with the biggest effects in the least-liquid names (CER to 17.71%/yr, FXI) (pp.6, 17-18, 28-29). The mirror image is a daily reversal: yesterday's last half hour negatively predicts today's (β −9.12 for SPY, negative in all 11 assets) because a positive own-stock cross-sectional slope (+2.76) is swamped by a larger negative cross-stock covariance term (pp.30-31).

## Doctrine mapping (S5)
### Intraday momentum
- [3, 8-10] Core regression r13 on r1: slope 6.94 (×100), t 4.08, R2 1.6%; r12 alone 11.8, R2 1.1%; joint 6.81/11.4, R2 2.6% ≈ sum of parts — independent complementary forecasters (table)
- [11-12] OS: R2_OS 1.4/0.9/2.0% (r1/r12/both); crisis Dec 2007-Jun 2009 joint R2 6.9% (r1 13.6, r12 21.1); ex-crisis 1.1% — pattern exists over the whole sample (table)
- [28-29] Pervasive across 10 ETFs: IS R2 1.16% (DIA)-8.54% (EEM); OS R2 0.70% (QQQ)-6.53% (EEM); CER to 17.71% (FXI) (table)
- [29-30] Anti-data-snooping: robust t 4.08 exceeds the usual 1-3 range; persistence across crisis/vol/volume/institutional/business-cycle/news splits; alternative-dataset replication found late in revision (principle)
- [31] r13_lag negatively predicts r13 in all 11 assets (SPY −9.12**); cross-sectional slope +2.76 vs negative-and-larger cross-stock term — market time-series predictability only partially inherits cross-sectional persistence (table/analysis)

### Session & timing
- [8] 13 half-hour slots 9:30am-4:00pm ET; r1 = prior close → 10:00am (p0 = prior-day 4:00pm price); r13 = 3:30-4:00pm (definition)
- [4-5] Why the edges: earnings and most macro news released pre-open; ~30-minute digestion; closing prices carry institutional weight (NAVs, mark-to-market) — first and last half hours are the day's key windows (principle)
- [19] η(r1): long/short last half hour on the sign of r1, flat at the close; η(r1,r12): trade only when both signs agree, else flat (rule)
- [32] r1 decomposition: overnight leg significant *** for all 11 assets (SPY 7.78, t 4.66); open-to-10am leg mostly insignificant; endpoint within the first half hour immaterial (SPY 7.00-7.53 across 5-min endpoints) (table)
- [32] Only r1 and r12 survive at 5% in the 12-regressor multiple regression (SPY R2 4.10%) — midday slots are dead (table)

### Backtest & validation
- [8] TAQ SPY Feb 1, 1993-Dec 31, 2013; drop days <500 trades (100/250 thresholds immaterial; SPY crossed 500 trades Jul 16, 1996, 10,000 Sep 17, 2001; 2013 avg 278,017) (parameter)
- [10] Recursive OS design: initial window ends Dec 31, 1997 (estimation from returns before Jan 3, 1998), extended monthly; R2_OS vs the recursive historical average — a hard benchmark (Welch-Goyal 2008) (definition)
- [22] Mean-variance sizing: w = (1/γ)·r̂/σ̂², γ = 5, weights capped [−0.5, 1.5]; CER = utility gain vs historical-mean allocation (formula)
- [20-21] Timing economics: η(r1) 6.67%/yr (t 4.36), sd 6.19, Sharpe 1.08, skew 0.90; Always long −1.11% (Sharpe −0.18); buy-and-hold 6.04% (Sharpe 0.29); η(r1,r12) 4.39%/yr, success 77.05% (ex-zero-days 8.85%/yr, Sharpe 1.39) (table)
- [27-28] Cost accounting: median bid/ask at 3:30pm, buy at ask/sell at bid, exit at the closing auction unadjusted; post-Jul 1, 2001 only; IS with $2/$10 commissions — η(r1) net 4.46%/yr (2001+) and 6.52%/yr (2005+), IS 1.49-2.72% (table)

### Risk
- [13] Volatility terciles: R2 0.6% → 1.0% → 3.3% (r1 2.34/5.40/7.20) — predictability increases with first-half-hour realized volatility, >5× low-vol (table)
- [11-12] Crisis concentration: r1 stable across subperiods (4.22 pre / 4.41 post), r12 regime-dependent (12.49 post-crisis insignificant) — r1 is the stable core, r12 the regime amplifier (table)
- [23-24] NBER recessions: joint R2 6.6% vs 1.0% expansions (r1 11.4***, r12 22.4**) — higher volatility + lower liquidity make arbitrage harder (table)
- [25] Macro-news days: MCSI 2.6→5.5%, GDP 2.7→3.0%, CPI 2.5→5.0%, FOMC minutes 2.5→11.0%; η(r1) release-day Sharpe 2.35-3.86 vs 0.97-1.01 nonrelease (table)
- [26] Sign asymmetry: momentum stronger after up-mornings (R2 4.5% vs 0.9%); down-morning weakness attributed to disposition effect and costlier shorting (table)
- [16] Month-end: momentum weaker in the T−3..T+3 window; volume ~5.9% lower (condition)
- [21] Distribution shape: half-hour timing carries high kurtosis (15.65-34.10) and positive skew (0.90-1.87) — right-tail-heavy daily profile (parameter)

### Microstructure (volume & imbalance)
- [17, 40] U-shaped activity: SPY volume ~15M shares in first/last half hours vs ~5M midday (trough ≈ 4.8e6 at slot 7); volatility U stronger on high-vol days (figure)
- [13] Volume terciles: R2 1.1%/2.3%/3.1% — mirrors the volatility result (table)
- [14] Trade size (last-half-hour volume/trades): r1 unaffected (6.61 vs 6.09); r12 stronger on large-trade days (10.48**, t 2.53 vs 11.13*, t 1.69) — institutions trade all day (table)
- [14] Amihud illiquidity: r12 27.00*** (t 5.40) on high-illiquidity vs 12.32*** liquid; joint R2 8.1% vs 2.9% — harder to arbitrage away when liquidity is low (table)
- [15-16] Institutions lift r12: high-holdings slope 19.06 vs 11.62; high-Ancerno-imbalance 15.02*** vs 10.09 insignificant; Ancerno timestamps unusable intraday (61% stamped 9:30am, 51% 4:20pm; proxy covers ~10% of institutions) (table/warning)
- [41] Proportional spread at 3:30pm: max spike ≈ 38-39 bp in late 2001, ~1-3 bp band 2005-2007, ≈ 0.5-1 bp by 2013 (~1.2 bp stabilization per body text) — the cost regime that makes the session trade viable (figure)

## Gate candidates (R4 + session-gate focus)
- **MIM-session-momentum-r1** (candidate): long (short) the last half hour when r1 > 0 (< 0), exit at the close; SPY 6.67%/yr, Sharpe 1.08, success 54.37%, OS R2 1.4% [19-21, 11].
- **MIM-sign-agreement-flat** (candidate): η(r1,r12) — in the market only when both signals agree, else flat; 4.39%/yr, 77.05% success (8.85%/yr, Sharpe 1.39 ex-zero-days) [19, 21].
- **MIM-overnight-signal** (candidate): signal = prior close → open/10:00am (overnight leg *** for all 11 assets; endpoint within the first half hour immaterial) [32].
- **MIM-vol-tercile-filter** (candidate): scale exposure on high first-half-hour realized-vol days (R2 3.3% vs 0.6%) [13].
- **MIM-volume-tercile-filter** (candidate): scale exposure on high first-half-hour volume days (R2 3.1% vs 1.1%) [13].
- **MIM-news-day-boost** (candidate): overweight MCSI/GDP/CPI/FOMC-minutes release days (R2 to 11.0%; η(r1) Sharpe 2.35-3.86; FOMC 20.04%/yr) [25].
- **MIM-up-morning-only** (candidate): long-side conviction only after r1 > 0 mornings (R2 2.3-4.5% vs 0.5-0.9% after down mornings) [26].
- **MIM-illiquid-etf-set** (candidate): prefer less-liquid ETFs — EEM/FXI/IYR OS R2 4.60-6.53%, CER 14.69-17.71% vs SPY-class 0.70-1.03% [28-29].
- **MIM-spread-cost-gate** (candidate): deploy only when the 3:30pm proportional spread is ~1-2 bp (post-2005: net 6.52%/yr, IS 1.49-1.64% incl. commissions) [28, 41].
- **MIM-monthend-skip** (candidate): down-weight T−3..T+3 around month-end (weaker momentum, volume ~5.9% lower) [16].
- **MIM-r12-regime-gate** (candidate): treat r12 as regime-dependent — crisis slope 21.1 vs post-crisis insignificant 12.49 (t 1.16); require regime confirmation [11-12].
- **MIM-recession-gate** (candidate): both predictors strongest in recessions (joint R2 6.6% vs 1.0%) — pair with a recession/vol regime indicator [23-24].

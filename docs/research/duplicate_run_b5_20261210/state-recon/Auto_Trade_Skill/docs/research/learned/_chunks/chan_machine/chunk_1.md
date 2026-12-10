# chunk_1 pages 1-133

## Coverage
- actionable: 117 pages (12-13, 17-41, 43-74, 75-97, 99-133)
- skipped: 16 pages (1-2, 8, 10, 16, 42, 98 no text layer; 3-7 front matter: half-title, publisher blurb, title page, copyright, dedication; 9 table of contents; 11 preface chapter-roadmap only; 14 acknowledgments; 15 part divider)

## Distilled notes

### p.1-2 (skipped: no text layer)

### p.3-7 (skipped: front matter — half-title, Wiley series blurb, title page, copyright, dedication)

### p.8 (skipped: no text layer)

### p.9 (skipped: table of contents)

### p.10 (skipped: no text layer)

### p.11 (skipped: preface roadmap, no technique)

### p.12 (actionable)
- [rule/validation] Never trade anyone else's published strategy live without a thorough independent backtest that removes biases and data errors; the book's prototypes deliberately contain hidden biases to be found.
- [analysis/operations] Author's research stack is MATLAB ($150 home license, $45 per toolbox); book positions itself as an advanced sequel to Chan 2009/2013, readable independently.

### p.13 (actionable)
- [process/operations] All example code and some data live at epchan.com/book3 (login in Box 1.1); several licensed datasets must be purchased or rented from original vendors, not downloaded free.
- [parameter/operations] Suggested MATLAB toolboxes in priority order: Statistics and Machine Learning, Econometrics, Financial Instruments (options).

### p.14 (skipped: preface acknowledgments)

### p.15 (skipped: part divider page)

### p.16 (skipped: no text layer)

### p.17 (actionable)
- [definition/analysis] An algo trading system feeds historical or live market data into one computer program that either backtests or submits orders through a broker API and receives order-status notifications back.
- [principle/operations] Reuse the same program box for backtest and live execution so the model traded is exactly the model tested.
- [process/operations] Chapter 1 roadmap: data vendors, backtest/execution platforms, brokers, five performance metrics, optimal leverage, simplest asset allocation.

### p.18 (actionable)
- [figure/analysis] Fig 1.1 (p.18): Algorithmic trading at a glance — market data (historical + live) flows into the single computer program; the program sends orders and gets order status through the broker API and broker's server, with backtest results returned to the program itself.
- [setup/operations] CSI daily stock/futures data: scheduled evening auto-update, split/dividend adjustment, delisted-stock history for survivorship-bias-free backtests, multiple futures rollover methods.
- [exception/validation] Prefer original futures contract prices over back-adjusted continuous contracts — the roll method can embed look-ahead bias into backtests.
- [setup/operations] Quandl consolidates vendor data behind APIs (MATLAB/Python); free daily stock data and cheaper-than-Compustat fundamentals.

### p.19 (actionable)
- [rule/validation] Consolidated open/close prices can inflate backtest performance (Box 6.2): best execution prices are primary-exchange auction prices, second best are BBO midprices at open/close; CRSP supplies BBO at close only.
- [setup/validation] CRSP is survivorship-bias-free and ships splits/dividends separately; academics get it cheaply through WRDS.
- [analysis/operations] Bloomberg terminal: primary-exchange close, survivorship-bias-free US history, and the fastest, most obscure-stock news coverage — valuable for event-driven strategies (Eikon untested).

### p.20 (actionable)
- [setup/operations] Daily options data (ORATS, ivolatility, OptionMetrics/WRDS) is survivorship-bias-free and carries closing bid-ask quotes, Greeks, IVs — vital because thinly traded OTM/long-tenor options' last trades misstate tradable prices.
- [definition/validation] Implied volatility surface: IVs computed on real strikes/tenors, interpolated to synthetic strikes/tenors that never traded.

### p.21 (actionable)
- [setup/money] Rent intraday option prices from QuantGo and extract end-of-day quotes programmatically rather than buying expensive daily options data.
- [setup/operations] Fundamental/estimate data map: Quandl (cheap), Compustat (institutional), IBES (analyst estimates), Estimize (crowd-sourced, claimed more accurate per Wang 2014); short interest from Compustat and SunGard Astec (live intraday feed, no historical timestamps).

### p.22 (actionable)
- [definition/operations] Elementized (machine-readable) news feeds come from Bloomberg/Dow Jones/Thomson Reuters; sentiment vendors: Ravenpack, Thomson Reuters News Analytics, MarketPsych, Accern; NewsEdge sells an unsigned impact score (movement magnitude, not direction — options-trader friendly).
- [exception/validation] Sentiment scores are computed differently per vendor, so any news-sentiment model is partly a bet on that vendor's method.
- [table/operations] Intraday historical vendors: tickdata.com, nanex.net, CQG, QuantGo.com, kibot, and exchanges directly.

### p.23 (actionable)
- [parameter/microstructure] Live feed latency tiers: >25 ms okay for most intraday work (eSignal, IQFeed, CQG, Interactive Data, Bloomberg); <10 ms vendors are rare (S&P Capital IQ/QuantHouse, SR Labs, Thomson Reuters); direct exchange feeds only for HFT (FX exchanges give direct feeds free).
- [setup/operations] Connect MATLAB to brokers via Trading Toolbox or third-party IB adaptors (quant2ib, IB-Matlab, Kuznetsov's free File Exchange API).
- [analysis/operations] Language notes: R is slowest and uncompilable (Rcpp as bridge, IBroker for IB); Python is faster than R, compiles to C/C++, has Visual Studio/PyCharm IDEs, pandas/rpy2, IBPy.

### p.24 (actionable)
- [table/operations] Table 1.1 ranks MATLAB/R/Python: MATLAB wins ease, IDE, speed, broker connectivity, support; R wins toolboxes and price but is slowest with no compilation; Python ties best IDE and compiles to C/C++.
- [principle/operations] Scripting (REPL) languages shorten strategy research cycles, but production execution needs OO design, exception handling, version control — cumbersome and slow when imposed on scripts.

### p.25 (actionable)
- [process/operations] Chan's firm: prototype in MATLAB/Python (test on Quantopian first to catch look-ahead bias), then CTO independently rebuilds the strategy in C# to cross-check the backtest, reuse classes, and drop latency before going live.
- [checklist/operations] Platform criteria: integrated historical+live data or vendor adaptors, strategy design in generic languages (Python/Java), broker API connections, US-equities backtest and live trading.
- [table/operations] Qualifying platforms: Quantopian, QuantConnect, NinjaTrader, Marketcetera, AlgoTrader, OpenQuant, Deltix, QuantHouse; HFT needs Lime Brokerage's Strategy Studio (speed plus level-2 quotes).

### p.26 (actionable)
- [definition/microstructure] Payment for order flow: broker forwards your order to a favored market maker/exchange for a ~penny-per-share rebate; DMA brokers (Interactive Brokers, Lime) let you keep the rebate yourself.
- [exception/money] Many FX brokers earn by widening the spread they show over the interbank spread (changes over time, obscures cost comparison); commission-only FX brokers give transparency.

### p.27 (actionable)
- [rule/risk] SIPC insurance does not cover commodity futures accounts (MF Global, PFGBest failures) and NFA oversight failed to catch FCM problems; mitigation: pick a securities-broker/FCM that auto-sweeps excess futures cash into an insured securities account (Interactive Brokers does).
- [definition/risk] Herstatt/settlement risk: FX counterparty bank collapses between the two legs of a trade; since 2002 the Fed-regulated CLS bank settles both legs simultaneously across 18 central-bank currencies, largely eliminating it.

### p.28 (actionable)
- [checklist/risk] Levered losses can exceed equity (SNB's Jan 15, 2015 CHF de-peg: EURCHF -29% in a day; small FX brokers failed) — trade through a fully-owned limited-liability vehicle (corporation, S-corp, LLC, LP) so worst case is vehicle bankruptcy, or invest via someone else's limited partnership.
- [definition/analysis] Five preferred metrics: CAGR, Sharpe, Calmar, maximum drawdown, maximum drawdown duration; CAGR assumes no cash transfers and constant leverage — resize daily from equity and leverage; backtest at leverage 1 with returns = P&L / total gross market value (e.g., long $100/short $100 with $1 P&L = 0.5%).

### p.29 (actionable)
- [definition/sizing] Kelly optimal leverage = mean of excess returns / variance of excess returns; above it CAGR declines and is almost guaranteed to hit -100% at high enough leverage.
- [exception/risk] Kelly assumes Gaussian returns (second moment only) and is too high in practice: SPY-like stats (mean ~0.05%/day, sd ~1%) suggest leverage 5, but one -20% day (Black Monday 1987) wipes out equity — lower leverage until backtest max drawdown across several crises is tolerable.

### p.30 (actionable)
- [definition/analysis] Sharpe ratio also presumes Gaussian returns; fat-tailed return distributions make maximum drawdown the better tail-risk measure (and it is asymmetric — only downside extremes matter), so use Calmar = CAGR / |max drawdown over the most recent 3 years|.
- [definition/analysis] MAR ratio is Calmar with drawdown over the whole backtest, so it grows with backtest length and is ill-defined; author trades only strategies with backtest Calmar >= 1.
- [definition/analysis] Markowitz optimizes one-period expected return at fixed variance (or vice versa); portfolio math uses net returns, not log returns: net return = P(t)/P(t-1) - 1 (can never be Gaussian); log return = log P(t) - log P(t-1).

### p.31 (actionable)
- [definition/analysis] Eq 1.1: mean log return mu = mean net return m - s^2/2 (s = std of net returns, ~std of log returns); approximation becomes exact in continuous time, derivable from Ito's Lemma; needed later for compound-growth maximization.
- [process/validation] Box 1.1: simulate N subperiod log returns with mu = 100%/N and s = 200%/sqrt(N) (N = 100, 1e4, 1e6); m - s^2/2 converges to mu as N grows (netVsLogRet.m).

### p.32 (actionable)
- [table/analysis] Table 1.2 numerically confirms m - s^2/2 -> mu convergence for N = 100, 10,000, 1,000,000.
- [definition/sizing] Portfolio expected return = F'M and variance = F'CF (F = capital/leverage vector, C = covariance of net returns); minimizing F'CF for each fixed expected return by quadratic programming traces the efficient frontier; the tangency portfolio maximizes Sharpe.
- [analysis/operations] Book code at epchan.com/book3, userid and password both "calmar".

### p.33 (actionable)
- [figure/analysis] Fig 1.2 (p.33): Efficient frontier — expected return vs minimum standard deviation; a line from the origin (risk-free = 0, zero variance) touches the frontier at the tangency portfolio and its slope is that portfolio's Sharpe ratio; minimum-variance portfolio marked on the curve.
- [process/sizing] Box 1.2: efficient frontier of 6 ETFs (EWC, EWG, EWJ, EWQ, EWU, EWY) via quadprog, no shorts, weights sum to 1; mapping x=F, H=2C, f=0, A=-I, b=0, Aeq=[M;1'], beq=[m;1].

### p.34 (actionable)
- [process/sizing] Box 1.2 (cont.): loop target expected returns m(i) through quadprog collecting optimal F and minimum variance v(i) — the plotted (sd, m) set is the frontier.

### p.35 (actionable)
- [table/sizing] Box 1.2 results: tangency (max Sharpe) weights = (0.45, 0.26, 0, 0, 0, 0.29); minimum-variance weights = (0.38, 0, 0.60, 0, 0.01, 0) — both nonnegative and summing to 1.
- [definition/sizing] Maximizing expected compound growth rate mu = F'M - (1/2)F'CF (set partials to zero) yields the Kelly optimal allocation F* = C^-1 M; maximizing Sharpe under fixed leverage gives the same allocation normalized to total leverage 1.

### p.36 (actionable)
- [definition/sizing] Maximum compound growth rate equals the square of the maximum Sharpe ratio (S*^2); 1-period mean-variance optimization and infinite-horizon compound-growth maximization share the same solution.
- [process/sizing] Box 1.3: Lagrange derivation maximizing log Sharpe subject to F'1 = 1; the multiplier is zero (scale-free constraint), reducing to CF = (F'CF)/(F'M) M, solved by F = C^-1 M.

### p.37 (actionable)
- [principle/sizing] Kelly allocation C^-1M doubles as the max-Sharpe (tangency) portfolio — Kelly vs Markowitz is a false conflict up to a leverage constant.
- [principle/analysis] Past returns predict future returns poorly and their estimates don't improve with sample size; covariances are easier to predict and do improve — so build minimum variance portfolios when return estimates are untrustworthy.

### p.38 (actionable)
- [analysis/sizing] Minimum-variance bonus: low-volatility stocks consistently outperform high-volatility ones (Baker et al. 2011); investor preference produced ETFs SPLV, ACWV, EEMV, USMV.
- [definition/sizing] Risk parity allocates capital inversely proportional to each asset's volatility (SPLV; Bridgewater's $70B All Weather); crowded risk management breeds contagion — 2015's panic forced risk-parity liquidation (All Weather lost 7% in 2015).
- [rule/risk] Replace equal-volatility targeting with equal maximum-drawdown targeting per portfolio component: volatility isn't the true enemy, tail risk is.

### p.39 (actionable)
- [process/operations] Chapter 1 wrap-up + exercises 1.1-1.15 drill: API definitions, IDEs, MATLAB toolbox choice, REPL languages, survivorship-bias-free data needs (index membership dates matter), best/second-best closing prices, IV surfaces, Calmar vs MAR, settlement risk since 2002, CLS bank, SIPC on futures, LLC/LP benefit, Gaussian impossibility of net returns, Kelly allocation, min-variance vs risk parity.

### p.40 (actionable)
- [process/validation] Exercises 1.16-1.26: CLS bank mechanics, SIPC coverage of futures, LLC protection, proofs that a geometric random walk has E[V(t)] = e^(mt) and expected compound growth = mu, Kelly allocation = tangency portfolio, contagion risk, volatility's flaws and alternatives.
- [setup/operations] Endnote: index backtests also require historical index membership (add/remove dates), not just delisted prices — see masteretfdata.com for index composition history.

### p.41 (actionable)
- [parameter/risk] Endnotes: SIPC max coverage is $500,000 for securities + cash combined; "excess cash" = futures balance above margin requirement; risk-free rate may be assumed 0 since 2008; VaR and expected shortfall are non-Gaussian stand-ins for volatility.

### p.42 (skipped: no text layer)

### p.43 (actionable)
- [definition/analysis] Factor risks are undiversifiable and both serially and cross-sectionally correlated over time (long value/short growth loses through bubbles like dotcom; short-options strategies lose whenever volatility rises); white-noise risk, by contrast, diversifies away.
- [analysis/risk] Market-neutral portfolios still carry factor risk — none of the book's strategies are riskless arbitrage.

### p.44 (actionable)
- [definition/analysis] Alpha = returns unassociated with known factor risks; its noise shrinks toward zero with diversification but alpha is scarce, secret, capacity-limited, and decays; factor premia persist publicly because the compensating risk cannot be diversified away.
- [definition/analysis] "Smart beta" = regression coefficient on a factor; "dumb" beta = coefficient on the market index; factor models proper are simple linear regressions with factors as predictors.

### p.45 (actionable)
- [definition/analysis] Time-series factors share one value across all assets and vary in time (market return, HML — high minus low book-to-market hedge portfolio returns); factor loading = the per-stock dimensionless regression coefficient (factor exposure).
- [definition/analysis] Eq 2.1: Return(t,s) - rF = alpha(t,s) + sum_i beta_i(s) * Factor_i(t) + eps(t,s); eps is white noise, uncorrelated serially and cross-sectionally — the only diversifiable part; with no alpha model, alpha is constant per stock.

### p.46 (actionable)
- [rule/validation] Textbook factor models are contemporaneous (same t on both sides) — descriptive/explanatory, not predictive; naive deployment just buys past winners and shorts past losers assuming factor persistence.
- [process/analysis] Predictive variant eq 2.2 regresses next-period return on current factors; descriptive models still earn their keep for risk management (offset opposing loadings) and performance attribution, but not return prediction.

### p.47 (actionable)
- [setup/validation] Example 2.1 (Fama-French prediction): daily Mkt-RF, SMB, HML from French's data library; SPX prices from CRSP survivorship-bias-free mid-quotes at close, 2007-01-03 to 2013-12-31; first half is trainset.
- [rule/microstructure] Use close midprice, not last trade, to sidestep the bid-ask spread that widens at the close.

### p.48 (actionable)
- [analysis/validation] Per-stock multivariate fitlm on [mktRF, smb, hml] predicts next-day return; long top 50 / short bottom 50 by predicted return (only stocks with finite data that day): in-sample CAGR 242%, Sharpe 3.7, but out-of-sample negative — Fama-French factors have no 1-day predictive power.
- [process/analysis] fitlm adds a constant automatically (no manual ones-column) and silently drops NaN rows.

### p.49 (actionable)
- [definition/analysis] Cross-sectional factor loadings (P/E, gross margin, etc.) vary across stocks and are constant in time, observed directly; the factor values themselves must be recovered by regression — the mirror image of time-series factors.
- [analysis/entry] Brute-force start: regress next-quarter returns on every fundamental loading obtainable (27 used in Example 2.2) — OOS CAGR ~12%; then prune and hunt innovative non-statement loadings to curb overfitting.

### p.50 (actionable)
- [table/entry] Table 2.1 lists 27 size-independent loadings (CURRENTRATIO, DE, DILUTIONRATIO, PB, TBVPS, ASSETTURNOVER, EBITDAMARGIN, EPSGROWTH1YR, EQUITYAVG, EVEBIT, EVEBITDA, GROSSMARGIN, INTERESTBURDEN, LEVERAGERATIO, NCFOGROWTH1YR, NETINCGROWTH1YR, NETMARGIN, PAYOUTRATIO, PE, PE1, PS, PS1, REVENUEGROWTH1YR, ROA, ROE, ROS, TAXEFFICIENCY) from Sharadar via Quandl; size-scaling items (revenue, market cap) excluded — SMB factor covers size effects.

### p.51 (actionable)
- [process/validation] Cross-sectional fitting: pool all stocks x quarters into one vector via reshape and fit a single model; per-quarter separate fits are too noisy (~500 points) and factors needn't change quarterly; fitlm auto-ignores NaN rows so only earnings-announcement days enter per stock.

### p.52 (actionable)
- [analysis/entry] Weak fit is still tradable: R^2 = 0.015, yet long predicted-positive / short predicted-negative held 63 trading days yields OOS CAGR 12.3%, Sharpe 1.7, max drawdown 7.6%.
- [principle/validation] Predictive financial models are routinely very weak — low R^2 does not preclude profits.

### p.53 (actionable)
- [figure/analysis] Fig 2.1 (p.53): Fundamental cross-sectional factor model on SPX — cumulative returns rising steadily to ~0.5 across the 2010-2013 out-of-sample span.
- [exception/validation] Throwing in all 112 factors (including size-scaling ones) inflates train R^2 to 0.961 (adjusted 0.671) and train CAGR to 48%, but test-set CAGR goes negative — textbook overfitting from too many predictors.

### p.54 (actionable)
- [definition/entry] Chattopadhyay-Lyle-Wang two-factor model: loadings log(ROE) and log(BM), with ROE = 1 + net income before extraordinary items / prior-quarter book value; buy $1 next month on positive predicted return, short otherwise.
- [analysis/entry] Out-of-sample (Jul 2010-Dec 2013): two-factor CAGR 9.3% Sharpe 1.0; ROE alone does better — CAGR 20.2%, Sharpe 1.3 — so ROE is the more reliable predictor; caveat: portfolios run net long.
- [figure/analysis] Fig 2.2 (p.54): One- and two-factor models on SPX stocks (out-of-sample) — equity curves of log(ROE) alone versus log(ROE)+log(BM), climbing to roughly 0.9 and 0.7 over 2010-2013.

### p.55 (actionable)
- [exception/entry] Hedging net long exposure with SPY cuts either variant's OOS CAGR to ~0; daily quintile-rank market-neutral version (long top / short bottom predicted quintile, >=5 stocks with prior-day earnings announcements) loses money.
- [exception/entry] The published 4.3% market-neutral CAGR came from a top-98th-percentile-cap universe; ROE one-factor on small caps (SML) earns >5%, while Kaplan (2014) finds value factors useless for SPX stocks — large caps defy fundamental factors.
- [analysis/entry] ROE is a first-principles cousin of Greenblatt's return-on-capital / earnings-yield Magic Formula.

### p.56 (actionable)
- [process/entry] Example 2.3 mechanics: ROE = 1 + ARQ_EPS / backshifted ARQ_BVPS; BM = 1/ARQ_PB; set ROE <= 0 or BM <= 0 to NaN (standard practice to drop negative-earnings/negative-book stocks).

### p.57 (actionable)
- [analysis/entry] The market-neutral quintile implementation (sort predicted returns, >=5 finite predictions required, long top fifth, short bottom fifth) returns CAGR -9.2% — ranking on these factors fails for SPX stocks.

### p.58 (actionable)
- [definition/entry] Implied moments on 30-day-tenor options: Vol = (CIV(0.5) + PIV(-0.5))/2; Skew = CIV(0.25) - PIV(-0.25); Kurt = CIV(0.25) + PIV(-0.25) - CIV(0.5) - PIV(-0.5) (ATM = |delta| ~0.5, OTM = |delta| ~0.25); expected stock returns are strongly positively related to each moment.
- [analysis/entry] Intuition: high IV = CAPM risk premium; high kurtosis = tail-risk premium; high implied skew signals bulls buying OTM calls / selling OTM puts — and they are right on average.

### p.59 (actionable)
- [process/entry] Implied-moments multisort recipe: sort by skew, keep top/bottom 30%; re-sort each side by kurtosis, keep top/bottom 30%; re-sort by implied vol, keep top/bottom 30%; monthly rebalance; unlevered ~9.68%/yr on 1999-2012 optionable US stocks (Bali, Hu, Murray 2015).
- [exception/entry] Tenor choice is immaterial — the IV-vs-delta ratio is independent of tenor (Sinclair 2016).

### p.60 (actionable)
- [process/entry] Example 2.4: OptionMetrics IV surface for SPX stocks with options, 2007-2013, 743 symbols; re-sort and re-enter daily so 21 overlapping 21-day portfolios are live; unlevered daily return = P&L / total gross market value of all portfolios.

### p.61 (actionable)
- [exception/entry] Implied-moments earns ~0 on large caps (like ROE/BM, options factors lack power there); implement on all optionable stocks instead.
- [definition/entry] Monthly change in implied vol (An et al. 2013): stocks whose ATM call IV rose most over the past month have high future returns, put side opposite; decile spread ~1%/month (~6%+ unlevered CAGR holding one month); 1996-2011, 1,000-2,300 stocks.

### p.62 (actionable)
- [definition/entry] Put-call implied-vol deviation VS(t,s) = sum_j w_j(t,s) [IV_call_j - IV_put_j] with open-interest-average weights; long top quintile VS / short bottom, hold a week: ~12.4% unlevered CAGR (Cremers-Weinbaum 2010, 1996-2005) — rising VS = option traders bullish.
- [exception/entry] VS predictive power decayed to 3.7% CAGR in the sample's last three years.

### p.63 (actionable)
- [definition/entry] Volatility smirk/skew = OTM put IV - ATM call IV (Zhang-Zhao-Xing 2008): top-quintile-skew stocks underperform bottom quintile by 16bp/week, so short-high/long-low weekly earns ~4.2% unlevered CAGR; informed bears buy OTM puts, ATM calls are the liquid benchmark.
- [parameter/entry] Skew construction details: OTM put moneyness 0.8-0.95 (pick closest to 0.95), ATM call 0.95-1.05 (closest to 1), tenor 10-60 days, weekly skew averaged Tuesday-close to Tuesday-close.
- [definition/entry] Daily change in implied market vol (Chang 2009): stocks with high loading on daily VIX changes have low future returns because they hedge market risk and are bid up; monthly long lowest-quintile loading / short highest ≈ 3.6% unlevered CAGR (1996-2007).

### p.64 (actionable)
- [definition/entry] Short interest ratio SIR = shares borrowed to short / shares outstanding; SPX daily decile sort 2007-2013: low-SIR long / high-SIR short loses, opposite earns 2.2% — on SIR, the most-shorted stocks actually outperform.
- [parameter/entry] Days-to-cover DTC = shares borrowed / 20-day average volume: DTC long-short yields 5.8% CAGR, Sharpe 1.1 with the expected negative loading (short sellers right); power weakening and the sign reportedly flipped since 2012.

### p.65 (actionable)
- [definition/entry] Liquidity premium (Ibbotson 2014): less liquid stocks earn more; liquidity = 12-month volume / shares outstanding; top-3500-cap universe, long least-liquid quartile / short most-liquid, annual rebalance for cost control: 7.27% CAGR 1972-2013.
- [exception/entry] Chan's daily SPX variant (21-day average volume / latest shares outstanding, 50 least vs 50 most liquid): illiquid-long loses; the sign flips — long liquid / short illiquid earns 8.4% CAGR 2007-2013, opposite Ibbotson's large-universe result.
- [figure/analysis] Fig 2.3 (p.65): Liquidity factor on SPX component stocks — equity curve climbing to ~0.8 over 2007-2014.

### p.66 (actionable)
- [definition/analysis] Statistical factors are hidden factors extracted purely from the returns covariance matrix: PCA diagonalization gives eigenvectors as factor loadings (ordered by eigenvalue, orthogonal components, descending variances), and regression on those loadings recovers the factor time series.
- [analysis/entry] Predictive PCA-factor model on SPX stocks: CAGR 15.6%, Sharpe 1.4 (2007-2013) — positive returns even on large caps, unlike most fundamental/options factors.
- [analysis/entry] Statistical factors suit short horizons (fundamentals frozen intraday) and markets without useful fundamentals, e.g., FX.

### p.67 (actionable)
- [figure/analysis] Fig 2.4 (p.67): Statistical factor on SPX — out-of-sample cumulative returns rising to ~1.4 over 2008-2014.

### p.68 (actionable)
- [process/entry] Example 2.5 setup: pca() on 252-day lookback of SPX daily returns with numFactors = 5 (both optimizable), dropping stocks with any NaN in the window; the first eigenvector is all-positive — the top statistical factor is the market itself (no negative-beta SPX stocks).
- [process/validation] Look-ahead guard: regress future returns only through the second-to-last trainset day, then predict t+1 from day-t factors that were excluded from the fit.

### p.69 (actionable)
- [process/entry] Daily signal: sort predicted next-day returns; long $1 each of the top 50 and short $1 each of the bottom 50 (topN = 50 is another in-sample parameter); OOS CAGR 15.6% (StatisticalFactors_predictive.m).

### p.70 (actionable)
- [rule/entry] Combine many factors in one regression only if not collinear; standard cure is stepwise removal guided by AIC/BIC.
- [principle/entry] Ranking stocks by a loading and trading the quantiles often beats trading regression-predicted returns because outliers ("high-leverage points") distort coefficients — the rank method is immune, exactly why Spearman beats Pearson correlation on outlier-laden series.
- [process/entry] Multisort: sort by one loading at a time, keep top/bottom quantiles, re-sort within by the next loading; start with the strongest predictor; the order matters and must be learned on the trainset only.

### p.71 (actionable)
- [exception/entry] Factor signs depend on the universe and industry: liquidity is negative for the top-3500 stocks (Ibbotson) but positive for SPX (Chan); consider group-wise sorting (market cap, industry, growth/value) so the book is neutral to each grouping factor's risk.
- [setup/entry] Turnkey factor sites: magicformulainvesting.com (Greenblatt two-factor), Factorwave.com (Sinclair's options-derived factors).

### p.72 (actionable)
- [analysis/entry] Chapter summary: factor premia persist (undiversifiable risk, high capacity, slow-changing factors) but decay as perceived risk falls (SMB, call-put IV deviation, daily market-IV change, DTC); log(ROE)/log(BM) and implied moments return ~0 on large caps.
- [rule/entry] Non-large-cap factor results deserve skepticism for higher transaction costs; exceptions that stay alive on large caps: liquidity factor and rolling recomputed statistical factors.

### p.73 (actionable)
- [process/validation] Exercises 2.1-2.8: rolling 252-day trainset, add a 252-day UMD factor, monthly/quarterly horizons, per-quarter factor values, measure net exposure and hedge it (expect ~0% CAGR SPY-hedged, 20% for ROE-only), locate Chattopadhyay's 4.3% table entry.

### p.74 (actionable)
- [process/entry] Exercises 2.9-2.12: replicate 8.4% liquidity factor with free Quandl shares-outstanding data; run PCA factors on intraday FX (ratedata.gaincapital.com); optimize numFactors/lookback; size positions proportional to predicted return.
- [definition/analysis] Endnotes: multiple regression = many predictors, one response; multivariate regression = many responses (equivalently many separate multiple regressions); Chattopadhyay universe also required price above $1 and out of the bottom 5th percentile of prices; dropping non-positive ROE/BM to NaN is standard (Brown et al. 2007).

### p.75 (actionable)
- [analysis/entry] Time-series techniques (ARIMA, VAR, VEC, Kalman) matter most where fundamental intuition fails short-term prediction — currencies (Lyons: textbook models explain essentially zero of monthly FX changes) and bitcoins.
- [setup/operations] Examples use MATLAB Econometrics Toolbox; R users find analogs in the forecast, vars, and dlm packages.

### p.76 (actionable)
- [definition/analysis] AR(1): Y(t) - mu = phi(Y(t-1) - mu) + eps; weakly stationary (constant mean and variance) iff |phi| < 1, hence mean reverting; |phi| > 1 trends; phi = 1 is a random walk.
- [analysis/entry] AUD.USD 1-minute midprices Jul 2007-Aug 2015: phi = 0.99997 (SE 0.00001) — technically weakly stationary, practically a near random walk; estimate with arima/estimate (MLE).
- [rule/microstructure] Fit on midprices, not trade prices — bid-ask bounce fabricates phantom mean reversion that cannot be traded.

### p.77 (actionable)
- [process/entry] AR(p) is multiple regression on p lagged prices; pick p by exhaustive search minimizing BIC (negative log-likelihood plus a penalty proportional to parameter count) using aicbic over p = 1..60.
- [parameter/entry] AUD.USD 1-min midprices: BIC-optimal p = 10; coefficients then estimated by estimate() (buildARp_AUDUSD.m).

### p.78 (actionable)
- [table/entry] Table 3.1 AR(10) coefficients for AUD.USD: mu = 1.37e-6, phi1 = 0.993434, remaining phis small alternating signs (phi5 = 0.0066, phi10 = 0.0041) with tight standard errors.
- [process/entry] Trading rule: forecast one bar ahead with forecast(fit, 1, 'Y0', most recent p prices); go long when predicted price exceeds current, short when below.

### p.79 (actionable)
- [figure/analysis] Fig 3.1 (p.78): AR(10) strategy on AUD.USD — cumulative returns ~1.6x from Aug 2014 to Aug 2015.
- [exception/microstructure] The 158% annualized OOS return assumes fills at midprice — requires a low-latency execution program managing limit orders; market orders would destroy it.

### p.80 (actionable)
- [definition/analysis] ARMA(p, q) adds q lagged innovation terms to AR(p), often cutting needed lags; fit by nested BIC search over the (p, q) grid with p+q as the complexity penalty (reshape LOGL/PQ matrices to vectors for aicbic).

### p.81 (actionable)
- [analysis/entry] AUD.USD optimum is ARMA(2, 5): phi1 = 0.649 (clearly < 1, strong mean reversion) — yet OOS annualized return falls from 158% to 60%; the moving-average complexity did not pay here (buildARMA_AUDUSD.m).

### p.82 (actionable)
- [figure/analysis] Fig 3.2 (p.82): ARMA(2,5) on AUD.USD — smoother but weaker cumulative returns (~0.7) over the same out-of-sample year.
- [definition/analysis] ARIMA(p,1,q) on (log) prices equals ARMA(p,q) on (log) returns/differences; modeling returns directly never reduced lags in the author's tests (AUD.USD log: p = 1, q = 9).

### p.83 (actionable)
- [definition/analysis] An ARMA in Y is more flexible than one in delta-Y (delta-Y models cannot include Y levels; Y models can express both); needing both deltas and levels calls for VEC(p); ARMA-in-delta converts to ARMA-in-levels but not vice versa.
- [definition/analysis] VAR(p) generalizes AR(p) to m series via m×m autoregressive matrices; noises are contemporaneously cross-correlated but serially uncorrelated; suited to correlated instruments like an industry group (AAPL, EMC, HPQ, NTAP, SNDK; CRSP midprices 2007-2013).

### p.84 (actionable)
- [process/entry] VAR lag selection: p = 1 minimizes BIC for the hardware group (typical); fit with vgxset/vgxvarx (Table 3.3 constant offsets, coefficient matrix, noise covariance), predict with vgxpred one step ahead.

### p.85 (actionable)
- [definition/entry] Sector-neutral dollar weights wi = (ri - mean(r)) / sum_j |rj - mean(r)|, gross market value $1 — position sizes proportional to predicted return minus group mean; OOS 2013: 48% annualized, Sharpe 0.9.
- [definition/analysis] VEC(q), with q = p - 1, rewrites VAR(p) as delta-Y(t) = M + C Y(t-1) + sum Ai delta-Y(t-i) + eps; C is the error-correction matrix — the natural bridge to cointegration thinking.

### p.86 (actionable)
- [figure/analysis] Fig 3.3 (p.86): VAR(1) trading strategy on computer hardware stocks — cumulative ~0.55 across 2013.
- [analysis/entry] vartovec exposes C (Table 3.4): all diagonal entries negative except NTAP — those stocks are serially mean reverting (weakly); cointegration would show as a significantly negative Johansen eigenvalue, but VEC predicts fine without it (some stocks trend, others revert).

### p.87 (actionable)
- [rule/operations] VAR on the full SPX universe needs exceptionally large memory; log prices often behave better and connect to continuous-time VAR/VEC.
- [definition/analysis] State space models introduce hidden states x: state transition x(t) = A(t)x(t-1) + B(t)u(t) (eq 3.6) and measurement y(t) = C(t)x(t) + D(t)eps(t) (eq 3.7), with u, eps Gaussian white noises; linear case = Kalman filter.

### p.88 (actionable)
- [definition/analysis] Kalman moving-average model: treat the MA as a hidden variable with x(t) = x(t-1) + B u(t) (A = identity) and y(t) = x(t) + D eps(t); B and D are unknown time-invariant covariance parameters estimated by MLE on training data (NaN placeholders in ssm()).
- [setup/entry] Assume one hidden MA per stock with diagonal B and D (no cross-correlations of noises) — five stocks, five states; relaxing this multiplies parameters and overfitting risk.

### p.89 (actionable)
- [process/entry] ssm(A,B,C,D) + estimate() with randn initial params (50 unknowns/bar) yields Table 3.5: B diag (-3.74, 0.34, -0.73, -0.67, -1.00), D diag (-0.0000454, -0.08, 0.22, 0.19, -0.15); diagonal signs are immaterial by noise symmetry; consider log prices for more plausible Gaussianity.
- [exception/validation] Freeing cross-correlations of state/measurement noises vastly increases estimation time and overfitting danger.

### p.90 (actionable)
- [process/entry] filter(model, y) returns filtered states x(t) — the "moving average" tracking prices within ~0.1% — and output(t).ForecastedObs gives next-bar predictions; predicted returns then feed the same sector-neutral allocation as the VAR model.
- [exception/validation] Despite estimating only noise variances, the Kalman MA strategy overfits badly: strong trainset (Fig 3.4), near-zero testset (Fig 3.5).
- [analysis/entry] Other Kalman uses: estimate recent-trend slope for momentum prediction; estimate hidden states directly (filtering's original meaning); related filters: Hodrick-Prescott, wavelet.

### p.91 (actionable)
- [figure/analysis] Fig 3.4 (p.91): Kalman MA strategy in-sample 2007-2010 on hardware stocks — cumulative returns ~2.5x.
- [figure/analysis] Fig 3.5 (p.91): Same strategy out-of-sample 2011-2014 — oscillates around zero between -0.15 and +0.25.

### p.92 (actionable)
- [process/entry] Kalman hedge-ratio model (EWA-EWC pairs): y = EWC, C(t) = [EWA(t), 1] time-varying, hidden state x = [hedge ratio, offset]' evolving as a random walk (eqs 3.10-3.11); B = NaN(2) unconstrained, D = NaN; trainset Apr 26, 2006-Apr 9, 2012; D-hat = -0.08.

### p.93 (actionable)
- [table/analysis] Estimated B gives state-noise covariance [[0.00055, -0.011], [-0.011, 0.27]] — cross-correlated, unlike Chan 2013's assumed independent variances of 0.0001 each; measurement noise D^2 = 0.0059 vs the arbitrarily assumed 0.001.
- [figure/analysis] Fig 3.6 (p.93): Kalman slope estimate between EWC and EWA — starts far from Chan 2013's values, wanders ~0.2-1.6, converges near 0.8.

### p.94 (actionable)
- [figure/analysis] Fig 3.7 (p.94): Kalman offset estimate between EWC and EWA — drifts from ~0 to ~25, settling near 10.
- [process/entry] Entry/exit rule: forecast error e = y - yF; long EWC (short EWA) when e < -sqrt(ForecastedObsCov), i.e., price below forecast by more than one forecast standard deviation; exit when e > -sqrt(ymse); symmetric shorts for e > sqrt(ymse) (SSM_beta_EWA_EWC.m).

### p.95 (actionable)
- [figure/analysis] Fig 3.8 (p.95): EWC-EWA Kalman strategy in-sample 2006-2011 — cumulative ~0.5, but flattening late in the trainset.
- [figure/analysis] Fig 3.9 (p.95): Out-of-sample Apr 2011-Apr 2012 — drifts down to about -0.03.

### p.96 (actionable)
- [exception/validation] Late-trainset flattening could be regime change (EWA/EWC losing cointegration) or, more likely, overfitting of the noise covariance matrix B.
- [principle/validation] State-space overfitting is the central hazard: constrain the model (lags = 1 for ARMA/VAR, diagonal noise covariances for SSM) and train on large datasets — pointing at intraday applications.

### p.97 (actionable)
- [process/validation] Exercises 3.1-3.8: prove |phi| < 1 from stationarity; re-backtest the AR strategy with market orders (bid/ask data) to see the midprice illusion; verify ARIMA log-price/log-return coefficient equivalence (p=1, q=9); VAR on EWA/EWC; map the Kalman MA to an equivalent EMA N; diagonal-B Kalman on EWC/EWA should reproduce Chan 2013's CAGR 26.2% and Sharpe 2.4; log-price VAR/VEC; Kalman-slope momentum backtest.
- [definition/analysis] Endnote: strictly stationary = all distributional behavior invariant to time shifts; weakly stationary = only constant mean and variance (plus covariance for multivariate series).

### p.98 (skipped: no text layer)

### p.99 (actionable)
- [principle/validation] Standard quant workflow is hypothesis-driven (physicist style): hunch about an inefficiency, build the strategy, confirm with data; AI/ML instead mines data without preconceived theory — derided because financial data are limited and non-stationary, so mined rules routinely fail out-of-sample.
- [exception/psychology] Machine-learned rules offer no diagnostic insight when they stop working, unlike handcrafted models whose failure can be understood and remedied.

### p.100 (actionable)
- [analysis/psychology] AI still earns its place: Renaissance's most profitable strategy reportedly had no rational financial justification (which is why it wasn't arbitraged away), and AI is the pragmatic tool when handed indicators you have no intuition about.
- [definition/analysis] Model taxonomy: stepwise regression, regression/classification trees, SVM, HMM are (piecewise) linear; neural nets are nonlinear; trees/NN/stepwise predict continuous responses; classification trees/SVM discrete; all supervised except HMM (unsupervised, hidden classes).

### p.101 (actionable)
- [checklist/validation] Four overfitting reducers: cross validation (train on subsets, keep best out-of-sample performer), bagging (resample rows with replacement, average predictions), random subspace (resample predictors), random forest (bagging + subspace hybrid for trees); plus boosting, which refits on past errors — all aim to make weak learners generalize.
- [setup/entry] Running example throughout: predict SPY next-day return from past 1/2/5/20-day returns; AI techniques improve with more predictors, and fundamental variables outnumber uncorrelated technical ones.

### p.102 (actionable)
- [process/entry] Stepwise regression = linear regression plus automatic feature selection; throw "everything but the kitchen sink" at the algorithm; benchmark first with fitlm on all four return predictors, holding the second half of data as testset.

### p.103 (actionable)
- [analysis/validation] Benchmark result: full 4-predictor model in-sample CAGR 34.3% Sharpe 1.4, but test-set CAGR 0.4% Sharpe 0.1 — no better than random, the bar stepwise regression must beat.
- [definition/entry] stepwiselm: begin from the single best predictor (sum of squared errors default; AIC/BIC alternatives), greedily add predictors while fit improves, then try removing them while fit improves; 'Upper','linear' forbids interaction terms.

### p.104 (actionable)
- [analysis/entry] Stepwise keeps only ret2: in-sample improves to CAGR 43.5% Sharpe 1.6, and out-of-sample jumps to CAGR 10.6% Sharpe 0.7 (significance threshold ~ Sharpe 1); gains concentrate in 2009-2011 — daily retraining with expanding trainset is the fix to try.
- [process/entry] Two ways to exploit predicted magnitude instead of just its sign: trade only when |prediction| exceeds a threshold, or size positions proportional to prediction.
- [figure/analysis] Fig 4.1 (p.104): Out-of-sample performance of stepwise regression on SPY — cumulative returns rising to ~0.7, with most of the gain concentrated in 2009-2011.

### p.105 (actionable)
- [analysis/psychology] The selected ret2 coefficient is negative — future 1-day return reverts from the past two-day return; use machine-learned output to sharpen your own market understanding.

### p.106 (actionable)
- [definition/entry] Regression tree: pick the best predictor, split data by an inequality (e.g., ret2 < 1.5%), recurse on child nodes; split criterion minimizes child-node response variance (= MSE, since a node's prediction is the node average); the same predictor may be reused at every node.
- [checklist/entry] Stopping conditions: no variance reduction vs parent; parent below MinParentSize; any split would leave a child below MinLeafSize; MaxNumSplits reached; fitrtree with MinLeafSize = 100 keeps leaves big enough to resist overfitting.
- [figure/analysis] Fig 4.2 (p.106): Regression tree on SPY — diagram of inequality splits on x1/x2/x3 (e.g., x2 < 0.015314) with each leaf labeled by its average expected response.

### p.107 (actionable)
- [process/entry] Leaves encode tradable rules with their average response: long rule ret2 < 1.53% AND ret1 < -1.39% (leaf value 0.0047), short rule ret2 >= 1.53% (leaf -0.0045); both mean-reverting; in-sample CAGR 28.8% Sharpe 1.5, test CAGR 3.9% Sharpe 0.5.
- [figure/analysis] Fig 4.3 (p.107): Trading model based on regression tree — test-set equity from the extreme-leaf rules, going flat after early 2012.

### p.108 (actionable)
- [exception/validation] Using every leaf via predict() inflates in-sample CAGR to 73% but flips test CAGR to -7.2% — the case for ensemble techniques that tame full-tree prediction.
- [definition/validation] Cross validation: partition the training set into K roughly equal folds; train model i on all folds except i, test on fold i; pick the model with the best cross-validation accuracy.
- [figure/analysis] Fig 4.4 (p.108): Leaving out a subset of the training set for cross-validation test — the original trainset is divided into K blocks; block i is the test set for the model trained on the rest.

### p.109 (actionable)
- [process/validation] fitrtree('CrossVal','On','KFold',5) then kfoldLoss picks the minimum-MSE tree: test CAGR 0.6% Sharpe 0.11 — better than the un-CV'd full tree, worse than the two extreme leaves; different random seeds yield different trees.
- [parameter/validation] K = 5 not the default 10 because this trainset is small by ML standards (fold errors get noisy); K = 2 leaves too few candidate models.

### p.110 (actionable)
- [definition/validation] Bagging (bootstrap aggregating): draw K replicas of size N with replacement (repeats = in-bag, missing = out-of-bag); train a regression tree per bag, score it on its out-of-bag observations, but average ALL trees' predictions; TreeBagger(5, X, Y, 'Method','regression','MinLeaf',100).
- [figure/analysis] Fig 4.5 (p.110): Bagging with K bags — K size-N resampled trainsets drawn from the original N observations; samples omitted from a bag form that bag's out-of-bag test set.

### p.111 (actionable)
- [analysis/validation] Bagged-tree test performance: CAGR 7.2%, Sharpe 0.5 — clearly better than cross validation; paradoxically, raising K degrades OOS because a huge ensemble average converges to the single-trainset answer.
- [figure/analysis] Fig 4.6 (p.111): Regression tree with bagging (K = 5) — cumulative returns ~0.5 over 2010-2014.

### p.112 (actionable)
- [definition/validation] Random subspace: instead of resampling rows, randomly sample predictors (chosen ones get decreasing selection probability) per model, then average the weak learners — an "ensemble" method; MATLAB's fitensemble 'Subspace' supports classification only.
- [definition/validation] Random forest = bagging + per-node predictor subsampling; TreeBagger's NumPredictorsToSample defaults to 1/3 of predictors; setting 'all' collapses it toward plain bagging and drops test CAGR from 7.2% to 1.5% (Sharpe 0.5 to 0.2).

### p.113 (actionable)
- [definition/validation] Boosting (LSBoost = Friedman's gradient descent): iteratively fit a tree to the residuals (actual minus predicted responses) of the previous iteration, M trees total, take the last tree's output as the prediction; fitensemble(..., 'LSBoost', M, 'Tree').

### p.114 (actionable)
- [figure/analysis] Fig 4.7 (p.113): Boosting iterations vs Sharpe — trainset Sharpe climbs toward 7-8 by 6000 iterations while testset Sharpe stays near zero and insignificant; cross-validating the best tree at each iteration actually worsens performance.
- [exception/validation] Unlike CV and bagging, boosting does not cure overfitting despite theoretical arguments that it shouldn't overfit.

### p.115 (actionable)
- [definition/entry] Classification tree: split criterion is Gini's Diversity Index 1 - p+^2 - p-^2 (0 = pure node); pick the predictor minimizing the summed GDIs of child nodes; node prediction = majority class; fitctree on response (retFut1 >= 0) with MinLeafSize 100 and 5-fold CV.
- [analysis/entry] CV classification tree test results: CAGR 4.8% Sharpe 0.4 — beats the CV regression tree, loses to the random-forest regression tree; adding special high-positive/negative return classes didn't help.
- [figure/analysis] Fig 4.8 (p.115): Support vector machine illustrated — pluses and minuses split by a separating hyperplane; the support vectors on each side bound the maximized margin.

### p.116 (actionable)
- [definition/entry] SVM: find the hyperplane in predictor space separating classes with the largest margin; nearest points on each side are the support vectors; when classes overlap, maximize margin while penalizing misclassified points; fitcsvm with 5-fold CV.
- [analysis/entry] Linear SVM test results: CAGR 13.3% Sharpe 0.8, no late-period decay — the best classifier here; explanation: a genuine linear model overfits less than piecewise-linear trees (and even underperforms in-sample for the same reason).
- [analysis/entry] Kernel experiments: polynomial kernel and 'auto' kernel scale didn't improve; Gaussian radial basis slightly better; kernels map data to higher dimensions where a hyperplane separates classes — flexibility that opens overfitting room.

### p.117 (actionable)
- [figure/analysis] Fig 4.9 (p.117): Cross-validated SVM on SPY test set — steady cumulative climb to ~0.7 over 2010-2014.
- [definition/analysis] HMM motivation: "bull/bear", "mean-reverting/trending", "risk-on/risk-off" are unobservable regimes — classification with hidden classes is unsupervised learning's domain.

### p.118 (actionable)
- [definition/entry] HMM machinery: transition matrix T rows sum to 1 (example T = [[0.60, 0.40], [0.75, 0.25]]: bull stays bull with P=0.60) plus emission matrix E giving each state's probabilities of observable up/down days (example E = [[0.19, 0.81], [0.97, 0.03]]: bear emits down days 97%).

### p.119 (actionable)
- [figure/analysis] Fig 4.10 (p.119): Hidden-state transition probabilities — Bull self-loops 0.60, Bull-to-Bear 0.40, Bear-to-Bull 0.75, Bear self-loop 0.25.
- [process/entry] Train T and E (plus optional emission priors) by maximizing emission log-likelihood with EM: MATLAB's hmmtrain often returns singular solutions, so use Bayes Net Toolbox's learn_params_dbn_em; run ~10 restarts from random initializations and keep the highest-likelihood model.
- [analysis/validation] HMM is just a heavier time-series model — more parameters, more data-snooping scope; state labels (bull, fear, risk-on) are pure conventions the algorithm cannot distinguish.

### p.120 (actionable)
- [process/entry] Prediction: hmmdecode(data(1:t), T, E) gives filtered state probabilities pstates(t); pstates(t+1) = T' * pstates(t); emission probabilities pemis(t+1) = E' * T' * pstates(t); buy SPY when P(up) > P(down) (hmm_test.m).
- [analysis/entry] Results: in-sample CAGR 8.7%, test only 1% — weak; variations: re-estimate parameters after every observation, continuous Gaussian/Student-t emissions (Dueker 2006), emissions conditioned on observed predictors; hmmdecode is not online (needs full history), unlike the Kalman filter's online update.

### p.121 (actionable)
- [process/entry] hmmviterbi(data, T, E) returns the most probable hidden-state sequence — a principled answer to "bull or bear market today?".
- [analysis/psychology] Regimes and regime shifts are theoretical constructs; ultimately only expected returns matter.

### p.122 (actionable)
- [definition/entry] Feed-forward neural network = composition of linear-weighted sums and sigmoid nonlinearities S(x) = 1/(1+e^-x); neuron j computes Ij = sum_i (w_j,i x_i + w_j,0) then S(Ij); layer sizes via hiddenSizes (e.g., [2 4 3]); final output layer is linear.
- [figure/analysis] Fig 4.11 (p.122): Feed-forward network for the SPY example — inputs x1..x4 (plus constant 1) pass through S/ΣW layers (2-4-3 neurons) into a single linear output y.

### p.123 (actionable)
- [process/entry] Start with the smallest architecture, hiddenSizes = 1 (one neuron, one layer); set divideParam trainRatio 0.6 / valRatio 0.4 / testRatio 0 so training early-stops when validation error starts rising.
- [analysis/validation] Single-neuron net: in-sample CAGR 19%, out-of-sample -4%; hiddenSizes [2,2] gives IS 20% / OOS 5% but is highly seed-dependent — weight-initialization randomness lands in different local minima, so ensembling is needed.

### p.124 (actionable)
- [table/validation] Retraining 100 networks (pick lowest validation error): 1 neuron IS 29% / OOS 3.2%; more neurons/layers raise in-sample but hurt out-of-sample (2-3 neuron variants go negative OOS) — only the single-neuron single-layer network is dependable.
- [table/validation] Averaging 100 networks' predictions (bagging-like): same pattern, best OOS only 5.5% for the 3-layer/3-neuron case (fragile); even the best NN result is weak versus simpler methods on this problem.

### p.125 (actionable)
- [exception/validation] Deep learning (many layers, few nodes per layer) reportedly learns better, but only with high-dimensional inputs and abundant samples — rare in finance unless you have order-book or unstructured news/social data.

### p.126 (actionable)
- [process/entry] Aggregation trick: instead of 500 per-stock models, pool all SPX stocks into ONE model by normalizing predictors and response by recent daily return volatility (ret1N = ret1./vol1, retFut1N = retFut1./vol1) so cross-stock magnitudes are comparable; already-normalized indicators like RSI need no treatment.
- [exception/entry] Un-normalized pooling fails (WTW's +100% day vs WMT that may never see one); the exact normalization factor matters less than making all variables similar magnitude.

### p.127 (actionable)
- [analysis/entry] Cross-validated regression tree on normalized pooled SPX data (2007-2013, CRSP midprices): test CAGR 2.3%, Sharpe 0.9, strongest during the Aug 2011 debt-downgrade turmoil; the un-normalized control returns CAGR -0.7%, Sharpe -0.4.
- [figure/analysis] Fig 4.12 (p.127): Cross-validated regression tree on SPX components — modest grind to ~0.12 cumulative with a 2011 spike.

### p.128 (actionable)
- [process/entry] Stock-selection application: stepwise regression over the 27 size-independent fundamental loadings (Table 4.3, same list as Table 2.1) to discover which factors truly predict next-quarter (63-day) returns; Sharadar data via Quandl.

### p.129 (actionable)
- [table/entry] Table 4.4 — stepwise regression selects 7 significant fundamental factors: CURRENTRATIO, TBVPS, EBITDAMARGIN, GROSSMARGIN, NCFOGROWTH1YR, PS, ROA; stepwiselm (like fitlm) auto-ignores NaN-heavy rows, so only earnings-announcement days contribute.

### p.130 (actionable)
- [process/sizing] Trading the predictions: enter at next day's close when predicted 63-day return is positive (short when negative), holding 63 days; divide total P&L by the summed absolute positions (63 stacked capital units) so reported daily returns aren't silently levered 63x (smartsum dailyRet computation).
- [figure/analysis] Fig 4.13 (p.130): Stepwise regression on SPX component stocks using fundamental factors — cumulative returns reaching ~0.15 across 2011-2014.

### p.131 (actionable)
- [analysis/entry] Stepwise fundamental-factor strategy out-of-sample: CAGR 4%, Sharpe 1.1 (Fig 4.13).
- [principle/validation] Overfitting-reduction methods matter as much as the choice of weak learner; more rows and more predictors always help — SPY (~1,000 rows x 4 columns) and pooled SPX (~10,000 effective rows x 27 columns) are tiny versus ML's typical millions x hundreds; promising data directions: 1-ms level-2 quotes and unstructured news/social data; Domingos: machine learning efficacy "relies heavily on the input features".
- [rule/entry] Escalation policy for new prediction problems: start with the simplest technique (stepwise regression) and move to more complex ones (neural networks) only if simple ones fail — "in trading, complexity doesn't pay."

### p.132 (actionable)
- [process/validation] Exercises 4.1-4.8: daily retraining of the SPY stepwise model, magnitude thresholds, prediction-proportional sizing with levered-return accounting, random subspace/forest on fundamental factors with discretized response, kernel/scale tuning for SVM, online HMM decoding, per-step HMM re-estimation, bull/bear classification via HMM.

### p.133 (actionable)
- [process/validation] Exercises 4.9-4.10: compile every technical indicator you can find as predictors for the SPY and SPX problems; apply random forest to classification trees for SPY return prediction.
- [analysis/operations] Endnotes: AI strategies are black boxes by nature; downloadable code lr.m, stepwiseLR.m, rTreeBagger.m, cTree.m, svm.m, nn_feedfwd*.m, stepwiseLR_SPX.m; the aggregated SPX trainset holds ~654,583 rows but only ~10,000 are non-NaN because fundamentals update quarterly.

## Recall audit
1. Recall (Kelly & metrics): Kelly optimal leverage = mean/variance of excess returns; backtest at leverage 1 with returns = P&L/gross MV; Kelly too high in practice (SPY mean 0.05%, sd 1% -> leverage 5, but a -20% Black Monday day wipes out); Calmar = CAGR/|maxDD last 3 years|, MAR uses full history; trade Calmar >= 1. Cites p.28-30.
   - Diff vs digest: all confirmed — leverage-1 rule, 0.5% example, -20%/Black Monday, 3-year window, Calmar>=1 (p.28-30). No correction.
2. Recall (portfolio optimization): compound growth mu = F'M - F'CF/2; F* = C^-1M is both Kelly and max-Sharpe tangency; max growth = S*^2; quadprog ETF example tangency (0.45, 0.26, 0, 0, 0, 0.29), min-variance (0.38, 0, 0.60, 0, 0.01, 0). Cites p.32-36.
   - Diff vs digest: confirmed including weights and H=2C quadprog mapping (p.33-35). No correction.
3. Recall (Fama-French): Mkt-RF/SMB/HML predict SPX next-day returns; CRSP mid-quotes 2007-2013, first-half trainset, top/bottom 50; IS CAGR 242% Sharpe 3.7, OOS negative. Cites p.47-48.
   - Diff vs digest: confirmed (p.47-48); also fitlm auto-constant. No correction.
4. Recall (ROE/BM): ROE = 1 + net income/prior-quarter book; OOS two-factor CAGR 9.3% SR 1.0, ROE-only 20.2% SR 1.3; SPY-hedged ~0; quintile rank -9.2%; small caps >5%. Cites p.54-57.
   - Diff vs digest: confirmed; added detail that quintile version needs >=5 stocks with prior-day earnings announcements. No correction.
5. Recall (options factors): Implied moments Vol/Skew/Kurt from 30-day tenor, deltas ±0.5/±0.25, triple top-30% sort monthly, 9.68% unlevered 1999-2012 but ~0 on SPX; put-call parity deviation VS quintile weekly 12.4% decaying to 3.7%; smirk 16bp/week -> 4.2% weekly short-high. Cites p.58-63.
   - Diff vs digest: my recalled Kurt expression dropped PIV(-0.5) — fixed to CIV(0.25)+PIV(-0.25)-CIV(0.5)-PIV(-0.5) (p.58). 1 correction.
6. Recall (short interest & liquidity): SIR long-low/short-high loses (reverse 2.2%); DTC = shorted/20-day avg volume -> 5.8% CAGR SR 1.1, sign reversal since 2012; Ibbotson liquidity 7.27% 1972-2013 annual rebalance; Chan's daily SPX variant flips sign, long liquid 8.4%. Cites p.64-65.
   - Diff vs digest: confirmed all numbers (p.64-65). No correction.
7. Recall (statistical factors): PCA on 252-day covariance, numFactors=5, first PC all-positive = market; predictive regression per stock, long/short $1 top/bottom 50; CAGR 15.6% SR 1.4 on SPX. Cites p.66-69.
   - Diff vs digest: confirmed; look-ahead guard regresses only through second-to-last trainset day (p.68). No correction.
8. Recall (AR/ARMA): AUD.USD 1-min midprice AR(1) phi=0.99997; BIC search -> p=10; forecast>price signal, 158% OOS needing midprice execution; ARMA(2,5) phi1=0.649 but OOS drops to 60%; ARIMA(p,1,q) on log prices = ARMA on log returns, never fewer lags (p=1,q=9). Cites p.76-82.
   - Diff vs digest: confirmed all values (p.76-82). No correction.
9. Recall (Kalman pairs): EWC-EWA state = [hedge ratio, offset] random walk, C(t)=[EWA,1]; estimated noise covariance [[0.00055,-0.011],[-0.011,0.27]], D^2=0.0059; entry when forecast error exceeds one forecast std; OOS flattening blamed on regime change or B overfitting; diagonal-B variant reproduces Chan 2013 CAGR 26.2% SR 2.4. Cites p.92-97.
   - Diff vs digest: confirmed; Kalman MA hardware strategy also overfits OOS (p.90-91). No correction.
10. Recall (AI chapter): benchmark 4-predictor regression OOS 0.4%/0.1; stepwise keeps ret2 -> OOS 10.6%/0.7, negative coefficient = mean reversion; all-leaves tree OOS -7.2%; bagging K=5 OOS 7.2%/0.5; linear SVM OOS 13.3%/0.8; NN usable only at 1 neuron/1 layer; pooled SPX normalized CV tree 2.3%/0.9 vs -0.7% unnormalized; stepwise fundamentals select 7 factors, OOS 4%/1.1; "in trading, complexity doesn't pay". Cites p.102-131.
   - Diff vs digest: recalled bagging K as 10 initially — digest uses K=5 bags matching the CV fold count (p.110-111); recalled SVM test CAGR as ~13% — exact 13.3%. 2 corrections.

drift=0 after 3 corrections over 10 summaries.

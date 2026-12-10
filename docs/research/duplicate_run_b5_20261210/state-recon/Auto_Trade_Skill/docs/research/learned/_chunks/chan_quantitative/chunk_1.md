# chunk_1 pages 1-128

## Coverage
- actionable: 103 pages (13-16, 25-33, 35-55, 57-103, 105-114, 117-128)
- skipped: 25 pages (1-2, 8, 22, 24, 34, 56, 116 no text layer; 3-7 title pages/publisher blurb/copyright/dedication; 9-12 table of contents; 17-21 preface: audience, prerequisites, book organization; 23 acknowledgments; 104, 115 references only)

## Distilled notes

### p.13-16 (actionable)
- [principle/analysis] Metalabeling is Chan's key to ML in trading: predict the probability of profit of your OWN strategy's signals (a private target nobody else models) instead of public market direction, where millions of competing predictors drive signal-to-noise toward zero.
- [principle/analysis] Alpha decay has two causes — crowding (too many traders on the same strategy) and regime shifts from market-structure/macro changes; "adapt and evolve your strategies, or watch them die" because the market is nonstationary and your models shouldn't be static.
- [process/psychology] Abandoning a strategy in a prolonged drawdown is ultimately a discretionary judgment requiring market knowledge, which must be constantly absorbed from public/social sources — Chan blocks an hour daily for his Twitter feed.
- [analysis/operations] 2nd-edition additions worth using: rigorous estimates for minimum backtest length and paper-trading duration, quantification of how data snooping depresses live Sharpe, Conditional Parameter Optimization (regime-based parameter selection via ML), and Python/R code for every example.

### p.25-27 (actionable)
- [definition/analysis] Quantitative trading = buy/sell decisions made strictly by computer algorithms that the trader designed and programmed from strategies backtested against historical data.
- [definition/analysis] QT is broader than technical analysis: only quantifiable chart patterns qualify (subjective head-and-shoulders reading doesn't), while fundamentals (revenue, cash flow, debt-to-equity) and machine-parsed news are legitimate inputs — anything convertible to bits counts.
- [definition/analysis] Statistical arbitrage, the book's focus, trades the simplest instruments — stocks, futures, sometimes currencies — and needs no advanced degree; high-school-level math/stats/programming suffices.
- [principle/risk] Wealth doesn't require complex instruments, which can be ruinous (2007-08 mortgage-backed securities; Bear Stearns' demise).
- [principle/analysis] Chan's institutional lesson: sophisticated math at top banks/funds produced "losses, more losses, and losses," while the simplest quant strategies (researchable by a smart high-schooler) finally made him profitable — make everything as simple as possible, but not simpler.
- [analysis/psychology] Typical independent quants come from varied careers (traders, programmers, bankers, biochemists, an architect), many backtest in plain Excel — independence, not credentials, is the common thread.

### p.28-31 (actionable)
- [principle/psychology] Ideal independent quant profile: some prior finance/programming exposure, savings to survive losses and income gaps (strategies have intrinsic rates of return that cannot be hurried), and emotion balanced between fear and greed — thrill-seeking overconfidence is as dangerous as paralysis.
- [principle/money] Treat QT as a small business: start near $50k and scale only after consistent profitability; scaling is mostly a leverage number in your program, not a fundraising exercise.
- [parameter/money] Leverage landscape: prop-firm members have traded ~$2M intraday on $50k equity (×40); retail futures/options/FX leverage exceeds ×10 (ES: ~$12k margin controls ~$167.5k notional); overleveraging for overnight riches is dangerous.
- [process/operations] A semiautomated day ≈ 2h pre-open (download/process data, read news alerts, generate orders, send baskets, log P&L) + ~0.5h at close (exits, transmission checks, shutdown); everything in between should run on autopilot.
- [rule/psychology] Manually overriding an automated system intraday usually worsens performance, and the urge to intervene scales with free time — schedule other activities (the gym) during market hours.
- [process/operations] Full automation endpoint: zero daily manual trading steps, with alarms that alert whoever is on duty when software/connectivity breaks (autonomous-vehicle analogy; Chan's Feb 2020 Covid-selloff beach breakdown still ended the day profitable).
- [principle/operations] Operations take little time; the real ongoing workload is R&D on new strategies, which can be scheduled freely rather than on obligation.

### p.32-33 (actionable)
- [principle/operations] Trading needs no marketing: counterparties transact on price alone, so all effort goes to the product (strategy + software); a consistently profitable strategy practically markets itself, while a mediocre one can't be retained even by great salespeople.
- [analysis/operations] Time-to-market: Chan went from zero to a funded, executing strategy in ~3 months ($100k retail account) versus 3× the capital, 5× the people, and 24× the time for his failed dot-com — the pipeline is find → backtest → business setup → ATS → money management.

### p.35-38 (actionable)
- [principle/analysis] Finding ideas is the easy part — books, papers, forums, blogs, and Twitter publish complete methodologies with backtests; the scarce skill is taste: judging viability and personal fit BEFORE spending backtest time.
- [rule/validation] Academic strategies carry caveats: often too complicated, alpha-decayed by publication lag, dependent on expensive fundamental data, or profitable only in illiquid small caps where real fills betray the backtest.
- [table/analysis] Table 2.1 (p.36) sources of trading ideas: academic (SSRN, NBER, HBS research, Columbia IEOR seminars, Quantpedia aggregator), blogs/podcasts (Think Newfound, Mutiny Fund, Chat with Traders, Eran Raviv, Godot Finance, Moontower, epchan.blogspot.com), forums (Elite Trader, Wealth-Lab), Twitter (@bennpeifert, @choffstein, @Quantocracy, @mikeharrisNY, @sinclaireuan, @chanep), SFO magazine.
- [rule/validation] Most ready-made public strategies fail careful backtesting (short shelf life, narrow stock classes, missing transaction costs) — the trick is systematic variation: shortening the holding period and moving entry/exit times turned one Wealth-Lab suggestion into a main profit center.
- [principle/analysis] Reciprocity beats secrecy: blogging one idea returns many reader ideas and free bug-checking — a reader's failed backtest killed a professor's seasonal strategy before Chan lost money, and independently confirmed Chan's own backtest; the proprietary part is your variations, never the vanilla version.
- [principle/analysis] Independence improves idea flow versus institutional secrecy (a Millennium trader ripped a published paper from his programmer's hands): small allocations don't threaten anyone's capacity, so people share freely.

### p.39-41 (actionable)
- [condition/entry] Fit strategy to working hours: part-timers should trade overnight-holding strategies or fully automate; Chan's own progression was once-daily ETF limit orders → pre-open + pre-close ordering → full intraday automation.
- [condition/entry] Fit strategy to programming skill: VB/Java/C#/C++ ability opens high-frequency and large-universe strategies; otherwise once-a-day, few-instrument strategies run fine in Excel with broker macros (or hire a contractor).
- [condition/money] Capital floor: don't start under $50k; $100k divides low- from high-capital regimes; capital dictates instruments (futures/FX/options for leverage), account type, and intraday-vs-overnight (Regulation T: ×4 intraday vs ×2 overnight — overnight portfolios need double the capital).
- [definition/sizing] Dollar-neutral portfolio = long market value equals short market value; market-neutral = portfolio beta vs a market index ≈ 0; both consume twice the capital/leverage of directional books — hedging cuts risk and return proportionally.
- [parameter/money] Portfolio margin (e.g., IBKR) is risk-based: long-only risky small caps may require ~50% overnight margin while dollar-neutral large-cap portfolios need ~20%; typically requires NAV ≥ $100k, which then holds $250k long + $250k short.
- [condition/analysis] Capital caps data budgets: no real-time feed for large universes, no expensive high-frequency or survivorship-bias-free history, no Bloomberg-grade news, no historical fundamentals — each exclusion eliminates whole strategy families.
- [rule/validation] Corner-cutting can be safe when limitations are known: Chan backtested on survivorship-biased Yahoo data for 2+ years, and a $1M-account trader still does so profitably — with intraday strategies; bias hurts long-horizon value strategies most; pay Sharadar's small fee for bias-free data when possible.

### p.42 (actionable)
- [table/analysis] Table 2.2 (p.42) capital-availability matrix: low capital → prop membership, futures/FX/options, intraday only, directional, small stock universe, daily survivorship-biased data, low-coverage/delayed news, no historical fundamentals; high capital → retail account, all instruments, overnight OK, market-neutral OK, large universe, bias-free high-frequency data, real-time news, bias-free fundamental/news history.
- [rule/risk] Futures contract size is a risk, not just leverage: ES's $12k minimum margin controls ~$167.5k notional, so a ≥10% S&P day (multiple occurrences Feb-Apr 2020) wipes a minimum-margin account — trade the micro E-mini (MES) at 1/10th size instead.

### p.43-44 (actionable)
- [condition/sizing] Goal sets holding period: regular monthly income requires short holding periods (or staggered sub-portfolios launched monthly and held a year); even month-long holds fluctuate too much per month unless diversified across hundreds of names.
- [principle/sizing] Buy-and-hold is mathematically NOT optimal for long-term growth: with sufficient leverage available, the maximum-growth strategy is the maximum-Sharpe-ratio strategy — prefer the short-hold, small-return, high-Sharpe book even for capital-gains goals (barring taxes and margin limits).

### p.44-45 (actionable)
- [definition/analysis] Benchmark depends on strategy type: 10%/yr is unimpressive for a long-only book (an index fund matches it) but good for a long-short dollar-neutral book whose benchmark is the ~0% three-month T-bill; long-only benchmark = the traded securities' own index (Russell 2000 for small caps, gold spot for gold futures).
- [definition/analysis] Information ratio = average excess return ÷ standard deviation of excess return, with excess = portfolio − benchmark; Sharpe ratio is the special case using the risk-free benchmark for dollar-neutral strategies; most traders quote Sharpe even for directional books because everyone agrees on the risk-free rate while index choice is arbitrary.
- [rule/psychology] SAC's then-head of risk management dismissed Sharpe in favor of raw returns — wrong: a higher Sharpe permits higher leverage, and it is the leveraged return that matters in the end, not nominal return.

### p.46 (actionable)
- [rule/analysis] Pre-backtest Sharpe probes: strategies trading only a few times a year rarely have high Sharpe (side strategy material, not main profit center); deep (>10%) or lengthy (≥4 months) drawdowns presage low Sharpe.
- [definition/risk] Any peak-to-trough dip in the equity curve (cumulative P&L assuming no redemptions/infusions) is a drawdown.

### p.47 (actionable)
- [figure/risk] Fig 2.1 (p.47): Drawdown, maximum drawdown, and maximum drawdown duration — an equity curve (2000-2003) annotating one drawdown, the global maximum drawdown, and the longest recovery window.
- [parameter/analysis] Sharpe rule of thumb: annualized SR < 1 → unsuitable standalone; profitable almost every month → SR typically > 2; profitable almost every day → SR usually > 3.
- [definition/risk] Drawdown(t) = current equity − global equity maximum on/before t; maximum drawdown = global max minus the LATER global min (time order matters); the global max is the high watermark; max drawdown duration = longest loss-recovery time.

### p.48 (actionable)
- [parameter/risk] Quote drawdowns in % of high-watermark equity; max DD and max DD duration typically occur over different periods (Fig 2.1 reading: duration ≈20 months, Feb 2001-Oct 2002; max DD ≈$1.8×10⁴, from $2.3×10⁴ to $0.5×10⁴).
- [rule/psychology] Pre-commit a drawdown tolerance (e.g., 20% & 3 months vs 10% & 1 month) and compare it to the candidate strategy's backtest — drawdowns are the most gut-wrenching experience in trading at any scale.

### p.48-50 (actionable)
- [definition/microstructure] Transaction cost = commission + liquidity cost (bid-ask spread paid when taking) + opportunity cost (unfilled limit orders) + market impact (your own flow moves price — even displaying a large bid can) + slippage (trigger price vs execution price from transmission delay; a cost on average — if it averages a gain, deliberately delay orders a few seconds).
- [parameter/microstructure] One-way cost estimate = half the average bid-ask spread + commission (for order sizes near top-of-book size): S&P 500 stocks ≈ 5bp per side → 10bp round trip; ES futures ≈ 1bp.
- [rule/validation] If a published backtest doesn't state that costs were included, assume results are before transaction costs.
- [analysis/microstructure] Cost-sensitivity demo: 5-minute Bollinger-band mean reversion on ES (fade beyond ±2 moving standard deviations, exit back inside 1) posts Sharpe ≈ 3 gross but ≈ −3 after just 1bp per side — intraday mean reversion lives or dies on costs.

### p.50-52 (actionable)
- [definition/validation] Survivorship bias: a price database missing stocks removed by bankruptcy/delisting/merger/acquisition (same term for dead funds); it inflates backtests, worst for value strategies that buy "cheap" names — some were cheap because the companies were dying; demand survivorship-bias-free ("point-in-time") data or be skeptical.
- [rule/validation] Weight recent years most: early backtest years are flattered by fewer competitors, wider historical spreads, more missing (dead) stocks, and regime shifts (decimalization, repeal of the short-sale rule, subprime crisis) — more data is more robust ONLY under stationarity, and financial series are famously nonstationary.
- [rule/validation] Data-snooping bias: optimizing many parameters (a 100-parameter model will look fantastic historically) fits transient accidents; even 1-2 parameters suffer from repeated tuning; the more rules and parameters, the worse — simple models stand the test of time.

### p.52-53 (actionable)
- [condition/validation] AI/ML works in trading only under three properties: (1) nonreflexive targets that don't change when successfully predicted (earnings surprises, nonfarm-payroll surprises — unlike returns, which react to their own prediction); (2) numerous, meaningful, scrubbed features (restated financials embed look-ahead bias vs point-in-time financials); (3) private targets — metalabeling whether your own signals will profit — instead of public returns where you'd compete with the world's best ML.
- [analysis/validation] AI's structural handicap in markets: overfitting safeguards work with billions of independent consumer/credit records but fail on finance's limited independent data (tick data is serially correlated) — Chan's many-parameter models always aced backtests and failed live.

### p.54-55 (actionable)
- [definition/analysis] Capacity = the capital a strategy can absorb before returns degrade; retail traders should hunt LOW-capacity niches institutions can't use — hyper-frequent trading, few names per day, rare seasonal commodity trades — precisely because they remain un-arbitraged.
- [checklist/entry] Chapter 2 screen before any deep backtest: beats its benchmark? high enough Sharpe? shallow/short drawdowns? survivorship bias in the data? performance decaying in recent years? low-capacity niche shielding it from institutions? plus personal fit — babysitting time, programming skill, capital, income-vs-growth goal.

### p.57 (actionable)
- [principle/validation] Re-backtest even fully published strategies: replication proves you understood the spec exactly, catches the original's errors (scientific due diligence), and unlocks variation experiments that become your own edge.

### p.58-59 (actionable)
- [analysis/operations] Excel: WYSIWYG backtesting — data columns visibly date-aligned, look-ahead bias nearly impossible (unless macros), and the same spreadsheet can double as the live order generator; limited to simple models, which are often the best anyway.
- [analysis/operations] MATLAB: still the most productive language for quants per Chan (easier and faster than Python, vendor support, ideal for 1,500-symbol portfolios, built-in PCA and advanced stats, ~$50 toolboxes, Trading Toolbox or undocumentedmatlab.com for live trading; home license ≈ Microsoft Office price).

### p.60-63 (actionable)
- [analysis/operations] Python: de facto standard (numpy/pandas, scikit-learn, plotly, seaborn) but version conflicts break production systems, it is slow (Aruoba et al. 2018), support is crowd-sourced, IDEs trail MATLAB, and statsmodels lags R's econometrics packages.
- [analysis/operations] R: strongest for classical statistics/econometrics (academic implementations — copulas, GARCH), weaker on ML packages; Chan's rule — don't use ML to CREATE new strategies, only to improve existing ones.
- [process/operations] Example 3.1 (pp.59-63): the same Yahoo Finance downloader implemented in MATLAB, Python (pandas_datareader), and R (tidyverse/quantmod) — trivial data retrieval is every backtest's first dependency.

### p.64-65 (actionable)
- [analysis/operations] QuantConnect: C#/Python web platform; LEAN engine models trade fills, slippage, margin, transaction costs, and bid-ask spread; ~400TB of financial/alternative data; 7 asset classes; backtest→live with zero code changes so you trade exactly what you tested.
- [analysis/operations] Blueshift (QuantInsti): integrated research/backtest/live for US, India, and FX markets with free minute-level data; Python or visual no-code builder; turnkey backtest→live transition.
- [table/operations] Table 3.1 (p.65) databases: daily stocks — Yahoo (free, split/dividend-adjusted, survivorship-biased, one symbol per pull), Sharadar (bias-free), Algoseek (rent tick data, enriched with identifiers), CSIdata (cheap, biased, delisted history purchasable), CRSP (bias-free, expensive, monthly updates); intraday stocks/futures — Algoseek, Tickdata (institutional, expensive); daily/intraday FX — Interactive Brokers free with account.
- [rule/operations] Skip the Bloomberg/Dow Jones/FactSet/Thomson Reuters/Tick Data tier (institutional pricing); search phrases like "free historical intraday futures data" first.

### p.65-68 (actionable)
- [process/operations] Split adjustment: multiply all pre-ex-date prices by 1/N for an N-to-1 split (N may be fractional = reverse split); dividend adjustment: multiply pre-ex-date prices by (Close(T−1)−d)/Close(T−1); multipliers (never subtractions) keep historical daily RETURNS invariant — Yahoo's convention.
- [rule/operations] Never backtest unadjusted data: ex-date price gaps trigger phantom signals; buy pre-adjusted history instead of adjusting yourself (tedious, error-prone).
- [process/operations] Example 3.2 (IGE): a 2:1 split on 6/9/2005 halves prior prices; nine 2005-2007 dividend multipliers compound to 0.976773 (applied on/after 6/9/2005), and 0.976773 × 0.5 = 0.488386 applies before it — reproduces Yahoo's adjusted closes to the penny; every new dividend re-scales the whole earlier chain.

### p.68-70 (actionable)
- [process/operations] Build your own point-in-time database: snapshot the entire universe's prices to a file daily — a free, survivorship-bias-free archive for future backtests; interim fix: backtest recent periods where few names are missing.
- [analysis/validation] Example 3.3: buying the 10 lowest-priced of the 1,000 largest stocks on 1/2/2001 lost 42% with bias-free data (9 of 10 delisted in the dot-com bust) but "gained" 388% on a survivorship-biased database that dropped the dead names — bias inverted a disaster into a fantasy.

### p.70-71 (actionable)
- [rule/validation] Daily highs/lows are far noisier than opens/closes (tiny prints, other-market executions, bad ticks): a backtest that fills limit orders at recorded extremes almost always inflates returns.
- [rule/microstructure] Even MOO/MOC fills can miss the historical open/close because displayed prices may be primary-exchange (NYSE) or composite prints; still, open/close errors hurt less than high/low errors.
- [checklist/validation] Data sanity check: compute daily returns (all OHLC combinations) and inspect moves ≥4 standard deviations from the mean — genuine extremes should coincide with news announcements or index-wide extremes; otherwise suspect the data.

### p.71-72 (actionable)
- [definition/analysis] Standard performance trio = Sharpe ratio, maximum drawdown, MAR ratio; CAGR invites denominator disputes (one side vs both sides of capital, leveraged vs unleveraged, point-in-time vs moving-average equity) — avoid quoting raw returns for comparisons.
- [definition/risk] MAR ratio = CAGR ÷ maximum drawdown; roughly leverage-independent, though not exactly — with volatility present, doubling leverage doesn't double CAGR.
- [rule/analysis] Risk-free-rate subtlety: do NOT subtract rF for dollar-neutral portfolios (self-financing — short proceeds fund the longs, margin credit interest ≈ rF washes out) nor for long-only day trades (no financing cost); subtract rF only when the strategy incurs actual financing cost.

### p.72-76 (actionable)
- [parameter/analysis] Annualized Sharpe = √N_T × period-Sharpe, where N_T = trading periods per year (monthly ×√12, daily ×√252); NYSE-hours-only hourly strategies use N_T = 252 × 6.5 = 1,638 — the common mistake is computing N_T as 252 × 24 = 6,048 (the book's code multiplies by √252, confirming the square root).
- [process/analysis] Example 3.4: IGE buy-and-hold 11/26/2001-11/14/2007, excess daily return = return − 4%/252, SR = √252 × mean/std ≈ 0.79; hedged twin (short equal $ SPY simultaneously) nets (r_IGE − r_SPY)/2 — divide by 2 because twice the capital — giving SR ≈ 0.78.

### p.77-81 (actionable)
- [process/risk] Example 3.5 DD machinery: cumulative compounded return → running high watermark → drawdown_t = (1+cumret_t)/(1+HW_t) − 1 → duration = count of consecutive non-zero-drawdown days; the hedged IGE/SPY strategy shows maxDD ≈ 10.5% (Excel figure; MATLAB variant −9.5%) and max DD duration of 497 trading days.
- [figure/risk] Fig 3.1 (p.79): Maximum drawdown and maximum drawdown duration for Example 3.4 — cumulative-return curve over ~1,600 days annotating the 10.53% max drawdown and the 497-day drawdown duration.

### p.81-83 (actionable)
- [definition/validation] Backtest = generating historical trades from information available AT THAT TIME and measuring subsequent performance; buggy backtests almost always flatter; look-ahead bias = using information from ahead of the trade moment ("buy within 1% of the day's low" needs the close; full-sample regression coefficients used for daily signals).
- [rule/validation] Fix: lag every signal input (moving averages, highs/lows, volume) to the previous period's close unless you enter at that period's close; Excel's cell alignment makes look-ahead visually obvious, while MATLAB/Python/R demand deliberate lag discipline.
- [checklist/validation] Truncation test for look-ahead: run on full history → save positions file A; delete the last N days (10-100) → rerun → file B; truncate A to match and compare — any mismatch means future data leaked into positions.

### p.83-85 (actionable)
- [rule/validation] Finance's statistically independent data is scarce (only ~the past 10 years is really usable; tick data is serially correlated), so keep parameters minimal — rule of thumb: ≤5 parameters (entry/exit thresholds, holding period, MA lookback).
- [rule/validation] Snooping extends beyond parameters: repeatedly backtesting qualitative choices (enter at open vs close, hold overnight, large- vs mid-cap universe) also inflates; Bailey et al.'s Deflated Sharpe Ratio discounts the backtest Sharpe by the number of tweaks performed.
- [parameter/validation] Minimum backtest length (Bailey et al.): 95% confidence that true SR ≥ 0 requires backtest SR ≈ 1 on 681 data points (2.71y of daily data); backtest SR ≥ 2 needs only 174 points (0.69y); confidence that true SR ≥ 1 requires backtest SR ≥ 1.5 on 2,739 points (10.87y) — the same math sets minimum paper-trading length.

### p.85-87 (actionable)
- [process/validation] Out-of-sample protocol: split history into a training set (optimize parameters AND qualitative decisions) and a more recent test set (untouched); test-set performance must at least be reasonable, else simplify the model by deleting parameters; its minimum size obeys the same sample-length math.
- [process/validation] Moving optimization (re-fitting parameters in a rolling lookback window, or trading the AVERAGE over several parameter sets) makes a model effectively "parameterless" and eliminates parameter snooping; Conditional Parameter Optimization (ML-chosen parameters per regime/trade) is the intelligent upgrade.
- [rule/validation] Paper trading is the ultimate OOS test and surfaces operational issues; a published strategy's post-publication window is a free genuine OOS period — as long as you never re-optimize on it.

### p.87-95 (actionable)
- [setup/entry] Example 3.6 GLD/GDX pair trade: OLS of GLD on GDX over a 252-day training set gives hedge ratio ≈1.64; trade the z-scored spread — long at z ≤ −2, short at z ≥ +2, exit when z returns inside ±1; carry positions forward (fill/ffill) until an exit signal fires.
- [parameter/entry] Results: training SR ≈ 2.1-2.3, test SR ≈ 1.5 at ±2/±1 thresholds; loosening to ±1 entry / ±0.5 exit improved BOTH sets (≈2.9 train, ≈3.0 test) — but when optimizing on the training set hurts the test set, choose parameters good on both.
- [analysis/entry] Why it works: the GLD − 1.64×GDX spread behaves in a highly mean-reverting manner (cointegration analysis deferred to Ch7); infrequent trading keeps transaction costs negligible here.
- [checklist/validation] The 60-day-cutoff truncation check printed no look-ahead warning — this backtest passed the bias test.

### p.95-96 (actionable)
- [process/validation] Sensitivity analysis: perturb every parameter and feature; if performance collapses for anything but the optimum, suspect data snooping; delete model conditions one by one and keep every removal that doesn't hurt the TEST set (training-set deterioration is acceptable) — but never adjust anything to improve the test set, or it becomes your training set.
- [rule/validation] After minimizing parameters, divide trading capital across several parameter values/condition sets — averaging over parameters further narrows live-vs-backtest divergence.

### p.96-101 (actionable)
- [setup/entry] Example 3.7 (Khandani-Lo short reversal): buy the stocks with the worst previous one-day returns, short the best, weights proportional to negative distance from the equal-weight market return, rebalanced daily; the original paper's SR 4.47 (2006) is generated by small and microcaps.
- [analysis/analysis] Confined to the S&P 500 universe (2006): SR ≈ 0.25 gross (MATLAB; 0.96 Python, 0.42 R) and ≈ −3.19 after 5bp per side (−2.16 Python, −3.38 R) — universe selection plus transaction costs annihilate the celebrated strategy; with biased data these results are upper bounds.
- [process/operations] Engineering notes: NaN-skipping smartsum/smartmean/smartstd handle stocks whose price series start/stop mid-sample; deduct costs as pnl − Σ|Δweights| × per-side cost.

### p.101-103 (actionable)
- [rule/analysis] Refinement law: whatever changes improve the training set must also improve the test set; well-known simple strategies decay (stock pair trading eroded by crowding) but minor, little-known variations revive them.
- [checklist/entry] Variation catalog: exclude pharma stocks (dramatic news impact) and stocks with pending M&A deals; shift entry/exit timing or trade frequency; switch the stock universe (the same reversal strategy: SR 4.47 on small caps, unprofitable on large caps).
- [rule/analysis] Ground refinements in fundamental economics or well-studied market phenomena rather than trial-and-error tweaks — otherwise data-snooping bias looms.
- [setup/entry] Example 3.8: the SAME reversal strategy updating positions at the market OPEN instead of the close turned ≈0.25/−3.19 Sharpe into strongly positive results gross and net — execution timing alone was the edge.
- [checklist/analysis] Chapter 3 inventory: data hygiene (split/dividend adjustments, high/low noise, survivorship bias), annualized Sharpe + max drawdown, look-ahead bias, data-snooping bias (sample size, OOS testing, sensitivity analysis), transaction costs, refinement variations.
- [principle/validation] Pragmatic sequencing: skipping some precautions for a quick potential-read is acceptable; paper/live trading reveals problems no backtest shows — revisit rigor after going live.

### p.105-107 (actionable)
- [definition/operations] Structure choice: retail brokerage = total independence, no one questions the strategy, leverage capped by Regulation T (~2× overnight); proprietary trading firm membership = FINRA Series 7 exam, own capital invested, far higher buying power, profit split, loss capped at initial investment, plus firm and SEC/FINRA rules.
- [rule/risk] Individual retail accounts carry UNLIMITED liability — brokers demand make-whole payments when levered losses exceed 100% of margin (Swiss franc unpegging, January 2015); trade through an LLC or S-corp (pass-through taxation, no lawyer needed as sole shareholder; bizfilings.com, Stripe Atlas) to cap loss at invested capital.
- [rule/psychology] Prop firms' galling restrictions (no penny stocks, no overnight short carries) are paternalistic risk management you'll wish for after the almost inevitable big drawdown — unfettered freedom invites ruin.
- [condition/operations] Retail-vs-prop decision = capital need × strategy style × skill: leverage-hungry market-neutral strategies → prop; low-capital high-frequency futures → retail; less experienced traders benefit from imposed restraints, veterans don't.
- [rule/operations] Keep a unique, highly profitable strategy OUT of prop accounts — the firm can discover it and piggyback with house capital, degrading your returns through market impact.

### p.108-109 (actionable)
- [table/operations] Table 4.1 (p.108) retail vs proprietary: account requirement (none vs Series 7 + FINRA restrictions), initial capital (substantial vs small), leverage (Reg T ~2× overnight/4× intraday vs firm discretion up to 20×+ intraday or hedged), liability (unlimited unless LLC/S-corp vs limited to investment), fees (low commissions, minimal monthly vs higher commissions + significant monthly fees), brokerage bankruptcy risk (SIPC-insured vs uninsured), trade-secret risk (low vs piggybacking), style restrictions (none vs possible), risk management (self-imposed vs imposed).
- [rule/money] Trader tax status is available even with a retail brokerage account — trading losses can offset ordinary income, not just capital gains — so the prop-firm tax advantage is mostly illusory.

### p.109-111 (actionable)
- [rule/operations] Commissions are only part of transaction cost: execution speed and dark-pool access matter more — dark pools are off-exchange institutional liquidity or internal customer-order crossings (Liquidnet, ITG Posit); the cost/benefit can only be measured by trading on multiple brokerages simultaneously and comparing actual execution costs.
- [analysis/microstructure] Goldman's REDIPlus (Sigma X engine routing to internal crossings and external liquidity) improved execution prices by more than a few cents/share versus IBKR market orders — more than covering higher commissions; IBKR responded with routing options including Quantitative Brokers futures algos.
- [checklist/operations] Broker must-haves: broad product range (futures and FX!), an API for live data + automatic order entry (without an API, high-frequency trading is impossible), a paper trading account (Alpaca, IBKR, Oanda) to test code without real losses, and a simulator replaying recorded quotes for debugging anytime (IB demo account).
- [checklist/operations] Prop-firm due diligence: strong balance sheet and risk management (member blowups sank firms like Refco), exchange-registered broker-dealer status (SEC/exchange-audited; non-broker-dealer firms were shut down starting with Tuco Trading, March 2008), clean FINRA brokercheck.finra.org Disclosures, elitetrader.com member reputation, and easy capital redemption — none of this matters for SIPC-insured retail accounts.
- [rule/operations] Multiple simultaneous accounts are allowed if fully disclosed as "outside business activities" to the firms and FINRA (remote membership usually carries no noncompete) — run retail + several props, compare execution speed and liquidity, and match each strategy to its best venue.

### p.111-113 (actionable)
- [process/operations] Startup infrastructure: a decent PC + high-speed internet + uninterruptible power supply — under a couple thousand dollars upfront and ≤$100/month genuinely suffices to trade a million-dollar portfolio.
- [rule/operations] Skip the TV: a professional real-time newsfeed (Thomson Reuters/Dow Jones plans $100-200/month vs Bloomberg >$2,000; Bloomberg's free radio stream; CNBC PRO streaming) covers it — and more real-time information can degrade decisions (Mauboussin's horse-handicapper study).
- [process/operations] Growth upgrade path: faster machines → a VPS with DIRECT (non-public-internet) connection to the broker's servers (speedytradingservers.com; a few hundred $/month) — cuts slippage where "every millisecond counts" and survives household disasters (internet/power outages, flooding); monitor via Windows Remote Desktop; add multiple monitors.

### p.113-114 (actionable)
- [checklist/operations] Account feature checklist: relatively low commissions, tradeable variety of instruments, deep liquidity access, and most importantly an API for real-time data retrieval + order transmission; infrastructure checklist: PC, high-speed internet, UPS, real-time data/news feed, VPS.
- [principle/operations] Nutshell: retail = freedom + SIPC capital protection + lower leverage; prop = much higher leverage + restraints + no insurance; retail accounts take <1 month to set up, prop accounts several months (contracts, Series 7) — hold both to compare execution speed and depth of liquidity.

### p.117-118 (actionable)
- [definition/operations] ATS = retrieve up-to-date market data → run the trading algorithm → submit orders to the broker; full automation minimizes human error and delay (indispensable for high frequency) and no longer requires professional Java/C#/C++ — QuantConnect, Blueshift, MATLAB Trading Toolbox, Python Backtrader, R IBroker make it amateur-programmer (or no-code) territory.
- [process/operations] Semiautomated path for low-frequency strategies: the order-generating program (often the backtest program itself, with input data refreshed from broker/platform/vendor APIs) writes an order file submitted via broker basket/spread traders, DDE-linked Excel macros, or API; nonprice data comes free from brokers — IB supplies dividends and earnings estimates (via Zacks) and expected earnings dates (via Wall Street Horizon, small fee).

### p.119-121 (actionable)
- [figure/operations] Fig 5.1 (p.119): Semiautomated trading system — broker/data-vendor historical+live market data API → Excel/MATLAB/Python/R → orders file (.xlsx/.csv) → broker's basket/spread trader app → orders received by broker.
- [rule/operations] The order generator should be the SAME program as the backtest (no re-implementation bugs), but its input data file must be refreshed with the latest data each run.
- [process/operations] DDE mechanics: spreadsheet expressions like =accountid|LAST!IBM stream live quotes into cells; order files hold (symbol, side, size) triplets, e.g., ("IBM","BUY","100"), plus broker-required flags (Day Only / Good Till Cancel); a basket trader submits many orders in one keystroke; a spread trader monitors real-time pair conditions and fires orders throughout the day.
- [analysis/operations] IB's execution sprawl: BasketTrader plus ComboTrader (all spread types — futures, options, stock, stock-vs-option), SpreadTrader (futures/options spreads), OptionTrader (options spreads) — functionality accretes over time and must stay backward compatible, hence confusing.
- [process/operations] Chan's daily BasketTrader routine: pre-open program wrote a 1,000+-line order file → uploaded → one-keystroke submission (some fills at the open, rest later or never) → cancel unexecuted orders before the close → exit-all button flattens positions.
- [rule/microstructure] Pair-trading limit prices belong on the SPREAD, not the individual legs (leg limits make the spread trader redundant); REDIPlus's spread trader entered orders all day, and its limit-price updates can be automated by writing the spread file from MATLAB.

### p.122 (actionable)
- [process/operations] REDIPlus DDE variant: MATLAB generates per-symbol DDE formulas; a post-open Excel macro sweeps the sheet and submits orders — semiautomation suits only a few order waves per day, since Excel-embedded APIs are too slow for continuous wave generation.
- [rule/risk] Semiautomation's hidden benefit: a human sanity check before orders leave for the broker (recall Knight Capital's $440 million software error, August 1, 2012).

### p.122-124 (actionable)
- [figure/operations] Fig 5.2 (p.122): Fully automated trading system stack — real-time data feed → your proprietary desktop program (e.g., C++) → desktop API from your brokerage → your brokerage account.
- [process/operations] Fully automated = press "start" in the morning and "close" at night; requires a broker API in Visual Basic/Java/C#/C++, or execution via QuantConnect/Blueshift, or MATLAB's Trading Toolbox; RESTful APIs (Alpaca, Interactive Brokers, even Robinhood) accept any language's HTTP requests but are slower than native APIs — unsuitable for latency-sensitive strategies.
- [rule/operations] Excel-macro full automation fails in practice: DDE data updates and order submission are slow, and brokers cap live symbol counts (IB default: 100 symbols at a time unless the prior month's commissions justify more).
- [rule/operations] Integrated platforms (TradeStation) make live order submission trivial once you backtest there, but they are too inflexible for math-heavy strategies (e.g., PCA-based portfolios) that general-purpose languages handle easily.

### p.124-125 (actionable)
- [process/operations] Consultant economics: $50-100/hour or a fixed fee of $1,000-5,000 for typical independent-trader projects; find programmers via your broker's referral page (IB maintains one), elitetrader.com, or Upwork as a last resort (freelancers lack financial-markets and trading-technology depth).
- [rule/operations] Protect strategy IP from consultants: NDAs are practically unenforceable, but (1) most "unique" strategies are already widely traded, (2) high-capacity strategies barely feel one extra trader, (3) compartmentalize — one programmer builds the infrastructure, another implements the strategy, and NEITHER learns the actual parameter values.

### p.125-127 (actionable)
- [rule/microstructure] Don't trade stocks priced under $5 (institutional practice): fixed capital buys more shares (inflating commissions) and low-priced names carry wider percentage bid-ask spreads.
- [rule/microstructure] Cap every order at ≈1% of average daily volume (any lookback) to bound market impact.
- [parameter/microstructure] The 1% ADV cap binds even inside indices: Bel Fuse (S&P 600) traded ~30,000 shares/day at ~$10 → an order cap of just 300 shares ≈ $3,000.
- [parameter/sizing] Scale capital weights proportional to the FOURTH ROOT of market cap — market caps span ~10,000×, so linear scaling zeroes small caps and kills diversification; keep the largest/smallest weight ratio ≤10, subject to the liquidity cap.
- [rule/microstructure] Slicing a large order into pieces over time trades market impact for slippage (trigger price vs average execution price) — usually the wrong remedy for retail-sized orders.
- [rule/microstructure] Un-fixable slippage is a broker defect: slow software, risk-control pipelines (buying-power checks before routing), thin exchange connections, or shallow dark-pool access — weigh these when choosing a brokerage.

### p.127-128 (actionable)
- [checklist/validation] Paper-trade the ATS first: it is practically the only way to find software bugs without losing real money, it instantly exposes look-ahead bias (crucial data you cannot actually obtain before ordering), and paper fills/P&L should reconcile with backtest theory within transaction costs + expected execution delays — bigger gaps mean bugs.
- [checklist/operations] Paper trading builds intuition backtests can't: P&L volatility, typical capital utilization, trades per day, and operational timing (Chan: ~20 min to download/parse data + ~15 min to transmit orders — a strategy needing pre-open data fresher than ~35 minutes requires redesign).
- [rule/validation] A month-plus of paper trading can unmask data-snooping bias (true OOS), but attention decays and neglect corrupts the test — decisive snooping detection usually requires trading with a small amount of real capital.

## Recall audit
10 closed-book summaries drafted from memory before re-checking the digest:
1. Sharpe rules of thumb: SR<1 unfit standalone; near-monthly profitability → annualized SR>2; near-daily → SR>3. (p.47)
2. Bailey minimum backtest length: 95% confidence true SR≥0 ⇔ backtest SR≈1 & 681 daily points (2.71y); SR≥2 ⇔ 174 points (0.69y); true SR≥1 ⇔ SR≥1.5 & 2,739 points (10.87y); same math sizes paper trading. (p.84-85)
3. Cost rules: one-way ≈ half avg bid-ask + commission; S&P stocks ~5bp/side, 10bp round trip, ES ~1bp; 5-min ES Bollinger mean reversion SR +3 → −3 after 1bp. (p.49-50)
4. GLD/GDX pair: OLS hedge ratio ≈1.64 on 252-day train; enter z=±2, exit ±1; train SR≈2.1-2.3, test≈1.5; ±1/±0.5 → 2.9/3.0; passed 60-day truncation check. (p.87-95)
5. Sharpe annualization: annualized SR = N_T × period-SR (12× monthly, 1,638× hourly NYSE-hours; mistake 252×24=6,048); dollar-neutral SR needs no risk-free subtraction (self-financing). (p.72-73)
6. Survivorship toy: 10 cheapest of top-1000 on 1/2/2001 → −42% true vs +388% with biased data. (p.69-70)
7. Look-ahead A/B test: full-data positions file A vs truncated rerun B (cut 10-100 days); any mismatch = future-data leak. (p.83)
8. Retail vs prop: Reg T 2× overnight / 4× intraday vs prop discretion up to 20×+; Series 7 for prop; SIPC covers retail only; LLC/S-corp caps liability (Swiss franc unpegging Jan 2015). (p.105-108)
9. Execution sizing: avoid <$5 stocks; order ≤1% ADV; weights ∝ fourth root of market cap with max/min ratio ≤10; Bel Fuse cap = 300 shares ≈ $3,000. (p.125-126)
10. Metalabeling: ML should predict the probability of profit of your own private strategy (with nonreflexive targets like earnings/payroll surprises and point-in-time features), not public returns everyone competes on. (p.14, 52-53)

Diff vs digest re-check: summary 5 initially recalled the annualization as a LINEAR multiplier (×12 monthly, ×1,638 hourly), as the digest prose renders it; the book's own code (SR = SQRT(252) × mean/std) contradicts a linear multiplier, so corrected to √N_T (k=1). Summary 3 initially recalled the ES cost as ~0.5bp; digest states about 1 basis point (k=2). All other facts/cites (681/174/2,739; 2.71/0.69/10.87y; 5bp/10bp; 1.64 hedge ratio; ±2/±1 → 2.1-2.3/1.5 and ±1/±0.5 → 2.9/3.0; −42%/+388%; 10-100-day cutoff with 60-day instance; Reg T 4×/2×, 20×+, Series 7, SIPC, Jan-2015 franc episode; $5 floor, 1% ADV, fourth root, ≤10 ratio, Bel Fuse 30k/300/$3k; metalabeling p.14 & 52-53) matched the digest exactly.

drift=0 after 2 corrections over 10 summaries.

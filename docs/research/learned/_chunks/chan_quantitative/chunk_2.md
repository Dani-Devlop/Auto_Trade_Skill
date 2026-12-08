# chunk_2 pages 129-256

## Coverage
- actionable: 99 pages (129-215, 217-228)
- skipped: 29 pages (216 chapter-7 references; 229-232 bibliography; 233 author biography; 234 no text layer; 235-255 index; 256 publisher EULA)

## Distilled notes

### p.129 (actionable)
- [checklist/analysis] When live trading diverges from backtest, diagnose in order: ATS software bugs; ATS trades differ from backtest trades; execution costs higher than expected; market impact from illiquid stocks.
- [rule/validation] Data-snooping test on live underperformance: strip as many rules and parameters as possible; if the backtest collapses, the bias is real and the strategy must be abandoned; if performance survives, poor live results may just be bad luck.
- [definition/analysis] Regime shift = a drastic change in market structure or macro environment that makes previously profitable strategies unprofitable.
- [parameter/microstructure] US stocks decimalized since April 9, 2001 (previously 1/16–1/18 fractions); this quietly gutted statistical-arbitrage profitability.

### p.130 (actionable)
- [principle/microstructure] Decimalization reduced frictions in price discovery; stat-arb desks act as market makers earning from those frictions (Sterge's explanation), so pre-2001 stat-arb backtests vastly overstate current potential.
- [rule/risk] Shorting regulatory history: plus-tick rule until June 2007, alternative uptick Rule 201 from February 2010; short-strategy backtests outside June 2007–Feb 2010 are inflated unless the rule is modeled.
- [condition/execution] "Hard to borrow" small-cap/illiquid stocks cannot be shorted because no lender exists, so historical profitable shorts may never have been executable.

### p.131 (actionable)
- [process/analysis] Subtle, unpublicized regime shifts may specifically hit your stock category; Chapter 7 offers automatic regime-shift detection models.
- [principle/operations] An ATS auto-generates and transmits orders; its three advantages: faithful adherence to the backtested strategy, ability to run many strategies simultaneously, and speed essential to high-frequency trading.

### p.132 (actionable)
- [definition/operations] Semi-automated: MATLAB/Python/R writes an order text file, trader manually uploads to a basket/spread trader and clicks transmit; fully automated: the program feeds data and transmits orders through the day unattended.
- [rule/money] Minimizing transaction cost is mainly keeping order size small relative to average daily volume and market capitalization.
- [checklist/validation] Paper trading's five jobs: surface software bugs; expose look-ahead/data-snooping bias; reveal operating difficulties and schedules; estimate transaction costs realistically; build intuition for P&L volatility, capital usage, portfolio size, trade frequency.
- [process/analysis] Underperformance triage: kill bugs, cut costs, simplify the strategy; whatever remains is data-snooping bias or regime shift.

### p.133 (actionable)
- [principle/money] Optimization objective: maximize long-term wealth = maximize long-term compounded growth rate g; ruin (equity hitting zero) must be excluded because it forces long-term growth to zero.
- [definition/risk] All strategies suffer drawdowns (minutes to years); manage them to a tolerable level while levering optimally, and allocate capital across strategies to maximize risk-adjusted growth — the Kelly formula is the central tool.
- [condition/risk] Model each strategy's returns as Gaussian with fixed mean mi and sd si (excess returns, net of financing); acknowledged crude given fat tails, with remedies later.

### p.134 (actionable)
- [parameter/sizing] Thorp's optimal allocation for n strategies: F* = C⁻¹M — inverse of the return covariance matrix times the vector of mean one-period simple, unlevered, uncompounded excess returns.
- [principle/money] All trading profits are assumed reinvested, so the levered compounded growth rate is the quantity that matters.

### p.135 (actionable)
- [definition/money] Cij = covariance between strategies i and j; returns are per-period (e.g., $0.10 on $1-long/$1-short gives m = 0.05 regardless of account equity).
- [parameter/sizing] If strategies are independent, C is diagonal and the Kelly formula reduces to fi = mi/si², the optimal leverage per strategy.
- [analysis/money] Puzzle (Ex 6.1): a fair ±1%/minute geometric random walk loses ≈0.005%/minute compounded, because compounded growth g = m − s²/2 is negative whenever the arithmetic mean m is zero.

### p.136 (actionable)
- [principle/risk] Risk always depresses long-term compounded growth — the mathematical reason risk management matters.
- [parameter/sizing] Half-Kelly betting: use half the recommended leverage because parameters are estimated with error and returns are not truly Gaussian.
- [rule/sizing] Retail leverage caps: 2 (overnight) or 4 (intraday); scale every fi by l/(|f1|+…+|fn|), ignoring possible offsetting positions that could permit more.
- [parameter/money] Maximum compounded growth rate at optimal leverage: g = r + S²/2, where S is the portfolio Sharpe ratio.

### p.137 (actionable)
- [analysis/sizing] Ex 6.2 SPY: annual mean 11.23%, sd 16.91%, r = 4% → excess mean 7.231%, Sharpe 0.4275, Kelly leverage f = 2.528, levered compounded growth 13.14%.
- [principle/analysis] Kelly f is time-scale invariant (annualizing or not does not change it), unlike the Sharpe ratio.
- [analysis/money] Unlevered cash-only SPY growth is g = r + m − s²/2 = 9.8%, not the 11.23% arithmetic mean return.

### p.138 (actionable)
- [process/analysis] Ex 6.3 setup: allocate across OIH, RKH, RTH ETFs — merge adjusted closes on the union of dates, compute daily returns, drop days with any missing return.

### p.139 (actionable)
- [parameter/analysis] Annualized inputs (252×): mean excess returns M ≈ [0.1396, 0.0294, −0.0073]; covariance matrix C with OIH variance 0.1109, RKH 0.0372, RTH 0.0420 and positive cross-covariances.

### p.140 (actionable)
- [setup/sizing] Kelly allocation F = C⁻¹M = [1.292, 1.172, −1.488]: long OIH, long RKH, short RTH (RTH has negative mean excess return).
- [parameter/money] Multistrategy Gaussian results: max growth g = r + FᵀCF/2 = 15.29% and Sharpe S = √(FᵀCF) = 0.4751 — the diversified portfolio beats the best single stock (OIH growth 12.78%).

### p.141 (actionable)
- [process/analysis] Python replication: pandas merges the three price files, pct_change returns, subtract daily rf (0.04/252), M = 252·mean, C = 252·cov, F = inv(C)·M.

### p.142 (actionable)
- [process/analysis] R replication: read tab-delimited files, sort by date, union of days with NaN-fill, excess returns minus 0.04/252, pairwise-complete covariance.

### p.143 (actionable)
- [rule/sizing] Kelly demands continuous rebalancing: after a 10% SPY loss (portfolio $227,520, equity $74,720), immediately cut the portfolio to 2.528 × $74,720 = $188,892.
- [parameter/sizing] Re-run allocation at least once each trading day end-of-day; refresh F* itself from trailing mean/sd with a lookback ≈ 6 months for strategies holding ~1 day — short lookbacks gradually de-emphasize decaying strategies.

### p.144 (actionable)
- [rule/sizing] For strategies with a variable daily signal count, use Kelly to set the maximum number of positions/capital; being below Kelly leverage is always the safe side.
- [principle/risk] Risk management always shrinks positions after losses (realizing them) and grows them after profits; this mechanical selling is believed to drive "financial contagion" across hedge funds (Khandani & Lo, Aug 2007).

### p.145 (actionable)
- [analysis/risk] Aug 2007 quant meltdown: Goldman Global Alpha −22.5% in a week, Renaissance −8.7% first half of August, despite holding almost no mortgage securities — contagion, not fundamental exposure.
- [analysis/risk] Jan 2021 GameStop squeeze: Renaissance Institutional Equities −9.5%, Melvin Capital −53% as forced short covering and portfolio deleveraging hit unrelated positions.

### p.146 (actionable)
- [principle/risk] Contagion mechanism: a fund's big loss → liquidation of large (often unrelated) positions → price moves hit funds with similar books → their risk systems sell → cascade.
- [parameter/risk] Traders prefer half-Kelly partly because lower leverage means smaller forced sell-offs; true return distributions have fat tails (Taleb's black swan events).
- [rule/risk] Tail-leverage cap: from backtest, take the maximum historical one-period loss (period = Kelly rebalance interval) and require leverage ≤ tolerable one-period equity drawdown ÷ that worst loss.

### p.147 (actionable)
- [rule/risk] Use the smaller of half-Kelly and the worst-loss cap: S&P's worst one-day loss 20.47% (Oct 19, 1987) means a 20% one-day tolerance caps leverage near 1 — below half-Kelly's 1.26.
- [principle/risk] Scenarios never seen in history are unknowable; theoretical models are legitimately silent on them (Wittgenstein echo).
- [rule/exit] Stop loss fallacy: in a discontinuous crash, stop orders fill far below the stop — you realize the catastrophic loss instead of avoiding it; stops only help if prices keep worsening (momentum regime) over the trade's expected lifetime.

### p.148 (actionable)
- [condition/exit] Regime heuristic: drastic moves with news/fundamental causes (e.g., overvalued stock reverting to lower equilibrium) are momentum — don't stand in front of the freight train; drastic moves without news are liquidity events that usually mean-revert quickly.
- [definition/risk] Risk taxonomy beyond position risk, in decreasing likelihood: model risk, software risk, natural disaster risk.
- [rule/validation] Model-risk mitigation: have an independent collaborator duplicate the backtest (as science requires replication); edge erosion from competition/regime shift is handled by decaying leverage gradually to zero as trailing mean return → 0 (never an abrupt drawdown-triggered shutdown).

### p.149 (actionable)
- [rule/operations] Software risk check: continuously verify the ATS's actual trades equal the backtest program's theoretical trades (omnipresent bugs otherwise).
- [checklist/operations] Natural disaster risk includes mundane failures — internet down before hedging, power cut mid-transmission; mitigation is the physical-infrastructure redundancy of Ch 5.

### p.150 (actionable)
- [principle/psychology] Psychologically unprepared traders override their automated systems on days with abnormal P&L; behavioral finance names the failure modes.
- [definition/psychology] Endowment effect / status quo bias cause holding losers too long; loss aversion causes exiting winners too soon because pain of giving back profit outweighs pleasure of more gain.
- [rule/psychology] If a position was entered by mistake (bug, operational error, bad data), exit immediately on discovery; waiting for mean reversion without a model that says "enter now" usually deepens the loss.

### p.151 (actionable)
- [principle/risk] Loss aversion is rational for one finite-capital trader: avoiding ruin trumps any ensemble-average positive EV (Peters & Gell-Mann's ensemble-vs-time-series distinction).
- [analysis/psychology] Box 6.1, Kahneman's coin gamble (tails lose $100, heads win $110, EV +$5): most people refuse — and the refusers are right.

### p.152 (actionable)
- [analysis/risk] Box 6.1 math: playing the $1,000-capital coin game repeatedly (payoffs scaled to capital) yields expected growth ≈ −0.0005125 per round — a +EV gamble that compounds to ruin.
- [principle/risk] Evaluate risks by time average (expected compound growth of finite capital in sequence), not ensemble average; risks severely depress compound returns even with positive average returns.

### p.153 (actionable)
- [rule/psychology] Representativeness bias: after a big loss traders over-weight recent experience and tweak parameters so the system would have dodged it — only adopt tweaks that beat the old system on a long backtest, not the last few weeks.
- [rule/psychology] Despair (shutting a losing model or recklessly doubling it) and greed (rapidly levering a hot model) are both irrational; Kelly discipline instead says gradually reduce capital on losers and stay under Kelly leverage on winners.
- [rule/risk] The one golden rule: keep portfolio size under control at all times; overleveraging destroyed LTCM (2000) and Amaranth (2006 — a $6B loss on one natural-gas calendar spread by one trader, Brian Hunter).

### p.154 (actionable)
- [analysis/psychology] Chan's confessed failures: added $100M+ to a 6-month-old strategy in a fit of greed (>$1M investor loss); later scaled a stubborn XLE–CL mean-reverting spread to ~$500k and exited with a near-six-figure loss right before it reverted.
- [process/psychology] Training regimen: start with a small portfolio, gain discipline and confidence gradually until actual P&L tracks theoretical performance — Kelly faith then prevents repeats.

### p.155 (actionable)
- [principle/risk] Most trading blowups stem from overleveraging a superbly performing model (overconfidence), not from an erroneous model; Kelly's side benefit is optimal cross-strategy capital allocation via the return covariance.
- [principle/psychology] Ultimate risk-management mind-set: neither despair nor greed; scale up slowly only after testing model, software, operations, and money management; outside income or a diversion helps sustain the discipline.
- [parameter/money] Appendix: levered Gaussian compounded growth g(f) = r + f·m − s²f²/2, with f leverage, m one-period excess mean return, s its standard deviation.

### p.156 (actionable)
- [parameter/money] Kelly derivation: set dg/df = m − s²f = 0 → f = m/s² for one Gaussian strategy/security.

### p.157 (actionable)
- [principle/analysis] Ch 7 roadmap: mean-reverting vs momentum strategies and regimes; stationarity/cointegration; CPO regime adaptation; factor models; seasonal strategies; high-frequency strategies; exit strategies; leverage vs beta.

### p.158 (actionable)
- [principle/entry] Prices must be mean-reverting or trending for any strategy to profit; constructing a strategy = deciding regime + time horizon + initial reference price (low price: buy if mean-reverting, short if trending).
- [definition/entry] Time-series mean reversion (a single stock reverting to its own mean) is rare; cross-sectional mean reversion (a pair/portfolio spread) happens far more often.

### p.159 (actionable)
- [rule/validation] Bad ticks inflate mean-reversion backtests — the strategy buys a fictitious low quote and sells the next correct quote for fake profit; cleanse data before trusting results.
- [rule/validation] Survivorship bias distorts mean-reversion backtests disproportionately: the database omits stocks that were acquired (you'd have shorted) or went bankrupt (you'd have bought).
- [principle/entry] Momentum mechanism 1: slow diffusion of information — earnings surprises change expected earnings and investors react incrementally.

### p.160 (actionable)
- [setup/entry] PEAD (post-earnings-announcement drift): buy stocks whose earnings beat expectations, short stocks that miss; any news altering earnings expectations can start a trend of unknown duration.
- [principle/microstructure] Momentum mechanism 2: incremental execution of a large order for liquidity reasons — likely the biggest source of short-term momentum, but modern execution algorithms hide it.
- [principle/entry] Momentum mechanism 3: herdlike behavior — investors treat others' (possibly meaningless) trades as information (Schiller), propagating one erroneous decision into a stampede.

### p.161 (actionable)
- [condition/entry] Liquidity-driven and herd-driven momentum have unpredictable time horizons (order size? herd tipping point?), so they cannot be reliably traded without a tipping-point model.
- [parameter/entry] More predictable momentum sources: persistence of futures roll returns and forced sales/purchases from risk management or rebalancing (detailed in Chan 2013).
- [principle/analysis] Competition effects differ: mean-reversion edges decay toward zero with more signals becoming genuine fundamental moves; momentum edges shorten in holding period as equilibrium price is reached sooner.

### p.162 (actionable)
- [definition/analysis] Regimes studied: bull/bear, inflationary/recessionary, high/low volatility, mean-reverting/trending; retail call-buying "meme" stocks (2020–) is a recent regime change that destroyed funds like Melvin.
- [principle/entry] Regime changes may demand a new strategy or merely new parameters; conventional rolling re-optimization reacts too slowly, so Chan proposes CPO — re-optimizing parameters as often as every trade.
- [rule/analysis] Government-preannounced regime changes (decimalization 2001, plus-tick removal 2007) need no prediction, only an assessment of consequences.

### p.163 (actionable)
- [definition/analysis] Unconditional Parameter Optimization = optimizing trading parameters on a fixed/expanding train set (walk-forward variant included); parameters move slowly because the train set barely changes day to day.
- [setup/entry] CPO mechanics: train a supervised ML model (random forest with boosting) on market-condition features plus candidate parameter values to predict the strategy's outcome (e.g., next-day return); each period, feed all parameter combos and adopt the argmax-predicted set.

### p.164 (actionable)
- [setup/entry] Ex 7.1: GLD–GDX lead-lag strategy on 1-minute bars 2006–2020 (80/20 train/test); three parameters — GDX_weight {2, 2.5, 3, 3.5, 4}, entry_threshold (10-value grid), lookback {30…720} min; spread = GLD_close − GDX_weight·GDX_close; only GLD is traded.
- [parameter/entry] Bollinger Z-score = (Spread − Spread_EMA)/√Spread_VAR, with EMA and exponential variance of the spread.

### p.165 (actionable)
- [rule/entry] Entry rules: buy GLD when Z < −entry_threshold; short when Z > entry_threshold; liquidate long when Z > exit_threshold and short when Z < −exit_threshold; after train-set optimization fix exit_threshold = −0.6 × entry_threshold.
- [rule/exit] Trade 9:30–15:59 ET on 1-min bars, force-liquidate at 16:00; the daily strategy return (sum of all round trips) is the ML label.
- [process/entry] Unconditional optimization = exhaustive grid search (5×10×8 = 400 combos) maximizing cumulative in-sample return — gradient methods fail due to multiple local maxima; conditional = after each close, predict next-day return for all 400 combos and adopt the best.

### p.166 (actionable)
- [parameter/entry] Features: 8 technical indicators (Bollinger Z-score, Money Flow, Force Index, Donchian Channel, ATR, Awesome Oscillator, ADX) computed on each of GLD and GDX over 7 lookbacks (50, 100, 200, 400, 800, 1600, 3200 min) plus the 3 trading parameters = 115 features; 400 training rows per day.
- [parameter/entry] Model config: regression type, random forest with GBDT boosting, time-series mode, test size 0.2 (via predictnow.ai API).

### p.167 (actionable)
- [process/operations] PredictNow.ai workflow: create_model with a params dict, train on the feature dataframe with label "Next_day_strategy_return", then poll getstatus/getresult.

### p.168 (actionable)
- [process/operations] Live prediction step: read example_input_live.csv with one row per parameter combination (same indicator values), call client.predict, read returned labels.

### p.169 (actionable)
- [setup/entry] Argmax loop: parse "date parameter-string" output rows, track the combo with the highest predicted return; that params_cond_optimized set runs the strategy next day.

### p.170 (actionable)
- [analysis/validation] CPO vs unconditional OOS (2018–2020): cumulative return 83% vs 73%; annual 19.77% vs 17.29%; Sharpe 2.325 vs 1.947; Calmar 1.454 vs 0.984 — CPO improves every metric.
- [principle/entry] CPO philosophy: ML predicts the return of your own strategy (which nobody else arbitrages) rather than the asset's return; the trader's strategy still makes the trade decisions, so the system stays transparent and interpretable.
- [table/validation] CPO comparison table (p.170): annual return/Sharpe/Calmar for unconditional vs conditional optimization.
- [figure/entry] Fig 7.1 (p.170): Equity curves of Conditional vs Unconditional Parameter Optimization, 2018–2021 — the conditional curve compounds visibly higher over the out-of-sample window.

### p.171 (actionable)
- [parameter/entry] Endnote: Spread_EMA_t recursion weights the new spread by 2/lookback_period (seeded with Spread_0); Spread_VAR_t updates exponentially from squared deviations of the spread from the prior EMA.

### p.172 (actionable)
- [definition/entry] A stationary series is integrated of order zero, I(0) — it never drifts farther from its initial value; most stock prices are geometric random walks, but long-one/short-other pairs can form a stationary spread = cointegration; cointegrating pairs are typically same-industry stocks (pair trading = classic mean reversion).
- [figure/entry] Fig 7.2 (p.172): Spread between GLD and GDX (long 1 GLD, short 1.6766 GDX) oscillating in a fixed band roughly −6 to +10 — what a stationary, tradeable spread looks like.

### p.173 (actionable)
- [setup/entry] Ex 7.2 method: free MATLAB spatial-econometrics package's cadf (cointegrating augmented Dickey-Fuller) test decides cointegration; the OLS regression coefficient gives the hedge ratio (shares of security 2 per 1 share of security 1).

### p.174 (actionable)
- [parameter/entry] GLD–GDX cadf t-statistic −3.18 sits between 5% critical value −3.38 and 10% value −3.08 → >90% probability cointegrated; hedge ratio 1.6766 (GLD = 1.6766·GDX + stationary residual z).
- [process/entry] Python route: statsmodels coint (Engle-Granger) for the test, OLS for the hedge ratio on a 252-day trainset.

### p.175 (actionable)
- [exception/validation] The Python Engle-Granger test returns t = −2.36, p = 0.34 — contradicting MATLAB's verdict; Chan's ruling: free Python statistics libraries come with no accuracy guarantees, MATLAB has PhD staff behind it.
- [process/entry] R route: zoo (na.locf for gaps) plus CADFtest package.

### p.176 (actionable)
- [parameter/validation] R CADFtest on GLD~GDX: t = −3.24, p ≈ 0.005 — rejects no-cointegration at the 99.5% level, corroborating MATLAB.

### p.177 (actionable)
- [rule/validation] Moral of the tri-language exercise: do not trust Python's statistics/econometrics packages (MATLAB and R agree; Python alone disagrees).
- [exception/entry] Counterexample KO vs PEP: same industry group but <90% probability of cointegration — same-sector membership is not sufficient.
- [principle/entry] Stationarity guarantees a mean-reverting strategy is profitable only while stationarity persists; the converse fails — nonstationary series can still offer many short-term reversal opportunities.

### p.178 (actionable)
- [definition/entry] Correlation of two price series = correlation of their returns over some horizon; it says nothing about long-run divergence, whereas cointegration bounds long-run spread divergence while daily returns may be quite uncorrelated.
- [figure/entry] Fig 7.3 (p.178): Spread of KO minus 1.01×PEP wandering from about −30 to +40 over decades — a nonstationary "spread" a pair trader would ride into disaster.

### p.179 (actionable)
- [figure/entry] Fig 7.4 (p.179): Stocks A and B — B mostly flat and uncorrelated with A, yet the A−B spread always snaps back to ~$1: cointegration without correlation.
- [analysis/entry] KO/PEP cadf t = −2.14 (above the 10% critical −3.038) → not cointegrated, even though return correlation 0.4849 is highly significant.

### p.180 (actionable)
- [process/analysis] Correlation test: corrcoef on daily returns gives R = 0.4849 with P = 0 (significantly correlated); Python pearsonr equivalent returns the same.

### p.181 (actionable)
- [parameter/analysis] Python KO/PEP numbers: coint t = −1.58, p = 0.73 (no cointegration); hedge ratio 1.0114; daily-return correlation 0.4849 with p ≈ 0.

### p.182 (actionable)
- [process/analysis] R CADFtest KO~PEP: t = −2.23, p = 0.16 — cannot reject the no-cointegration null.

### p.183 (actionable)
- [rule/entry] Stationarity exists outside equities: CAD/AUD cross rate (commodity currencies), futures calendar spreads (same underlying, different expiries), fixed-income pairs (same issuer, different maturities).

### p.184 (actionable)
- [definition/analysis] Factor model (APT): excess returns R = Xb + u — X is N×F factor exposures (loadings), b is F factor returns, u specific returns.
- [definition/analysis] Time-series factors are returns of long-short hedge portfolios — common drivers shared by all stocks but varying over time; factor exposure = a stock's sensitivity to each driver; specific return = unexplained residual, assumed uncorrelated across stocks.

### p.185 (actionable)
- [definition/analysis] Fama-French Three-Factor model: (1) market return, (2) SMB = long small-cap/short big-cap hedge portfolio return, (3) HML = long high-book-to-price ("cheap")/short low book-to-price ("expensive") return.
- [parameter/analysis] Factor exposures are contemporaneous regression coefficients (beta, SMB loading, HML loading), not predictive unless you can predict tomorrow's factor returns; exposures often normalized to zero mean, unit sd across a universe; small caps carry positive SMB loading, growth stocks negative HML; factor history downloadable from Ken French's Dartmouth library.

### p.186 (actionable)
- [definition/analysis] Cross-sectional factors (P/E, dividend yield, ROE): exposures are directly observable per stock; the factor return for one period is estimated by regressing all stocks' same-period returns on their exposures — also contemporaneous.
- [parameter/analysis] Factor-choice quality test: bad exposures leave large specific returns and low R²; a good factor model on monthly returns of 1,000 stocks with 50 factors shows R² ≈ 30–40% (Grinold & Kahn).

### p.187 (actionable)
- [principle/entry] Factor returns are more stable than stock returns — stronger serial autocorrelation ("momentum") — so assume this period's fitted factor returns persist into the next period to predict excess returns; mean reversion itself can be a factor via exposure = negative of prior-period return.
- [parameter/money] Historical factor-data vendors: S&P Capital IQ, Compustat, MSCI, Sharadar (most affordable); deeper treatment in Ruppert (2015).
- [setup/entry] Ex 7.4: statistical factors via PCA need nothing but historical returns.

### p.188 (actionable)
- [parameter/analysis] PCA factor assumptions: constant (time-independent) exposures over the estimation window; factor returns mutually uncorrelated (diagonal ⟨bbᵀ⟩); eigenvectors of ⟨RRᵀ⟩ serve as exposures, eigenvalues are the factor-return variances; keep only the top few eigenvectors — the count is a tunable model parameter.

### p.189 (actionable)
- [setup/entry] PCA trading strategy on S&P 600 small caps: lookback 252 days, 5 factors, each day long the topN = 50 stocks with highest expected returns and short the bottom 50, assuming factor returns persist one more day; transaction-cost parameter set to 0.

### p.190 (actionable)
- [parameter/entry] MATLAB implementation result: AvgAnnRet = 2.02%, Sharpe = 0.21; mvregress handles NaNs and keeps runtime under a minute.

### p.191 (actionable)
- [parameter/entry] Python result: 4.05% average annual return, Sharpe 0.58 (differences from MATLAB are round-off level); R re-implements the same loop.

### p.192 (actionable)
- [analysis/entry] Fundamental/macro factor models only work while investors keep valuing companies with the same metrics — i.e., factor returns must have momentum.

### p.193 (actionable)
- [analysis/entry] HML (value) factor suffers steep drawdowns whenever growth is favored — late-1990s internet bubble, 2007, 2017–2020, 2020 Covid — and such drawdowns afflict practically any model holding stocks overnight.
- [checklist/exit] Exit signals come in only four logical types: fixed holding period; target price or profit cap; the latest entry signal; a stop price.

### p.194 (actionable)
- [rule/exit] For momentum, the optimal holding period equals the average lifetime of the information-diffusion process; it shrinks over time as diffusion accelerates and competitors pile in, and estimating it from few trades risks data-snooping bias.
- [parameter/exit] Ornstein-Uhlenbeck model of mean reversion: dz = θ(μ − z)dt + dW; regress the daily spread change dz on the spread deviation to estimate θ; half-life of reversion = ln(2)/θ — the expected time to revert halfway, computed from the whole series, not just trade days, hence statistically robust.

### p.195 (actionable)
- [parameter/exit] Ex 7.5 GLD–GDX half-life: regress dz on (prevz − mean) → θ, halflife = −ln(2)/θ ≈ 7.84 days ≈ the holding period to expect before the spread becomes profitable.

### p.196 (actionable)
- [parameter/exit] Python replication: theta = −0.088423 → half-life 7.839031 days (full-sample re-run of coint: t = −3.70, p = 0.018).

### p.197 (actionable)
- [parameter/exit] R replication: hedge ratio ≈ 1.64, deltaSpread ~ 0 + prevSpread regression, half-life 7.839031 — all three languages agree.

### p.198 (actionable)
- [rule/exit] For a mean-reverting position the target price is simply μ, the historical mean; exit when the half-life elapses OR the target is hit (whichever first).
- [rule/exit] Latest-entry-signal-as-exit: when a re-run of the entry model flips sign, exit (or flip); for momentum strategies this is a justified stop-loss surrogate with no extra tunable parameter — avoiding the data-snooping an arbitrary stop price invites.

### p.199 (actionable)
- [rule/exit] A reversal model can never generate a stop loss (re-running it on a losing position just re-signals the same direction); exit via holding period or profit cap instead — the only exception is news convincing you a momentum regime has begun.
- [principle/entry] Seasonal (calendar-effect) strategies buy/sell on fixed dates each year; equity seasonality has mostly weakened or vanished (widely known), but commodity-futures seasonality persists because real economic demand drives it.

### p.200 (actionable)
- [setup/entry] January effect: small caps with the worst prior-calendar-year returns beat the best performers in January — December tax-loss selling creates artificial lows that recover; failed in 2006–2007 but spectacular in January 2008 (SocGen turmoil, emergency 75bp Fed cut — a great month for mean reversion).
- [setup/entry] Ex 7.6 backtest: S&P 600, buy the lowest prior-year-return decile, short the highest, hold through January, 5bp one-way cost.

### p.201 (actionable)
- [process/operations] Defensive backtest utilities: assert(pred) to hard-fail on violated assumptions and fwdshift(day, x) to shift a series forward — both prevent silent date misalignment.

### p.202 (actionable)
- [parameter/entry] January effect results: 2006 −2.44%, 2007 −0.68%, 2008 +8.81% portfolio returns (Python matches).

### p.203 (actionable)
- [parameter/entry] R results identical; portfolio return formula = (mean January return of losers decile − mean of winners decile)/2 − 2 × one-way cost.

### p.204 (actionable)
- [setup/entry] Heston-Sadka year-on-year seasonality: each month buy stocks that performed best in the same calendar month one year earlier, short the worst; >13%/yr before 2002 but Chan finds the effect dead since; the S&P 500 dataset used carries survivorship bias.

### p.205 (actionable)
- [process/operations] Utilities isLastTradingDayOfMonth(tday) (logical month-end mask) and generalized backshift(day, x) support month-end-only backtests.

### p.206 (actionable)
- [parameter/entry] Year-on-year strategy result: average annual return −1.27%, Sharpe −0.12 — the published seasonality no longer trades profitably.

### p.207 (actionable)
- [parameter/entry] R variant confirms: −1.14% annual, Sharpe −0.11.
- [setup/entry] Commodity seasonal survivor: gasoline — buy the May-expiry RB contract near mid-April, sell by end of April; profitable 19 of 21 years through 2015, the last 9 out-of-sample, driven by pre-summer driving-season demand.

### p.208 (actionable)
- [setup/entry] Gasoline sidebar rule: long one May RB (NYMEX unleaded gasoline) future at the close of April 13 (next trading day if holiday), exit at the close of April 25 (previous trading day if holiday); profit every year since 1995 except 2009 (−$890) and 2012 (−$7,997).
- [table/entry] Gasoline annual P&L / max drawdown table 1995–2015, 2007–2015 marked out-of-sample (e.g., 2005 +$6,985, 2008 +$9,740, 2015 +$8,539).
- [analysis/operations] Half-size mini QU contract exists but is illiquid; research lineage: Paul Kavanaugh's PFGBest seasonal tables — the broker itself failed in 2012 via client-money embezzlement.

### p.209 (actionable)
- [setup/entry] Natural gas sidebar rule: long one June NG (NYMEX natural gas) future at the close of February 25 (holiday-adjusted), exit April 15 (holiday-adjusted); profitable 14 consecutive years at writing, powered by summer air-conditioning power demand.
- [table/entry] Natural gas annual P&L / max drawdown table 1995–2016, 2008–2016 out-of-sample (e.g., 2002 +$9,860, 2008 +$10,137, 2010 −$8,360).

### p.210 (actionable)
- [analysis/entry] Natural gas OOS held up poorly (losses 2009, 2010, 2012, 2015); NG futures are notoriously volatile — Amaranth lost $6B, Bank of Montreal $450M — so size down via the half-size QG mini contract.
- [rule/validation] Once-a-year seasonal trades are hard to distinguish from data-snooping; robustness checks: try different entry/exit dates, and only trade seasonalities with a real economic rationale.

### p.211 (actionable)
- [principle/entry] If high Sharpe is the goal, trade high frequency with no overnight holds (Chan's pedestrian definition of HFT vs the experts' sub-second one).
- [principle/entry] Why HF strategies earn high Sharpe: law of large numbers — hundreds/thousands of daily bets shrink the percent deviation from a positive mean; high Sharpe then permits high leverage and stratospheric return-on-equity.

### p.212 (actionable)
- [principle/microstructure] HF strategies profit from tiny persistent inefficiencies or providing liquidity for a fee; positions are modest, so deleveraging is fast and failure mode is slow return decay, not sudden or contagious loss.
- [rule/validation] Backtesting HF strategies demands bid/ask/last data (sometimes order book) because transaction costs decide everything at minute/second horizons; often only real-time running is a true test.
- [principle/operations] HF execution is technology-bound: C-family languages and servers colocated at exchanges/backbones; hard for an independent at first but a legitimate gradual goal.

### p.213 (actionable)
- [principle/sizing] High-leverage vs high-beta: with Kelly leverage, growth ∝ Sharpe²; if two portfolios share the same average return, prefer lower risk — empirically low-beta stock portfolios have higher Sharpe, so lever them up rather than buying high-beta names.
- [parameter/sizing] Qian's risk parity: a 23/77 stock/bond allocation levered 1.8 matches 60/40 risk at higher Sharpe; the market chronically underprices high-beta stocks; caveat — fat tails warn against extreme leverage on low-beta portfolios.

### p.214 (actionable)
- [principle/analysis] Summary bullets: mean-reverting regimes are more prevalent than trending ones; mean-reversion backtests face outlier-quote and survivorship-bias traps; trends are triggered by information diffusion, large institutional order execution, or herding.

### p.215 (actionable)
- [principle/analysis] More summary: competition erodes mean-reversion opportunities and shortens momentum holding periods; CPO re-optimizes parameters daily/per-trade; stationarity/cointegration underpin pair trading; factor models linearly map fundamentals with long holding periods and long drawdowns; exit logic must match the regime; O-U half-life estimation is robust while momentum holding-period estimation is error-prone; stop loss suits momentum but never reversal; equity calendar effects died, commodity futures seasonality lives; HF Sharpe rides the law of large numbers; a levered low-beta portfolio beats an unlevered high-beta one for compounded growth.

### p.216 (skipped: chapter references)
### p.217 (actionable)
- [principle/operations] Central mystery resolved: small independents with shabby offices earn steady profits through crises that destroy star-studded funds — the explanation is capacity, not genius.

### p.218 (actionable)
- [definition/operations] Capacity = the amount of equity a strategy can generate good returns on; a high Sharpe is far easier on $100k than $100M, and low-capacity, market-maker-like strategies are the independent trader's untouchable niche.
- [principle/microstructure] Big capital must pay for liquidity, forcing long holds, macro regime exposure, headline drawdowns, competitive overleveraging, and model complexity that invites data-snooping — while still crowding into similar positions that contagion-melt down together.

### p.219 (actionable)
- [principle/operations] Institutional constraints (banned long-only, banned futures, forced sector-neutrality, forced momentum) mathematically lower any optimization's objective; managers also force fast scaling of winners and instant liquidation of losers — both non-optimal.
- [analysis/operations] Non-quantitative senior management plus mercurial tempers mean rationality is often the first casualty when money is lost.

### p.220 (actionable)
- [principle/risk] Institutional incentive asymmetry: trading other people's money has near-unlimited upside and firing as the worst downside, so fund traders are structurally pushed toward riskier strategies that slip past risk managers.
- [analysis/operations] Kerviel at Société Générale cost $7.1B and hid for three years using back-office knowledge; Chan recounts a similar IT-savvy prop trader manufacturing fake profits until a crash exposed him.

### p.221 (actionable)
- [process/operations] Growth path once Kelly-driven growth hits capacity: add strategies (higher-frequency ones need infra/tick-data spend; longer-horizon ones add capacity but need fundamental data), enter futures/FX, collaborate or hire consultants, deepen automation, hire a monitor, or take on subadvisors (iasg.com, rcmalternatives.com).
- [rule/money] Reinvest earnings in data, infrastructure, and personnel like any business; start taking outside investors when capacity exceeds what Kelly says you can prudently deploy — their fees defray infrastructure.

### p.222 (actionable)
- [process/operations] Alternative monetization: bring strategy plus track record to a larger fund or prop firm for a profit-sharing contract (QTS itself hires subadvisors to smooth returns).
- [principle/analysis] Alpha decay never stops — strategies lose potency as adoption spreads, so ongoing research is mandatory; decade-scale regime upheavals kill strategies outright, but as long as markets demand instant liquidity a profitable quant niche survives.

### p.223 (actionable)
- [process/operations] MATLAB overview: interpreted array-processing language with editor/debugger, the standard stat-arb backtesting platform for portfolio strategies infeasible in Excel.

### p.224 (actionable)
- [process/operations] MATLAB basics: no declarations, ';' suppresses output, '%' starts comments, y = 0.8*ones(1,3) mass-initializes, vectorized z = x + y replaces loops, code compiles to C/C++ executables.

### p.225 (actionable)
- [process/operations] Vector operations: subarray selection by index list (x([1 3])), row concatenation with ';' and column concatenation with ','.

### p.226 (actionable)
- [process/operations] Indexing tools: logical masks v(v<1.1), find() for index vectors, 2-D matrices, ':' whole-row/column selection, deletion via x(1,:) = [], transpose via '.

### p.227 (actionable)
- [process/operations] Cell arrays hold mixed elements (numbers, strings, arrays); long list of elementwise built-ins (sum, cumsum, corrcoef, repmat, sort, regexp, datenum, etc.); tables/timetables give labeled access like TT{'23-Oct-2020','TSLA'}.

### p.228 (actionable)
- [process/operations] Tables + synchronize/retime simplify panel data (e.g., merging P&L and allocation tables, daily→monthly resampling in one line); useful toolboxes (~$50 each for home use): Optimization, Global Optimization, Statistics and Machine Learning, Deep Learning, Signal Processing, Financial, Financial Instruments, Econometrics, Datafeed, Trading.
- [process/operations] Free user toolboxes (LeSage spatial-econometrics, Murphy Bayes Net) and building a personal utility-function library compound strategy-development productivity.

### p.229-232 (skipped: bibliography)
### p.233 (skipped: author biography)
### p.234 (skipped: no text layer)
### p.235-255 (skipped: index)
### p.256 (skipped: publisher EULA)

## Recall audit
- S1 Kelly allocation math: recalled F* = C⁻¹M with diagonal shortcut fi = mi/si², half-Kelly rationale, retail caps 2 (overnight) / 4 (intraday) with scaling by l/Σ|fi| (p.134-136). Diff vs digest: matches; retail cap and scaling formula confirmed at p.136.
- S2 Growth-rate identities: recalled g = r + S²/2 at Kelly optimum (p.136), g = m − s²/2 unlevered (p.135/137), SPY example f = 2.528, Sharpe 0.4275, growth 13.14%, Kelly f time-scale invariant (p.137). Diff: matches; SPY arithmetic mean 11.23%/sd 16.91%/rf 4% confirmed.
- S3 Kelly rebalancing behavior: recalled the $227,520→$188,892 deleveraging after a 10% loss, daily end-of-day rebalance, ~6-month lookback for 1-day holds, Kelly as max-capital guide (p.143-144). Diff: matches all figures.
- S4 Tail-risk leverage cap: recalled cap = tolerable one-period drawdown ÷ max historical loss, Black Monday 20.47% Oct 19 1987, cap ≈1 vs half-Kelly 1.26, min of the two (p.146-147). Diff: matches.
- S5 Stop-loss regime rule: recalled stops realize catastrophic losses in gaps, help only in momentum regimes; news/fundamentals → momentum, unexplained liquidity events → mean reversion; reversal models never stop out (p.147-148, 198-199). Diff: matches; added justified-stop via re-run entry signal at p.198.
- S6 Loss aversion rationality: recalled Kahneman $100/$110 coin gamble EV $5, expected growth −0.0005125/round on $1,000, Peters & Gell-Mann ensemble vs time series, "time average not ensemble average" (p.151-152). Diff: matches.
- S7 Cointegration workflow: recalled cadf t −3.18 vs cv −3.38/−3.08 → >90% cointegrated, hedge ratios 1.6766 (MATLAB) vs 1.631 (Python/R), Python test contradicting (t −2.36/p 0.34) and Chan's distrust ruling, KO/PEP counterexample t −2.14, correlation 0.4849 (p.174-181). Diff: matches; corrected hedge-ratio page cites (Python/R OLS gives 1.631 on 252-day trainset).
- S8 Half-life: recalled O-U dz = θ(μ−z)dt + dW, regress dz on spread deviation, half-life = ln(2)/θ, GLD-GDX θ −0.088423 → 7.84 days, robust because whole series used (p.194-197). Diff: matches; formula variant halflife = −log(2)/θ with negative theta confirmed in code.
- S9 CPO: recalled ML (random forest + GBDT) predicting strategy's next-day return from features (8 indicators × 2 ETFs × 7 lookbacks + 3 params = 115) and 400 daily parameter rows, argmax adoption after close, OOS Sharpe 2.325 vs 1.947 and cumulative 83% vs 73% (p.163-166, 170). Diff: matches; exit_threshold = −0.6×entry_threshold confirmed at p.165.
- S10 Seasonality + exits: recalled four exit types (p.193), January effect results −2.44/−0.68/+8.81 for 2006/07/08 (p.200-202), Heston-Sadka dead post-2002 (−1.27% ann, Sharpe −0.12, p.204-206), gasoline Apr 13→25 (19/21 yrs) and NG Feb 25→Apr 15 with OOS losses (p.207-210). Diff: matches; NG table runs to 2016 with 2008 start of OOS confirmed.

drift=0 after 2 corrections over 10 summaries

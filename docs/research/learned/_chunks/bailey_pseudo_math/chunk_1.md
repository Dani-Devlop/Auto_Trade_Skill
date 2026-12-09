# chunk_1 pages 1-32

## Coverage
- actionable: 30 pages (1-30)
- skipped: 2 pages (31-32: references list only)
- source: SSRN author version (First version Sept 2013, this version 7 Oct 2013, ssrn.com/abstract=2308659); pdf page = printed page

## Distilled notes

### p.1 (actionable)
- [parameter/validation] Bibliographic record: "Pseudo-Mathematics and Financial Charlatanism: The Effects of Backtest Overfitting on Out-of-Sample Performance", Bailey (LBNL/UC Davis), Borwein (Newcastle), Lopez de Prado (Hess Energy/LBNL), Zhu (Western Michigan); First version Sept 2013, this version 7 October 2013; electronic copy at ssrn.com/abstract=2308659.
- [condition/operations] Acknowledgments name practitioners from Moore Capital, Courant, Morgan Stanley, ETH Zurich, SAC Capital, Kepos, PIMCO and Oxford as reviewers of the argument, and DOE contract DE-AC02-05CH11231 as funding source.

### p.2 (actionable)
- [principle/analysis] ABSTRACT: high IS performance is easily achievable after backtesting a relatively small number of alternative strategy configurations; the higher the number of configurations tried, the greater the probability that the backtest is overfit.
- [definition/validation] "Backtest overfitting" coined in this paper: spuriously validating a pseudo-mathematical argument through a simulation of historical performance after trying many configurations.
- [principle/operations] Because analysts rarely report the number of configurations tried, investors cannot evaluate the degree of overfitting in most investment proposals; backtest overfitting is "particularly pernicious" because financial time series give overfitting a detrimental effect on future performance.
- [parameter/validation] Keywords and JEL codes recorded: backtest, historical simulation, probability of backtest overfitting, investment strategy, optimization, Sharpe ratio, minimum backtest length, performance degradation; JEL G0, G1, G2, G15, G24, E44.

### p.3 (actionable)
- [quote/psychology] Epigraph from Feynman [1964]: "you cannot prove a vague theory wrong [...] if the process of computing the consequences is indefinite, then with a little skill any experimental result can be made to look like the expected consequences."
- [definition/validation] Backtest defined: a historical simulation of an algorithmic investment strategy computing the P&L series the strategy would have generated over that period; popular statistics (Sharpe ratio, Information ratio) quantify return on risk.
- [definition/validation] In-sample (IS) performance = simulated over the sample used in strategy design ("learning period"/"training set"); out-of-sample (OOS) = simulated over a sample not used in design ("testing set"); a backtest is realistic when IS performance is consistent with OOS performance.
- [definition/validation] Overfitting (borrowed from machine learning): the model targets particular observations rather than general structure; example: parameters tuned to remove specific recommendations known to have lost IS - "data snooping".
- [setup/entry] Crossing moving averages momentum example: compute MA over previous m observations and MA over previous n observations (m<n); own stock X when the m-average crosses above the n-average; because sample size bounds the (m,n) combinations, it is "relatively easy" to find the pair that maximizes backtest performance.
- [principle/analysis] Hundreds of such popular strategies are "marketed to unsuspecting lay investors as mathematically sound and empirically tested."

### p.4 (actionable)
- [principle/validation] Machine-learning anti-overfitting methods fail for investment strategies for three reasons, given explicitly: (1) they require explicit point forecasts and confidence bands over a defined horizon, while trading systems emit qualitative buy/sell recommendations at random frequency with no forecast, confidence or holding period; (2) other strategy components can be overfitted even when the forecasting equation is honest - entry thresholds, risk sizing, profit-taking, stop-loss, cost of capital; (3) regression overfitting methods do not control for the number of trials attempted.
- [analysis/validation] Trial-count illustration: researcher asked for SR above 2 with AIC rejecting overfitting at 95% confidence (5% false-positive rate) is EXPECTED to find one passing specification after only 20 trials; AIC's assessment ignored the hundreds of hidden trials, so the researcher can present a spec that falsely passes AIC and shows SR>2.
- [principle/analysis] Academic studies claiming profitable strategies are "almost unanimously" based on IS statistics; Harvey, Liu and Zhu [2013] conclude "most claimed research findings are likely false" across hundreds of claimed factors.
- [process/validation] "Model sequestration" (Leinweber and Sisk [2011]): propose a strategy at a conference, announce that OOS results will be published six months later on pure not-yet-observed data - a meritorious extreme variation of hold-out; common criticism of ordinary hold-out is that the researcher had access to the full sample anyway.

### p.5 (actionable)
- [principle/validation] Section 1.1 stated intents: show that a relatively small number of trials identifies a high-backtest strategy; compute MinBTL an investor should require given N; methodology works for any performance statistic, Sharpe used only as the example.
- [analysis/psychology] Pseudoscientific vocabulary list investors are encouraged to search: "stochastic oscillators", "Fibonacci ratios", "cycles", "Elliot wave", "Golden ratio", "Hindenberg Omen", "parabolic SAR", "pivot point" - terms evoking precise mathematical concepts whose usage in finance is "in almost all cases, scientifically unsound".
- [principle/psychology] "Our silence is consent, making us accomplices in these abuses": the authors call on mathematical scientists to stop tolerating investment products misleadingly marketed as mathematically founded.
- [definition/analysis] Strategy design begins with a prior or belief (e.g. lead-lag in a yield curve betting on reversion); model forms include cointegration equations, vector-error correction models, systems of SDEs; the researcher backtests to discover optimal sample sizes, signal update frequency, entry and profit-taking thresholds, risk sizing, stop losses, maximum holding periods.

### p.6 (actionable)
- [definition/analysis] Sharpe ratio definition: ratio of average excess returns (in excess of a risk-free asset such as a Government Note) to the standard deviation of the same returns; excess returns assumed IID Normal per Eq. (1).
- [definition/validation] Because the true mean and variance are unknown, the true SR cannot be known with certainty - "Sharpe ratio calculations are likely to be the subject of substantial estimation errors" (Eq. 2).
- [parameter/validation] Lo [2002] result (Eq. 3): the estimated annualized Sharpe ratio converges (large T) to a Normal CDF transform with variance (1 - z*SR/2)/(y*q) terms; increasing q (observations per year) does NOT reduce the variance of the annualized SR distribution.
- [definition/validation] Distinction: MinTRL (Bailey and Lopez de Prado [2012]) evaluates a single realized track record (N=1); MinBTL addresses overfitting prevention when COMPARING multiple strategies - the N>1 case.

### p.7 (actionable)
- [rule/validation] PROPOSITION 1 (Eq. 4): for N IID standard-normal trial statistics, the expected maximum is approximated by (1-gamma)*Phi_inv(1-1/N) + gamma*Phi_inv(1-1/(N*e)) for N>1, with gamma the Euler-Mascheroni constant approx 0.5772156649; an upper bound is sqrt(2 ln N).
- [parameter/validation] Worked number: trying only N=10 configurations yields an EXPECTED best-IS Sharpe of 1.57 although every configuration, including the "optimal" one, has true (OOS) Sharpe zero.
- [principle/validation] As long as more than one configuration is tried (N>1) there is a non-null probability of selecting a strategy with null expected OOS performance; because the hold-out method does not take trial count into account, it cannot assess the representativeness of a backtest.

### p.8 (actionable)
- [rule/validation] THEOREM 1 (Eq. 6): MinBTL (in years) needed to avoid selecting, among N independent strategies, one with IS Sharpe SReq_bar but expected OOS Sharpe zero is derived by solving Eq. (5) for y; MinBTL must grow with N to keep the expected maximum Sharpe constant.
- [parameter/validation] Worked number: with 5 years of data and threshold SR=1, no more than 45 independent model configurations should be tried, otherwise an annualized IS Sharpe of 1 with expected OOS Sharpe of zero is "almost guaranteed".
- [rule/validation] MinBTL is explicitly "a necessary, non-sufficient condition" to avoid overfitting; a backtest can still be overfit on samples longer than MinBTL; the more precise measure is deferred to Bailey et al. [2013] (the PBO paper).
- [parameter/validation] Handy upper-bound approximation for MinBTL given in text: roughly 2*ln(N)/SR_bar^2 (in years).

### p.9 (actionable)
- [analysis/entry] Model complexity arithmetic: a 1-parameter switch (N=2) is hard to overfit; 5 parameters with 2 values each give N=2^5=32; 7 binomial independent parameters give N=2^7=128 trials with expected maximum Sharpe above 2.6.
- [condition/analysis] Physical limits: a 1-Pflop/s supercomputer performs about 2^50 raw computations per second (less than 2^58 per year); searching N=2^100 would take 2^42 supercomputer-years, so a skill-less BRUTE-FORCE perfect fit is impossible - but Theorem 1 shows perfect fitting is not needed.
- [principle/analysis] "Backtested strategies that significantly beat the market typically rely on some combination of valid insight, boosted by some degree of overfitting"; believing the inflated performance leads to over-leveraging, which is how overfitting becomes damaging.
- [principle/entry] "Most Technical Analysis strategies rely on filters, which are sets of conditions that trigger trading actions" - each filter multiplies trials, so "extra caution is warranted to guard against overfitting in using Technical Analysis strategies" and over-complex non-parametric tools such as Neural Networks and Kernel Estimators.
- [rule/operations] KEY CONCEPT (verbatim sense): a researcher who does not report the number of trials N used to identify the selected backtest configuration makes it impossible to assess the risk of overfitting; N is almost never reported, so "a large proportion of published backtests may be misleading".
- [principle/operations] Large mutual-fund groups discontinuing and replacing poor funds introduce survivorship and selection bias - the effect "is the same as that of hiding experiments and inflating expectations" even when the motivation is innocent.

### p.10 (actionable)
- [principle/psychology] The authors are not calling analysts "snake oil salesmen": most genuinely believe their backtests; hedge-fund managers are often unaware that researcher backtests may be useless; one goal is awareness that considering a backtest without controlling for the probability of overfitting is futile.
- [principle/analysis] Section 5 (no compensation effects): even if the prior is false there is always a parameter combination that is optimal IS; OOS will underperform because the chosen parameters target specific data points (buying just before a rally by chance) rather than expressing the prior.
- [setup/validation] Monte-Carlo construction: N=1000 Gaussian random walks, each T=1000 observations (one year, ~4 obs per trading day), mu=0; split 500/500 into IS/OOS; researcher sees only IS; SR computed per path on both halves.
- [analysis/validation] Figure 3 result (before selection): scatter of SR IS vs SR OOS shows no relation (intercept p-value 0.6261, slope p-value 0.7469).

### p.11 (actionable)
- [analysis/validation] Figure 4: the single path with highest IS Sharpe - its OOS half is what the investor actually receives.
- [analysis/validation] Figure 5 (selection added): expected IS performance ranges 1.2-2.6 while OOS ranges -1.5 to 1.5 around the true mean (zero); p-values 0.2146 (intercept), 0.2131 (slope); selecting optimal IS had no bearing on OOS; with a positive true mean, OOS would be positive but still inferior to IS.

### p.11-12 (actionable)
- [principle/risk] Section 6 (compensation effects): overcrowded investment opportunities, major corrections, economic cycles, reversal of financial flows, structural breaks and bubble bursts create compensation effects; when the performance series lacks memory, overfitting is neutral (OOS just falls back to the mean), but with memory IS optimization is DETRIMENTAL to OOS performance.
- [definition/analysis] Global constraint example: re-centering each path to remove its sample mean (Eq. 8) removes one degree of freedom and introduces memory.
- [rule/validation] PROPOSITION 2 (Eq. 9): for two configurations A and B of the same model, imposing a global constraint implies the compensation-effect ordering (the IS-better configuration underperforms OOS).
- [analysis/risk] Figure 6 result: adding this single global constraint makes OOS performance NEGATIVE even though the underlying process was trendless, with a strongly negative IS-OOS relation (intercept p 0.5005, slope p 0 = statistically significant); "the more we optimize IS, the worse is OOS performance."

### p.12-13 (actionable)
- [definition/analysis] Serial dependence: same detrimental effect occurs for a first-order autoregressive performance series (Eq. 10-11), a less restrictive condition than a global constraint.
- [parameter/analysis] PROPOSITION 3 (Eq. 12): half-life of an AR(1) process with autoregressive coefficient phi is ln(0.5)/ln(phi) observations; example phi=0.99 needs about 138 observations to retrace half the deviation from equilibrium (half-life concept credited to Rutherford 1907).
- [analysis/risk] Figure 7 result: re-running the Monte Carlo on the AR(1) process reproduces the significant negative IS-OOS relation (intercept p 0.4513, slope p 0); serial correlation is "a well-known statistical feature present in the performance of most hedge fund strategies".
- [rule/validation] PROPOSITION 4 (Eq. 13): the same compensation-effect conclusion as Proposition 2 holds WITHOUT a global constraint when the performance series is first-order autoregressive and stationary.

### p.13 (actionable)
- [setup/psychology] Stock-market-forecast fraud scheme: manager emails monthly forecasts to 2^n prospects (half up, half down); after each month he drops the names that received the wrong forecast and resends to the remainder; after n rounds, x = 2^0 names have seen n consecutive infallible forecasts and are tempted to hand over savings - "a fraudulent scheme based on random screening" (cites Harris [2003, p.473] for a similar example).
- [rule/risk] Defense against the scheme: require the manager to produce n large enough that manufacturing the successful experiments is uneconomic; caveat - n may be uneconomic for a skill-less manager yet still economic for a mediocre manager inflating skills.
- [principle/operations] Not reporting the number of trials N behind a successful backtest is "a similar kind of fraud": only the model that works is publicized; medical-research analogy (only best outcomes publicized) and the alltrials.net project (all results, positive and negative, made public) cited as the standard to copy.
- [principle/risk] Because compensation effects (Section 6) make overfitting detrimental, "the customary disclaimer 'past performance is not an indicator of future results' is too optimistic" - when overfitting is not controlled, good backtest performance is an indicator of NEGATIVE future results.

### p.14 (actionable)
- [setup/entry] Section 8 context: institutional asset managers act predictably on a regular calendar (PIMCO rebalancing duration, Goldman/AIG/JP Morgan/Morgan Stanley rolling commodity holdings, Fidelity/BlackRock month-end flows, Treasury auctions, de-levering before payroll/FOMC/GDP, tax effects end-December and mid-April, electoral cycles) - hence hedge funds' fondness for seasonal strategies.
- [definition/entry] The seasonal research question "Is there a time interval every _____ when I would have made money on a regular basis?" (day/week/month/quarter/auction/NFP/ECB/presidential year) is flagged as dangerous: "there is always a time interval that is arbitrarily 'optimal', regardless of the cause."
- [analysis/entry] Doyle and Chen [2009] show the weekday effect "wanders"; Hirsch [1987] ("Do not sell stocks on Monday"), the 45th-edition Stock Trader's Almanac, the "Santa Claus Rally", the quadrennial political cycle and the "Best Six Consecutive Months" (Nov-Apr) are listed as popular seasonal claims that random data can mimic.
- [principle/analysis] OOS disappointment of a seasonal strategy is NOT evidence the market arbitragued it away - "the effect was never there, it was just a random pattern that gave rise to an overfitted trading rule."

### p.15 (actionable)
- [setup/entry] Worked EXAMPLE: optimal monthly trading rule over 4 customary parameters - Entry_day in [1,...,22], Holding_period in [1,...,20], Stop_loss in [0,...,10] (multiples of volatility), Side in {-1,1} - forming a 4-dimensional mesh of 8,800 nodes.
- [parameter/entry] On 1000 daily prices (~4 years) of a pure random walk, the optimal node is Entry_day=11, Holding_period=4, Stop_loss=-1, Side=1 with annualized Sharpe 1.27 (Figure 8).
- [analysis/validation] That backtest also passes significance tests: PSR-Stat = 2.83 implies less than 1% probability the true Sharpe is below 0 (Bailey and Lopez de Prado [2012]); what the analysis MISSES is the probability that the backtest is overfit - the subject of Bailey et al. [2013].
- [rule/validation] Closing warning of the example: "the reader would be well advised to remain highly suspicious of backtests and of researchers who fail to report the number of trials attempted"; the experiment is reproducible from the paper's Python implementation (Appendix 4) and generalizes to trend-following, momentum, mean-reversion and event-driven claims.

### p.16 (actionable)
- [quote/psychology] Conclusions open with Fermi recalling von Neumann: "with four parameters I can fit an elephant, and with five I can make him wiggle his trunk" (Mayer et al. [2010]) - and the paper notes the same bitter truth applies to backtesting with peculiarities.
- [principle/validation] Backtest overfitting is "difficult indeed to avoid"; any perseverant researcher will find a backtest with a desired Sharpe ratio regardless of requested sample length; complexity is only one facilitator.
- [principle/operations] Since most published backtests do not report trials attempted, many may be overfitted; allocating capital to them yields performance around zero if the process has no memory, potentially significantly negative if it has memory.
- [rule/risk] Final normative rules: the more trials an analyst executes, the higher the IS Sharpe an investor should demand (MinBTL logic); overfitting is suspected as "a large part of the reason why so many algorithmic or systematic hedge funds do not live up to the elevated expectations generated by their managers."

### p.17-19 (actionable)
- [analysis/validation] Appendix A.1 (proof of Proposition 1): the maximum of IID Gaussian draws converges to a Gumbel distribution via the Fisher-Tippet-Gnedenko theorem (Gaussian is in the Gumbel Maximum Domain of Attraction); normalizing constants from Embrechts et al. [2003, pp.138-147] and Resnick [1987]; the expected value of the normalized maximum converges to the Euler-Mascheroni constant, yielding Eq. (4).
- [analysis/validation] Appendix A.2 (proof of Proposition 2 / Eq. 9): algebra on two configurations A, B of the same model under the global constraint produces the compensation ordering.

### p.20-22 (actionable)
- [analysis/validation] Appendix A.3 (Propositions 3-4, Eqs. 12-13): half-life ln(0.5)/ln(phi) derivation for AR(1) and the memory-based compensation proof without a global constraint.
- [process/validation] Appendix A.4: Python implementation of the 8,800-node seasonal-rule experiment (the fraud-reproduction recipe), intended to let readers demonstrate overfitting for trend/momentum/mean-reversion/event-driven claims.

### p.23 (actionable, figure)
- [figure/validation] Figure 1 "Overfitting a backtest results as the number of trials grows" (p.23): expected Sharpe ratio of the optimal IS strategy plotted against N (blue dotted line = upper bound sqrt(2 ln N) per appendix text); renders to inbox/raw/batch7/figures_bailey_pseudo_math/appendix-23.png (150dpi); description from caption + appendix derivation text (vector plot, not visually inspected).

### p.24 (actionable, figure)
- [figure/validation] Figure 2 "Minimum Backtest Length needed to avoid overfitting" (p.24): trade-off curve between trials N (x-axis) and MinBTL in years (y-axis) at threshold SR=1; renders to appendix-24.png (150dpi); description from caption + Theorem 1 text.

### p.25 (actionable, figure)
- [figure/validation] Figure 3 "Performance IS vs. OOS before introducing strategy selection" (p.25): scatter of SR IS (x) vs SR OOS (y) for mu=0, N=1000, T=1000; circular cloud centered at (0,0) proving IS optimization has no bearing on OOS without memory; VERIFIED VISUALLY against 150dpi render (page-25.png): regression box reads "[SR a posteriori]=0.01+0.01*[SR a priori]+err | adjR2=-0.0".

### p.26 (actionable, figure)
- [figure/validation] Figure 4 "Performance IS vs. performance OOS for one path" (p.26): single random-walk path split IS/OOS showing the IS-optimized half against the OOS half the investor receives; description from caption + surrounding text; render page-26.png.

### p.27 (actionable, figure)
- [figure/validation] Figure 5 "Performance degradation after introducing strategy selection" (p.27): after model selection IS SRs range 1.2-2.6 while OOS SRs scatter -1.5..1.5 around zero; description from caption + text; render page-27.png.

### p.28 (actionable, figure)
- [figure/validation] Figure 6 "Performance degradation as a result of strategy selection" (p.28): re-centered (global-constraint) paths show SIGNIFICANT NEGATIVE IS-OOS relation - the more optimized IS, the worse OOS; description from caption + text (p-values 0.5005/0); render page-28.png.

### p.29 (actionable, figure)
- [figure/validation] Figure 7 (p.29): same negative IS-OOS relation under AR(1) serial dependence (p-values 0.4513/0); description from caption + text; render page-29.png.

### p.30 (actionable, figure)
- [figure/validation] Figure 8 "Backtested performance of a seasonal strategy (example 1)" (p.30): the 1000-day random walk and the overfit optimal node (Entry_day=11, Holding=4, SL=-1, Side=1, SR 1.27); description from caption + text; render page-30.png.

### p.31-32 (skipped)
- Skipped: references list (Bailey et al. 2013 PBO ssrn 2326253; Bailey-Lopez de Prado 2012 SR Efficient Frontier ssrn 1821643; Doyle-Chen 2009; Embrechts et al. 2003; Resnick 1987; Harris 2003; Harvey-Liu-Zhu 2013; Lo 2002; Mayer et al. 2010; Hirsch 1987; Leinweber-Sisk 2011; Stodden et al. 2013; Schorfheide-Wolpin 2012; Weiss-Kulikowski 1990) - no strategy content.

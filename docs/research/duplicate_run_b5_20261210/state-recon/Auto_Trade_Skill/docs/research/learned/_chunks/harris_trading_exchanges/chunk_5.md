# chunk_5 pages 441-550
Source: Larry Harris, "Trading and Exchanges" (OUP 2003), pdf p.441-550 = book p.428-537 (offset -13): end of ch.21 Liquidity & Transaction Cost Measurement, ch.22 Performance Evaluation and Prediction, Part III opener (market structures), ch.23 Index and Portfolio Markets, ch.24 Specialists, ch.25 Internalization/Preferencing/Crossing, start of ch.26 Competition Within and Among Markets.

## Coverage
- actionable: 108 pages (441-445, 447-494, 496-550)
- skipped: 2 pages (p.446: chart-only — full-page scan of Table 21-1, text layer is dot artifacts, content unrecoverable; p.495: blank — page contains only a scanner watermark URL)

## Distilled notes

### p.441 (actionable)
- [rule/execution cost] To detect trade-timing skill, the benchmark price must not depend on trade time; the effective spread fails because it uses the contemporaneous quote midpoint, which a timing broker can exploit invisibly (p.441)
- [condition/execution cost] Estimator accuracy conflicts with timing power: accurate cost estimates want benchmarks near the trade, timing detection wants distant ones — so timing measurement requires analyzing many trades (p.441)
- [example/execution cost] Split-order example: 4,000-share buy split 2x2,000 fills at 30.10 then 30.20 as quotes shift from 30/30.10 to 30.10/30.20; each shows a 0.05/share liquidity premium (200 dollars) though the second trade is costlier because the first moved quotes; if the trader is the day's only buyer, VWAP shows zero cost despite spread and impact paid (p.441)

### p.442 (actionable)
- [rule/execution cost] The split-order problem arises whenever the benchmark depends on the order's own fills: effective-spread and VWAP estimators understate total cost; implementation shortfall, using a benchmark fixed before impact, is immune (p.442)
- [example/execution cost] Same 4,000-share example vs decision midpoint 30.05: implementation shortfall books 5c first trade + 15c second = 10c/share, 400 dollars total — the true economic cost (p.442)
- [example/execution cost] Closing-price benchmark (30.20) yields −10c and 0c = −200 dollars apparent profit, but realizing it via 30.10/30.00 exits would convert to a 400-dollar round-trip loss; negative measured costs are just unrealized profits (p.442)

### p.443 (actionable)
- [warning/execution cost] Opening-price benchmarks bias cost measurement by strategy style: momentum traders (buy after rises) overstate costs, contrarians understate them; VWAP benchmarks are biased the same way (p.443)
- [warning/execution cost] Informed traders' costs are understated by any benchmark set after their trades: informed traders show smaller realized spreads than effective spreads — a speculation profit, not implementation quality (p.443)
- [condition/execution cost] Informed-trader bias grows with benchmark lag — worst for closing-price, less for VWAP — and is most acute when trading short-lived information that quickly becomes public (p.443)

### p.444 (actionable)
- [definition/execution cost] Gaming: a broker arranges trades to optimize the evaluation metric instead of best execution; it occurs whenever the benchmark price moves with the broker's own timing choices (p.444)
- [example/execution cost] Effective-spread gaming = always offer liquidity, never take it, re-pricing when the market walks away: measured costs always look negative while impatient clients get poor fills; with an opening benchmark a broker delays rising-price buys to the next day (p.444)
- [rule/execution cost] Gaming defense: average benchmarks over long windows (week vs day VWAP) so delaying no longer refreshes the benchmark — paid for by extra noise in the estimate (p.444)

### p.445 (actionable)
- [analysis/execution cost] Practical estimator choice: retail traders use effective spread (roughly unbiased for small orders); sponsors who don't know when managers ordered use VWAP — its bias/gaming/noise is still milder than opening or closing benchmarks (p.445)
- [table/execution cost] Table 21-1 summarizes the properties of the price-benchmark transaction cost estimators; it is a full-page graphic on p.446 whose text did not survive extraction (p.445)

### p.447 (actionable)
- [principle/microstructure] Aggressive trades push prices, and prices reverse once value traders see the profit opportunity — reversals run from intraday to multi-month horizons (p.447)
- [formula/execution cost] Average absolute transaction price change exactly equals the bid/ask spread only if quotes are constant and all trades print at bid/ask; it overestimates when quote increments exceed the spread and underestimates otherwise; trimming extreme price changes helps (p.447)
- [formula/execution cost] Roll serial-covariance estimator: Effective Spread = 2*sqrt(−SCov); unbiased only for large samples, random equal-probability buy/sell arrivals, quote changes uncorrelated with trader arrivals — violations make it understate, so use only when no quote data exist (p.447)
- [definition/execution cost] Missed trade opportunity cost = unfilled size × signed distance between a subsequent price and a benchmark; failing to trade often costs more than trading (p.447)

### p.448 (actionable)
- [formula/execution cost] Glosten-Harris order-flow model: Pt = Vt + Θt; transitory component Θt = a·Qt + b·Qt·Sizet (fixed plus proportional in signed size); permanent-value change ΔVt = Λ·Qt·Sizet + εt; regress price changes on signed size, change of sign, and change of signed size (p.448)
- [definition/microstructure] Permanent price effect = adverse-selection component from dealers' inferences about informed flow; transitory effect = liquidity-supply cost — the mapping from Glosten-Milgrom spread components to price effects (p.448)

### p.449 (actionable)
- [example/execution cost] DINE example: decided to sell 100,000 shares at 1.00-dollar midpoint, only 30,000 filled, price later 82 cents — implementation-shortfall missed-opportunity cost = 70,000 × 18c = 12,600 dollars (p.449)
- [condition/execution cost] Two extra problems for opportunity costs: measurement date (a rebound to 1.00 makes it zero; the counterfactual full fill would have earned 18,000 dollars more) and whether the order was real — a wishful 4-million-share sell (10% of shares out, 50x the 80,000-share ADV) implies an absurd 714,600-dollar cost (p.449)
- [rule/execution cost] Measure opportunity costs against the same benchmark used for transaction costs so both are comparable; in practice monitor that unfilled orders had reasonable sizes rather than modeling counterfactual prices (p.449)

### p.450 (actionable)
- [figure/execution cost] Plexus iceberg decomposition of implementation shortfall: manager timing (decision price → desk submission), trader timing (desk submission → broker release), market impact (broker release → execution, intraday), missed trade opportunity (decision → 30 trading days later, on the unfilled part); the four components sum to total shortfall (p.450)
- [parameter/execution cost] Plexus magnitudes: visible costs — 12bp commissions + 20bp market impact; hidden costs — 53bp timing + 16bp missed trades; hidden costs dominate and shifting costs between buckets is the trap to avoid (p.450)

### p.451 (actionable)
- [rule/execution cost] Aggressiveness optimum: trade faster if the transaction cost saved exceeds the opportunity cost added, slower if the reverse; in practice most traders assume marginal cost = average cost per unit (p.451)
- [condition/execution cost] Few traders estimate marginal costs at all — the average-cost proxy drives aggressiveness choices, and it misleads exactly when liquidity shifts inside the order's execution window (p.451)

### p.452 (actionable)
- [warning/execution cost] The marginal=average shortcut holds only while liquidity is stable; liquidity demonstrably varies through time, so traders model that variation to predict their costs (p.452)
- [analysis/execution cost] Cost-prediction regressions use three variable families: order traits (size, price placement), contemporaneous conditions (spread, displayed depth, recent volume, momentum, uptick-vs-downtick money flow), and general conditions (average volume, volatility, market cap as liquidity proxy) (p.452)
- [rule/system_design] Strategists must tell traders why they trade and set price limits equal to the information's value; holders of short-lived information should willingly pay heavy transaction costs rather than miss the trade (p.452)

### p.453 (actionable)
- [principle/psychology] Joint incentive contracts that reward total performance make strategists and traders cooperate; contracts that apportion results separately turn them into adversaries who blame each other (p.453)
- [analysis/system_design] Do not reward strategists for blaming traders when their strategies cannot be profitably implemented, nor traders for blaming strategists when orders are unrealistically large — evaluate the joint operation (p.453)

### p.454 (actionable)
- [principle/portfolio] Chapter takeaway: good managers consider transaction costs when making portfolio composition decisions (p.454)
- [analysis/execution cost] Question set flags a benchmark variant: use ask prices as buy benchmarks and bid prices as sell benchmarks instead of quote midpoints — a conservative implementation-shortfall twist worth backtesting comparisons (p.454)

### p.455 (actionable)
- [principle/analysis] Ch.22 opener: predicting prices is hard; persistent losers should stop trading because they trail buy-and-hold index funds; the speculator's most important decision is whether to trade at all (p.455)
- [definition/portfolio] Active managers speculate trying to exploit opportunities; passive managers buy-and-hold, with index replication the dominant passive strategy (p.455)

### p.456 (actionable)
- [principle/validation] The demonstrated limits of performance evaluation explain why index markets are so popular — sponsors who cannot pick skilled managers rationally index (p.456)
- [definition/portfolio] Performance-contingent management contracts are designed to align manager and client incentives, but designing them well requires appreciating evaluation limits (p.456)

### p.457 (actionable)
- [example/analysis] Sizzler sidebar: 65 company + 200 franchised restaurants, 1998 Chapter 11, researched turnaround story — then July 2000 E. coli outbreak (42 patrons infected, 17 hospitalized, one child died) knocked the stock down 35%; thoroughly researched theses still carry unhedgeable event risk (p.457)
- [principle/analysis] A rising tide lifts all boats: market moves can mask inept management (up-markets) or drown skilled management (down-markets); evaluation must strip out uncontrolled, unforecastable factors (p.457)

### p.458 (actionable)
- [table/psychology] Luck x skill 2x2 grid: lucky+skilled "Blessed", lucky+unskilled "Insufferable", unlucky+skilled "Cursed", unlucky+unskilled "Doomed" — luck is random and independent of skill, so single outcomes identify nothing (p.458)
- [warning/psychology] The grid explains short-sample illusions: a lucky unskilled manager outscores an unlucky skilled one, and neither ranking tells you who will win next period (p.458)

### p.459 (actionable)
- [example/validation] Beardstown Ladies: claimed 23.4%/yr over 10 years to 1993; audited recomputation found 9.1%/yr vs the S&P 500's 14.9% — the gap came from investment accounting error (apparently a 2-year return mistaken for a 10-year, or uncounted cash contributions) (p.459)
- [formula/portfolio] Internal rate of return = compounded rate that replicates the portfolio's capital flows between beginning and ending values — approximately a time- and value-weighted geometric average of returns between flows (p.459)

### p.460 (actionable)
- [formula/portfolio] Holding period return assumes all distributions are reinvested and answers what one dollar invested at period start became; HPR and IRR diverge when capital additions/distributions are not pro rata (p.460)
- [formula/portfolio] Split total return into current yield (income/portfolio value; e.g., 10-million dividends on 100-million = 10%) and capital gains return (total − yield); the split matters when income and gains are taxed differently (p.460)
- [example/psychology] "When is 100−50=0?": +100% then −50% sums arithmetically to +50% but geometric HPR is exactly 0; ProFunds UltraOTC fell 94.7% (Mar 10–Apr 4, 2001) then rose 95.6% (Apr 4–May 2) — 10,000 dollars became 1,037 dollars (p.460)
- [definition/portfolio] Relative return = portfolio return minus a benchmark return chosen to represent no-active-management performance (p.460)

### p.461 (actionable)
- [warning/validation] Smoothing illiquid valuations: managers mark slowly, especially on declines, so reported risk understates true risk; withdrawals force sales below last marks and returns crash — positive serial correlation in reported returns is the smoothing fingerprint (p.461)
- [definition/portfolio] A benchmark's job is removing noise not attributable to the manager; market-adjusted return = portfolio return − market index return (e.g., +10% and −15% in the worked example) (p.461)
- [definition/risk] Beta scales market exposure: a 0.5-beta stock moves 0.5% per 1% market move; portfolio beta is the value-weighted average of security betas, and the market's own beta is 1 by construction (p.461)
- [example/regulation] AIMR-PPS sidebar: presentation standards exist because exotic contracts, infrequently traded instruments, FX, and ownership structures let reasonable people compute different results from the same data (p.461)

### p.462 (actionable)
- [table/portfolio] Table 22-1 benchmark indexes by asset class: large-cap US = S&P 500/S&P 100/Russell 1000/NYSE Composite; small-cap = Russell 2000/Wilshire 1750; total market = Russell 3000/Wilshire 5000; utilities; oil (CBOE OIX); large-cap tech = Nasdaq 100; country = DAX, FTSE 100, TOPIX, Nikkei 225, CAC 40; world/regional = MSCI; commodity/hedge = LIBOR, GSCI, 3-month T-bills; corporate/high-yield/municipal = Lehman and Merrill indexes; money market = 6-month T-bills (p.462)
- [rule/portfolio] Match the benchmark to the asset class held — using an equity index against a hedge-fund-style book (LIBOR/GSCI class) guarantees spurious conclusions (p.462)

### p.463 (actionable)
- [condition/portfolio] Low-beta portfolios trail rising markets and beat falling ones; high-beta portfolios do the reverse; risk-adjusted excess return = raw return − beta×market return, the realized alpha (p.463)
- [formula/portfolio] Return decomposition: Raw Return = Excess Return + Market-Timing Return + Market Return, where timing return = beta×market − market; managers time by shifting beta (cash, futures, puts/calls, shorting); compute frequently because beta moves with each trade; extend to multifactor (size, growth) models (p.463)
- [example/psychology] Foolish John: made 23% while the S&P made 33% (−10% relative); next year he lost 20% vs −10% market — two-year HPR −1.6% vs S&P +19.7% and savings-account +10.3%; wrong reference frame turns luck into overconfidence (p.463)

### p.464 (actionable)
- [formula/portfolio] Buy-and-hold benchmark = the beginning-of-period untraded portfolio; portfolio return minus it measures the manager's direct contribution, but it credits multi-year ideas only to their first period, biasing managers toward short-term ideas and year-end delay; a deferred benchmark (all trades valued one year later) fixes it (p.464)
- [condition/validation] Predicting from past performance requires three conditions: past results reflected skill, those skills still work in current conditions, and the manager still has them; any failure makes the prediction worthless (p.464)
- [example/regulation] Reg FD (2000) sidebar: material information must be disclosed publicly at once, so the interview-access skills that once produced informational edge no longer predict performance (p.464)

### p.465 (actionable)
- [condition/validation] Two ways to test luck-vs-skill: analytic (identify the actual skills that produced results — very hard) or statistical (show luck alone can't explain them); the statistical route has its own difficulties (p.465)
- [example/psychology] "Our Faith in Past Performance" sidebar: people assume good past performance implies good future performance — the premise this whole chapter dismantles (p.465)

### p.466 (actionable)
- [principle/validation] Even highly skilled managers should not show remarkably large average returns; expect modest skill before running any test (p.466)
- [analysis/validation] The statistical question is whether observed performance exceeds what luck alone could explain; return distributions give the probability of every possible outcome, which is how statisticians set that bar (p.466)

### p.467 (actionable)
- [parameter/validation] t-test critical values scale with confidence: 95% confidence uses the standard high cutoff, 90% confidence only 1.31, 50% confidence 0; significance level = 1 − confidence (p.467)
- [condition/validation] Why the t-test works: luck is random and nets out over time, skill is systematic; power rises when confidence falls, skill rises, luck matters less, and more years of data are used (p.467)
- [example/psychology] Student's t sidebar: W.S. Gosset invented the t-test in 1908 for Guinness brewery quality control and published under the pseudonym "Student" (p.467)

### p.468 (actionable)
- [parameter/validation] Calibrate expected skill realistically: competition among informed traders, information costs, and market efficiency make 2%/year average outperformance the level that would delight most professionals (p.468)
- [analysis/portfolio] Any celebrated record must be judged against this modest skill ceiling — the chapter next puts famous managers' numbers into exactly this perspective (p.468)

### p.469 (actionable)
- [table/validation] Table 22-2 power of a one-sided t-test (monthly returns, annual SD 7%): with 0% skill power equals confidence; with 2% skill — 50% confidence gives 61/74/82% power at 1/5/10 years, 75% gives 34/48/59%, 95% gives 8/15/23%; with 4% skill — 50% gives 71/90/96%, 75% gives 45/72/87%, 95% gives 12/35/56% (p.469)
- [warning/validation] At the conventional 95% confidence and a realistic 2% skill, a decade of data still only detects skill 23% of the time — most genuinely skilled managers fail the test (p.469)

### p.470 (actionable)
- [warning/validation] A coin flip identifies "skilled" 50% of the time — better than a 95%-confidence t-test on 1-5 years of a 2%-skill manager; the data most evaluators have simply cannot separate skill from luck (p.470)
- [example/psychology] "One Year of Data Just Doesn't Cut It" sidebar: many decisions get made on a single year of returns — statistically indefensible (p.470)

### p.471 (actionable)
- [rule/validation] Choose confidence and power from decision economics: demand high power when expected profits from a correct hire are large, high confidence when the index-fund alternative is attractive; good decisions don't always need textbook 95% levels (p.471)
- [analysis/analysis] The evaluator sets confidence (which implies power) ex ante; the two errors — hiring an unskilled manager and skipping a skilled one — carry different costs whose relative sizes define the optimal test (p.471)

### p.472 (actionable)
- [formula/analysis] Four-state manager-selection table: unskilled+test-negative → index fund at −0.15%/yr market-adjusted; unskilled+test-positive → −2.00%/yr (Type I error); skilled+test-positive → +1.00%/yr; skilled+test-negative → index fund −0.15% (Type II error); probabilities are confidence×P(unskilled), (1−confidence)×P(unskilled), power×P(skilled), (1−power)×P(skilled) (p.472)
- [formula/analysis] Table 22-4's consequence grid — active manager +1.00%/yr if skilled, −2.00%/yr if not, index fund −0.15%/yr either way — is maximized over confidence for each sample size (p.472)

### p.473 (actionable)
- [table/validation] Table 22-5 optimal t-test design by years of monthly returns: 1yr → 100% confidence/0% power/0.000% expected excess; 2yr → 99/4/0.001; 5yr → 95/24/0.030; 10yr → 94/42/0.086; 20yr → 94/64/0.171; 50yr → 97/87/0.298 (p.473)
- [parameter/validation] Assumptions behind Table 22-5: skilled managers beat the index by 1.15%/yr and only 1/3 of managers are skilled, so a perfect test would yield 0.383%/yr — even 50 years of data captures only 0.298% of it (p.473)
- [analysis/portfolio] The manager-selection option is worth just 8.6bp/yr with 10 years of data — most investors rationally skip it and index (p.473)

### p.474 (actionable)
- [warning/backtest] Testing a manager you chose because he performed well is conditional sampling: standard tests always answer "skilled"; the correct test asks whether he beats the best of the whole (mostly unseen) manager population (p.474)
- [definition/backtest] The proper null is crowd-luck: evaluate the winner's record against the return distribution of the luckiest managers in a group of known size, not against a random manager's (p.474)

### p.475 (actionable)
- [table/backtest] Table 22-6 (unskilled managers, annual market-adjusted SD 7%): the best of 100,000 managers over 1 year shows median 30.4% (75th 31.7, 95th 34.2); over 5 years 13.6%; over 10 years 9.6%; the 99th-percentile manager sits near 16.3/7.3/5.1% for 1/5/10-year periods (p.475)
- [warning/backtest] The luckiest managers also run the least diversified portfolios, so their true market-adjusted SD exceeds the 7% assumed — crowd-winner luck is understated by the table (p.475)

### p.476 (actionable)
- [example/validation] Buffet sidebar: Berkshire book value grew 2,078-fold through Dec 2000 (23.6%/yr vs S&P 11.8%/yr); naive t-stat 4.9 (p=0.0011%) is wrong because he's a selected winner; proper test — best of 10,000 zero-skill managers with SD 14.3% beats the market by ≥11.8%/yr with 0.5% probability (5% at 100,000 managers) → Buffet is probably skilled (p.476)
- [analysis/validation] Skill-vs-luck is a low signal-to-noise problem: the skill signal is tiny relative to the noise of unanticipated factors (p.476)

### p.477 (actionable)
- [warning/backtest] Real managers cluster into similar strategies, so their market-adjusted returns are correlated; Table 22-6 assumed zero correlation and therefore understates how good the luckiest of a correlated crowd looks (p.477)
- [condition/backtest] Correlated strategies shrink the number of independent luck trials in a crowd — selection bias among crowd winners is worse than independent-trials math implies (p.477)

### p.478 (actionable)
- [definition/portfolio] Closet indexers: active managers whose portfolios nearly replicate their benchmark; high correlation makes significant outperformance nearly impossible but also makes significant underperformance rare — a career-risk choice, not a client-serving one (p.478)
- [condition/portfolio] Closet indexing is rational for the manager: benchmark-hugging collects active fees while nearly eliminating the tracking error that loses clients (p.478)

### p.479 (actionable)
- [parameter/validation] Discriminating skill with high precision would require a model explaining 98.6% of return variation; factor models reach R² below 90% on annual data; the plain market-adjusted model has R² = 81% when portfolio SD is 16% and market-adjusted SD is 7% (p.479)
- [condition/backtest] Statistical power comes from sample-period length, not sampling frequency (a 10-year window is 10 annual, 120 monthly, ~522 weekly returns); sampling more often helps only when total observations are under ~20 (p.479)
- [example/psychology] "A Good Dissertation Topic" sidebar: skilled managers should perform better in liquid markets, so skill tests should condition on time-varying liquidity — no such test exists (p.479)

### p.480 (actionable)
- [warning/backtest] Two data-quality failure modes: distributional shape (some strategies produce wildly non-normal returns) and data accuracy (malice, negligence, or oversight misreport performance); ignoring either risks ruinous decisions (p.480)
- [warning/psychology] The stakes are total loss, not mere miscalibration — investors who ignore distribution and accuracy problems can lose their entire savings (p.480)

### p.481 (actionable)
- [warning/backtest] "Sell volatility" scheme: smooth high-return distributions from short-option-like strategies make t-test confidence and power wildly wrong vs normal-distribution assumptions — the returns look statistically bulletproof while carrying hidden tail risk (p.481)
- [warning/backtest] The peso problem is the extreme asymmetric case: long small gains punctuated by rare huge losses defeat naive significance testing (p.481)

### p.482 (actionable)
- [example/risk] St. Petersburg paradox: doubling-down wins 1 dollar per sequence with infinite wealth, but any finite bankroll eventually goes broke even flipping a fair coin; the paradox survives regardless of odds (p.482)
- [warning/psychology] Enhanced-index managers exploit the same structure: hold the index and double down on losing side-bets — beats the market in most periods until bankruptcy; it appeals to managers avoiding the psychological cost of admitting a bad idea (p.482)

### p.483 (actionable)
- [warning/backtest] Return smoothing corrupts statistics mechanically: lower volatility → lower standard errors → inflated t-ratios → overconfident conclusions; smoothing delays loss recognition, so the eventual revaluation prints as an artificial peso problem (p.483)
- [definition/psychology] Pyramid (Ponzi) schemes pay old investors with new capital; returns look spectacularly skilled until the base stops growing; the only defense is verifying actual assets and income against reports — a performance record is no substitute for due diligence (p.483)

### p.484 (actionable)
- [example/psychology] Ponzi sidebar: Charles Ponzi's Securities Exchange Company (Boston, Dec 1919) purportedly arbitrated postal reply coupons (a 1906 60+-country postal convention product) while running the classic pyramid (p.484)
- [definition/psychology] A plausible trading narrative wrapped a pure redistribution fraud — the story structure, not the instrument, is what to recognize (p.484)

### p.485 (actionable)
- [warning/backtest] Fund-family sample selection: every fund in a family can honestly beat its own benchmark while the family's overall record is misleading — the blind-men-and-elephant of performance marketing (p.485)
- [warning/backtest] Each marketed fund is itself a selected sample: the literature you can read reflects the family's launch and closure choices, not all attempts (p.485)

### p.486 (actionable)
- [example/backtest] Mail-fraud scheme: write 20,480 people opposite market predictions, halve the list monthly by correctness; after 10 rounds, 20 people (20 = 20480/2^10) have seen 10/10 correct calls, plus 200 at 9/10 and 900 at 8/10 — apparent genius manufactured purely by selection (p.486)
- [warning/backtest] Survivorship inference rule: judge any great record against the full sample of managers/newsletters that ever existed, including the failures nobody publicizes (p.486)

### p.487 (actionable)
- [definition/backtest] Regression to the mean: selection inflates only past averages, never future ones; when the past average is selection-driven, the subsequent average is reliably lower — the gap between the two is the selection-bias diagnostic (p.487)
- [rule/backtest] Compare a claimed past average with subsequent returns on the same process: a large drop is evidence of selection, not of deteriorating skill (p.487)

### p.488 (actionable)
- [example/validation] Buffet reconsidered: book value beat the S&P by 13.2%/yr over 1965-1990 but only 6.84%/yr over 1990-2000 — classic regression toward the mean; the clean out-of-sample 1991-2000 t-stat is 1.95 (p slightly above 4%, i.e., 1 in 25 unskilled managers would do better) → still probably skilled (p.488)
- [warning/psychology] Winners reach our attention far more than losers, and self-attribution (own wins = skill, own losses = luck) is the most dangerous selection bias we face (p.488)
- [example/psychology] "More Caveman Psychology" sidebar: evolution hardwired us to find causes for every event, which is why we prefer skill explanations to luck explanations (p.488)

### p.489 (actionable)
- [principle/psychology] Absolute advantage ≠ winning: a 2:20 marathoner wins nearly every local race but is merely ordinary against Olympic-class fields; only performance relative to actual opponents matters (p.489)
- [principle/portfolio] Trading is a tournament against other skilled, adaptive players — measure strategies against the opponent pool, never against an absolute skill bar (p.489)

### p.490 (actionable)
- [table/analysis] Table 22-8, individual factors correlated with trading/manager performance: intelligence, experience, education/training, creativity, memory, discipline, organizational skills, drive, performance-linked compensation, interpersonal skills, presentation skills — each with observable indicators (test scores, written insights, years of experience, consistency, working hours, poker skill) (p.490)
- [warning/validation] Prediction from past performance is essentially worthless statistically: skill's typical contribution is too small relative to noise from competitive trading that makes prices unpredictable (p.490)

### p.491 (actionable)
- [table/analysis] Table 22-9, firm-level factors: qualified personnel, information resources (databases, correspondent networks), research, organizational structure, internal controls (risk management, audit), trading facilities, leadership (p.491)
- [analysis/portfolio] Skilled managers do exist (per the strategy chapters 10-12) and some may beat the market by more than 2%/yr — but past returns alone cannot identify them; screen on the characteristic factors instead (p.491)

### p.492 (actionable)
- [principle/psychology] Survival is a game against nature, which does not adapt against us; trading is zero-sum against competitors who constantly adapt — this asymmetry explains why evolutionary success bred no trading instinct (p.492)
- [principle/analysis] Profitable edges decay because the environment fights back: any recurring strategy invites adaptive counter-strategies from other traders (p.492)

### p.493 (actionable)
- [principle/portfolio] The single best skill indicator: can the manager clearly articulate the comparative advantage that generates profits in the zero-sum game; managers who confuse absolute with comparative advantage should be avoided (p.493)
- [analysis/portfolio] Managers who do not constantly think about their comparative advantages cannot know when they should trade — trade timing derives from advantage, not from opportunity-spotting alone (p.493)

### p.494 (actionable)
- [analysis/portfolio] Question set: do the chapter's evaluation principles transfer to corporate managers of real assets; how do closed-end fund discount/premium dynamics differ from open-end evaluation (p.494)
- [definition/portfolio] Closed-end funds are corporations holding financial portfolios whose shares trade only in the secondary market — no direct purchases or redemptions with the fund (p.494)

### p.496 (actionable)
- [analysis/market_structure] Final part opener (economics of market structures): ch.23 index markets (uninformed traders benefit), ch.24 specialists (compelled liquidity needs offsetting benefits), ch.25 internalization/preferencing, ch.26 consolidation vs fragmentation, ch.27 screen-vs-floor, ch.28 extreme volatility and circuit breakers, ch.29 insider-trading prohibition (mostly labor economics) (p.496)
- [principle/market_structure] Specialists are broker-dealers compelled by exchanges and regulators to supply liquidity they would not freely choose — they must extract offsetting benefits from their unique positions, the running thesis of the part (p.496)

### p.497 (actionable)
- [definition/market_structure] Ch.23 opener: index trading is a landmark 20th-century financial innovation — dollar volume in equity index products now exceeds dollar volume in the underlying securities, and it is spreading to debt markets (p.497)
- [definition/market_structure] Index products = index futures, index options, and index-replicating securities; index markets exist to trade index risk cheaply (p.497)

### p.498 (actionable)
- [definition/market_structure] DJIA: price-weighted index of 30 large US stocks (now including finance/services), the best-known US index; Dow Jones long refused to license it to derivatives exchanges (p.498)
- [example/market_structure] Workaround: the American Stock Exchange created its own approximate index so options/futures could exist without the DJIA license — index intellectual property shapes product availability (p.498)

### p.499 (actionable)
- [definition/market_structure] Weighting mechanics: value-weighted index divisors need no adjustment for splits (total capitalization unchanged); equal-weighted and geometrically weighted variants also exist (p.499)
- [example/portfolio] "They Each Manage About 3 Percent of All World Equity" sidebar: Barclays Global Investors' scale shows how large passive replication has become (p.499)

### p.500 (actionable)
- [example/market_structure] Russell reconstitution: annual re-ranking at the June-close (based on May-end caps) moves stocks between Russell 1000/2000/3000; in 1996-2001 additions beat deletions by an average 15% in June and lagged by 5% in July — heavy index-fund flow, partly transitory, partly possible liquidity-value/momentum effects (p.500)
- [rule/execution cost] Index funds can slightly improve returns by supplying rather than demanding liquidity, substituting non-index components when index names are expensive, rebalancing only with flows/dividends, and holding subsets — but each raises tracking error, so many funds skip them (p.500)
- [analysis/market_structure] S&P index membership changes produce the same rebalancing price impacts (p.500)

### p.501 (actionable)
- [parameter/portfolio] Turnover = total value of purchases (or sales, or their average) ÷ portfolio value per period; active managers often exceed 100%/yr and charge 1-3%; passive managers construct once and hold (p.501)
- [definition/portfolio] Passive managers build the portfolio and then hold it — the mirror image of active turnover, with flows and index changes as their only trades (p.501)

### p.502 (actionable)
- [analysis/market_structure] Index funds are cheap to run and easy to audit because index returns are published — clients can verify replication directly (p.502)
- [parameter/market_structure] Program trade definition (NYSE/SEC statistical rule): 15+ coordinated transactions totaling ≥1 million dollars; program trades ≈27% of NYSE volume, with index arbitrageurs ≈9% of program volume (≈2.4% of total) and the other 91% from portfolio strategies (p.502)
- [principle/market_structure] Index markets lead price discovery: index traders price only index risk while component traders price all security-specific risks, so cash traders read index markets for direction (p.502)
- [example/market_structure] "Program Trade Buzzer" sidebar: SuperDot orders once printed on dot-matrix printers whose simultaneous buzz announced program trades; now routed straight into specialists' electronic books (p.502)

### p.503 (actionable)
- [example/market_structure] ESP (post-1987 crash NYSE innovation): a full S&P 500 portfolio sized ≈6 million dollars to dodge fractional-share problems, with five major investment banks as competing market makers each posting firm bids and offers (p.503)
- [analysis/market_structure] The ESP design answers crash-driven institutional package demand with competing dealer quotes rather than a single privileged market maker (p.503)

### p.504 (actionable)
- [analysis/market_structure] Firm bid/offer package markets serve traders without program-trading systems — they pay dealers to absorb the trading problem; dealers quote better prices because they trade better and can place portfolio pieces with other clients cheaply (p.504)
- [condition/execution cost] Package pricing reflects facilitation cost: when dealers can place significant parts of the portfolio with other clients, the trade is cheap; when they must warehouse it, quotes widen (p.504)

### p.505 (actionable)
- [definition/market_structure] Open-end index funds price at closing NAV and trade only with the fund: no intraday trading, required cash buffers, forced underlying trades when flows don't net (p.505)
- [definition/market_structure] ETFs: trusts holding index portfolios whose units trade like stocks; large traders create/redeem in kind, so no small-investor flows to accommodate, intraday tradability, fewer tax liabilities, no shareholder accounting (p.505)
- [definition/market_structure] Derivative index products: index futures (low margin, but roll costs at expiry) and cash-settled index options (used by speculators, hedgers, gamblers) (p.505)

### p.506 (actionable)
- [principle/market_structure] Ch.23 summary points: index funds turn over little; investors hold index products to avoid costs and active-management losses; index markets are the low-cost venue for index risk; index dealers ignore security-specific risk (p.506)
- [analysis/market_structure] Liquidity logic: index order flow concentrates in one venue, few traders know more than others about broad index values, and one trade replaces hundreds — so index spreads are far tighter than the basket's (p.506)

### p.507 (actionable)
- [definition/market_structure] Ch.24 opener: specialists must continuously quote two-sided markets, keep markets orderly, and prevent rapid price jumps — the designated primary market maker model; the NYSE is the largest such exchange (p.507)
- [definition/market_structure] Specialists are broker-dealers supplying liquidity and arranging trades; exchanges/regulators/business models compel liquidity they wouldn't otherwise offer (p.507)

### p.508 (actionable)
- [principle/market_structure] Specialist-supplied liquidity is a public good — hard to fund in competitive markets because beneficiaries free-ride, so regulators must weigh intermarket competition carefully (p.508)
- [analysis/market_structure] How markets compete with each other determines whether specialist liquidity can be sustained — the issue reappears fully in ch.26 (p.508)

### p.509 (actionable)
- [definition/market_structure] Specialist systems usually assign one specialist per stock/options class; conflicts of interest (ch.7) force extensive regulation; designated multiple market maker systems instead obligate several traders to supply liquidity (p.509)
- [definition/regulation] The many regulations around specialists exist to solve dealer/broker conflict-of-interest problems — the specialist is simultaneously liquidity supplier, broker, and information monopolist (p.509)

### p.510 (actionable)
- [definition/market_structure] Specialists are traders of last resort: they must quote meaningful two-sided markets (spreads not too wide) when nobody else will (p.510)
- [condition/market_structure] Obligations are bounded: no firm quotes required at block sizes, and no duty to arrest prices when fundamentals are moving (p.510)

### p.511 (actionable)
- [figure/market_structure] Price continuity's origin: in the ticker-tape era the public saw only last trade prices (paper tapes that ticked), so exchanges policed smooth price sequences because discontinuities were invisible until too late (p.511)
- [condition/market_structure] Ticker-tape publics submitted orders without knowing prevailing bids and offers — only the last print — which is why continuity became the exchange's substitute for quote transparency (p.511)

### p.512 (actionable)
- [rule/market_structure] Precedence protects the public: specialists trade only when no public orders rest at better prices (price priority + public precedence rules), and exchanges discourage specialists from filling their own books' limit orders because price improvement takes the book's trade (p.512)
- [figure/market_structure] "Confirmation versus Cancellation" sidebar: floor markets with weak audit trails let trades be confirmed or cancelled opaquely (p.512)

### p.513 (actionable)
- [condition/market_structure] One-tick books nearly paralyze specialists: public precedence forbids buying at the best bid until public size fills, and liquidity preservation forbids crossing to the ask — they must wait for marketable orders (p.513)
- [analysis/market_structure] Tick size thus sets specialist participation rates: a narrow increment plus negative obligations pushes specialists out of the flow, a wide one invites them in (p.513)

### p.514 (actionable)
- [definition/market_structure] Specialists also broker for brokers: they perform services for floor brokers charging commissions the end clients never see (p.514)
- [strategy/market_structure] Specialist as oral bulletin board: brokers report large buyers/sellers; the specialist matches sides and pages parties together or promises to watch (p.514)

### p.515 (actionable)
- [table/market_structure] Table 24-1, participation-rate levers: to raise buy probability — quote the most aggressive bid, improve prices on incoming sells, augment bid size; to raise sell probability — mirror on the offer; to lower either — quote only the best book price and no more than the book's aggregate size (p.515)
- [analysis/market_structure] Book asymmetries inform specialists: a heavy buy-side book means they needn't supply buy-side liquidity soon — knowledge they exploit rather than a service they sell (p.515)

### p.516 (actionable)
- [strategy/market_structure] Quote matching: buy ahead of a buy-heavy book — profit if prices rise, and if they fall the book absorbs the selling; the strategy's profit comes mostly from making better trade/no-trade decisions with book information (p.516)
- [analysis/market_structure] While sellers exhaust the book's buy side, the specialist can sell inventory to any arriving market buyers — liquidating position under the book's temporary protection (p.516)

### p.517 (actionable)
- [example/market_structure] SPDR stop-gunning story: with SPY near 100.5, the Amex specialist sold S&P 500 futures to gun prices down and clear buy limits above 100 so a 500,000-share stop order (stop 100) would activate and let him cover cheaply; a market maker's 100.5 bid for 100,000 shares defeated the plan and the specialist lost heavily on his futures short (p.517)
- [strategy/market_structure] Stop orders license aggressive dealing: knowing a stop sell will repurchase inventory at the stop price, a specialist sells in front of his book; if he doesn't want activation he simply fills incoming sells above the stop price (p.517)

### p.518 (actionable)
- [example/market_structure] Defensive quotation example: book shows 4 lots bid at 11.00, 10 at 12.00, 18 offered at 12.10; after a 2,000-share sell (1,000 from the book, 1,000 to his account at 12.00), Jack holds inventory and must requote (p.518)
- [rule/market_structure] Order exposure rules: specialist quotes must be at least as good as the best book prices and at least as large as the book's aggregate sizes at those prices; quoting small size to hide large public size is discouraged (p.518)
- [analysis/psychology] Jack hides his weakness: he leaves quotes unchanged rather than bid 11.95/offer 12.05, hoping a market buy arrives that he improves to 12.09 — quotation choice manages other traders' inferences (p.518)

### p.519 (actionable)
- [example/market_structure] Stopped-stock example: market 50 bid for 20, 27 offered at 50.10; Johanna stops an incoming buy-10 at 50.05 and requotes 50.05 for 10 — if similar stocks rise she waits for another seller to fill it; if they fall she exercises instantly before a public trader takes the option (p.519)
- [definition/market_structure] Stopped stock = guaranteed execution at least as good as the immediate-fill price; unmatched stops must be executed by day-end, and the guarantee makes stops look-back timing options: decide after seeing what the market did (p.519)

### p.520 (actionable)
- [definition/market_structure] Subsequent traders: when specialists stop orders, later opposite-side orders fill the stopped order (and get the improved price); specialists would rather fill both sides themselves but booked public limits block them (p.520)
- [analysis/market_structure] Because exchanges and brokers rate specialists on price-improvement frequency, stopping lets specialists "improve" prices without trading when trading would be unprofitable (p.520)

### p.521 (actionable)
- [warning/market_structure] Who is harmed by stopping: limit order traders lose profitable fills, so frequent stopping makes limit strategies unattractive and pushes the public toward market orders — a zero-sum redistribution toward the specialist (p.521)
- [analysis/market_structure] The open: NYSE specialists run the opening single-price auction and supply liquidity on the weak (imbalanced) side, where adverse selection risk is real (p.521)

### p.522 (actionable)
- [example/market_structure] "The Opening Option": prior close 35.2; book schedules 35.1 (31 demand/14 supply), 35.2 (30/15), 35.3 (18/34, excess supply 16); wanting to sell 16 lots, the specialist sells 15 so the market opens at 35.2 — selling 17 would print 35.1 and depress his own sales; choosing the clearing price after seeing all orders is a valuable option (p.522)
- [warning/market_structure] Electronic proprietary traders who create/cancel limit orders programmatically erode the floor specialist's informational dealing edge as systems get faster (p.522)
- [example/psychology] Boyd's broken-leg legend: the first NYSE "specialist" (1875) was an injured broker who sat and traded only Western Union; brokers left orders with him (p.522)

### p.523 (actionable)
- [analysis/market_structure] Specialty assignment is a natural monopoly via the order flow externality: most order flow → most knowledge → most effective dealing → most order flow; electronic routing entrenched incumbents, so specialties are effectively uncontestable head-to-head (p.523)
- [figure/market_structure] "Consolidation among NYSE Specialist Trading Firms" sidebar: the number of specialist firms has been shrinking (p.523)

### p.524 (actionable)
- [analysis/market_structure] Specialist transfers are judged politically — regulators' positions follow which group lobbies harder; the system's beneficiaries differ by trading venue (p.524)
- [figure/market_structure] "Nasdaq's Partial Solution to the Free Rider Problem" sidebar: Nasdaq's structure limits the free riding that specialist liquidity otherwise invites (p.524)

### p.525 (actionable)
- [warning/market_structure] Specialists harm limit order traders by selectively stepping in front when they judge the trade profitable — the core structural conflict of the specialist model (p.525)
- [strategy/market_structure] Specialist trading preferences: pick small uninformed counterparties; trade ahead of the heavy side of the book to harvest order option values; stop market orders to mint look-back timing options (p.525)

### p.526 (actionable)
- [analysis/regulation] Question set: how minimum price increments drive specialist profitability and what the "right" increment is; whether specialists should be compelled to improve prices; how stopping changes public order placement (p.526)
- [analysis/market_structure] The set also asks what quick confirmations are worth when only last-trade prices are visible — linking continuity rules to the trader's information set (p.526)

### p.527 (actionable)
- [definition/market_structure] Ch.25 opener definitions: internalization = dealers fill their clients' orders themselves; preferencing = brokers route marketable orders to dealers in exchange for monetary/nonpecuniary order-flow payments (p.527)
- [definition/market_structure] Preferencing also covers routing limit orders to ECNs that pay liquidity fees on executions; crossing = brokers match buy and sell orders internally (p.527)

### p.528 (actionable)
- [definition/market_structure] Best execution = clients' orders fill quickly at the best available prices; verifying it is genuinely hard, which is why definitions stay controversial (p.528)
- [figure/market_structure] Primex Auction System sidebar: participants expose orders to an auction venue as a best-execution tool (p.528)

### p.529 (actionable)
- [strategy/execution cost] Third-market best-execution algorithm for agency limit buys (mirror for sells): reprice/resize your own bid to mirror the order; while the limit is at the best bid, match incoming marketable sells to it; buy for your account when trades print below the limit price; count volume at the limit vs recorded NYSE size and execute when exceeded; park a duplicate order in the specialist's book and query SuperDot for size ahead (p.529)
- [analysis/execution cost] The procedure is deliberately rules-based — mirror, match, count, hedge — so best execution for agency limits is operational and auditable rather than discretionary (p.529)

### p.530 (actionable)
- [analysis/market_structure] Wholesale order flow is most valuable when execution standards are weak and market orders fill at wide spreads; competition for that flow drives dealers to pay brokers inducements (payments for order flow) (p.530)
- [analysis/execution cost] In near-perfect competition, excess dealing profits are competed away into broker inducements — the payment ends up in commissions, not dealer margins (p.530)

### p.531 (actionable)
- [definition/regulation] SEC disclosure rules: Rule 11Ac1-5 — market centers (dealers, exchanges, ECNs) file monthly uniform execution-quality statistics; Rule 11Ac1-6 — brokers publish quarterly routing reports identifying venues; both enable third-party dealer/broker ratings (p.531)
- [warning/execution cost] The retail audit problem: clients can't judge execution quality, limit-order audits are worse (should it have executed at all?), and without norms traders can't benchmark — most never learn whether executions were good or bad (p.531)
- [warning/psychology] Broker incentives skew visible: clients weight auditable commissions over hidden spreads, so the industry prefers low commissions to good executions — yet regulators and lawsuits force real best-execution effort (SEC mandate sidebar: regularly and rigorously examine execution quality) (p.531)

### p.532 (actionable)
- [analysis/regulation] The audit industry's answer: TAG (Transaction Auditing Group) and MSI nightly collect subscribing brokers' trades, compare against price/quote data, and flag dealer handling failures (p.532)
- [analysis/regulation] Nightly whole-book comparison against quotes industrializes best-execution verification that individual retail clients could never perform (p.532)

### p.533 (actionable)
- [warning/market_structure] Anticompetitive angle: internalization and preferencing dull dealers' and limit order traders' incentives to post aggressive prices; retail order-flow payments just rebate part of the wide spreads as lower commissions (p.533)
- [example/psychology] "Meet or beat any advertised price" sidebar: price-matching claims resolve to matching minus a little — a caution for interpreting execution-quality promises (p.533)

### p.534 (actionable)
- [warning/market_structure] Internal crosses expose orders only to the broker's own clients, not to other willing counterparties; wanting commissions from both sides, brokers under-expose orders — a structural liquidity loss (p.534)
- [figure/market_structure] "Exclusive Listings" sidebar: real estate agents likewise arrange exclusive trades rather than exposing to the wider market (p.534)

### p.535 (actionable)
- [definition/regulation] ACATS (NSCC-run Automated Customer Account Transfer Service) moves retail accounts between brokers in under six business days — cheap switching prevents broker lock-in and market power (p.535)
- [analysis/regulation] Authorization verification is built into ACATS; the capability's real function is disciplining broker pricing through credible client exit (p.535)

### p.536 (actionable)
- [principle/market_structure] Ch.25 summary: internalization/preferencing likely deliver better net prices (spread plus commission) to small uninformed traders, but they shift power from public limit order traders to dealers, and brokers profit from double commissions on internal crosses (p.536)
- [analysis/regulation] Question set: should order-flow payments vary with stock characteristics (informed-content of flow), and what does payment economics imply for retail commissions (p.536)

### p.537 (actionable)
- [analysis/market_structure] Ch.26 opener: exchanges, brokers, ECNs, and dealers race to build trading systems offering better service at lower cost, and the pace is accelerating (p.537)
- [warning/market_structure] The worry: proliferation of market centers fragments trading in the same instruments (p.537)

### p.538 (actionable)
- [example/market_structure] AOL Time Warner traded at the NYSE, all US regionals (Boston, Chicago, Cincinnati, Pacific, Philadelphia), major ECNs/ATSs (Island, Instinet, REDIBook, Archipelago, Bloomberg Tradebook, BRUT, POSIT), the third market/Nasdaq dealers (Madoff, Knight), the upstairs block market, foreign exchanges, plus options, futures (from late 2002) and bank-written synthetics (p.538)
- [figure/market_structure] Cheap computing enables hand-impossible matching features (display orders only to committed fillers, dollar-balance checks, all-or-nothing strategy orders, condition-indexed limits, cross-instrument substitution); "Dispatch Messenger to ECN" sidebar traces quote dissemination from horseback to light speed (p.538)

### p.539 (actionable)
- [figure/market_structure] OM Gruppen's SAXESS sidebar: Stockholm vendor selling/operating exchange trading systems — technology itself became a market (p.539)
- [analysis/market_structure] Fragmentation history: floor membership persisted because being on the floor was the only way to learn market conditions; electronic networks broke that monopoly (p.539)

### p.540 (actionable)
- [analysis/market_structure] The ideal consolidated market treats every trader identically (no size/credit/experience preferences); electronic networks undercut face-to-face networking costs (p.540)
- [condition/market_structure] Innovative entrants succeed only if the innovation cuts transaction costs or improves services — and they must first solve the incumbent's order flow externality (p.540)

### p.541 (actionable)
- [strategy/market_structure] ECN-vs-Nasdaq mechanics: route or internally cross each market order to the better market; park unmarketable limits, update the Nasdaq quote when the book improves, and honor Nasdaq-routed marketable orders — limit orders get whole-market exposure (p.541)
- [warning/market_structure] Dual exposure risks double execution; if either venue is slow to execute/quote/cancel/report, both may fill the same order before cancellation propagates (p.541)
- [analysis/market_structure] Routing systems give ECNs precedence over Nasdaq but not over the NYSE (cancel-confirm latency is too long), which is exactly why ECNs took share from Nasdaq and not the NYSE; new entrants must integrate with the incumbent or mass-advertise a simultaneous switch (p.541)

### p.542 (actionable)
- [analysis/market_structure] Preferencing as competitive weapon: dealers matching same-terms fills make traders venue-indifferent, letting dealers skim uninformed order flow away from fully displaying order-driven markets (p.542)
- [figure/market_structure] "Order Exposure on the NYSE Floor" sidebar: floor brokers generally handle large market-not-held orders off-book (p.542)

### p.543 (actionable)
- [analysis/market_structure] Competition for order flow reveals which structures traders actually want; with identical traders, fragmentation is transitory — the best structure wins flow back (p.543)
- [analysis/regulation] Structures are welfare-relevant regulatory choices, and details matter (e.g., most non-US systems don't even allow undisclosed orders — cf. Paris CAC) (p.543)

### p.544 (actionable)
- [figure/market_structure] eSpeed (Cantor Fitzgerald government bonds): traders confidentially signal willingness; the system publishes best bid/ask; taker and maker alternately reveal increasing sizes until one stops, then trade at the last agreed size — anonymity plus progressive size discovery (p.544)
- [condition/market_structure] Exposure preferences split by trader type: large traders want minimal order exposure, strict time precedence, and an economically significant tick (protection from quote matchers); small traders want exposure and small ticks; crossing networks (POSIT) offer total confidentiality with aggregate-size-only disclosure (p.544)
- [warning/execution cost] Displayed-book problems for large orders: exposure scares off counterparties and invites front-running, so size-sensitive traders split orders — sometimes trading against each other repeatedly without knowing (p.544)

### p.545 (actionable)
- [analysis/market_structure] NYSE and Nasdaq are hybrid systems (NYSE essentially an order-driven public auction layered with dealer/floor elements); hybridization serves heterogeneous trader needs (p.545)
- [condition/market_structure] Unequal patience: impatient and patient traders want different market structures, so no single structure fits all (p.545)

### p.546 (actionable)
- [analysis/market_structure] Credit/trust screening: trustworthy traders prefer to exclude deadbeats; when they can't, they pay for failures directly or indirectly through clearinghouse guarantees (p.546)
- [definition/market_structure] Markets rationally exclude participants who would impose costs on others if allowed to trade (p.546)

### p.547 (actionable)
- [rule/market_structure] Three mechanisms consolidate a fragmented market: (1) order adjustment to information revealed in other segments; (2) liquidity demanders route to the most liquid segment and suppliers to the highest demand; (3) arbitrageurs enforce the law of one price; consolidation needs cheap public trade/order information and fails when brokers don't seek best prices (p.547)
- [table/portfolio] Table 26-1 buy-side order-routing vendors: Blackwood PRO, Bloomberg Tradebook, Bridge IOE, ITG RouteNet, Lava ColorBook, REDIPlus (Goldman/Spear Leeds), SunGard Smart BRASS/PowerNet, RealTick — most bundled with order-management systems for market sweeps (p.547)

### p.548 (actionable)
- [warning/regulation] Fraud ceiling: confederate fills at inferior prices are far easier to hide in fragmented markets (fewer observers) than consolidated ones — fragmentation has an agency-cost dark side (p.548)
- [figure/market_structure] "Anyone Care to Swim?" sidebar: traders describe fragmented venues as liquidity pools they must dive into (p.548)

### p.549 (actionable)
- [principle/market_structure] Network externalities: a trading system's value rises with each buyer and seller connected, producing winner-take-all markets where entrants can't get a toehold without mandated linkage (1975 ITS mandate; APIs and vendor routers may achieve linkage without regulation) (p.549)
- [figure/market_structure] "How Many Disks Have You Received from AOL?" sidebar: AOL's mass mailing built an unassailable network position — the market-entrant version is rushing to build network scale first (p.549)

### p.550 (actionable)
- [warning/market_structure] Lost time precedence: precedence rules bind inside exchanges but not across them — regional specialists and third-market dealers (e.g., Bernard Madoff's) fill orders at prices NYSE/Amex traders quoted first, and brokers print internal crosses at thin venues; universal time precedence would favor limit order traders (p.550)
- [analysis/market_structure] Quote matchers tax liquidity (their profits show up as higher costs for precommitted traders); exclusion requires secondary precedence (time + public order) plus an economically significant tick — but competition lets small venues attract flow with tiny ticks, undercutting limit-order protection everywhere (p.550)

## Chunk highlights (for assembly)

### Key definitions
- **Gaming** (p.444): brokers optimizing a cost-evaluation metric instead of delivering best execution; possible whenever the benchmark moves with the broker's own timing.
- **Missed trade opportunity cost** (p.447/449): unfilled size × signed distance from a benchmark to a subsequent price; measurement date and order realism are the two extra judgment calls.
- **Permanent vs transitory price effect** (p.448): adverse-selection (inference) component vs liquidity-supply component of the spread — the Glosten-Harris decomposition.
- **Market-adjusted / risk-adjusted return** (p.461/463): portfolio minus market index; further minus beta×market for realized alpha; plus timing return decomposition.
- **Statistical power vs confidence** (p.467): power = P(test says skilled | skilled); confidence = P(not flag unskilled); choose both from decision costs/benefits.
- **Regression to the mean** (p.487): selection inflates past averages only; the past-vs-subsequent gap diagnoses selection bias.
- **Comparative advantage** (p.489/493): the only legitimate reason to expect trading profits in a zero-sum game against adaptive opponents; its articulation is the top manager-selection indicator.
- **Specialist / trader of last resort** (p.507/510): exchange-assigned market maker obligated to continuous meaningful two-sided quotes, with bounded obligations (no block quotes, no trend fighting).
- **Stopped stock / look-back timing option** (p.519): guaranteed-price halt of an incoming marketable order letting the specialist decide after observing the market.
- **Internalization & preferencing** (p.527): dealers filling client orders vs brokers routing order flow for payments; plus ECN liquidity-fee routing and internal crossing.
- **Best execution** (p.528): quick fills at best available prices — mandatory in principle, unmeasurable in practice for retail.
- **Network externality** (p.549): trading-system value grows with participants; winner-take-all dynamics and mandated-linkage politics.

### Parametrized formulas / rules
- [TE-001] Effective spread via serial covariance (p.447): Effective Spread = 2*sqrt(−SCov) of transaction price changes; valid only with random equal-prob buy/sell arrivals and no quote-shift correlation; underestimates otherwise.
- [TE-002] Missed trade opportunity cost (p.447/450): unfilled size × signed(subsequent price − decision benchmark), Plexus convention measured 30 trading days after the decision.
- [TE-003] Glosten-Harris order-flow regression (p.448): ΔPt = Λ·Qt·Sizet + εt + a·ΔQt + b·Δ(Qt·Sizet); coefficients give permanent (Λ) and transitory (a,b) cost components.
- [TE-004] Plexus iceberg decomposition (p.450): commissions 12bp + impact 20bp (visible) vs timing 53bp + missed trades 16bp (hidden); components sum to implementation shortfall.
- [TE-005] Cost-prediction regressors (p.452): order size, price placement, spread, displayed depth, recent volume, price momentum, money flow, average volume, volatility, market cap.
- [TE-006] Return decomposition (p.463): Raw Return = Risk-adjusted Excess + (beta×market − market) + Market; compute beta-weighted frequently.
- [TE-007] t-test power table (p.469, monthly returns, SD 7%/yr): 2% skill at 95% confidence → power 8/15/23% for 1/5/10 years; 4% skill → 12/35/56%.
- [TE-008] Optimal test design (p.473): expected value of manager selection is 8.6bp/yr with 10 years of data (skilled premium assumed 1.15%/yr, 1/3 prior) — selection option is rarely worth exercising.
- [TE-009] Selection-corrected significance (p.476): compare a chosen winner against the distribution of the best of N unskilled managers (N = strategies/managers screened); e.g., best of 10,000 (SD 14.3%) beats market ≥11.8%/yr with 0.5% probability.
- [TE-010] Program trade definition (p.502): ≥15 coordinated trades totaling ≥1 million dollars; ≈27% of NYSE volume, index arbitrage ≈2.4% of total volume.
- [TE-011] Russell reconstitution effect (p.500): additions beat deletions ~15% in June and lag ~5% in July (1996-2001 averages) around the annual re-ranking.
- [TE-012] Consolidation mechanisms (p.547): cross-segment information adjustment + best-price order routing + arbitrage consolidate fragmentation iff trade/order information is publicly cheap.

### Playbook candidates
- TE-IS-benchmark (p.442): measure strategy cost vs a pre-decision implementation-shortfall benchmark; never judge sliced orders against post-impact midpoints or VWAP, which understate cost (and closing benchmarks can show negative cost).
- TE-style-adjusted-TCA (p.442/443): when backtesting TCA, correct benchmark bias by strategy style — momentum vs opening/VWAP benchmarks overstates costs, contrarian understates, informed flow understates with lagged benchmarks.
- TE-roll-spread (p.447): when quote data are absent, estimate the effective spread as 2*sqrt(−SCov) of price changes and treat it as a lower bound.
- TE-missed-cost-horizon (p.449/450): compute missed-opportunity cost at a fixed horizon (e.g., 30 trading days) vs the decision benchmark, and sanity-check that unfilled order sizes were feasible (≤ some fraction of ADV).
- TE-iceberg-ledger (p.450): decompose every backtest execution into manager timing / trader timing / impact / missed opportunity so hidden costs (~69bp institutional) cannot masquerade as alpha.
- TE-geo-compounding (p.460): always compound returns geometrically across periods — arithmetic summation turned +100%/−50% into "50%".
- TE-alpha-decomposition (p.463): report raw returns split into market, beta-timing, and selection components; flag any "alpha" that is really beta or timing exposure.
- TE-smoothing-detector (p.461/483): reject or haircut any track record with positive serial correlation and volatility below asset-class norms — smoothed or short-vol returns inflate t-stats artificially.
- TE-selection-benchmark (p.474-476): when a screen picks the best of N strategies, judge it against the expected best-of-N distribution of zero-skill strategies (N = full trials count, including abandoned ones), not against zero.
- TE-skill-power-gate (p.469/473): require very long out-of-sample windows (10+ years) before inferring skill at conventional confidence — otherwise treat short-track alpha as noise and index.
- TE-reconstitution-trade (p.500): trade the annual Russell reconstitution: buy June additions ahead of forced index-fund buying and fade the July reversal.
- TE-index-lead-signal (p.502): use index-product price changes as the leading signal for basket/component price discovery; index markets print index risk first.


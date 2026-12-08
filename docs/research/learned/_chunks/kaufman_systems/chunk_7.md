# chunk_7 pages 901-1050

## Coverage
- actionable: 149 pages (901-1009, 1011-1050)
- skipped: 1 pages (1010: chart image only, OCR text noise, no usable content)

## Distilled notes

### p.901 (actionable)
- [process/validation] Walk-forward (step-forward) test: optimize on a 2-year in-sample block, apply best params to the next 6 months as out-of-sample, roll forward 6 months, repeat; final result = accumulated OOS pieces in proper time order.
- [exception/validation] Short-term bias: short in-sample windows cut long-term trades mid-trend, so slow systems score unreliably; erratic best params flipping fast↔slow across windows means intervals are too short.
### p.902 (actionable)
- [condition/validation] Fix short-term bias by lengthening to ~5-year in-sample / 1-year out-of-sample, matched to the trend horizon you actually intend to trade.
- [exception/validation] Feedback trap: respecifying rules after seeing OOS results makes that data in-sample; the improved numbers are pure fitting with no validation left.
- [process/validation] Massive testing (millions of combos) needs search shortcuts: genetic algorithms or Monte Carlo sampling.
### p.903 (actionable)
- [parameter/entry] Example GA parameter set: long MA 30-250, band .5-4%, short MA 3-30, band .1-1.5%, RSI 5-20, thresholds ±40-95, stop .25-3.0%, equity MA 5-50 — 8 params = 2.33 billion tests.
- [process/validation] GA mechanics: string of 8 cells holds one param set; seed a pool of 1,000-5,000 random strings; rank by objective function; clone top strings; cull pool to best 5,000; mate 10-15% by exchanging string halves.
### p.904 (actionable)
- [process/validation] GA mutation: change one random cell in 10% of strings each pass; save best score per pass and stop when the objective function stops improving; rerun the whole search 5 times with new seeds.
- [analysis/validation] For 2+ billion combinations the GA converges in ~50 passes (~15 minutes) and returns "astoundingly good" — though unverified against the true maximum.
- [process/validation] Monte Carlo sampling builds a random subset of parameter strings you can analyze as if it were the full test set.
### p.905 (actionable)
- [process/validation] MC stopping rule: give every parameter value a counter; when each value's count is roughly uniform (a normal distribution of choices), the sample is adequate; rerun and compare best results to confirm you're near the maximum.
- [principle/analysis] Lake-area analogy: probability a random point falls in the lake equals area ratio — random sampling estimates the whole from a fair subset.
### p.906 (actionable)
- [rule/validation] A rule change is an improvement only if the entire test surface rises (Fig 21.10b); if it lifts one peak while turning other params into losses (Fig 21.10a), it's overfitting one pattern at others' expense.
- [exception/validation] Narrow "fixes" that repair one or two historical cases raise false expectations and put the investor at risk.
### p.907 (actionable)
- [principle/validation] Any indicator combo can be reverse-fitted to have sold before the 1987 crash; fitting an isolated event says nothing about the next drop (Schwager: don't extrapolate from isolated past examples).
- [principle/validation] Test windows dominated by one regime (1990-2003 S&P bull) bias params long and mislead; statistics can be framed to prove either side.
- [exception/risk] Omissions: unseen price shocks (e.g. 9/11) are the market moves your test data lacks; without them you can't know if the system survives the next one.
### p.908 (actionable)
- [checklist/validation] Ask scenario questions before trading: worst case, volatility spike survival, shorter holding safer, 8-day MA vs 10-day breakout.
- [principle/validation] Robust = fewest parameters on the most data; Futures Truth's best real systems use 4 or fewer optimized variables.
- [condition/validation] Forecasting systems need (1) a sound premise with a real fundamental cause, (2) adaptation without absolute price levels (volatility-scaled stops, seasonal shifts, risk-based sizing).
### p.909 (actionable)
- [process/validation] (3) Proper testing uses the most data including shocks; OOS is usually the most recent data, alternate years for fast systems, or paper trading until enough trades accumulate.
- [definition/validation] Blind simulation = step-forward testing: fixed-length tests, optimal params applied forward, drop old data, repeat; score = combined unseen results.
- [definition/analysis] Benchmarks anchor expectations: S&P 500 return-to-risk ratio ≈1.0 means ~16% chance annual risk exceeds annualized return.
### p.910 (actionable)
- [checklist/analysis] Measure results with: net profit, number of trades (small samples unreliable), reliability (>60% captures profits regularly; trend systems run 30-40%), average $/trade vs slippage, max drawdown, annualized return.
- [parameter/operations] Realistic slippage: S&P ~50bp/side, fixed income ~$45, energy ~$100 round-turn; overestimating costs unfairly kills fast systems.
- [rule/money] Max drawdown is erratic and understates future risk; capitalize accounts at ~3× the historical max drawdown, ideally averaged over a range of tests.
### p.911 (actionable)
- [checklist/analysis] Criteria 7-10: smoothness (gross profit/gross loss >2.0 very good; Sharpe or regression-residual alternatives), time-to-recovery (faster recovery beats smaller DD), time in the market (less exposure preferred — only defense against shocks), slope of annualized returns (horizontal best).
- [rule/validation] Set parameter ranges in advance to fit the concept (short MA 3-15 ⇒ RSI 3-10); a 45-day RSI "best" signals an overfit dead end.
### p.912 (actionable)
- [rule/validation] Set expectations at the average of ALL tests: adjusted return = average − 1 standard deviation of test returns; meeting this gives ~84% chance of future profitability.
- [process/validation] Reserve 10% of data for final out-of-sample validation (recent, older, middle, or every-other-year data all work).
- [condition/risk] Stability check: data must span bull, bear, and sideways periods; review quarterly returns, not just the total.
- [exception/risk] Outlier periods: profit from a price-shock day has ~50% odds of having been a loss — convert some shock-day profits to losses in the evaluation.
### p.913 (actionable)
- [exception/validation] Many large profits with no large losses is a sure sign of overfitting; study the biggest trades for shocks or bad data.
- [process/validation] Sensitivity test: nudge each param up/down — a robust result degrades modestly in places; if every neighbor is worse you sit on an overfit peak.
- [principle/validation] Beware books proving methods with cherry-picked examples; only long tests with full statistical disclosure prove a system.
### p.914 (actionable)
- [principle/validation] A strategy tuned to one index market should profit on correlated siblings (Nasdaq, Dow); failure on them marks overfit — they double as free out-of-sample data.
- [exception/validation] Mail-order one-market systems ("The Cattle Trader") with hidden rules are almost certainly fine-tuned and untestable.
- [definition/validation] Student t-test: t = mean trade / (stdev/√n), df = n−1; with 10 trades t must exceed 1.833 for 95% confidence that results differ from zero.
### p.915 (actionable)
- [process/validation] To compare two systems' trade results use mean, variance, and trade counts of both with Satterthwaite's degrees-of-freedom approximation.
- [definition/entry] Point-and-figure reversal criterion = box size × number of boxes; test results are symmetric along the fast↔slow diagonal because equal reversal values perform alike.
### p.916 (actionable)
- [figure/entry] Fig 21.11 Point-and-figure mapping (p.916): (a) 2-D grid of box size vs reversal boxes, fastest top-left; (b) profit score vs total reversal value — use both to find the most consistent parameter area.
- [condition/entry] Fixed point values break as markets rise: a 10% S&P move was ~25 points in 1987 vs ~150 in 2000, so a fixed box flips meaning over time.
### p.917 (actionable)
- [parameter/entry] Make P&F box size adaptive to price level: box = p×√Price or p×ln(Price) (the log version equals plotting on a log chart).
- [process/analysis] Worked comparison: Nasdaq-100 daily 1997-2003, moving average vs linear regression slope, both entering on trendline turns, $125/trade costs.
### p.917-919 (actionable)
- [table/analysis] Table 21.2 Nasdaq trend tests (p.918-919): both methods profitable across most periods (validates "market trends"); LRS wins on average $328,756 vs $254,400 with smaller stdev $176,634 vs $208,936 — pick by average and variance, not peak.
### p.920 (actionable)
- [figure/analysis] Fig 21.12 Comparison of Nasdaq trend following (p.920): MA sags in the 80-110-day band, LRS stays consistent; tests flatten above 150 days because trades converge.
- [condition/operations] Transaction costs hit only the fast end: 2-3 day tests lose 50%/30% to $125 costs, 25-day only 4.5% — small per-trade profits can be below the cost of doing business.
### p.921 (actionable)
- [checklist/validation] Six-point test-process audit: well-distributed param sample (similar fast/slow trade counts), use average±stdev, score risk+profit (profit factor > net profit), average scores to kill spikes, realistic costs, and when in doubt take the conservative option (lower risk, fewer trades).
- [rule/entry] Eliminate period ranges with too-few trades (2 trades in 7 years ≈ 34-year holds) and note MA whipsaws impose a minimum trade count as periods lengthen.
### p.922 (actionable)
- [parameter/entry] Narrow final LRS range to 30-180 days; two success bands (40-120 broad, 140-180 rich); within the band prefer an orderly profit-factor peak — interpolate outliers (80-day ≈ 3.39 PF).
### p.923 (actionable)
- [analysis/risk] Profiting from worst results: investigate the largest drawdown across ALL tests (use the max, never the average) — a broad bad zone shows timing flaws; costs-exceeding-per-trade zones show the method can't trade fast.
### p.924 (actionable)
- [setup/entry] Reverse the worst test: a 3-day LRS losing $797/trade becomes $547/trade × 547 trades = $299,209 when signals are flipped — reversal only pays when losses exceed 2× the transaction cost.
- [figure/analysis] Fig 21.14 Dual use of test map (p.924-925): best-score region = follow-the-trend, worst-score region = fade/countertrend entries once costs are cleared.
### p.925 (actionable)
- [setup/entry] Fade-entry rules: trade long-term MA direction, but enter when the WORST-scoring short MA turns against price (countertrend timing); close on long-term line cross or opposite signal; 1-day delay allowed.
- [principle/microstructure] Countertrend entries get better fills for size; once in the trade, delayed exits add risk but often improve timing.
### p.926 (actionable)
- [process/validation] Retest after 5-10% new data accumulates; run one final all-data optimization before trading — large parameter shifts warn of too-short tests or bad selection.
- [exception/validation] A big shift on retest means either genuinely new volatile patterns or an original test too short (fast↔slow jumping = insufficient data).
### p.927 (actionable)
- [figure/validation] Fig 21.15 Consecutive tests (p.927): best-performance zone drifts slightly between successive optimizations; big jumps signal weak data.
- [definition/risk] Probability of a drawdown ≥ P: 1−e^(−2μ/σ) per period (Wolberg); with 30% annual return and σ/μ=9, a 12% monthly drawdown is expected in ~5% of months.
### p.928 (actionable)
- [principle/analysis] "Is the model broken?" — judge by drawdown size/duration vs the tested profile; systems decaying from day one are broken, not unlucky.
- [principle/analysis] Comprehensive studies: robustness = same rules profitable across many markets and calculation ranges; Colby's encyclopedia lets indicators be compared side by side.
### p.929 (actionable)
- [analysis/analysis] Davis & Thiel (pre-1970): all US crops, ~5 years, close-only, fast MAs ≤10 days, 100 skip/average/leap combos — 1960s markets trended enough for 3-5 day MAs to win.
- [principle/analysis] Rising volume/participation adds noise; profitable trend periods have lengthened decade by decade.
### p.930 (actionable)
- [analysis/entry] Maxwell (pork bellies, 324 systems, 49% profitable): best rule = slow trend turns first, fast trend times the entry; the worst system used a 2-day confirmation lag on 3/10-day trends — delays kill fast signals.
- [exception/validation] Maxwell's fatal flaw: only 50-day test windows of one contract year — insufficient sample despite sound rules.
### p.931 (actionable)
- [process/analysis] Hochheimer compared simple vs exponential vs step-weighted MAs under identical rules: close-only signals, always in the market, no trade on locked-limit (high=low) days.
- [analysis/entry] Result: longer calculation periods (best 40-70 days) beat short ones for every averaging method — first evidence of the shift away from 10-day trading.
### p.932 (actionable)
- [table/entry] Table 21.4 Simple MA results 1970-76 (p.932): best days cluster 40-70; soybeans needed 728 trades at 21% reliability — many false trends; unstated $50 costs would eat ~15% of the profit.
### p.933 (actionable)
- [table/analysis] Table 21.5 Simple MA 1986-96 with $50 costs (p.933): currencies uniformly robust (best days 40-75); six of fifteen markets unprofitable at every period; only 45% of all tests profitable — trending got harder and slower.
- [rule/entry] Short trends are unstable: a profitable 15-day MA usually rides one or two big moves and rarely repeats.
### p.934 (actionable)
- [table/entry] Table 21.6 Two-MA crossovers 1970-76 (p.934): fewer trades and higher % profitable than the single MA; the fast MA times, the slow one sets direction — expect a 2-trend system to outperform a 1-trend.
- [process/entry] Overlapping fast/slow test ranges let the optimizer collapse to a single trend if that's what works — an honest design.
### p.935 (actionable)
- [table/validation] Table 21.7 Crossover retest through 1979 (p.936): 11 of 17 markets re-picked identical or near-identical parameters; 5 of the other 6 went slower — parameters were stable.
- [principle/validation] Keep original test records and retest with new data to visualize how markets change (noise up → longer trends; risk up → returns shrink).
### p.936 (actionable)
- [table/analysis] Table 21.8 Out-of-sample 1977-79 (p.936): $201,649 gross on one contract each, but a conservative 5%-of-range slippage column totals −$205,214 — costs flip the program to a net loss.
- [condition/microstructure] Fast trend systems live on small per-trade profits; even MOC fills slip (buyer gets high of range), and fast-market slippage runs hundreds of dollars.
### p.937 (actionable)
- [table/entry] Table 21.9 Crossovers 1996-2003, $100 costs (p.938): German DAX 120/120 combos profitable, Nasdaq 93/120, S&P 0/120 — S&P noise defeats short trend trading while higher-volatility twins pay.
- [analysis/analysis] Robustness rises with volatility (Eurodollar 2/20 → 30-yr bond 71/120); grains and softs can't clear $100 costs on $40-100/trade profits.
### p.938 (actionable)
- [table/entry] Table 21.9 continued (p.938): grouped by sector — indices, rates, currencies, energies, livestock/softs; natural gas and unleaded gas show both profit and robustness, heating oil less so.
### p.939 (actionable)
- [definition/entry] N-day breakout: buy on close above the N-day high, sell on close below the N-day low; close-based signals avoid the ambiguity of a day exceeding both bands.
- [table/entry] Table 21.10 Breakout results through 1979 (p.939): fewer trades, better reliability, smaller drawdowns than MAs; sugar's 50¢ spike dominates.
### p.940 (actionable)
- [table/entry] Table 21.11 Breakout retest 1997-2003 (p.940): average robustness 51% vs crossover 42%; average profitable trades 51% vs 28% — breakouts self-adjust because the range widens with volatility, trading risk for reliability.
### p.941 (actionable)
- [rule/entry] Modified 3-crossover filter: don't take a crossover signal unless the slope of a third, equal-or-faster MA agrees with trade direction; needed because a simple MA can rise while price falls (dropped old price outweighs new).
### p.942 (actionable)
- [table/entry] Table 21.12 Crossover vs Modified 3-Crossover (p.942, OCR-degraded): summary stats — profits −15.3%, equity drop −15.5%, reliability +9%, trades −26.1%.
### p.943 (actionable)
- [rule/entry] The filter's real benefit is per-trade profit (+latitude for slippage) though total profit dips; TradeStation code provided (length3 < length2 < length1).
- [setup/entry] 4-9-18 crossover model: each MA twice the speed of the previous, slightly ahead of the conventional 5/10/20, same periods for all markets — built-in robustness.
### p.944 (actionable)
- [table/validation] 4-9-18 through 1976: only 2 of 17 markets lost money — a fixed unoptimized model nearly matching optimizations proves robustness. Table 21.13 1996-2003: only ~50% of markets profitable, energy/ag/softs mostly lose.
### p.945 (actionable)
- [principle/validation] Without costs many 1996-2003 markets profit — strategy viable but volatility too low; if rigid periods fail, stop trusting past best params and rely on robustness percentages.
- [rule/entry] Generalize fixed values: express stops as % of price or volatility multiples, and let trend calculation periods vary with volatility/noise/volume.
- [exception/operations] Missed trades are a hidden cost: shock-day gaps make some signals untradeable (Gulf War: >10% missed) — book them as slippage by comparing system trades to actual fills.
### p.946 (actionable)
- [process/analysis] Realistic costs both ways: zero costs flatter fast systems; oversized costs leave only fat-per-trade params; replace estimates with actuals once trading.
- [analysis/analysis] Lukac/Brorsen/Irwin 12×12 step-forward study defines 12 systems: CHL, PAR, DRM, RNQ, DRP, MII, LSO, REF, DMC, DRI, MAB, ALX — 3-year optimize, trade next year.
### p.947 (actionable)
- [table/analysis] Table 21.14 Annualized returns by market and system (p.947, OCR-degraded grid): cross-tab of the 12 methods against 12 futures markets.
### p.948 (actionable)
- [rule/analysis] Big-picture reading: reject systems profitable in <50% of markets and markets that fail most systems (cattle lost everywhere; RNQ/REF/MAB consistently bad); CHL, PAR, MII, DMC won 8/12 markets.
- [principle/risk] Price shocks = large moves from unexpected, unpredictable events; scheduled-report surprises scale with how badly expectations missed.
### p.949 (actionable)
- [table/analysis] Table 21.15 Returns by system and year (p.949): RNQ and MAB lose every year; CHL, MII, DMC consistently positive — the combined grid is the anti-overfitting view.
- [rule/risk] Never attribute shock profits to skill: if historic tests caught 8 of 10 shocks, at least 3 should have been losses — profits inflated, risk (the fatal error) understated.
- [process/risk] Corrective accounting: average returns across tests but keep the largest drawdown; build a pre-made list of major price shocks to audit trades against.
### p.950 (actionable)
- [rule/risk] If a system profits from >50% of shocks, flip some 1-day shock profits into equal losses (one day only — the system should adapt after) and check shock sizes are evenly split.
- [principle/risk] Price shocks are the most common cause of catastrophic loss through overleverage and undercapitalization; a windfall could equally have been ruin.
- [analysis/risk] Anatomy of an optimization setup: crude oil MA tests spanning Iraq's Aug 6, 1990 invasion and the Jan 17, 1991 US attack.
### p.951 (actionable)
- [table/risk] Table 21.16 Test 1 (p.951): optimizing through Aug 3, 1990 picks a 15-day MA that is SHORT into the Kuwait invasion — the optimizer harvested the shock without knowing it.
### p.952 (actionable)
- [table/risk] Table 21.17 Test 2 (p.952): through Jan 16, 1991 picks a 20-day MA, LONG into the US attack; total profit without shocks only $3,225.
### p.953 (actionable)
- [table/risk] Table 21.18 Test 3 (p.953): with both shocks included the best period jumps to 35 days and $28,335 — but only $2,495 excluding shocks, and the detail shows it shorted the day before invasion: pure overfit; the honest pick is ~60 days at far lower profit.
### p.954 (actionable)
- [principle/validation] A sound premise ties price movement to investor/economic responses (rate hikes → equities fall; bad news → bonds up); trading rules tested blind have no guarantee of a profitable solution.
- [principle/analysis] Even a simple MA trend needs justification: long periods mimic government policy; short periods must claim a behavioral edge.
### p.955 (actionable)
- [checklist/validation] Fix before testing, no hindsight: data length, commission/unit, slippage/unit, and the parameter range that matches your philosophy (policy trend 50-300d; medium 20-100d; day trade 5min-1d).
- [condition/operations] Costs matter most for short holds; overestimation can erase genuinely profitable fast systems — aim for accuracy, then let misses teach (negative feedback).
### p.956 (actionable)
- [principle/validation] Of 1,000 random tests ~5% look "significant" anyway; success = beating that norm, i.e. many more than 50 standout results.
- [condition/validation] Robust profile: average of all tests positive after costs, average minus 1σ positive, and a right-skewed (long profit tail) return distribution.
- [definition/validation] Robustness: consistent results across broad parameter ranges, many markets, many years — insensitive to moderate param changes; judge by averages (profit, trades, DD, $/trade) plus stdev, not peaks.
### p.956-962 (actionable)
- [checklist/validation] Kaufman's full robustness checklist: (1) what to test — validation not discovery, sound premise, fully programmable rules, expectations written BEFORE testing, distrust good surprises; (2) how — look-ahead-proof platform, most/best data, concept-matched ranges, test key params first, compensate unequal increments, define success criteria, visualize with 2-3D maps; (3) evaluate — hand-verify calculations, enough trades, most combos profitable, logic changes must lift ALL-test averages or lower their stdev; (4) choose — final optimization includes OOS data, pick from broad stable success areas, profits uniform over time, shock audit, scale leverage to personal risk, prefer less time in market, OOS must match test profile; (5) trade & monitor — identical rules, identical data source, log slippage.
### p.962 (actionable)
- [principle/validation] If test data doesn't resemble the coming regime (S&P 1990-99 longs into 2000-01), extend data backward or find regime-matched data; start simple, add complexity slowly, stop early.
- [principle/validation] Real-time always underperforms historic: simplest, most general rules and params represent the future best even with lower test returns.
### p.963 (actionable)
- [process/analysis] Chapter 22 roadmap: computer use/abuse, price shocks (the top underestimate), gambling techniques/Theory of Runs, combining dissimilar systems, trading limits, system similarity.
### p.964 (actionable)
- [principle/operations] "Make sure your report system is clean before automating — otherwise the computer just speeds up the mess" (Townsend); memory, not raw speed, is the buying criterion.
- [process/operations] Development software splits into end-of-day analysis and intraday execution platforms (data feeds, bar-by-bar decisions).
### p.965 (actionable)
- [process/operations] Data acquisition: ~25 years daily comes with platforms; futures testing needs back-adjusted continuous series; intraday from CQG/Tick Data/CME disks; foreign exchange data needs conversion and reduction — often cheaper to buy clean than convert.
### p.966 (actionable)
- [checklist/operations] Data cleaning program: flag outliers (>2% moves), missing dates (>4-day gaps), open/close outside high-low, and bar-frequency anomalies per 5-minute interval; one bad tick or decimal shift can create a phantom trade that distorts everything.
### p.967 (actionable)
- [principle/entry] Use platform-standard tools before custom code: if prices trend, any averaging method profits — the trend PERIOD matters more than the trend technique.
- [process/operations] Export optimization grids to a spreadsheet for sorting, averaging, and variance; use user groups and add-ins before writing your own.
### p.967-968 (actionable)
- [process/operations] Programmer selection: pick someone who already knows the platform language (scientific background preferred), contract fixed-price — new-feature estimates are always optimistic.
- [process/operations] Define steps: outline every rule unambiguously, list all combination options, hand-mark expected signals on a real price series to verify the program.
### p.968 (actionable)
- [principle/validation] Longer data wins unless a structural break invalidates it; a system should at least not lose in old low-volatility years.
- [process/operations] Paper trade before risking money: OOS data gets contaminated during development, so live simulation is the cleanest validation left.
### p.969 (actionable)
- [checklist/operations] Document paper-trading expectations first (frequency, holding period, reliability, profit/loss sizes); assume worst fills — worst price of the next 5 minutes or worst of the closing range.
- [process/validation] A conscientious development ends in one of four outcomes: profitable, not profitable, not implementable, or too slow/expensive; build and verify one piece at a time.
### p.970 (actionable)
- [rule/validation] Vertical (test trend alone first, then add filter) vs integrated (test together): the integrated approach is justified only if the combined % of profitable test combos exceeds the trend-alone %.
- [exception/validation] Complex/transparent trade-off: non-transparent systems can be silently wrong, are hard to debug, and can't be eyeball-verified on a chart.
### p.970-971 (actionable)
- [exception/analysis] Common failure causes: (1) ambiguous rules — "confirmed by volume" must become a precise test (vs 10-day average volume, not yesterday); (2) parameter range mismatch — medium trends have wildly variable holding periods, so one period can't fit; combine long+medium instead.
### p.971 (actionable)
- [rule/analysis] (3) Market-specific behavior: correlated sectors should behave alike (two wireless names); fixed income trends longest, equity indices noisiest — expect different params per market type and look for patterns.
- [principle/psychology] Write expectations (signals/day, % of range captured) as a benchmark; deviations immediately expose missing or misapplied rules.
### p.972 (actionable)
- [setup/entry] Winner in disguise: a consistently losing short-term system in a noisy market is a mean-reverting signal source — reverse it only if losses far exceed transaction costs.
- [principle/risk] Simple vs complex: complexity earns its keep only through a better return-to-risk ratio; otherwise run the simple system with bigger reserves.
### p.972-973 (actionable)
- [checklist/risk] If equity dives immediately: re-check the 6 key steps — sound premise, precise rules, wide-pattern data, capital above any tested drawdown, diversified portfolio, trade every signal.
- [exception/risk] LTCM lesson: rationalizing away large historic losses invites ruin; rising correlations mean history understates risk.
### p.973-974 (actionable)
- [exception/risk] Misjudged volatility: Nasdaq volatility grew ~6× from 1996 to 2000 — stops and position size must scale with it, or the historic risk profile is fiction.
- [analysis/analysis] Evolving marketplace: growing participation adds noise, delaying trend recognition → later entries/exits and visible performance decay.
### p.974 (actionable)
- [process/operations] Start slowly: minimum-size mirror of the full portfolio verifies cost estimates and equity cycle before scaling; quiet markets = low slippage but no profits, fast markets = slippage where you expected profits.
- [principle/operations] Delegate day-to-day execution once validated; even a large early profit can be a warning, and large losses often follow large profits.
### p.975 (actionable)
- [principle/risk] In a shock, money moves the market: diversification fails as everything liquidates together; unrelated markets turn volatile "sympathetically," compounding risk but offering post-shock profits.
- [principle/risk] Hindsight fallacy: a profitable shock position was luck — assume ≤50% of open trades catch the right side of shocks, likely fewer.
### p.975-978 (actionable)
- [analysis/risk] Four modern shock case studies: Gorbachev abduction (Aug 1991, double shock — drop then reversal two days later), Labour's 1992 UK election win (−6% range, 90% retracement), Gulf War oil (prices rose 28% anticipating invasion; on Jan 17, 1991 futures fell from ~$30.80 to $20.50), 9/11 (markets closed, reopened 5.4% lower, low 5 days later, then a steady recovery).
- [figure/risk] Figs 22.1-22.4 Shock charts (p.976-978): annotated DM, BP, crude oil, and Nasdaq dailies showing gap, absorption, and reversal phases.
### p.978 (actionable)
- [rule/risk] Common shock anatomy: some shocks favor trend positions, others reverse them; after absorption, prices move the OPPOSITE way for a long stretch — adequately capitalized accounts can harvest the reversal.
### p.979 (actionable)
- [process/risk] Shock detector (code given): flag a shock when true range > average true range × shockfactor (volatility excludes the current day); end the shock when true range falls below half the shock size; log date, size, and days to normalize.
### p.980 (actionable)
- [table/risk] Table 22.1 Removing shock profits (p.980): stripping 3×-volatility periods cuts 10-year returns by ~half (crude −52%, T-bonds −57%, DM −60%, BP −47%, S&P −21%) — optimized params lived off luck.
- [setup/risk] Crisis management rules: exit windfall-profit positions; hold large-loss positions expecting the reversal; with adequate reserves, add on peak volume or when volatility subsides.
### p.981 (actionable)
- [exception/risk] System disconnect: in the 1987 crash all three MAs (50/100/200-day) turned down on the biggest drop day — trend signals sold the low; after shocks, MAs are out-of-phase for months.
- [rule/risk] Invoke crisis rules during shocks, then reinitialize trendlines at new price levels once volatility drops below the shock threshold.
### p.982 (actionable)
- [principle/sizing] Theory of Runs: assume no edge per trade (like roulette, where costs are the 2.7% house take); the only lever is money management — varying bet size.
- [definition/sizing] A run of n needs n+1 boundary events: P(run of n per 256 coups) = (1/2)^(n+1); expect 32 single-runs down to 1 run of 6, plus one run ≥7 per 256 (average length 8).
### p.983-985 (actionable)
- [process/sizing] Martingales: double after each loss, reset after a win; size the initial bet as capital ÷ 128 to survive a run of 8; a simulated sequence produced exactly a run of 8 and no more.
- [analysis/sizing] Result: Martingale turned $65 profit (per $1 base) vs −$20 flat betting over 256 coups, but a run of 9 needs 2^9 — casinos' table limits break the method; trading's analogue is capital exhaustion.
### p.985-986 (actionable)
- [rule/sizing] Anti-Martingales: double the WINNERS until a goal, then stop; profits depend on the long run arriving early — in 4,096 coups the method breaks even if the run lands mid-way.
- [table/sizing] Table 22.2 Simulated runs (p.985): red produced 138 occurrences including one run of 8; black 118 with max run 5.
### p.986 (actionable)
- [table/sizing] Table 22.3 Runs across 21 futures markets (p.986): fewer 1-runs and more 2-runs than random, tapering to random by length 3-4 — a 3-4 day run is the practical maximum to expect.
- [figure/sizing] Fig 22.8 Actual vs random movement (p.987): per-market run distributions (copper, cattle, cotton, potatoes vs 21-market combined) cluster around the expected random curve.
### p.987 (actionable)
- [setup/sizing] Combine runs with trend direction: in an established uptrend, down-closes are the entries — with-trend runs should show fewer down days and larger up-moves than random, improving the return ratio.
### p.988 (actionable)
- [setup/sizing] Runs trading with trend: in an uptrend, buy the close of a down day; Martingale variant doubles size each adverse day (one up day recoups); anti-Martingale variant doubles after each winning day, exits after a run of 3.
- [analysis/sizing] Flat sizing of a 35%-reliability, 3:1 P/L system nets $75/trade after $25 commissions — the baseline Martingale must beat.
### p.989 (actionable)
- [exception/sizing] Martingale on that profile needs $275+$550 losses then $2,175 win → $229/contract, but an RSI-based test once demanded 277 contracts (277× initial margin) — risk/reward unacceptable; a bigger flat position beats Martingale.
- [process/sizing] Complex Martingale: raise bets ~40% instead of doubling, split large bets across markets, and end the sequence when profits exceed losses.
### p.990 (actionable)
- [process/sizing] Worked sequences: equal-step increases recover with 40% winners; with a 1:3 win/loss system profile one win covers three losses; reverse-Martingale should risk only accumulated profits (bank the initial bet after two wins).
- [setup/entry] Delayed countertrend entry: wait 2-3 lower closes before buying the uptrend dip — a run of 3 only occurs 12.5% of the time, but persistence odds shrink with each extra day.
### p.990-991 (actionable)
- [setup/entry] Gustafson price-persistence system: buy S&P after 4 consecutive lower closes, exit after 5 consecutive up-closes or 8 days; 78% reliability in-sample (1988-95), 76% OOS through 2001 with $348,460 profit — exploits the market's upward bias; code provided.
### p.991 (actionable)
- [principle/psychology] Manual overrides happen, but intuitive filters devolve into holding losers for hope; judgment reads all news as supporting the current position — treat trading as a business with plan discipline.
### p.991-992 (actionable)
- [exception/entry] Filtering to only winning trades: stacking trend indicators (2nd, 3rd, 4th) shrinks opportunities until the system fits a handful of trades = overfit; no filter removes all losers.
- [exception/operations] Black-box systems: unverifiable rules, possible duplication of your own logic, unknown overfitting — you must understand every method you trade; it's your risk.
### p.992 (actionable)
- [principle/entry] Combine fundamentally DIFFERENT building blocks (breakout + time-driven MACD; MA vs cycle/wave views); trend speed matters more than smoothing type; momentum ≈ MA gives no diversification.
- [rule/risk] Don't double-count risk: if the system already tightens stops in high volatility, shrinking that market's position size duplicates the control.
### p.993 (actionable)
- [definition/risk] Trend lag = risk: max lag for limit-bound futures M = P − (L×N)/2 (price, limit move, MA days); faster MAs hug price and cut risk proportionally.
- [principle/risk] Trend profile: frequent small losses vs few large profits (conservation of capital); no smoothing exceeds ~40-45% profitable trades — sideways markets always generate whipsaws.
- [principle/entry] Mean-reverting profile: positions taken BEFORE the turn (timing-critical), profits capped at the mean so they must be frequent — and losses cannot then also be capped.
### p.994-995 (actionable)
- [rule/risk] The four available trade-off profiles: few large profits + many small losses (trend); many small profits + few large losses (mean reversion); more opportunities + more risk; fewer opportunities + less risk — no system escapes them.
- [principle/entry] Noise-based entry logic: small moves are mostly noise (large changes rarer), so early mean-reversion entries catch noise but occasionally ride an emerging trend into a big loss.
### p.995-996 (actionable)
- [figure/entry] Fig 22.10/22.11 Mean-reverting entry zones (p.995-997): slightly/moderately/extremely overbought-oversold bands — deeper entry = fewer opportunities, larger profit per trade, and lower risk per trade; theoretical minimum risk at the extreme.
### p.996-998 (actionable)
- [setup/entry] Commodex (1959, Gotthelf): ranks trend strength from single 10/20-day MA signals plus the double-MA relationship (long-term trend weighted most; strongest up = price above both MAs with fast below slow), reinforced by open-interest and volume growth momentum.
- [rule/exit] Commodex money management: trend index doubles as overbought/oversold; stops at 20-day MA band penetration; bank a protective stop on part of the position at 50% profit, liquidate half at 100%.
### p.998-999 (actionable)
- [rule/entry] Combining trend + trading range: trade the range while contained (use support/resistance zones), follow the trend after a breakout; for medium-wide ranges — enter shorts on MA turn-down, in the sell zone, or below support; exit at the buy zone or on upside resistance break; never initiate shorts AT support.
### p.1000 (actionable)
- [definition/microstructure] Trading limits pause price discovery after news to prevent unjustified extremes, giving wrong-side traders time to fund margin rather than liquidate; modern regimes auto-expand limits/circuit-break instead of fixed limits.
### p.1001 (actionable)
- [table/risk] Table 22.4 Sugar limit frequency (p.1001): 1974-75 saw up to 22.6% of days close at limit — fixed limits failed to scale with a 15× price rise, artificially compressing measured volatility.
- [figure/microstructure] Fig 22.13 US vs London coffee limit moves (p.1002): during three US lock-limits, limitless London prices moved MORE (overreacting ~1,000+ points) — no practical advantage from limits.
### p.1002 (actionable)
- [analysis/microstructure] Case detail: while New York was locked, London equivalents moved further in the same direction and kept going after New York reopened — locked traders would have exited worse in the unlimited market.
### p.1003 (actionable)
- [rule/microstructure] Limit ladder: after a limit close, limits expand 1.5×, then 2×, then are removed for a day if locks persist; circuit breakers pause, then reopen with wider ranges.
- [setup/risk] Limit moves are shocks with an open cash twin: hedge by trading cash after a short delay (doubles risk), then close the pair when prices reconverge; if the shock is structural, close both immediately.
### p.1004 (actionable)
- [analysis/psychology] The 1974 silver "system" (always buy, meet all margin calls, $5,000/contract, never sell) had 10:1 odds of loss depending on entry date — a leveraged bull-market bet, not a strategy.
- [principle/validation] The Nasdaq 1995-2000 replay: in a one-way bull any method "works"; the only true test is making money across different market types; these systems always resurface near the top.
### p.1005-1008 (actionable)
- [analysis/analysis] Signal-similarity study (Lukac, Brorsen, Irwin: 12 systems × 12 markets, 1978-84, step-forward): monthly return correlations all significant (max PAR-DRP 0.81); same-day trade coincidence low; but same-POSITION days run 53-83% for trend systems — exit crowding, not entry stampedes.
- [table/analysis] Tables 22.5-22.7 Correlation, same-day trades, same-position days (p.1007-1008): correlation among technical systems is high regardless of category; only CHL, MII, DRP, DMC were significantly profitable.
### p.1009 (actionable)
- [exception/risk] Correlation peaks at the worst time: a price shock triggers near-simultaneous entries across all trend systems, magnifying slippage; diversify by trading PHILOSOPHY, not calculation period.
- [condition/microstructure] In light volume a large system's fills can piggy-back others into a spike; during shocks correlation statistics are irrelevant — everything reverses together.
### p.1011 (actionable)
- [principle/risk] Chapter 23 thesis: a system alone fails without layered risk control — trade size, market diversification, strategy diversification, leverage, and shock preparedness; systematic risk is reducible, shock risk is not.
### p.1012 (actionable)
- [rule/risk] Mistaking luck for skill (Taleb): shock windfalls must be mentally booked as possible losses; LTCM engineered risk out of every trade except the improbable one.
- [rule/risk] Two shock defenses: hold positions only as long as necessary (in-market 40% of the time = 60% chance of missing a shock) and invest as little as possible (20% deleveraged return survives shocks that annihilate a 200% leveraged program).
### p.1013 (actionable)
- [principle/psychology] Bernoulli (1738) utility: marginal utility of wealth diminishes — small net-worth traders accept proportionally more risk; most people refuse even-odds symmetric bets (risk-averse), which is why trend systems' capital conservation appeals.
- [figure/psychology] Fig 23.1 Utility vs wealth (p.1013): quarter-circle utility curve flattens as wealth grows.
### p.1014 (actionable)
- [definition/psychology] Risk preference P = Σ wᵢpᵢ over outcome utilities; example: 60% × $4,000 / 40% × −$1,500 gives P=1.8, but the same investor ranks doubling the reward only 80/100 — subjective utility is concave, not linear.
- [figure/psychology] Fig 23.2 Investor utility curves (p.1014): five archetypes from extreme risk-aversion (concave down) to extreme risk-seeking (concave up).
### p.1015 (actionable)
- [principle/risk] Efficient frontier: rational investors pick upper-left (same risk more return, same return less risk); the max return/risk point is "optimal" but personal tolerance usually picks elsewhere.
- [figure/risk] Fig 23.3 Efficient frontier (p.1015): return-vs-risk scatter with frontier through dominant programs.
### p.1016 (actionable)
- [checklist/risk] Common-sense risk rules: risk ≤5% of capital per trade; predetermine every trade's max loss; exit quickly (first out is smartest); never meet margin calls (they signal review, not add-money); liquidate the WORST position first when cutting.
### p.1017 (actionable)
- [checklist/risk] Continued: stay consistent with your philosophy (a trend follower can't grab profits early); match the profile to your risk preference; plan contingencies.
- [definition/microstructure] Liquidity: fast markets (one-sided flow) and inactive markets (thin interest) both mean bad fills; Ginter-Richie execution cost C = K·Q·V/√(L₁L₂) — order size × volatility ÷ total and specific-market volume.
### p.1018 (actionable)
- [rule/operations] K factor rises when your order goes WITH the prevailing move; costs hurt frequent, small-profit, with-trend systems most — at equal gross profit choose fewer trades in the most liquid markets.
- [definition/analysis] Two return measures: average annualized (19.2%) vs slope of the regression through cumulative returns (17.9% — the slope penalizes decaying performance).
### p.1019 (actionable)
- [definition/risk] Universal criteria: bigger profits, smaller fluctuations, upward surges better than downward; any single stat (max profit, stdev alone) is naive — risk-only favors the system that never trades.
- [definition/risk] Sharpe ratio SR = (r − I)/σ; include the risk-free rate only when interest on unused capital is embedded in returns.
### p.1019-1020 (actionable)
- [exception/risk] Sharpe's blind spots (Fig 23.4): it can't distinguish consecutive losses from alternating ones, nor profit surges from evenly spread gains — equity PATH matters.
### p.1020 (actionable)
- [definition/risk] Schwager's Average Maximum Retracement: for each day, the worst retracement any starting date would have suffered, averaged over all days; monthly-low-equity variant is a good approximation.
### p.1021 (actionable)
- [definition/risk] Largest loss (Sweeney's max adverse excursion): the max drawdown is the practical floor — plan to survive at least the historic worst month.
- [definition/risk] Ulcer Index: RMS of daily shortfalls below the running equity high — a semi-variance of anxiety; higher UI = deeper/more persistent dips.
### p.1022 (actionable)
- [definition/risk] Potential risk metrics: DP = stdev of daily drawdowns from highs; SV = stdev of drawdowns below the fitted regression line (smaller); drop new-high days for a conservative version; 1σ → 16% chance of exceeding over n days, 2σ → 2.5%; drawdown ratio DR = R/DP or R/SV.
- [condition/risk] Risk inflators: small test samples, few historic equity drops, narrow product diversification, compounding positions.
### p.1023 (actionable)
- [definition/risk] Value at Risk: probability of unacceptable loss over a horizon from position sizes, volatilities, cross-correlations, and confidence interval; two-market form VaR = √(σ₁²+σ₂²+2ρσ₁σ₂); bank policy example caps daily loss at 0.5% of commitments.
### p.1024 (actionable)
- [analysis/risk] Worked VaR: $932k FX risk + $999k bund risk with ρ=−0.27 combine to $1.168M — offsetting correlation cuts the joint risk below the sum; general form multiplies CI × √(period) × weighted covariance matrix, volatility annualized with √252.
### p.1025 (actionable)
- [exception/risk] VaR fails exactly when needed: stress test with all markets making 2-3σ moves at near-1 correlation; end-of-period lognormal VaR also understates intra-period losses.
### p.1026 (actionable)
- [definition/risk] Fat tails: kurtosis of normal = 3, real return series reach ~25 (Mandelbrot's critique); no clean substitute distribution — handle extremes with stress tests treated like crisis management.
- [analysis/risk] System risk shapes: trend = many small losses/few large profits; mean reversion mirrored; breakout trade risk at entry = highest high − lowest low of the lookback window (range width).
### p.1027 (actionable)
- [rule/risk] Risk-adjusted return = annualized return ÷ chosen risk measure (stdev, AMR, or max DD); fast recovery time adds practical appeal without changing true risk.
- [exception/risk] How much bigger can risk be? A 1%/month chance of a 50% loss becomes a 50% cumulative chance by month 50; estimates carry ~10% error on 100 cases and hinge on regime coverage (e.g. Gulf-War crude).
### p.1028 (actionable)
- [principle/risk] "It's the money, not the markets": in a crisis everyone exits at once — stocks sell, bonds rally — no correlation analysis or diversification protects against a flight-to-safety shock.
- [analysis/sizing] Leverage worked example: fully funding a $30k soybean + $35k silver pair with $50k earns 20%/40% with zero ruin risk; 30% leverage funds both, diversifies, and lifts return to 60% with negligible added ruin risk.
### p.1029 (actionable)
- [table/sizing] Table 23.1 Varying leverage (p.1029): 0-95% leverage maps to 40%→900% return; 30% = diversification threshold, 90% = maximum speculator leverage (exchange minimum margin 5-20%), 95% = hedger/spreader territory.
- [exception/sizing] At 90% leverage a 10% adverse move is total loss, and the 75% maintenance rule can force a 25% top-up within 24 hours on a mere 2.5% move — possible on day one.
### p.1030 (actionable)
- [rule/sizing] Reserves: managers hold ~60% of capital uncommitted (range 10-90%); a 50% reserve halves both return and risk, and 90% leverage on half the capital ≈ 45% effective leverage (180% return in the example).
- [figure/sizing] Fig 23.5 Varying reserves (p.1030): return and risk scale down together as the reserve factor grows.
### p.1031 (actionable)
- [definition/risk] Individual trade risk: entry is peak uncertainty; trend styles absorb many small re-entry losses, breakouts accept a range-width loss — neither's cumulative cost is clearly smaller.
- [checklist/risk] Extra stop bases: 50-70% of initial margin (lagging), 1.0-2.5% of portfolio equity per trade (equalized but volatility-blind — drop markets whose volatility explodes), or beyond the historic maximum adverse excursion capped at 2.5%.
### p.1032 (actionable)
- [rule/exit] Stops fill worse than intended (gaps, fast markets, worst point of shocks); close-set stops get hit almost randomly; the system must be profitable BEFORE stops are added.
- [checklist/exit] Market-adaptive stop anchors: parabolic % advance, % swing points, N-day highest-high/lowest-low, KAMA as a stop, or 3× the 10-day average true range.
- [definition/exit] Trailing stop: advances, never retreats — fixed % behind the best close, volatility-based, or capturing a % of open profits.
### p.1033 (actionable)
- [parameter/exit] Kase Dev-Stop: DDEV = ATR + f×STDEV(TR) with f = 1, 2.06-2.25, 3.20-3.50 (higher corrects skew); long stop = trade high − DDEV, short = trade low + DDEV; ATR over 30 (intraday) or 20 (daily) periods.
### p.1034 (actionable)
- [exception/exit] Stops as false hope: in quiet/illiquid markets they fill with big slippage, in fast markets at the worst price, and large stop orders move the market — the real value is forcing the max-loss decision in advance.
### p.1035 (actionable)
- [principle/exit] Total losses are constant under noise: stops at 5/10/20 pips produce ~20/10/5 hits totaling ~100 pips + slippage each — tighter stops just add costs and perform worse; wider stops save more genuine trends.
- [rule/exit] Stop-trend conflict: if stops fire weekly but signals come monthly, the trend period is too slow — shorten the calculation period and drop the stop rather than layer a re-entry scheme.
### p.1036 (actionable)
- [table/exit] Table 23.2 Trend × stop tests, 10-year data (p.1036-1037): 5-300-day trends vs .02-10% stops on Chrysler, Siemens, DM, Eurodollars — the no-stop column is the most consistent across trend speeds; Siemens' diagonal optimum looks like a single-event artifact.
### p.1037 (actionable)
- [table/exit] Table 23.2 footnotes (p.1037): exponential-smoothing trend, close-only executions, no commissions/slippage — small stops alternate better/worse erratically as trend length grows, no consistent pattern.
### p.1038 (actionable)
- [table/exit] Table 23.3 4-year cash vs risk-adjusted stop tests (p.1038-1039): dividing by 1σ of equity makes the no-stop column's consistency clearer — fixed stops don't reliably improve risk-adjusted results.
### p.1039 (actionable)
- [table/exit] Table 23.3 continued (p.1039): Eurodollars cash returns hover near zero regardless of stop size, but drawdown-adjusted returns separate cleanly — risk adjustment, not stop tuning, reveals the better settings.
### p.1040 (actionable)
- [rule/risk] Managing without stops: reduce position size as volatility rises (the safest control), keep margin-to-equity low, and for stocks allocate equal dollars per trade (fewer shares when pricier); test any stop against the no-stop baseline first.
- [checklist/entry] Market ranking metrics (periods 5/10/20/40): correlation coefficient (>0.25 threshold, pairs with regression systems), net $ move over n/2n/4n days, regression slope as $/day, ADX (>0.20), and average absolute price change (volatility cuts both ways).
### p.1041 (actionable)
- [definition/entry] Wilder's directional movement: PDM = H−H(−1), MDM = L(−1)−L, take the larger outside-range part, zero on inside days; true range = max(H−L, H−prev close, prev close−L).
### p.1042 (actionable)
- [figure/entry] Fig 23.6 Defining DM (p.1042): rising market, outside day, and inside day cases; the unused direction is set to zero.
- [parameter/entry] Smooth DM and TR over 14 days with the 1/14 ≈ .071 recursive update: PDM14(t) = .071×PDM14(t−1) + PDM(t) — Wilder's original all-14 parameterization.
### p.1043 (actionable)
- [definition/entry] Directional indicators: PDI = PDM14/TR14, MDI = MDM14/TR14; DX = 100×|PDI−MDI|/(PDI+MDI) (normalized 0-100, loses direction); ADX = DX smoothed with .133; ADXR = (ADX + ADX 14 days ago)/2.
- [figure/entry] Fig 23.7 ADX/PDM/MDM on Nasdaq 100 (p.1044): ADX climbs as the downtrend confirms; MDM holds above PDM while prices fall.
### p.1044 (actionable)
- [rule/entry] ADX/ADXR amplitude: the ADX−ADXR gap measures the trend's overbought/oversold stretch — wider gap = stronger reaction.
- [rule/entry] Ruggiero's ADX regime rules: >25 trending; <20 consolidating; falling below 45 from above consolidating; above 10 on 3 of 4 days = new trend until the 5-day ADX difference turns negative.
### p.1045 (actionable)
- [definition/sizing] Commodity Selection Index: CSI = ADXR × ATR14 × √(100·V/(M·(150+C))) where V = $ per cent move, M = margin, C = commission; precompute the constant K per market — select/weight portfolio members by CSI rank (works for stocks with V=1, M = share value).
- [figure/entry] Fig 23.8 ADX vs ADXR (p.1045): ADX oscillates about ADXR; peaks mark trend extremes.
### p.1046 (actionable)
- [setup/entry] Hochheimer's DM trading rules: Rule 1 "with delay" — on PDI/MDI cross, place a stop at today's high/low for next day, kept while the cross persists; Rule 2 immediate — enter at next open; always in the market.
### p.1047 (actionable)
- [condition/entry] Expected differences: Rule 2 trades more with more whipsaws; Rule 1's fills are equal or worse but filtered; a highly reliable signal argues for immediate entry.
- [table/entry] Table 23.4 DM system results (p.1047): Rule 1 (confirmation) beats Rule 2 on returns across markets; short-history markets picked short periods — distrust them; PDM and MDM should share ONE calculation period philosophically.
### p.1048 (actionable)
- [setup/entry] Colby's 2-day DM rules on DJIA 1928-2000: long when 2-day PDI > MDI or ADX > its 2-day smoothing, exit on the reverse; $100 → $9,988 (+118% vs buy-and-hold), though shorts lost after 1987.
- [definition/entry] Efficiency ratio (Kaufman's Strategy Selection Indicator): ER = net price change ÷ sum of absolute daily changes over the window — direction ÷ noise.
### p.1049 (actionable)
- [parameter/entry] ER timeframe: noise dominates short windows, so smooth 16 days and compute ER over 65 days; below ER ≈0.15 trend returns are consistently negative, above it profits grow with ER.
- [rule/entry] Strategy selection: high ER (low noise) → trade trend systems; low ER (high noise) → mean reversion, including profit-taking against trend signals or buying trend-driven dips.
- [figure/entry] Fig 23.9 Efficiency ratio vs trend performance (p.1049): fan-shaped profit cloud widening toward low-noise upper right.
### p.1050 (actionable)
- [principle/entry] Mean reversion in practice needn't short rallies: it can mean taking profits on trend exits or building positions on trend-signal dips; ER classifies markets as trending or not without being directional itself.
- [definition/risk] Risk of ruin: R = ((1−A)/(1+A))^c where A = P−(1−P) is the trader's advantage (P = win rate) and c = capital units; 0 = safe, 1 = certain ruin — e.g. 60% winners gives A = 0.20.

## Recall audit
- 10 closed-book summaries FROM MEMORY first with cites; then diff and fix. End: drift=0 after <k> corrections over 10 summaries.

1. Walk-forward procedure (p.901): optimize 2 years in-sample, apply best params to the next 6 months out-of-sample, roll forward 6 months, accumulate OOS results. → matches source.
2. Short-term bias diagnostic (p.901-902): optimum params jumping fast→slow→fast across successive windows = test intervals too short; remedy is ~5-year in-sample with 1-year out-of-sample. → matches source.
3. Genetic algorithm (p.903-904): 8 parameters totaling 2,332,800,000 tests; pool of 1,000-5,000 random strings; mate 10-15% of pool; mutate one cell in 10% of strings; converges ~50 passes, repeated 5 times. → matches source.
4. Adjusted-returns rule (p.912): adjusted return = average of ALL test results − 1 standard deviation; satisfying it implies ~84% chance of future profitability. → matches source.
5. Reliability benchmarks (p.910): >60% profitable trades means profits are captured regularly; trend systems correctly run only 30-40%. → matches source.
6. Capitalization (p.910): investors typically fund accounts at 3× the maximum drawdown; prefer the average max DD across tests over the best test's DD. → matches source.
7. Smoothness (p.911): gross-profit/gross-loss ratio >2.0 is very good; alternatives are Sharpe or the stdev of regression residuals. → matches source.
8. Shock-removal study (p.980): deleting 3×-volatility price-shock periods from 10-year optimized trend results cut returns ~47-60% in crude oil, T-bonds, DM, BP (S&P only −21%). → matches source.
9. Breakout entry risk (p.1026): at entry, breakout risk = highest high − lowest low over the breakout period (range width); moving-average styles instead take many small losses. → matches source.
10. Leverage thresholds (p.1028-1029): 30% leverage adds diversification and raises return 40%→60%; 90% is the maximum speculator leverage (exchange minimum margin 5-20%); 95% ≈ hedger/spreader margin; a 10% adverse move at 90% leverage wipes the account. → matches source.

Diff against source notes: all 10 summaries verified against the digest text; corrections needed = 0 (one wording tightening on summary 8's S&P figure, sourced from Table 22.1 on p.980).
drift=0 after 1 correction over 10 summaries.

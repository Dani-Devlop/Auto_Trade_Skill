# chunk_2 pdf pages 61-120 (book ~102-221)

## Coverage
- actionable: 60 pdf pages (61-120, all pages yielded distilled notes; no page skipped)
- skipped: 0 pdf pages (none)

Scope note: this chunk actually contains ch.5 tail (spreads/arbitrage/neural nets/order concepts, book ~102-129), ALL of ch.6 expectancy (book 130-159), Part 3 opener + ALL of ch.7 setups (book 160-197), and ch.8 entries through book p.221 (ends mid-chapter, at "acceleration/deceleration" design-your-own-entry section). Chapter 9 stop types are NOT in this chunk (they start pdf p.121+). Stop-related content here = the 3×ATR/3×10-day-EMA-of-ATR trailing stop used in the random-entry and Wilder ARC systems (pdf p.110, 115).

## Distilled notes

### pdf p.61 (book p.102-103) (actionable)
- [definition/entry] Butterfly spread = two spreads sharing a common month (example: long 1 Sep 1996 / short 2 Dec 1996 / long 1 Mar 1997); off-floor it is commission-expensive, but a floor trader in Eurodollars/Euromarks gets low commissions + market-maker edge; usually very low risk with high profit expectation (book p.103 / pdf p.61).
- [setup/entry] Intercontract commodity spread: expecting a supply shortage → buy the nearby contract, sell the forward; shortages push nearby above forward = "backwardation".
- [rule/entry] "Cash and carry" for base/precious metals in good supply: take warehouse delivery and redeliver at a future date ONLY if the price return exceeds the interest rate for the period; if return ≤ interest (or negative), don't do it.
- [setup/entry] Intermarket spreading trades one market against another (S&P vs T-bonds, Eurodollars vs Euromarks, currency cross rates, gold vs silver); premise: the RELATIVE move of the two markets is your best trading idea.
- [principle/entry] Editor: spreading converts a relationship into a tradable instrument — buying gold is really trading the gold-vs-dollar relationship; any concept can be run via spreads.
- [example/analysis] Ray Kelly arbitrage track record: 40-60% returns per year 1987-early 1994 with only one losing month (2% loss) — arbitrage can be a genuine edge, not just theory.

### pdf p.62 (book p.104-105) (actionable)
- [definition/analysis] Arbitrage defined: the art/science of delving into minute detail, viewing every facet of a situation as unique — "the magic of discovery" (book p.104 / pdf p.62); opportunity belongs to those who love to solve the impossible riddle.
- [example/microstructure] Classic latency arb (LeFevre's bucket shops, early 1920s): phone was faster than teletype quotes, so the arb player sold to the shop at the stale tape price and bought back cheaper on the NYSE floor; over time shops got their own phones (competition closes the edge).
- [principle/risk] Economics has no moral code — money left on the table belongs to whoever picks it up (book p.105 / pdf p.62); arb opportunities persist until others copy them or regulators plug the loophole.

### pdf p.63 (book p.106-107) (actionable)
- [example/psychology] Snowblower anecdote (Tharp's first "risk arbitrage"): used father's unused credit-card offer to buy a $265 snowblower before a blizzard, cleared 11 driveways for $550, resold it back to the store for $200, netted $485 — illustrates spotting a time-limited mispricing and closing exposure fast.
- [example/analysis] DRIP discount arb: employee plan sold a $25 stock at $19; institutions were profiting; solving "how" turned an apparently mathematically losing structure into a tradeable strategy — obscurity is where the opportunity lies.
- [definition/portfolio] Hurdle rate = the minimum return a division head will accept to entertain a proposal; big firms split into divisions each with its own profit goals/hurdle rates (example: 30%), and cross-division arb strategies get blocked — corporate infrastructure creates the inefficiency the arbitrager is paid to correct.
- [principle/analysis] Arbitrage is time-sensitive: once discovered, competition lowers profits and regulators plug the loophole — the window ("the window") eventually shuts; lawyers and status quo are the usual walls to get past.

### pdf p.64 (book p.108-109) (actionable)
- [example/analysis] Infrastructure friction case: a strategy returning 67% on capital net of fees got negotiated down to 35% over ~2 years across three divisions (each with a 30% hurdle) — the trade was never done; a valid edge can die in approval processes.
- [example/microstructure] Fee granularity at scale: fixed $150/ticket is cheap, but the SEC 0.003% sale charge = $3,333.33 on a $100M trade and >$3M across 1,000 such trades/yr; routing the trade to Toronto saves it — audit per-unit government/exchange fees at your trade size.
- [warning/risk] No career stability in arbitrage — loopholes close and profits shrink; treat every edge as temporary and accept constant change (errors/miscalculations are part of learning).
- [principle/psychology] Integrity is "the last line of defense of most trading companies" (book p.109 / pdf p.64); an arbitrager's success is determined by commitment to go the extra distance; rivals' reverse engineering of your strategy is a normal part of price discovery — disclosing more only speeds the edge's decay.

### pdf p.65 (book p.110-111) (actionable)
- [principle/analysis] Editor: most trading/investing is a form of arbitrage (looking for inefficiencies); Kelly's version is the purest — "almost a license to print money" while the window is open (book p.111 / pdf p.65); serious professionals should continually hunt such opportunities.
- [setup/analysis] Neural networks excel at quantifying subtle intermarket relationships: they can process 10 years of data on 5/10/15 related markets simultaneously to measure each market's effect on the target — an anticipatory rather than retrospective vantage point.
- [definition/analysis] "Synergistic market analysis" (Mendelsohn, 1991): integrate intermarket analysis with traditional single-market technical analysis to quantify complex relationships, simultaneous impacts of multiple related markets, and their leads/lags.
- [principle/analysis] Forecasting is never 100% accurate but is a major decision-making aid under uncertainty; intermarket analysis AUGMENTS existing single-market approaches — no need to abandon what works.

### pdf p.66 (book p.112-113) (actionable)
- [figure/analysis] Figure 5-7 (book p.112): simple feed-forward back-propagation network — technical/fundamental/intermarket input data → hidden layer(s) → output (price, direction, or signal); trains by back-propagation of error.
- [definition/analysis] Two popular learning paradigms: (1) recurrent back-prop network — learns temporal information through the ORDER facts are presented; (2) feed-forward back-prop — encodes temporal information by preprocessing "snapshot" inputs; the feed-forward version is the usual financial-forecasting illustration.
- [rule/analysis] For nonlinear problems (stock/futures price direction), a network needs at least one hidden layer; the transfer function must be nonlinear and continuously differentiable (e.g., sigmoid); hidden-neuron count is found by experimentation, not formula.
- [rule/backtest] "Garbage-in, garbage-out" (book p.113 / pdf p.66): input selection must come from real market knowledge plus tools like principal component analysis to find correlations between related markets.
- [definition/backtest] Preprocessing methods: transformation (algebraic/statistical manipulation of raw inputs — differences, ratios, moving averages of OHLC/volume/OI are common transforms) reduces input count and eases learning; normalization distributes data evenly and scales it to the input-neuron range.

### pdf p.67 (book p.114-115) (actionable)
- [figure/analysis] Figure 5-8 (book p.114): example hidden neuron — networks are built from individual interconnected processing elements ("neurons"); inputs are weighted, summed, passed through a transfer function.
- [definition/backtest] Fact = one row of related numbers (first i values = inputs, last j values = outputs); a fact set = group of related facts; drop exact-duplicate facts; split the fact set into MUTUALLY EXCLUSIVE training and testing subsets.
- [definition/backtest] Back-prop nets run in two modes: learning (training facts modify internal weights) and recall (test inputs processed with learned weights); pick the final network by relative test-set performance.
- [rule/backtest] Initialize weights small and RANDOM — if all weights start equal, error changes stay proportional to weight values and the network may never learn.
- [parameter/backtest] Adjustable training parameters: learning rate (weight changes are proportional to it), temperature, gain, noise; each pass computes output error and back-propagates it layer by layer to minimize total error.

### pdf p.68 (book p.116-117) (actionable)
- [process/backtest] Automated train/test loop: halt training at predetermined intervals → run recall mode on the test set → evaluate against error criteria → resume training from the halt point; stop the whole process when test-set performance degrades (overtraining has begun); further-evaluate every interim result that met criteria.
- [warning/backtest] Overtraining = the net memorizes training-set idiosyncrasies and loses generalization (performs well in-sample, poorly out-of-sample and live) — the neural-net analog of curve fitting; it is a major pitfall to actively avoid.
- [definition/backtest] Error-statistic options: average error, average absolute error, sum-of-squares error, RMS error; after selection, retrain periodically and keep researching inputs/outputs/architecture/implementation.
- [tool/backtest] Parameter-space search tools: genetic algorithms (good for parameter optimization) and simulated annealing (automates learning-rate adjustment via a temperature term — high temperature = rapid learning, cooling = settling on a solution).
- [principle/backtest] Building an effective NN forecasting application requires substantial trading experience + programming/math skill + time; it is art plus science and labor-intensive even for expert teams — do not expect it to be easy money.

### pdf p.69 (book p.118-119) (actionable)
- [warning/entry] Simple moving averages lag: traditional MA systems enter/exit days after direction changes (giving back profits, turning winners into losers), and crossover systems whipsaw with alternating signals in sideways markets.
- [rule/backtest] Reduce MA lag: optimize MA length per market via system testing; add price filters or sensitivity bands around the MA; add a third MA (ProfitTaker's original architecture); use Bollinger bands or the 4-9-18-day MA combination (all elaborated in ch.8).
- [setup/analysis] Intermarket NN inputs (VantagePoint T-bond program example): open/high/low/close/volume/OI for 10 years of the traded contract PLUS nine related markets — T-bond cash, NY light crude, CRB index, deutschemark, US dollar index, Eurodollar, Comex gold, Japanese yen, S&P 500 — chosen for significant influence on T-bonds.
- [principle/entry] Trend FOREcasting vs trend FOLLOWING: since trend direction is crucial, predicting MAs up to 4 days ahead aims to identify trend changes "as they are happening, not after the fact" (book p.119 / pdf p.69) — the promised payoff of intermarket neural nets.

### pdf p.70 (book p.120-121) (actionable)
- [setup/entry] VantagePoint architecture = 5 separate neural nets, one per output: (1) tomorrow's high, (2) tomorrow's low, (3) a "neural index" signaling imminent top/bottom, (4) the 5-day MA of closes 2 days ahead, (5) the 10-day MA of closes 4 days ahead; MA predictions set trend direction.
- [exit/entry] Predicted high-low range acts like support/resistance: long in an expected up-move → set tomorrow's trailing stop a few ticks BELOW tomorrow's predicted low — avoids premature intraday stop-outs while capping loss if the predicted low is breached.
- [entry/microstructure] Day-trade tactics on predicted range: expected up day → wait for the market to trade DOWN toward the predicted low, buy a few ticks above it, exit intraday just below the predicted high; mirror for a down day (short just below predicted high, exit above predicted low); repeatable several times daily.
- [analysis/psychology] "There's an order to the universe" — three families of order concepts, all predicting TURNING POINTS: human-behavior cycles (Elliott), physical systems (sunspots/astro), mathematical order (Gann/magic numbers); their appeal exploits the need to be right and to control markets — highly marketable but treat claims skeptically.
- [setup/entry] Elliott Wave essentials: 5 impulse waves up + 3 corrective waves down; waves 2 and 4 run counter; the THIRD major wave is the most tradable; waves nest within waves across nine magnitude categories (Grand Supercycle → subminuette); rules + variations (stretching/compression, pattern variants) let you locate tradable turning points; the real task is deciding WHICH wave series produced a given turn.

### pdf p.71 (book p.122-123) (actionable)
- [setup/analysis] Physical-systems order logic: markets = human behavior; humans are physically/emotionally influenced by planetary physical systems; therefore patterns in those energies should have predictable market effects — a chain of assumptions, each one a possible failure point.
- [analysis/validation] Sunspot correlation claim: intense sunspot activity historically coincides with civilization highs, low activity with declines; sunspots release electromagnetic energy affecting earth — if predictable, traders would expect market effects.
- [analysis/validation] Nelson's storm study: dates of the worst storms 1940-64 vs DJIA ±10 days → statistically significant DJIA decline from 2 days BEFORE the storm to 3 days AFTER, amplified at new/full moon; confound: much of that span was already a bear market (pre-existing downward bias).
- [example/analysis] March 5-13, 1989 solar flare/proton event: magnetism shifted up to 8°/hr (normal deviation 0.2°), power/communications wrecked in Canada — best reading of market effect: none at all; a caution against over-weighting physical-system theories.
- [warning/analysis] Perceptual-bias trap: it is easy to assemble best-case examples that "prove" these theories (done hundreds of times); big difference between theory and reality. Even granting a small real effect (accuracy 48%→52%), that's a card-counter-grade edge — tradable in theory, but casinos ban counters for a reason.

### pdf p.72 (book p.124-125) (actionable)
- [setup/analysis] Mathematical order (Gann lineage): certain "magic" numbers matter in BOTH price levels and time (example set: 45, 50, 60, 66, 90, 100, 120, 135, 144, 618); expect corrections of 0.50/0.618/0.667 and target dates in magic-number day counts; with enough numbers you can always verify projections after the fact (birthday-paradox effect: ≥33 people → two likely share a birthday) — post-hoc verification ≠ edge.
- [rule/entry] Tradability criterion for prediction methods: if reliability beats chance (e.g., 55%), the method is a tradable event; all three order concepts predict turning points, which mostly gives ENTRY information (sometimes profit objectives).
- [process/entry] How to trade a predicted turn: (1) use the expected target date ± your accepted time variance as an entry WINDOW (turn predicted July 23 ±1 day → hunt entries July 22-24); (2) require the market to confirm — the move itself is the signal; simplest: take a volatility breakout during the window.
- [example/entry] Volatility-breakout arithmetic: 10-day average true range = 4 points → signal = 1.5 × ATR = 6 points → enter on a 6-point move from yesterday's close; then control the trade with stops, exits, and sizing (later chapters).
- [principle/system_design] Keys to trading orderliness concepts profitably = the same as any concept: good exits (preserve capital when wrong, create high payoff when right) + appropriate position sizing; even +1% accuracy is tradeable if exits/sizing carry it — de-emphasizing prediction to focus on exits/sizing should do "quite well" (book p.125 / pdf p.72).

### pdf p.73 (book p.126-127) (actionable)
- [principle/system_design] Ch.5 summary stance: no concept is declared more valid or valuable than another; the point is the breadth of tradeable ideas.
- [principle/entry] Trend following (Basso): markets occasionally move one direction for a long time; find a trending criterion, enter with the trend, exit when the trend ends or the signal proves false; easy to follow and profitable IF you understand it and follow it consistently.
- [principle/entry] Fundamental analysis (LeBeau): supply/demand analysis, often with a price objective, but the analysis (yours or an expert's) may have no relationship to what prices actually do; his seven suggestions apply to futures — equities are handled separately later in the book.
- [principle/entry] Seasonality (Toepke): combines supply/demand fundamentals with trend-following timing; ONLY valid where a real reason exists for the seasonal tendency.
- [principle/entry] Spreading (Thomas): trading relationships instead of products opens opportunities unavailable any other way.
- [principle/entry] Arbitrage (Kelly): the opportunity is a narrow window — "free money" while open; the window always eventually shuts, so the arb trader must continuously find new windows.
- [principle/system_design] Neural networks = a technology, not a concept; combine a prediction with another trading technique for interesting systems, but the emphasis must be on what makes money — exits and position sizing — "not on the areas that excite people's biases" (book p.127 / pdf p.73).
- [principle/entry] Order concepts recap: three types (human-emotion waves; physical events influencing behavior; mathematical order); many may have little validity, yet all can be traded profitably — exactly as random entry can — because exits and sizing, not prediction, carry the system.

### pdf p.74 (book p.128-129) (actionable)
- [principle/system_design] Order concepts are probably best suited to traders who feel they must know how markets work before committing — they give such traders a framework without promising an edge.
- [analysis/backtest] Concepts deliberately excluded from ch.5 for scope: scalping, statistical trading, counter-trend following, hedging.
- [warning/analysis] Spurious-correlation caution (footnote): the old-AFL/old-NFL Super Bowl "market indicator" was right >80% historically — and wrong in 1998 (old AFL team won, market up as of May 1, 1998); famous high-hit-rate correlations decay and should never be traded as systems.

### pdf p.75 (book p.130-131) (actionable)
- [definition/system_design] THE SIX KEYS to investment success: (1) reliability = % of trades that make money (win count ÷ total; the "hit rate"); (2) relative size of profits vs losses at the smallest unit (1 share/1 contract); (3) cost of making the trade (commissions + execution — a destructive force on the account every trade); (4) opportunity — how often you can trade; (5) size of trading capital; (6) position-sizing model — how many units per trade.
- [formula/risk] R multiples introduced: measure gains/losses as multiples of INITIAL RISK — willing to lose $500 → a $1,000 gain = 2R, $5,000 = 10R, a $1,000 loss = 2R loss; this normalizes trades of different sizes.
- [rule/risk] Average win ÷ average loss is only a rough reward/risk estimate — one giant profit among many small losses distorts it; R multiples are the more exact lens.
- [principle/system_design] Variables 1-4 constitute EXPECTANCY (this chapter's focus); variables 5-6 are money management/position sizing (ch.12) — the chapter promise: repeat the material through many metaphors until it sticks.

### pdf p.76 (book p.132-133) (actionable)
- [formula/system_design] Opportunity arithmetic: 20 cents per dollar risked × 100 trades × $100 risk = $2,000; making those 100 trades in one day = $2,000/day; in one year = $2,000/yr — SAME expectancy, wildly different outcome; opportunity (variable 4) is a first-class system variable.
- [principle/psychology] Most traders focus on just one of the six keys — usually being right (reliability) — to the exclusion of everything else; that fixation is naive given six interacting variables.
- [parameter/risk] Capital scale sets cost impact: a $100/trade cost is a 10% hurdle on a $1,000 account (must average >10% profit/trade just to break even) but negligible on $1M.
- [rule/risk] Percent-risk sizing equates 1R across markets: risk 1% of $100,000 = $1,000; if 1R = $1/share → buy 1,000 shares; if 1R = $10/share → buy 100 shares; both are identical 1-R risks — this is how R stays comparable when Rs differ per trade.
- [principle/risk] Snow-fight metaphor set-up: equity = your snow wall (bigger = more protection); white snowballs = winning trades (build the wall); black snowballs = losing trades (destroy wall volume); every snowball also has a slight destructive effect = trading costs.

### pdf p.77 (book p.134-135) (actionable)
- [principle/risk] Relative snowball size = variable 2: whites like golf balls vs blacks like 6-foot boulders → a single loss demolishes the wall no matter the win rate; conversely giant wins vs tiny losses build protection fast — payoff size matters more than frequency.
- [formula/risk] Worked expectancy-with-costs example: 99 losing trades × $1 (−$99) + one $500 winner = +$401 despite 99% losers; subtract $1/trade costs ($100 over 100 trades) → net $301 — costs must be included in expectancy, not ignored.
- [principle/system_design] Wall state = expectancy in action: growing wall = more white than black snow volume = positive expectancy; shrinking = negative; the net VOLUME (count × size) of white minus black is the bottom line, with costs as a drag on both.

### pdf p.78 (book p.136-137) (actionable)
- [formula/system_design] Frequency math: $500 net per 100 trades → $500/yr at 100 trades/yr vs ~$120,000/yr at 100 trades/day (20 trading days/month) — identical methods, opportunity is the difference; choose system profiles partly by trade frequency.
- [principle/system_design] Variables 5 (wall/capital size) and 6 (position sizing) are "the most important factors in your overall profitability" (book p.137 / pdf p.78); a too-small wall dies to a few black snowballs.
- [example/risk] Position sizing distorts losses: $1/share loss × a 10,000-share unit = $10,000 — 1% of a $1M account but 50% of $20K; the SAME per-share system is survivable or fatal depending on unit size vs equity.
- [definition/system_design] Expectancy (book definition): how much you expect to make, on average over many single-unit trades, PER DOLLAR RISKED.
- [setup/analysis] Marble game 1 setup: bag of 60 blue (win = amount risked) + 40 black (lose = amount risked), drawn with replacement — defines variables 1 and 2 for a known-population game to be compared against market trading, where probabilities/payoffs are unknown and must be estimated from testing or live samples.

### pdf p.79 (book p.138-139) (actionable)
- [formula/risk] FORMULA 6-1: Expectancy = (PW × AW) − (PL × AL), where PW/PL = probability of winning/losing, AW/AL = average win/loss. Game 1: (0.6×1) − (0.4×1) = 0.2 → 20 cents expected per dollar risked; at $2 risk/draw over 1,000 trials ≈ $400.
- [table/risk] TABLE 6-1 (book p.139), 100 marbles, drawn with replacement: 50 black lose 1:1; 10 blue lose 2:1; 4 red lose 3:1; 20 green win 1:1; 10 white win 5:1; 3 yellow win 10:1; 3 clear win 20:1. (Payoff column OCR-corrupt on the scan; values reconstructed from the worked prose that follows — verify vs original if precision matters.)
- [formula/risk] FORMULA 6-2 (additive expectancy): sum (PW×AW) over all winning classes, sum (PL×AL) over all losing classes, subtract — works for any number of distinct outcome classes.
- [rule/backtest] Even a 60%-win game will string 10 losses together over 1,000 trials — expectancy is a long-run average, never a promise about any session.

### pdf p.80 (book p.140-141) (actionable)
- [example/risk] Game 2 result: only 36% winners, but total positive expectancy 1.6 − negative 0.82 = 0.78 → 78 cents per dollar risked, nearly 4× game 1 — the key factor in system value is expectancy per dollar risked, NOT win probability.
- [warning/risk] Position sizing can make real expectancy unreachable: risk 100% of stake → the first black marble (40% chance) ends the game; risk 50% → three straight losses (≈1-in-5 at 60% win rate) leave you needing +700% to get back to even.
- [rule/risk] Position size must be low enough relative to equity that you can realize the system's long-term expectancy over many trades.
- [principle/risk] Division of labor: EXITS control variable 2 (size of wins vs losses — the risk itself); POSITION SIZING is variable 6 layered on top — size relative to equity; both are needed, neither substitutes for the other.
- [principle/system_design] Opportunity factor introduced with marble-draw rates: game 2 allows 1 draw/5 min vs game 1's 1 draw/min — when evaluating market systems, weigh how often the system lets you play.

### pdf p.81 (book p.142-143) (actionable)
- [formula/system_design] Opportunity-adjusted comparison: game 1 = 0.2 × 60 draws/hr = $12.00/hr; game 2 = 0.78 × 12 = $9.36/hr (at $1 risk/draw) → the LOWER-expectancy game wins under these constraints; always multiply expectancy by opportunity.
- [rule/system_design] Market translation: a 50-cent expectancy (after transaction costs) system giving 3 trades/week is much better than 50 cents at 1 trade/month.
- [warning/risk] THE PREDICTION TRAP: a 90%-accurate system can still lose everything — (0.9 × $275) − (0.1 × $2,700) = −$22.5 expectation; the few huge losses swamp the many small wins; 90% right and broke.
- [principle/psychology] Strong bias to be right overrides the desire to profit overall; needs to control the market end with the market controlling you — system viability = payoff × probability, evaluated WITH opportunity (variable 4).
- [definition/risk] R MULTIPLE defined: reward-to-risk ratio of a trade = points (or dollars/contract, or dollars/100-share lot) captured at exit ÷ INITIAL RISK; losing trades are simply negative R multiples.
- [principle/backtest] Market trades differ from marbles: you never know true probabilities or payoff sizes; estimate expectancy from historical testing and/or large real-time samples by computing the reward-to-risk ratio (R multiple) of every individual trade.

### pdf p.82 (book p.144-145) (actionable)
- [example/risk] FIGURE 6-1 worked R-multiple example (book p.144-145): entry 8/4/97 at 2,511; initial stop = 3 × ATR = 104 points (1R); exited 9/29/97 at 3,069 → 558 points ÷ 104 = 5.37R multiple; do this for every trade, winners and losers.
- [process/backtest] The R-multiple distribution (size, frequency, ORDER of individual R multiples) totally determines a method's expectation and drives the correct money-management algorithm for your objectives.
- [rule/risk] Treat trades as marble draws (draw → read R multiple → replace): build a position-sizing algorithm that exploits the expectation, is linked to each trade's initial risk AND ongoing account equity; a constant percent-risk algorithm makes every 1-R risk identical across times and markets.
- [rule/risk] Win % is inversely proportional to losing-streak length — sizing must survive long losing strings while still exploiting the big winners.
- [warning/risk] Traders abandon sound systems because of (1) unpreparedness for the actual distribution of trades and/or (2) overleverage/undercapitalization; you can estimate max consecutive losses over 1,000 trials from win %, but the "true" value is never knowable (fair coins produce long streaks).

### pdf p.83 (book p.146-147) (actionable)
- [figure/backtest] Figures 6-2/6-3 (book p.146-147): one 60-trade marble-game sample shows a 10-trade losing streak (trades 46-55); equity curves betting constant 1.0%/1.5%/2.0% of current equity: at 1.0% → 40.1% return over 60 trials, 12.3% peak-to-trough drawdown, significant losing streaks of 5, 6, and 10.
- [figure/backtest] Figure 6-4 (book p.147): betting a constant 1.0% AGAINST the expectation → "right" 64% of the time with a 10-trade winning streak, yet loses 37% of starting equity — win rate is not profitability.
- [principle/psychology] Streak psychology: mid-game losing streaks push players into either "a winner is due" or "bet against the expectation now" — both are usually ruinous; sizing bigger into a losing streak because you "know" a winner is coming is the classic blow-up.
- [process/backtest] Evaluate at least 10× more trades before choosing bet-sizing/leverage; rehearse mentally how you will respond to each scenario type, INCLUDING events you are not prepared for — that rehearsal is part of the system.

### pdf p.84 (book p.148-149) (actionable)
- [table/risk] TABLE 6-2 (book p.149): 2-year sample system, 103 trades, one unit per trade; totals: profit $54,147, loss $43,304, net $10,843; average gain $1,353.68, average loss $721.73; book's expectancy computation = (0.417 × $1,353.68) − (0.583 × $721.73) = $143.71 per trade. ANOMALY: OCR'd win/loss counts ("60 winners (58.3%) / 43 losers (41.7%)") are internally inconsistent with those averages (54,147 ÷ 40 ≈ 1,353.68; 43,304 ÷ 60 ≈ 721.73) — counts likely swapped/garbled in scan; verify against print.
- [principle/backtest] Why compute expectancy at all when total profits are visible: expectancy compares systems while factoring out time, position sizing, and differing instrument prices.
- [rule/backtest] From samples you may also get expectancy per trade = net profit ÷ number of trades — but it is NOT per-dollar-risked; always reduce to per-dollar-risked units before comparing systems.

### pdf p.85 (book p.150-151) (actionable)
- [table/risk] TABLE 6-3/6-4 method (book p.150-151): bin all trades in $500 ranges (bin size = the typical MINIMUM loss, which ≈ where disaster stops sit = the system's 1-R level); convert each bin to a probability and a payoff (bin gain/loss ÷ $500) → payoff matrix; positive side: (0.167×1)+(0.111×2)+(0.067×3)+(0.033×5)+(0.011×9)+(0.011×25) = 1.127; negative side: (0.367×1)+(0.189×2)+(0.033×3)+(0.011×6) = 0.91 → expectancy 1.127 − 0.91 = 0.217 = 21.7 cents per dollar risked.
- [warning/analysis] Outlier-win audit: the whole ~$10,843 system profit traces to ONE $14,256 trade — ask: what produced it, is its true probability really ~0.011, can you manufacture more such trades?
- [warning/analysis] Outlier-loss audit: eliminating one $3,221 loss would raise profits ~40% — for every outlier ask whether it's structural, a psychological mistake (then prevent it), or a legitimate tail.

### pdf p.86 (book p.152-153) (actionable)
- [example/backtest] Fred's option system: 21 trades May 1-Aug 31 (Table 6-5), +$1,890.43, average $90.02/trade — looks acceptable until converted; min loss ≈ $150 (Table 6-6 binning); delete scratch trades (n=18) before matrixing.
- [principle/backtest] Purpose of the Fred/Ethel pair: show that per-trade profit and win rate are marketing numbers; expectancy per dollar risked × opportunity is the honest comparison.

### pdf p.87 (book p.154-155) (actionable)
- [example/backtest] Fred's matrix (Table 6-7, $150 = 1R): positive side = (0.056×1)+(0.056×2)+(0.056×3)+(0.056×8)+(0.111×13)+(0.056×25) = 3.627; negative side = (0.111×1)+(0.278×2)+(0.111×3)+(0.056×8)+(0.056×25) = 2.848 → expectancy 0.779 ≈ 78 cents per dollar risked; rounding acknowledged.
- [warning/risk] Fred's biggest fault: one giant 25-to-1 LOSS cancels the 25-to-1 gain — without it the system would be outstanding; hunt and defuse similar losses first (his study assignment).
- [example/backtest] Ethel's stock system (Table 6-8): 18 trades over 1 year, +$7,175, average $398.61/trade, 55.6% winners vs Fred's 45% — naive metrics favor Ethel; the matrix decides. Note: normalize multi-lot trades to per-100-share values to strip position-size effects.

### pdf p.88 (book p.156-157) (actionable)
- [example/backtest] Ethel's matrix (Table 6-9/6-10, min risk ≈ $500 from losses of $477/$501/$589): positive = (0.333×1)+(0.056×3)+(0.111×8)+(0.056×15) = 2.229; negative = (0.168×1)+(0.111×3)+(0.111×4)+(0.056×8) = 1.393 → expectancy 0.836 = 84 cents per dollar risked > Fred's 78.
- [warning/analysis] Ethel's $7,358 single winner exceeds her entire $7,175 year — one trade made the year; "quite often true of good long-term systems" (book p.157 / pdf p.88) — plan sizing/psychology around dependence on rare big winners.
- [formula/system_design] Expectancy × opportunity verdict: Fred 78¢ × 54 opportunities/yr = $42.12 vs Ethel 84¢ × 18/yr = $15.12 → Fred's system is better on an opportunity-adjusted basis — IF both investors fully use their opportunities.
- [condition/system_design] Full opportunity use requires ALL of: (1) fully invested (position-sizing algorithm maxed) when opportunities exist; (2) exit the market when the exit strategy triggers; (3) redeploy cash into other opportunities when available; if any fails, expectancy × opportunity comparisons are invalid.

### pdf p.89 (book p.158-159) (actionable)
- [checklist/backtest] SEVEN-STEP EXPECTANCY REVIEW: (1) compute overall expectancy = total profit ÷ number of trades (not yet per-dollar-risked); (2) strip position sizing — evaluate single units or 100-share blocks only; (3) group trades into profit/loss bins of $100 or $500 sized by the typical smallest loss — that smallest loss ≈ your disaster-stop level = the system's 1-R; (4) convert bins to a probability matrix using the smallest loss as one unit; (5) compute expectancy from the matrix via Formula 6-2; (6) guideline: ≥100 trades AND >50 cents per dollar risked = a good long-term system (a lower expectancy is fine given enough opportunity); (7) determine the opportunity you will actually get.
- [principle/risk] Expectancy ≠ probability of winning; the bias toward being right gravitates people to high-probability entries, which often carry large losses and negative expectancy — always take your risk in the DIRECTION of the system's expectancy.
- [warning/risk] Even a high-positive-expectancy system loses money if a single position risks too much — recovery math (needing +X% after −Y%) makes big per-trade risk close to unrecoverable.

### pdf p.90 (book p.160-161) (actionable)
- [principle/system_design] PART 3 roadmap (book p.160-161): ch.7 setups; ch.8 entries (control reliability — "how often it makes money"); ch.9 taking losses (disaster stops); ch.10 profit-taking exits; ch.11 opportunity & cost; ch.12 position sizing; ch.13 data/software/testing/portfolio/OPM.
- [definition/system_design] Setup = a condition that must occur BEFORE other action; most entry/exit systems = a setup plus a trigger for action; ch.5 "order" windows are time setups, not systems.
- [principle/system_design] Lotto bias: publicly sold "systems" are often nothing but setups; enough best-case examples convinces readers a setups-only book is the Holy Grail — refuse the framing.

### pdf p.91 (book p.162-163) (actionable)
- [principle/entry] Entry controls reliability, but reliability ≠ expectancy (high reliability can coexist with negative expectancy); entry significance FALLS as time frame lengthens; most entry techniques are not much better than random entry — ch.8 will show the few that are.
- [principle/exit] Every system needs a capital-preservation exit — the disaster stop, "one of the most important criterion of any system" (book p.163 / pdf p.91); ch.9 covers purpose of disaster stops and wide-vs-narrow trade-offs.
- [principle/system_design] Position sizing (ch.12) is "the key topic behind any Holy Grail trading system" (book p.163 / pdf p.91) — the difference between ho-hum and the world's best; most system-development books don't cover it at all; ch.12 promises ideas seldom applied to stocks that produce exceptional returns.

### pdf p.92 (book p.164-165) (actionable)
- [definition/system_design] Ch.7 opens: setups = conditions that must occur before other action; a foundation for entry and exit technique discussions; e.g., a concept-predicted window of opportunity is a TIME SETUP — not an entry signal, not a system.
- [warning/psychology] Elliott Wave consultant case study: right on ~70% of his wave IDEAS but only ~30% of trades made money — very tight stops took him out repeatedly, he re-entered 3-4 times per idea, got too nervous to re-enter (missing moves) or refused violent moves; diagnosis: he mistook a setup for a complete system — no real entry criteria and no way to capitalize on his idea's reliability.
- [principle/system_design] If you learn one thing: a setup is about 10% (or less) of your trading system; most people place 90% of their emphasis there — setups are one of the LEAST important parts.
- [principle/entry] Fundamental-analysis setups = conditions ripe for entry (over/undervaluation via supply-demand) with NO timing content — the actual move may not occur for months after conditions are "ripe".

### pdf p.93 (book p.166-167) (actionable)
- [checklist/entry] THE FOUR PHASES OF ENTRY: (1) market selection, (2) market direction, (3) setups, (4) market timing — every trader should think through each.
- [checklist/portfolio] Market-selection criterion 1 — LIQUIDITY: ease of getting in/out at bid/ask; avoid stocks trading <10,000 shares/day (then a round lot = 1% of daily activity — an exit problem); with size, illiquid markets move against you merely from your presence.
- [rule/portfolio] Criterion 2 — NEWNESS: avoid brand-new futures contracts and newly listed stocks (<1 year) — unknown underlying behavior; exception: specialists in new issues in strong bull markets (rapid risers AND collapser — dangerous for amateurs).

### pdf p.94 (book p.168-169) (actionable)
- [checklist/portfolio] Criterion 3 — MARKET MAKERS & RULES: know which exchange makes the market, its rules, who the market makers are, their regulators, and what really happens to a stop order there ("executed easily for your benefit, or is it a license to steal?", book p.168-169 / pdf p.94); beginners should trade only established exchanges (NYSE, CBOT, CME); for overseas markets, interview experienced traders, learn worst cases, and confirm you can tolerate them.
- [rule/portfolio] Criterion 4 — VOLATILITY: day traders need high-volatility markets (only certain currencies, stock indexes, and bond markets qualify) — enough intraday movement to profit despite flat ending position; consolidation-turn traders likewise need volatility to net 2-3× initial risk.
- [rule/portfolio] Criterion 5 — CAPITALIZATION: speculators chasing sharp moves want low-cap stocks (under $25M) — research shows low caps supply the majority of 10x-plus movers (little supply + rising demand = dramatic price rise); conservative investors want high capitalization (several hundred million shares+) for slow, smooth price changes.

### pdf p.95 (book p.170-171) (actionable)
- [rule/portfolio] Criterion 6 — MARKETS FIT TRADING CRITERIA: trend followers need markets that trend well (strong relative-strength stocks; futures that trend several times a year); seasonal traders need agriculture/energy; Elliott traders need markets where Elliott works — the LESS capital you have, the more this selection matters; past criterion-fit predicts future fit.
- [rule/portfolio] Criterion 7 — INDEPENDENCE: select relatively INDEPENDENT markets (Basso's correction of "noncorrelated": under extreme conditions ALL markets correlate) — raises the odds at least one position is in a genuine trend.
- [rule/entry] MARKET DIRECTION phase: assess the predominant direction over the last 6 months to know what "animal" today's market is (the long-term trend); Seykota's test — hang the chart, walk across the room, trend obvious = tradeable market; principle still valid, but shorter criteria now fit shorter modern trends.
- [parameter/system_design] Trend-vs-sideways base rates: markets trend (up or down significantly) only ~15-20% of the time; ~70%+ sideways — an always-in system bleeds through the sideways 70%; build a sideways detector (Kaufman's vehicle, later this chapter) and stay OUT; sideways time = losses + commissions.

### pdf p.96 (book p.172-173) (actionable)
- [rule/entry] MARKET TIMING phase: the expected move should be STARTING before you enter — profitable traders wait for the move to begin; prediction alone is never the entry.
- [principle/entry] Very few entry techniques beat a random coin-flip entry — so do everything possible to confirm the market is moving your way before entry; that confirmation is the timing signal (more timing signals in ch.10).
- [setup/entry] FAILED-TEST setups: market tests a previous high/low, then falls back; Connors/Raschke's "Turtle Soup" fades 20-day breakouts because most 20-day breakouts now fail and revert; WARNING: the Turtles made billions trading those same breakouts (they moved to 40-day) — breakout-failure rates shift by era; pattern only worthwhile combined with exits + position sizing.
- [setup/entry] Open-follow-through setup: when a market CLOSES in the top of its range it has strong probability of OPENING higher next day (and mirror for bottom) — 70-80% reliability for an extreme same-direction open next day; usable as an exit tool or a test setup.
- [setup/entry] Trending-day reversal setup: yesterday = trending day (opens at one extreme, closes at the other) → even greater probability of a REVERSAL; the probability of closing in the same direction as the open is much lower than opening that way — the gap between open and close behavior is the exploitable edge.

### pdf p.97 (book p.174-175) (actionable)
- [figure/entry] Figure 7-1 (book p.174): Turtle Soup setup — several mid-July 20-day breakout highs, each followed by a substantial short-term decline (shortable each time).
- [figure/entry] Figure 7-2 (book p.174-175): trending day + follow-through "test" pattern, 3 parts: (1) Dec 8 trending day — opens at one extreme, closes at the other; (2) Dec 9 opens down MORE (continuation of the close direction); (3) intraday reversal back above yesterday's low close = final setup AND (here) the entry signal; market then trends up for days.
- [warning/entry] Probability asymmetry: high probability of opening in the same direction, much LOWER probability of closing that way — never treat the open projection as a close projection.
- [principle/entry] Anti-hype discipline: the author picked one graph to illustrate the pattern; setups are only a small part of the money-making equation — resist best-case excitement.

### pdf p.98 (book p.176-177) (actionable)
- [process/entry] Generalize the failed-test principle: market tests a new extreme, then falls back — design YOUR OWN related setups rather than relying on published ones; experiment.
- [setup/entry] CLIMAX REVERSAL / EXHAUSTION setup requirements (all three): (1) a signal the market has already reached an extreme; (2) a highly volatile environment; (3) a move in your desired direction as the entry point. Trading recipe: extreme occurs → optional volatility criterion (e.g., 5-day ATR = 2-3× the 50-day ATR) → signs of weakness (close at the opposite end of the range, or gap starts filling on a later day) → place entry against the prior trend for a short-term reversal.
- [warning/entry] Climax setups = "stop a freight train that is going very fast" (book p.176-177 / pdf p.98) — hoping to extract something before it resumes; primarily for brave SHORT-TERM traders; the long-term use is defensive: learn them to AVOID entering around such moves (high short-term reversal probability cuts both ways).
- [warning/analysis] Most "climax" patterns are subjective chart patterns, difficult to computerize, with evidence many aren't real/edgeful — restrict objective work to GAP climax moves.
- [setup/entry] GAP CLIMAX MOVE: market gaps to a new extreme WITHOUT follow-through, then falls back and closes opposite the climax; OR a subsequent day starts filling the gap. Basis: (1) gaps to an extreme tend to be filled; (2) days reversing from extremes tend to have next-morning follow-through.

### pdf p.99 (book p.178-179) (actionable)
- [warning/backtest] FILTERS (LeBeau's position): totally avoid them — with hundreds of built-in indicators, more fitting = a perfect hindsight "prediction" of every turn; optimized indicators fail live; short-term re-optimization to chase recency is usually fruitless.
- [principle/backtest] Simpler systems trade better — ONE exception: many indicators DO help if each is based on a DIFFERENT TYPE of data.
- [definition/entry] FILTERS vs SETUPS distinction: filters re-combine the SAME data (avoid); setups built from DIFFERENT reliable data are useful — the more (different) data, generally the better.
- [figure/entry] Figure 7-3 (book p.178): breakout (B) July 23-25 → retracement (R) July 28-29 → very low-risk breakout to a new high July 30; note possibly better intraday entries right after the first breakout (July 23/24).
- [setup/entry] RETRACEMENT setups for trend followers — four advantages: (1) tight stops → extract high reward-to-risk trades; (2) works for short-term swing OR long-term position trading; (3) an entry path into a market you originally missed; (4) the re-entry mechanism after a stop-out. Wyckoff (anchored): "Don't buy on breakouts. Wait for the retracement test." (book p.178 / pdf p.98) — trend signals are usually followed by at least an intraday retracement; that retracement is the low-risk setup.

### pdf p.100 (book p.180-181) (actionable)
- [setup/entry] DATA-TYPE 1 — time filter: a window when a move is "supposed" to occur (cycles, seasonal data, astrological influences) — time is different data from price, hence a legitimate setup source (see ch.5 time setups).
- [setup/entry] DATA-TYPE 2 — price data in SEQUENCE: e.g., trend established → retracement → resumption back in trend direction; sequence with a logical high-probability relationship beats isolated price data.
- [setup/entry] DATA-TYPE 3 — volume data: Arms Index (TRIN) = (advances ÷ declines) ÷ (up volume ÷ down volume); use a ~5-day MA of it: reading >1.2 = potential bottom, <0.8 = potential top → 1-3 DAY trades, always combined with a price entry moving in the expected direction.
- [setup/entry] DATA-TYPE 4 — composite data: trading an index (S&P) on index price alone is a severe disadvantage vs experts watching components (advances, up/down volume); the TICK = NYSE uptick count minus downtick count, published with every market update.

### pdf p.101 (book p.182-183) (actionable)
- [setup/entry] Tick-extreme setup: an extreme tick reading often predicts a short-term market turn (a test setup) → trade a reversal signal once the extreme is reached.
- [setup/entry] DATA-TYPE 5 — volatility: amount of market activity via price RANGE; distinct from price level itself. Seminar anecdote: a system that returned 100%/yr without optimizing was built on a NARROW-RANGE predictor of forceful movement — narrow-range setup + good entry = high reward-to-risk trades.
- [setup/entry] NARROW-RANGE SETUP 1: (a) market in a trend (above/below an MA, or high ADX value); (b) narrow range — range of last 5 days ≤ 60% (a presettable threshold) of the range of the last 50 days → then take an entry signal from the next chapter; claim: this setup can add 10-15 CENTS to expectancy per dollar risked in a long-term trend-following system.
- [setup/entry] NARROW-RANGE SETUP 2 (inside-day version): (a) inside day — today's range contained within yesterday's high-low; (b) narrowest range of the previous X days → a breakout in EITHER direction is typically a good short-term trading pattern.
- [setup/entry] DATA-TYPE 6 — business fundamentals: earnings, yield, sales, profit margins, owner earnings, shares outstanding, book value, EPS, business growth (the Buffett/O'Neil territory detailed next).
- [setup/entry] DATA-TYPE 7 — management information: who runs the investment and their track record; Buffett's management tenets; track record is critical for stocks AND mutual funds.
- [principle/entry] Meta-rule for setups: any reliable data few others have access to = potentially your Holy Grail setups — but don't get caught up in setup importance; setups raise winner reliability, yet a highly reliable system can still carry negative expectancy via a few huge losers.

### pdf p.102 (book p.184-185) (actionable)
- [principle/system_design] Effort allocation rule: spend AT LEAST as much time on stops and exits as on setups+entry; spend MORE time on money management than on all the rest combined — that allocation is where a Holy Grail chance exists.
- [setup/portfolio] STOCK SETUP MODEL 1 — O'Neil CANSLIM (book p.184-185), every letter = a setup: C = current quarterly EPS up ≥70% vs the same quarter a year ago; A = annual EPS with ~24%+ compounded 5-year growth; N = something NEW (new product/service, management change, industry change) PLUS the stock at a new high price (the new high may really be the ch.8 entry trigger); S = shares outstanding <25M (his best-performers study: average capitalization <12M shares, median 4.8M); L = LEADER — relative strength: rank 12-month price change of all stocks, consider only top 75-80%, weight recent 30-day change, buy only stocks he rates >80; I = institutional sponsorship — SOME needed, but too much is undesirable (crowded selling if anything goes wrong; once all institutions own it, the good move is over); M = MARKET direction — 75%+ of stocks follow the market averages, so require positive overall-market signs before buying.

### pdf p.103 (book p.186-187) (actionable)
- [warning/system_design] CANSLIM is entirely setups: it tells you nothing about actual entry (beyond the N new-high), nothing about protective stops, exits, or position sizing — what most people call "O'Neil's system" is just his setups; the missing parts must be supplied (ch.8+).
- [setup/portfolio] STOCK SETUP MODEL 2 — Warren Buffett value model: buy a BUSINESS, not stock; lifetime holds; the edge is preparation — learn every publicly traded US company and store it ("start with the A's"); almost nobody does this work, which IS the advantage. Per Hagstrom: 12 criteria — 9 are setups (below), 3 entry-ish (ch.8).
- [checklist/portfolio] Buffett business setups 1-3: (1) business must be understandable and simple (he avoids high tech he cannot evaluate); (2) consistent operating history — long-term track record, AVOID companies in severe change ("severe change and exceptional returns don't mix", book p.186-187 / pdf p.103); (3) the business can raise prices regularly without losing business — possible only when the product is needed and desired, has no close substitute, and is unregulated.

### pdf p.104 (book p.188-189) (actionable)
- [checklist/portfolio] Buffett management setups 4-6: (4) management honest with the public — managers hiding weaknesses behind GAAP deceive themselves too, and self-deception sabotages leadership; (5) RATIONAL capital allocation — the most important management task; avoid companies reinvesting capital at returns below the average cost of that capital (a "very common practice"); (6) avoid conformist managers — those who benchmark against peers, resist change, start projects to spend funds, imitate competitors, and collect yes-men.
- [checklist/portfolio] Buffett financial setups 7-9: (7) good return on equity with little debt — ROE = operating earnings (less unusual items like capital gains/losses) ÷ shareholder equity valued at COST, not market; (8) owner earnings = net income + depreciation + depletion + amortization − capital expenditures − working capital; note ~95% of US companies need capex ≈ depreciation — include it; (9) high profit margins — look for managers doing systematic cost cutting.
- [setup/portfolio] STOCK SETUP MODEL 3 — Motley Fool "Foolish Four" (from O'Higgins/Downes, Beating the Dow): buying the 10 highest-yielding Dow stocks nearly DOUBLES the index return; the single highest yielder is often a dog, but the SECOND-highest yielder has often yielded ~30%/yr — the setup exploits that.

### pdf p.105 (book p.190-191) (actionable)
- [setup/portfolio] Foolish-Four mechanics: setups = (1) stock must be among the Dow Jones 30 Industrials (index criterion — dividend-yield methods only work on large caps; small companies with high yield = trouble sign); (2) rank and select the 2nd through 5th highest dividend yields. ENTRY: buy on the first trading day of January (or the day you implement); O'Higgins variant: buy Nov 1, sell May 1 (historically best months). NO stop-loss; profit-taking covered in ch.10; money management = allocate 40% to the 2nd-best yielder, 20% each to 3rd/4th/5th (ch.11 topic).
- [principle/system_design] Teaching point: techniques that work are usually very simple and consist mostly of setups — you can definitely improve them by adding the neglected critical components (exits, sizing).
- [setup/entry] FUTURES SETUP MODEL 1 — Kaufman market efficiency: trend following must separate trend from NOISE (random activity); long trends are most dependable but react slowly (long MAs barely reflect sharp short moves, and signal only after the move ends) → an ADAPTIVE method is needed: speed up entry when markets move, stand aside when sideways.
- [principle/entry] Noise logic (Kaufman): with ~3-point daily noise, a 4-point move is insignificant (easily retraces) while a 30-point move over a month is tradable; if the market moves 20 points in ONE day, 3-point noise is irrelevant — a measure of market efficiency must combine noise AND speed of movement; "cleaner or faster" moves → shorter entry timeframes; "noisy or slow" → longer timeframes.

### pdf p.106 (book p.192-193) (actionable)
- [formula/entry] KAUFMAN EFFICIENCY RATIO: Movement speed = close yesterday − close 10 days ago; Volatility = Σ over the 10 days of |close today − close yesterday| (each move taken as positive); Efficiency ratio = movement speed ÷ volatility; ranges from 1 (no noise — pure movement) to 0 (noise dominates); updated every 10 days (a longer lookback is allowed).
- [setup/entry] ER as setup: either map the ratio onto a range of entry speeds (Kaufman's adaptive-MA example) or simply REQUIRE the ER to be above a threshold (e.g., 0.6) before taking any entry signal — a clean trendiness filter from price-only data.
- [setup/portfolio] FUTURES SETUP MODEL 2 — Gallacher fundamental method: first select markets by VALUE — historically "cheap" vs "expensive" (bacon cheap at $0.75, expensive at $3.49 works; gold went $35 → $850 → $280, so "cheap/expensive" is undefined there) — market selection is a core part of his method; only some markets admit value judgments.
- [principle/portfolio] Gallacher's conclusion about fundamentals: hard to extract precise setups — fundamentals yield only a BIAS (neutral / bullish / bearish) after per-market study of what currently matters (corn example: annual supply variation is the big mover; carryover stocks shelter bad-crop years, so LOW carryover + bad new crop = very high prices); the real setup is the OPINION you form; then still use a price entry signal, loss limits, systematic profit-taking, and sound position sizing.

### pdf p.107 (book p.194-195) (actionable)
- [setup/entry] FUTURES SETUP MODEL 3 — Ken Roberts 1-2-3 method, setup 1: market makes a 9-MONTH to 1-YEAR major high or low (highest high of the last ~9-12 months / lowest low).
- [setup/entry] Roberts setup 2 — the 1-2-3 reversal: point 1 = the major high/low from setup 1; point 2 = market moves AWAY from it; point 3 = market moves back TOWARD it (point 3 must NOT be a new all-time high/low); ENTRY = market then moves back past point 2. (Figure 7-4, book p.195: mid-Sept 1990 low, October point-2 rally, point-3 pullback, new highs a month later.)
- [warning/entry] Roberts' setups are subjective → many false positives: the 9-12 month window is imprecise and 1-2-3 patterns occur after almost EVERY short-term high with no defined time conditions; Figure 7-5 (book p.195): three OTHER 1-2-3 patterns on the same chart — all would have LOST; one exciting example hides the false-positive rate.
- [principle/system_design] Subjective patterns remain tradable IF you develop proper stops, profit-taking exits, and position-sizing algorithms around them — the pattern alone is never the system.

### pdf p.108 (book p.196-197) (actionable)
- [checklist/system_design] SUMMARY OF SETUPS (book p.196-197): devote ~10% of effort to selecting/testing setups; entering has FOUR components (market selection, market direction, setups, timing); three short-term setup families (failed tests of extremes; climax/exhaustion reversals; retracements to enter WITH the trend); setups are useful when built from NON-price data — time, event sequence, fundamentals, volume, composite, volatility, business, management data.
- [principle/portfolio] Index trading on price alone is very difficult — competitors use much more composite information.
- [principle/backtest] Filters are not useful additions — they are multiple views of the SAME data: perfect on history, useless on today's market.
- [analysis/system_design] Reviewed systems-as-setups: stocks — CANSLIM, Buffett, Foolish-Four; futures — Kaufman efficiency, Gallacher fundamentals, Ken Roberts (whose 1-2-3 was developed/published by William Dunnigan in the 1950s).
- [analysis/backtest] Footnote fairness note: Gallacher's own simple always-in reversal system returned ~350% despite unsophisticated exits — even crude systems can work, and deliberate exit/sizing upgrades should improve them.

### pdf p.109 (book p.198-199) (actionable)
- [principle/entry] Ch.8 premise: most people assume entry's purpose is better timing/reliability; 95%+ of system designers hunt mainly for a "great" entry; many 60%+-reliability short-term systems still lose money — high win rate can coexist with negative expectancy.
- [principle/entry] TWO valid entry approaches: (1) assume reliability matters and seek signals better than random; (2) forget reliability and seek entries that produce HIGH-R-MULTIPLE trades — approach 2 "has the potential to totally change the way people think about trading" (book p.198-199 / pdf p.109).
- [principle/entry] STALKING (cheetah metaphor): wait for exactly the right moment so risk is minimized — the cheetah waits for the weak/lame/young/old animal rather than chase; practically: shift down to a smaller timeframe to find the most opportune entry on your prey. Chapter plan: random-entry research → common techniques → design-your-own → entries in well-known systems.

### pdf p.110 (book p.200-201) (actionable)
- [example/backtest] THE RANDOM-ENTRY EXPERIMENT (Basso, 1991; replicated by Tharp): coin-flip entry, always in 4 markets (re-enter on each exit); volatility = 10-day EXPONENTIAL MA of average true range; initial stop = 3× that volatility reading; stop TRAILED from the close, moving only in your favor (closer on favorable moves or shrinking volatility); position sizing = 1% risk model; $100/contract slippage+commission included. Results: profitable in 80% of runs at 1 contract/market; 100% of runs with the 1% risk model; reliability 38% — about average for trend following.
- [analysis/backtest] LeBeau/Lucas entry studies (Technical Traders' Bulletin Guide): tested many entry signals with the ONLY exit at the close 5/10/15/20 days later, to compare each signal's win % vs random entry; most indicators FAILED to beat random — including all oscillators and the popular MA-crossover combos.
- [rule/backtest] A 60%+ reliability at the 20-day close looks promising — but close-only exits invite catastrophic losses; adding ANY protective stop lowers measured entry reliability (some signals dip below the stop, recover, and would have won — without you); adding a trailing stop lowers reliability further.
- [principle/exit] Consequence: a good trend-following system usually runs reliability BELOW 50% — stops cut would-be winners; the money comes from a few high-R trades per year.

### pdf p.111 (book p.202-203) (actionable)
- [entry/entry] CHANNEL BREAKOUT definition: enter LONG on the highest high of the last X days; enter SHORT on the lowest low of the last X days — a trending market MUST make new highs/lows, so you can never miss a major trend; if you miss a signal, new signals keep coming as the trend continues.
- [parameter/entry] Lookback selection: described by Donchian (1960s), popularized by the Turtles — originally 20-day, later moved to 40-day as 20-day degraded; current research: 40 to 100+ day breakouts still work fairly well; SHORTER lookbacks are poor EXCEPT on the short side — bear markets move swift and sharp and may need a quicker entry signal.
- [figure/entry] Figure 8-1 (book p.203): a 40-day channel breakout (clear signal Aug 2) working in an uptrend; "channel" is a misleading name — the technique is simply new X-day highs/lows.

### pdf p.112 (book p.204-205) (actionable)
- [table/entry] TABLE 8-1 (book p.204-205): 60 days of early-1995 corn OHLC prices demonstrating 20-day breakout mechanics — first 20 days establish the baseline (ends Jan 30, 1995, bolded row); every subsequent new 20-day high is bolded = entry target or actual entry signal; same logic applies to 20-day lows (which simply ratchet upward without new lows in this sample).

### pdf p.113 (book p.206-207) (actionable)
- [example/entry] Corn worked example: 20-day high Jan 12 = 170.25; Feb 6 retest at 170 becomes the 20-day high; clear entry Mar 6 at 171.5 (also a 40-day high — same signal either lookback); repeat signals Mar 10/13/14/15 → catches one of the all-time best corn moves; downside: 20-day low Jan 4 = 161.25, then no new 20-day low for the period.
- [setup/entry] Breakouts + setups: pair breakouts with strong fundamentals (high EPS in stocks, demand signs in commodities), or use the breakout itself as a SETUP — look for breakout → retracement → another breakout on a shorter timeframe; thousands of variants.
- [warning/backtest] Channel-breakout drawbacks: (1) LARGE DRAWDOWNS — a function of stop size; even exiting on a smaller counter-channel gives back lots of profit (more an exit problem than an entry problem); (2) CAPITAL-HUNGRY: 55-day-entry/13-day-exit testing with varied sizing suggests ~$1M is the optimal account; a $100K account can trade only a few markets vs the 15-20 such systems need.
- [checklist/entry] If trading channel breakouts: (1) add a sequential-price or non-price setup from ch.7 — e.g., require a narrow volatility band before the breakout, an "efficient market" (Kaufman ER), or a clear relative-strength trend; (2) solve drawdown/account-size problems mainly through MARKET SELECTION and careful STOP/EXIT selection.

### pdf p.114 (book p.208-209) (actionable)
- [figure/entry] Figure 8-2 (book p.209): clear visual trend — crude oil 1989; Seykota's entry: chart on the wall, view from across the room, trend obvious → enter with the trend; a Tharp client regularly makes ~$1M/yr in stocks on visual (somewhat intuitive) pattern entries.
- [principle/entry] Why visual entries work: price information is PURER than any indicator summary; a clear price trend continues with probability probably as high as ~60% — entering WITH a visible trend is likely much better than random entry.
- [analysis/entry] Chart-pattern taxonomy: DAILY patterns (gaps, spikes, key reversal days, thrust days, run days, inside days, wide-ranging days — short-term signals); CONTINUATION patterns (triangles, flags, pennants — meaningful only for with-trend breakout entries); TOP/BOTTOM patterns (double tops/bottoms, head-and-shoulders, rounded tops/bottoms, triangles, wedges, island reversals — for top/bottom pickers); candlesticks (doji, hammer, hanging man, etc.).
- [warning/backtest] Pattern-testing verdict: patterns are hard to computerize/test, and when tested they show NO evidence of raising entry reliability above the 50% level — most traders are better off simply entering WITH the major trend than hunting patterns (pattern reference: Schwager on Futures: Technical Analysis).

### pdf p.115 (book p.210-211) (actionable)
- [warning/psychology] PURE PREDICTION verdict: prediction has nothing to do with good trading — excellent forecasters struggle to make money; cautionary case: the self-styled "Michael Jordan of the markets" showed old $5,000→$40,000 accounts, then Tharp watched 6 months of live trading: account DOWN 97%, only ~22% of trades profitable, NEVER profitable in the period.
- [warning/psychology] Verification rule: be wary of claimed trading skill — watch the person trade, especially POSITION SIZING; "if they don't practice low-risk position sizing, then don't walk away — run!" (book p.210-211 / pdf p.115).
- [warning/entry] Why predictors fail: they constantly ANTICIPATE turning points (his November early-freeze soybean call never happened; his "dramatic cycle turns" never came) — prediction is fine ONLY when accompanied by market confirmation; if you predict a bottom, don't trade it until the market shows turning confirmation, e.g., a volatility breakout.
- [entry/entry] VOLATILITY BREAKOUT definition: a sudden dramatic one-direction price move measured off the PRIOR CLOSE — e.g., ATR ≈ 3 points × 0.8 = 2.4 points; yesterday closed 35 → buy-stop at 37.4 (upside breakout) / sell-stop at 32.6 (downside breakout); this is Tharp's RECOMMENDED entry for anyone trading prediction-based setups.
- [parameter/exit] Wilder's original volatility system: multiply ATR by a constant 3.0 (the ARC) and trail it from the close — it serves simultaneously as the EXIT for the current position and the ENTRY point for a new one; essentially the same 3×ATR exit used in the random-entry experiment (pdf p.110).

### pdf p.116 (book p.212-213) (actionable)
- [figure/entry] Figure 8-3 (book p.213): volatility breakouts (B) in bonds — one July 24, a stronger one Aug 2; note the large breakout-day ranges and how far prices break from the old close.
- [principle/entry] Volatility-breakout advantages: (1) partially UNCORRELATED with channel breakouts — it can fire without any 40-day trend structure, so profits from the two entries have little (maybe zero, with quick exits) correlation; (2) it signals trend END/START — at minimum, never trade AGAINST a strong volatility breakout.
- [entry/entry] DIRECTIONAL MOVEMENT assumptions (Wilder): up-trend day → today's high > yesterday's high; that difference = "+DI" movement; down-trend day → today's low < yesterday's low = "−DI"; INSIDE days (high and low within yesterday's range) are IGNORED; OUTSIDE days (both beyond) add BOTH up and down movement — use only the LARGER value.
- [analysis/backtest] Trendiness ranking (Babcock): markets ranked by profitability of a 28-day DMI system — trade the historically "trendy" markets on the theory they'll trend again.

### pdf p.117 (book p.214-215) (actionable)
- [formula/entry] DMI CALCULATION (6 steps): (1) sum +DI days and −DI days over a period (Wilder suggests 14); (2) divide each sum by the ATR for the same period; (3) DI difference = |ΣDI+ − ΣDI−|; (4) DI sum = ΣDI+ + ΣDI−; (5) DMI = (DI difference ÷ DI sum) × 100 → normalized 0-100; (6) lookback: LeBeau/Lucas report 14-20 days all work, 18 being optimal; ADX = a moving average of the DMI, usually over the same period.
- [definition/entry] ADX meaning: higher ADX = more directional movement; lower = less; it says NOTHING about direction — strength only.
- [checklist/entry] LeBeau/Lucas ADX interpretation rules: (1) as long as ADX is RISING, any level above 15 indicates a trend; (2) the GREATER the rise, the stronger the trend (15→20 beats 25→27); (3) falling ADX = trend weakening or market no longer trending; (4) while ADX is rising, overbought/oversold oscillators DON'T work — they only work when ADX is falling.
- [warning/entry] ADX problems: SPIKES — a sudden direction change can flip a longer-term ADX into a downtrend (trendless) reading, hiding a substantial real trend; LAG — you know you're in a trend only after it's underway (bad for early/short-term entry; irrelevant if you only want strong trends with clear signals).

### pdf p.118 (book p.216-217) (actionable)
- [entry/entry] Three ADX-based entries: (1) DI-cross + price penetration (Wilder's original): LONG after DI+ crosses above DI− AND the previous day's HIGH is penetrated; SHORT after DI− crosses above DI+ AND the previous day's LOW is penetrated — the price penetration is an essential part of the signal; (2) enter in the direction of market movement when ADX rises MORE THAN 4 POINTS in 2 days (needs a separate setup to pick direction — ADX has none); (3) enter when ADX reaches the HIGHEST VALUE OF THE LAST 10 DAYS (also needs a directional setup).
- [entry/entry] Moving-average entries: the 1-YEAR MA as a stock trend filter — Colby/Meyers (Encyclopedia of Technical Market Indicators): buying above the 1-year MA cross and selling below it outperformed buy-and-hold by a large margin; short MAs are quick (price needs few up days to be above its 5-day MA); Donchian 5/20: long when the 5 crosses above the 20, reverse short when it crosses below.
- [warning/entry] Why MA crossovers whipsaw: two-MA systems assume a two-direction market, but markets trend only ~15% of the time and consolidate ~85% — in consolidations you get whipsawed continually.
- [entry/entry] R.C. ALLEN 4-9-18 triple MA: enter when BOTH the 4-day and 9-day averages have crossed the 18-day (long if moving up, short if down); EXIT when the 4 crosses back through the 9; NO new entry until both 4 and 9 are on the same side of the 18 again — a built-in NEUTRAL ZONE that suppresses consolidation churn.

### pdf p.119 (book p.218-219) (actionable)
- [entry/entry] MA variant rundown: WEIGHTED MA (extra weight on recent data; e.g., 10-day weights 1,2,3,…,10 — "probably non-sense" but people equate complexity with edge); EXPONENTIAL MA (0.1 EMA ≈ 20-day: multiply current price by 0.1, add to yesterday's average, NOTHING is ever dropped — computationally handy); DISPLACED MA (shift the MA forward N days to cut whipsaws); ADAPTIVE MA (Kaufman; Chande & Kroll — measure market velocity vs noise, then adjust MA speed; must (1) gauge current market efficiency and (2) map that onto MA speeds — see Kaufman's ER entry, pdf p.106).
- [warning/entry] OSCILLATORS as top/bottom pickers (RSI, stochastics, Williams %R): "a fool's game" (book p.218-219 / pdf p.119) — no evidence their entry reliability beats chance, and the market rarely meets their assumptions; don't build systems on raw oscillator signals.
- [process/entry] The RIGHT way to use an oscillator (3 steps, in order): (1) wait for a clear price-based signal that the market is in a TREND; (2) wait for a slight reversal WITH the oscillator at an extreme (also price-based sequencing — must occur after step 1); (3) enter WITH the original trend when price signals resumption — e.g., price returns to the previous high (long) or low (short) that preceded the oscillator extreme.

### pdf p.120 (book p.220-221) (actionable)
- [entry/entry] Oscillator-retracement trade profile: the setup produces a HIGHLY RELIABLE signal with a VERY SMALL stop (the stop goes at the reaction extreme) → tiny dollar risk → potentially very high reward-to-risk; this is a retracement setup in disguise and Tharp's stated best use of oscillators.
- [definition/entry] Momentum reframed: the "momentum" indicator just measures price change (usually close-to-close) between time frames — call it SPEED/velocity instead; velocity = distance per unit time (with a fixed N-day window, speed = distance per N-day period); professional traders use velocity-type indicators more than any other.
- [entry/entry] SPEED-BASED entry concept: zero speed = no movement; the speed indicator oscillates across the zero line between fast-up and fast-down; POTENTIAL ENTRY SIGNAL = speed changes direction and begins ACCELERATING in the opposite direction.
- [principle/entry] Physics-of-trend reasoning (design-your-own entry template): a moving object continues in its direction more often than not; a fast-moving market usually SLOWS DOWN before reversing; increasing speed (acceleration) raises continuation odds — reason thoroughly about the CONCEPT behind any entry you design (the chapter's example continues beyond this chunk).

## Figures noted (14)
Figure 5-7 (pdf 66/book 112), Figure 5-8 (pdf 67/book 114), Figure 6-1 (pdf 82/book 144-145), Figures 6-2 & 6-3 (pdf 83/book 146-147), Figure 6-4 (pdf 83/book 147), Figure 7-1 (pdf 97/book 174), Figure 7-2 (pdf 97/book 174-175), Figure 7-3 (pdf 99/book 178), Figures 7-4 & 7-5 (pdf 107/book 195), Figure 8-1 (pdf 111/book 203), Figure 8-2 (pdf 114/book 209), Figure 8-3 (pdf 116/book 213).

## Anomalies / OCR notes
- pdf p.84 Table 6-2: OCR'd win/loss split (60 winners 58.3% / 43 losers 41.7%) contradicts the table's average gain/loss ($1,353.68 ⇒ ~40 winners; $721.73 ⇒ ~60 losers) and the book's own expectancy arithmetic (0.417/0.583) — counts likely garbled in the scan; flagged needs_ocr.
- pdf p.79 Table 6-1 payoff column OCR-corrupt; all payoffs reconstructed from the worked prose (black 1:1 loss, blue 2:1 loss, red 3:1 loss; green 1:1, white 5:1, yellow 10:1, clear 20:1 wins) — verify vs print if precision matters.
- pdf p.74 footnote 13 URL garbled (non-actionable).
- Chunk-boundary anomaly: task brief expected ch.9 stop-type content within pdf 61-120, but book p.221 ends mid-ch.8 (entry techniques); stop TYPES begin at pdf p.121 (chunk 3). Stop-adjacent material captured here: 3×ATR trailing stop family (pdf 110, 115), predicted-low trailing stop (pdf 70), disaster-stop concept + wide-vs-narrow promise (pdf 91).
- Header calibration verified: LEFT book page = 2×pdf − 20, RIGHT = 2×pdf − 19 matched every page header in this range.

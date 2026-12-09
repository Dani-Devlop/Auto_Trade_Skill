# chunk_1 pages 1-110

## Coverage
- actionable: 91 pages (15-16, 18-22, 26-64, 66-110)
- skipped: 19 pages (p.1 blank; p.2 & p.4 title pages; p.3 publisher/series blurb; p.5 copyright/legal page; p.6 epigraph (Pericles); p.7, p.13, p.17, p.23, p.25, p.65 blank; p.8-12 table of contents; p.14 preface narrative (biographical/provenance only: optimal-f lineage traces to Larry Williams' Kelly study; Chs 1-10 revise Vince's three prior books); p.24 part divider "PART I — Theory")

## Distilled notes

### p.15 (actionable)
- [definition/risk] Vince's redefinition: "Risk is the probability of being ruined" (p.15) — not variance or semivariance of returns, which are rejected as risk proxies except in rare situations.
- [definition/risk] Ruin = "touching or penetrating a lower barrier on your equity" (p.15); even where return variance matters, risk remains primarily drawdown to a lower absorbing barrier.
- [principle/risk] Stated goal of the new framework: maximize return for a given level of drawdown, not merely juxtapose returns and variance (p.15).
- [principle/psychology] Traders and fund managers have utility preference curves incongruent with maximizing returns, and Vince has never met anyone who could state their own utility preference function — the theory/practice disconnect this book targets (p.15).

### p.16 (actionable)
- [principle/portfolio] New material includes a study of correlations between pairwise portfolio components "and why that is such a bad idea" (p.16) — pairwise-correlation-based portfolio construction is criticized.
- [principle/risk] Chapter 12 juxtaposes the Leverage Space Portfolio Model with the probability of a given drawdown, yielding a now-superior, real-world-applicable portfolio model (p.16).

### p.18 (actionable)
- [definition/portfolio] Leverage and allocation are the same thing here: "Allocation is the relative leverage between multiple portfolio components" (p.18).
- [definition/portfolio] Money management and portfolio construction are treated as one exercise, collectively termed allocation, whatever the risk endeavor (bond portfolio, commodities fund, blackjack team) (p.18).
- [definition/psychology] ln utility preference curve: the curve of someone "who acts so as to maximize the ratio of his or her returns to the risk assumed" (p.18).
- [principle/system_design] Part I is deliberately pure theory — allocation/leverage to maximize returns without respect to anything else, keeping the geometric perspective (p.18).

### p.19 (actionable)
- [definition/psychology] By the ln-utility definition, a "sane" (academics: "rational") person is one levered to the optimal f level in a favorable game, or who minimizes number of plays in an unfavorable game (p.19).
- [principle/psychology] Betting all you are willing to lose in one play is not compulsive gambling — yet almost nobody has that self-control or a truly ln utility curve (p.19); Part II exists for non-ln utility.
- [principle/portfolio] Professional entities' allocation procedures mirror their clients' (non-ln) utility functions — "or they don't have clients for long" (p.19).
- [principle/system_design] The best professionals have employed these concepts only in rudimentary, primitive ways — "There is a long way to go" (p.19).

### p.20 (actionable)
- [principle/risk] Three major criticisms addressed: (1) drawdown was all but ignored; (2) optimal f is too wild — Vince knows of no professional funds trading at optimal f levels, and individuals who did panicked in drawdown; (3) optimal f / Leverage Space Model allocated without respect to drawdown (p.20).
- [principle/psychology] Nearly all human and institutional utility functions are ln within a drawdown constraint — they maximize the ratio of returns to drawdown risk up to a certain drawdown (p.20).
- [principle/risk] It was the drawdown, not the utility construct, that made trading at full optimal f intolerable in practice (p.20).

### p.21 (actionable)
- [principle/risk] Drawdown in a sequence of independent trials is "but one permutation of many permutations" (p.21) — to address drawdown you must address it in those terms (done in Ch. 12).
- [parameter/backtest] Complexity: deriving certain answers requires millions of calculations (as a sample) up to billions; remedy = packaging as black-box computer applications that do the heavy lifting (p.21).
- [formula/portfolio] Implementation inputs: scenarios, their outcomes, probabilities of occurrence, and joint probabilities of occurrence with scenarios in other scenario spectrums → machine derives optimal allocations/leverage satisfying an ln utility preference within a drawdown constraint (p.21).

### p.22 (actionable)
- [principle/risk] The trader's implicit objective that the formulas formalize: maximize returns within a certain probability of a given drawdown over the next period (p.21-22).
- [principle/analysis] These equations govern every trader whether acknowledged or not (gravity/9.8 m/s² tennis-serve analogy); inability to implement them does not invalidate them (p.22).

### p.26 (actionable)
- [definition/analysis] Axiom 1: the outcome of an individual event in a random process cannot be predicted — it can only be reduced to a probability statement (p.26).
- [definition/analysis] Laplace's definition: probability = ways the event can happen / total possible events; a probability statement is a number in [0,1], 0 = impossible, 1 = certain (p.26).
- [formula/analysis] (1.01) Probability = odds for / (odds for + odds against) — converts stated odds into implied probability (p.26).

### p.27 (actionable)
- [example/analysis] Odds→probability worked examples: 4:1 → 1/(1+4) = .2; 5:2 → 2/(2+5) = .2857142857 (p.27).
- [formula/analysis] (1.02) Odds (against, to one) = 1/probability − 1; always returns odds "to one"; P=.5 → 1:1; P=.2857… → 2.5:1 ≡ 5:2 (p.27).
- [principle/analysis] Odds and probability statements are interchangeable — speaking of odds is speaking of a probability (p.27).

### p.28 (actionable)
- [definition/analysis] Independent trials process (sampling with replacement): probability statement constant from event to event; coin toss canonical — five prior heads leave P(heads) = .5 (p.28).
- [definition/analysis] Dependent trials process (sampling without replacement): prior outcomes alter the probability statement; blackjack canonical (p.28).
- [definition/analysis] A random process has no natural beginning or end — "a random process of X events in length" is an arbitrary finite slice chosen for study (p.28).
- [principle/analysis] Vince does not (yet) assert markets are random; the random process is studied on certainly-random games (coins, casino) first, market application deferred (p.28).

### p.29 (actionable)
- [definition/analysis] The sole distinction between independent and dependent trials: fixed vs variable probability statement from one event to the next based on prior outcomes (p.29).
- [example/analysis] Dependent-trial arithmetic: after an ace is drawn without replacement, P(ace) drops 4/52 = .07692307692 → 3/51 = .05882352941 (p.29).
- [definition/analysis] Certain (knowable-in-advance) events are just random events whose probability statements equal 1 (p.29).
- [formula/sizing] (1.03) ME = (1 + A) * P − 1; P = probability of winning; A = amount you can win / amount you can lose (dimensionless payoff ratio); two-outcome events only; example: win $2 / lose $1 coin flip → ME = (1+2)*.5 − 1 = .5, i.e. 50¢ per flip (p.29).

### p.30 (actionable)
- [formula/sizing] (1.03a) General ME = Σ(i=1..N) Pi * Ai; Pi = probability of winning or losing outcome i; Ai = amount won or lost (currency); N = number of possible outcomes; preferred formula — handles any number of outcomes (p.30).
- [example/sizing] 2-for-1 coin toss via (1.03a): ME = .5*2 + .5*(−1) = .5 (p.30).
- [example/analysis] Three-number guessing game (P=.33 each; payoffs −$1, −$2, +$3): ME = .33*(−1) + .33*(−2) + .33*3 = 0 (p.30).
- [example/analysis] American roulette, single number: ME = 1/38*35 + 37/38*(−1) = −.05263157903 (p.30).

### p.31 (actionable)
- [rule/sizing] ME is linear in bet size but constant as percent of action: $1 bet loses 5.26¢ per spin, $5 bet loses 26.3¢ per spin — same percentage (p.31).
- [rule/sizing] Expectation of a series of bets = sum of individual expectations: (−.0526)*1 + (−.0526)*10 + (−.0526)*5 = −.8416 (p.31).
- [rule/system_design] Anchored: "The sum of negative-expectation bets is always a negative expectation!" (p.31) — bet-sizing schemes keyed to prior wins/losses cannot rescue a negative-edge game under independent trials.
- [example/analysis] Two-coin exact outcomes: HH .25, HT .25, TH .25, TT .25 (p.31).

### p.32 (actionable)
- [table/analysis] Combination/probability tables with asterisk multiplicity (number of ways): 2 coins — H2 .25, T1H1 .50, T2 .25; 3 coins — H3 .125, H2T1 .375, T2H1 .375, T3 .125; 4 coins — .0625/.25/.375/.25/.0625; 6 coins — .0156/.0937/.2344/.3125/.2344/.0937/.0156 (p.32).
- [definition/analysis] Asterisks = number of distinct exact sequences producing each combination; total asterisks = total possible exact sequences (2^N for N coins) (p.32).

### p.33 (actionable)
- [figure/analysis] Figure 1.1: Normal probability function — plotting the combination counts vertically builds the bell curve (p.33).
- [rule/analysis] Footnote: the coin toss is properly a Binomial (Bernoulli/coin-toss) distribution; Binomial → Normal as N grows provided P is not near 0 or 1; use the Normal to approximate the Binomial when N*P > 5 AND N*(1−P) > 5 — for P=.5 that means N ≥ 11 (p.33).

### p.34 (actionable)
- [table/analysis] 10-coin end-result table: H10 .001 (1 way), H9T1 .01 (10), H8T2 .044 (45), H7T3 .117 (120), H6T4 .205 (210), H5T5 .246 (252), then mirrored (p.34).
- [rule/analysis] P(all heads or all tails) shrinks with N: .25 (2 coins) → .125 (3) → .0625 (4) → .0156 (6) → .001 (10) (p.34).
- [example/analysis] Four flips have 16 possible exact sequences (HHHH through TTTT), all enumerated (p.34).

### p.35 (actionable)
- [definition/analysis] Exact sequence = the exact outcome of a random process; the set of all possible exact sequences = the sample space; a 4-coin flip can be 4 coins at once or 1 coin flipped 4 times (p.35).
- [definition/analysis] Flat bettor (1 unit each play) sees only 5 possible outcomes of 4 flips; "system" players (variable bet sizes) face all 16 exact sequences (p.35).
- [rule/analysis] Every exact sequence (permutation) is equally probable (.0625 each for 4 flips), but end results (combinations) are not equally probable (p.35).
- [table/analysis] 4-flip end-result probabilities: 4H .0625; 3H1T .25; 2H2T .375; 1H3T .25; 4T .0625 (p.35).

### p.36 (actionable)
- [warning/analysis] Common misconception: treating exact sequences and end results as the same thing — it is end results (not sequences) that conform to the bell curve / Normal Distribution (p.36).
- [formula/analysis] (1.04) SD of binomial end results: SD = N * sqrt(P*(1−P)/N) = sqrt(N*P*(1−P)) [radical lost in text layer — verify against print]; P = probability of the event (heads), N = trials; N=10, P=.5 → SD = 1.58113883 (p.36).
- [rule/analysis] Normal coverage bands: ~68.26% of events within ±1 SD of the center line, 95.45% within ±2 SD, 99.73% within ±3 SD; 10 flips: center = 5H/5T, ±1 SD ≈ 3.42–6.58 heads, so 7 heads is beyond 1 SD (p.36).
- [rule/analysis] P(end result exactly equals expectation) declines as N grows: even split .5 (2 coins) → .375 (4) → .3125 (6) → .246 (10) (p.36).

### p.37 (actionable)
- [figure/analysis] Figure 1.2: Normal probability function with center line and ±1 SD marked (p.37).
- [table/analysis] SD growth vs N (fair game): N=10 → SD 1.58 (15.8% of N); N=100 → 5 (5.0%); N=1,000 → 15.81 (1.581%); N=10,000 → 50 (0.5%) (p.37).
- [principle/analysis] Absolute distance from expectation grows with N while SD/N shrinks: longer play = farther from expectation in units but closer in percent of total action — the mathematically correct Law of Averages (p.37-38).

### p.38 (actionable)
- [formula/analysis] Law of Averages, correct form: T/N tends toward E/N as N increases (T = total profit/loss, E = expected profit/loss), while the difference between E and T increases with N (p.38).
- [figure/analysis] Figure 1.3: 60-coin-toss random process with ±1 and ±2 SD boundary lines that bend inward yet continue outward forever (p.38).
- [definition/risk] House-advantage game defined: 5% edge = win $1 on heads, lose $1.10 on tails (p.38).

### p.39 (actionable)
- [figure/risk] Figure 1.4: 60 tosses with a 5% house edge — ruin is inevitable because the upper SD bands bend down and eventually cross below zero (p.39).
- [table/risk] Negative-expectation drift ($1 units, 5% edge): N=10 → SD 1.58, expectation −.5, ±1SD +1.08 to −2.08; 100 → SD 5, exp −5, 0 to −10; 1,000 → exp −50; 10,000 → exp −500; 100,000 → exp −5,000; 1,000,000 → exp −50,000 (±1SD −49,500 to −50,500) (p.39).
- [principle/risk] Ergodicity: one person betting $1 one million times in succession ≡ one million people betting $1 at once; at 1M bets it takes >100 SDs of adverse deviation before the casino loses (p.39).

### p.40 (actionable)
- [parameter/risk] Trading is zero-sum plus a drain — commissions, fees, slippage — that "can run in excess of 5%" (p.40).
- [table/risk] 100-trial outcome bands (units): fair game +3SD→+15, 0→0, −3SD→−15; 5% house game +3SD→+10, +2SD→+5, +1SD→0, 0→−5, −1SD→−10, −2SD→−15, −3SD→−20 (p.40).
- [rule/risk] To profit after 100 trials at a 5% house edge you must do better than +1 SD — the probability of that is only .1587 (p.40).
- [rule/risk] At 0 SD from center the loss equals the house advantage: flat-betting an independent process loses at exactly the house-advantage rate (p.40).

### p.41 (actionable)
- [rule/risk] Axiom: in a negative-expectancy game "there is no money management scheme that will make you a winner" (p.41) — continued play eventually loses the entire stake regardless of scheme, stake size, or process type.
- [warning/risk] Misconception: a 5.26% negative ME does not mean losing 5.26% of your stake — you lose that percent of total ACTION: $500 stake, 500 × $20 bets = $10,000 action → expected loss $526, more than the stake (p.41).
- [rule/sizing] In a dependent process with an edge on 1 of 10 bets, the stake on the edge bet must exceed 9× the others merely to break even; resolve to bet only positive-expectancy situations (p.41).

### p.42 (actionable)
- [principle/risk] Positive expectancy at a casino exists only in card-counted blackjack, and only for very good players betting correctly (p.42).
- [parameter/analysis] Baccarat probabilities: Banker 45.842%, Player 44.683%, Tie 9.547%; ties are pushes → excluding ties Banker 50.68%, Player 49.32% (p.42).
- [formula/analysis] Baccarat MEs: player side = .4932*1 + .5068*(−1) = −.0136 (house edge 1.36%); banker side (5% commission on wins only) = .5068*.95 + .4932*(−1) = −.01174 (house edge 1.174%) (p.42).
- [principle/analysis] Baccarat = smallest negative expectancy of any casino game if you won't count cards; never bet the player side (p.42).

### p.43 (actionable)
- [parameter/analysis] Banker's edge over player = .00186 → after ~538 hands (1/.00186) the banker bettor is 1 unit ahead; both sides remain negative (p.43).
- [parameter/analysis] Expected loss rates at 1 unit/hand: banker −1 unit per ~85 hands (1/.01174); player −1 per ~74 hands (1/.0136) (p.43).
- [example/analysis] ME scales with action: $25-minimum baccarat banker loses ~$25 per 85 hands vs $2-minimum roulette red/black ~$9 ($2*85*.0526) per 85 spins — losing at a slower rate is not a slower pace (p.43).

### p.44 (actionable)
- [formula/analysis] Numbers game ME: 699*(1/1000) + (−1)*(999/1000) = −.3 — a 30% take; almost 6× worse than roulette; only most football pools and many state lotteries are worse (p.44).
- [definition/analysis] Pari-mutuel ("to bet among ourselves"): house takes a cut of the pool and redistributes the rest to winners; covers lotteries, football pools, numbers, horse racing; average ME atrocious yet containing positive-ME situations (p.44).
- [formula/analysis] Pool estimation: total pool ≈ average winning purse / (1 − take); numbers example $1,400/.7 ≈ $2,000 (p.44).

### p.45 (actionable)
- [process/analysis] Pari-mutuel positive-ME procedure: (1) estimate total pool; (2) divide by total combinations → average bet per combination ($2,000/1,000 = $2 in numbers); (3) ratio = average bet per combination ÷ amount bet on your number (ratio 1.5 means your number is underbet); (4) ME = ratio * (1 − takeout) − 1 → 1.5 * .7 = 1.05 → +5% ME (p.45).
- [warning/analysis] A positive ME is meaningless unless you can get enough trials off: with P(win) = .001 you need ~1,000 plays for the expectation to manifest (p.45).

### p.46 (actionable)
- [formula/analysis] Trials-to-manifestation: N = total combinations ÷ combinations you play; required time = N × time per trial; 7M-combination lottery playing 10,000 numbers weekly → ~700 weeks (~13.5 years) (p.46).
- [condition/analysis] Horse-racing assumption: (dollars bet on horse i to win / total win pool) accurately reflects that horse's true win probability — $2,500 of a $25,000 pool → P(win) = .10 (p.46).
- [rule/analysis] The exploit: if a horse's true win probability is X, its probability of finishing 2nd/3rd should not be less than X; opportunity = show/place pool share far below win-pool share (p.46).
- [formula/analysis] (1.03b) ME of a show (or place) bet = ((Wi/W)/(Si/S)) * (1 − takeout) − 1 (p.46).

### p.47 (actionable)
- [formula/analysis] (1.03b) variables: Wi = dollars bet on horse i to win; W = total dollars in the win pool; Si = dollars bet on horse i to show (or place); S = total dollars in the show (or place) pool; i = chosen horse (p.47).
- [warning/sizing] Bet size is iterative: your own place/show wager changes the ME and the payout (win probabilities stay fixed by Wi/W), so the Kelly-sized stake must be re-iterated (p.47).
- [warning/system_design] Execution is the hard part: pools re-form every ~60 seconds while you compute and queue — "The real-time employment of any winning system is always more difficult" than on paper (p.47).
- [rule/analysis] Streak axiom: streaks are no more predictable than the outcome of the next event, dependent or independent processes alike; only long-run counts of streak lengths are predictable (p.47).

### p.48 (actionable)
- [table/analysis] Expected streak counts for 1,024 fair flips: length 1 → 512 streaks (prob .50); 2 → 256 (.25); 3 → 128 (.125); 4 → 64 (.0625); 5 → 32 (.03125); 6 → 16 (.015625); 7 → 8 (.0078125); 8 → 4 (.00390625); 9 → 2 (.001953125); 10 → 1 (.0009765625); 11+ → 1 (.00048828125) (p.48).
- [rule/analysis] The table is the expected pattern only; a real 1,024-flip record merely resembles it, and a house edge skews the streak pattern by its amount (p.48).

### p.49 (actionable)
- [example/validation] "Don't bet after two losers" rule applied to one 28-flip exact sequence turned a break-even game ($0) into +$4 (12W/8L) — but that is one exact sequence, not the end result of a break-even game (p.49).
- [definition/validation] Stationary distribution: probability distribution does not change (roulette's constant −.0526). Nonstationary: expectation — even the whole distribution — changes over time; trading is nonstationary (the "drunk wandering through a casino" analogy) (p.49).
- [warning/system_design] Nonstationarity suggests one could trade the equity curve advantageously, but such techniques are beyond this book's mathematical scope; stationary vs nonstationary cases are profoundly different yet treated identically here (p.49).

### p.50 (actionable)
- [example/validation] The same rule on the next 28-flip sequence loses $7 (14L/7W) — rules mined from a P&L stream without proven dependency do more harm than good (p.50).
- [rule/validation] Unless dependency is proven (in a stationary process), no attempt to improve performance based on the stream of profits and losses alone is of any value (p.50).
- [parameter/validation] Runs test minimum: 30 closed trades — Normal-distribution statistics are invalid below 30 trials (p.50).
- [definition/validation] Z score = number of standard deviations the data is from the mean of the Normal distribution; it is converted into a confidence limit (degree of certainty) (p.50).

### p.51 (actionable)
- [table/validation] Z ↔ two-tailed confidence limit: 3.00↔99.73%; 2.58↔99%; 2.33↔98%; 2.17↔97%; 2.05↔96%; 2.00↔95.45%; 1.96↔95%; 1.64↔90%; 1.44↔85%; 1.28↔80%; 1.15↔75%; 1.04↔70%; 1.00↔68.27%; .94↔65%; .84↔60%; .67↔50% (p.51).
- [checklist/validation] Runs-test inputs: A) N = total number of trades; B) X = 2 * total winning trades * total losing trades; C) R = total number of runs in the sequence (p.51).

### p.52 (actionable)
- [process/validation] Runs-test procedure: reduce trades to +/− signs (a $0 P&L counts as a loss); a run = each sign change reading the sequence left to right, count starting at 1; numerator = N*(R − .5) − X; intermediate = X*(X − N)/(N − 1) (p.51-52).
- [example/validation] Worked example (12 trades: −3 +2 +7 −4 +1 −1 +1 +6 −1 0 −2 +1, net +7): N=12, 6W/6L → X=72, R=8; numerator = 12*(8−.5)−72 = 18; X*(X−N)/(N−1) = 72*60/11 = 392.727272 (p.52).

### p.53 (actionable)
- [formula/validation] Z = [N*(R − .5) − X] / sqrt[X*(X − N)/(N − 1)] [radical lost in text layer — verify against print]; example 18 / 19.81734777 = .9082951063 (p.53).
- [formula/validation] Step 6 two-tailed confidence-limit polynomial (garbled in text layer — verify against print): CL = 1 − (2 * (X*.31938153 − Y*.356563782 + X*Y*1.781477937 − Y²*1.821255978 + 1.821255978 + Y²*X*1.330274429) * (1/EXP(Z²)) * 6.283185307), with X = 1.0/((ABS(Z)*.2316419) + 1.0), Y = X² — note these X, Y are polynomial helpers, NOT the runs-test X (p.53).
- [formula/validation] One-tailed conversion: CL = 1 − (1 − A)/2 where A = two-tailed confidence limit; take the absolute value of a negative Z before converting (p.53).
- [rule/validation] Sign meaning: negative Z ⇒ positive dependency (fewer streaks than random; wins beget wins, losses beget losses); positive Z ⇒ negative dependency (more streaks; wins beget losses, losses beget wins) (p.53).
- [principle/validation] You may act on dependency at an acceptable confidence limit even without knowing its cause; knowing the cause would let you estimate when the dependency is in effect (p.53).

### p.54 (actionable)
- [parameter/validation] Acceptable confidence limit is a personal choice; statisticians recommend at least the high nineties, some >99%; absolute bare minimum to assume exploitable dependency = 95.45% (2 SD) (p.54).
- [rule/validation] Real-system reality: confidence limits above 95.45% are rarely if ever found; most systems are below 90%; even 90–95.45% is "not exactly a nugget of gold" (p.54).
- [example/validation] Broker's 423-trade system: Z = −1.9739 (>95% CL, wins beget wins); rule = pass all trades after a loss until a would-be winner → profits $71,800→$71,890, trades 423→360, win% 84.63→86.11, avg trade $169.74→$199.69, max DD $4,194→$2,880, max consecutive losers 4→2 (p.54).

### p.55 (actionable)
- [parameter/backtest] All case-study figures are net of $50 commissions + slippage per trade (p.55).
- [exception/validation] The runs test covers the win/loss SEQUENCE only, not trade sizes; wins and losses can be independent while their sizes are dependent (or vice versa) (p.55).
- [process/validation] Size-dependency test: run the runs test on winning trades alone (split at median win vs below) and separately on losing trades (p.55).
- [principle/validation] The linear correlation coefficient r (Pearson's r) quantifies size dependency from a different mathematical perspective than the runs test; use both together (p.55).

### p.56 (actionable)
- [formula/validation] (1.05) r = Σa[(Xa − X̄)*(Ya − Ȳ)] / sqrt(Σa(Xa − X̄)² * Σa(Ya − Ȳ)²) [formula mangled in text layer — verify against print]; X̄ = (X1 + … + Xn)/n (p.56).
- [figure/analysis] Figures 1.5/1.6: perfect positive correlation (r = +1.00; lines zig together) vs perfect negative correlation (r = −1.00; one zigs while the other zags) (p.56).

### p.57 (actionable)
- [process/validation] Nine-step r computation: (1) average Xs and Ys; (2) per-period deviations from each average; (3) per-period products of deviations; (4) numerator = Σ products; (5) square all deviations; (6) sum squared X-deviations and squared Y-deviations; (7) take square roots of each sum; (8) denominator = product of the two roots; (9) r = numerator ÷ denominator (p.56-57).
- [rule/validation] r always lies in [−1, +1]; a value of 0 indicates no correlation whatsoever (p.57).
- [process/validation] Lagged dependency test: X = trade P&L stream; Y = the same P&Ls skewed by one trade (each Y = previous X); average only overlapping values (first X and last Y excluded from their averages) (p.57).
- [example/validation] 21-trade sequence (1, 2, 1, −1, 3, 2, −1, −2, −3, 1, −2, 3, 1, 1, 2, 3, 3, −1, 2, −1, 3): r = .011322; companion Z = .5916 (<50% CL) — typical magnitude for real systems (p.57).

### p.58 (actionable)
- [parameter/validation] "High" correlation in futures systems: >.25–.30 positive or < −.25–−.30 negative; high positive correlation ⇒ big wins seldom followed by big losses and vice versa (p.58).
- [figure/analysis] Figures 1.7/1.8: individual outcomes of 21 bets/trades, unskewed vs skewed by 1 trade (p.58).

### p.59 (actionable)
- [table/validation] Correlation worksheet totals (21 trades): Σ(X−X̄)(Y−Ȳ) = 0.8; Σ(X−X̄)² = 73.2; Σ(Y−Ȳ)² = 68.2 → denominator = sqrt(73.2)*sqrt(68.2) = 70.65578 → r = .8/70.65578 = .011322 (p.59).
- [rule/validation] Use runs test + r together: (1) trade P&Ls are not necessarily Normal (the runs test is only as accurate as that Normality); (2) r is size-sensitive — it answers whether big wins follow big losses, big losses follow small losses, etc. (p.59).
- [rule/validation] Negative correlation ⇒ big losses tend to be followed by big wins and vice versa (p.59).

### p.60 (actionable)
- [rule/sizing] Exploit negative correlation: after a large loss, expect a large win → carry MORE contracts than ordinary, because if the next trade loses it will most likely not be large (p.60).
- [rule/backtest] Validate dependency out-of-sample: split the data segment into two or more parts and confirm the dependency persists in later parts — this eliminates spurious dependency (p.60).
- [warning/system_design] Fragility case: the 95%-CL example system's dependency vanished when its single optimizeable parameter was re-valued — apparent dependency can be an illusion (p.60).
- [rule/system_design] Default assumption: dependency does NOT exist for the majority of market systems; act only when Z score AND r indicate dependency AND it holds across markets AND across optimizeable parameter values (p.60).

### p.61 (actionable)
- [parameter/validation] Even a 95% confidence limit across all parameter values is "hardly high enough" to assume trade dependency (p.61).
- [principle/validation] Still run the tools: on rare occasions they turn up a "diamond in the rough," and they increase understanding of the operating environment (p.61).
- [rule/system_design] When dependency IS overwhelming (especially longer-term systems): exploit by passing certain trades or altering commitment on certain trades (p.61).
- [example/validation] Divergence examples: (−10, 10, −1, 1) → r = −.9172, Z = 1.8371; (10, −10, 10, −10) → r = −1.0, Z = 1.8371; (1, 1, −1, −1) → r = .5, Z = −.6124; (100, −1, 50, −100, 1, −50) → r = −.2542, Z = 2.2822 (>97% CL like-begets-unlike) — r and Z need not agree (p.61).

### p.62 (actionable)
- [definition/validation] Turning point = a trade whose P&L exceeds BOTH neighbors or is less than BOTH neighbors; computed on individual trade P&Ls, never the equity curve; valid trades run 2 … N−1 (p.62).
- [example/analysis] Rationale for 2/3: of the 6 equally likely orderings of (1,2,3), 4 produce a turning point (p.62).
- [formula/validation] (1.06) Expected number of turning points in a random series = 2/3 * (N − 2), N = total trades (p.62).
- [formula/validation] (1.07) Variance of turning-point count = (16*N − 29)/90; SD = sqrt(variance); Z = (actual − expected)/SD → confidence limit via two-tailed Normal (2.22) (p.62).
- [rule/validation] Interpretation at ≥95% CL: fewer actual turning points than expected ⇒ like begets like; more ⇒ like begets unlike (p.62).

### p.63 (actionable)
- [definition/validation] Phase length test: a phase = trades elapsed between consecutive turning points (high↔low, either order); tally complete phases between (but not including) first and last trades into three categories: length 1, length 2, length 3+ (p.62-63).
- [formula/validation] (1.08) Expected count of phase length D: E(D) = 2*(N − D − 2)*(D² + 3D + 1)/(D + 3)! [exponent grouping mangled in text layer — verify against print]; D = phase length, N = total trades (p.63).
- [parameter/validation] Chi-square test on the three phase-length categories uses 2.5 degrees of freedom (phase lengths not independent; per Kendall, Stuart & Ord, Advanced Theory of Statistics Vol. III, 1983) (p.63).
- [rule/validation] The phase length test detects dependence vs randomness only — it does not indicate like-begets-like direction (p.63).
- [formula/validation] (1.09) Fisher's Z transformation: F = .5 * ln((1 + r)/(1 − r)) converts a correlation coefficient r into a Normally distributed variable (p.63).

### p.64 (actionable)
- [formula/validation] (1.10) Variance of Fisher-transformed variables: V = 1/(N − 3), N = number of elements in the sample; population mean = 0 when population r = 0 (p.64).
- [formula/validation] (1.11) Z from a correlation coefficient: Z = .5*ln((1+r)/(1−r)) / sqrt(1/(N−3)); example r=.25 over 100 trades → Z = 2.515523856 → confidence limit > 98.8% (two-tailed, via (2.22)) (p.64).
- [condition/validation] N ≤ 30: derive the confidence limit from Student's distribution with N − 1 degrees of freedom instead (p.64).

### p.66 (actionable)
- [definition/analysis] Bins: number of distinct recorded outcome categories (10 finishing positions = 10 bins); fewer bins lose information content, more bins gain it, profile of the distribution unchanged (p.66).

### p.67 (actionable)
- [definition/analysis] Continuous distribution = infinitely thin bins (no bins at all); discrete = binned; a continuous distribution can be made discrete by binning, never the reverse (p.67).
- [figure/analysis] Figure 2.1: a continuous distribution as a series of infinitely thin bins (p.67).
- [rule/backtest] Trade P&L is essentially continuous; to process it, bin the data (e.g., $100-wide bins: $0–99.99, $100–199.99, …) — information loss is acceptable because the profile is preserved (p.67-68).

### p.68 (actionable)
- [formula/analysis] (2.01) Arithmetic mean A = (Σ(i=1..N) Xi) / N; Xi = ith data point; N = number of data points (p.68).
- [warning/analysis] Arithmetic means sampled from broad-tailed distributions converge poorly or not at all — the arithmetic mean is often a poor central-tendency choice (p.68).
- [definition/analysis] Median: middle value of size-ordered data; splits the distribution into two equal-area halves; undistorted by outliers; computable even for open-ended distributions (values beyond a bin pooled into one bin) (p.68-69).

### p.69 (actionable)
- [definition/analysis] Mode = most frequent occurrence = peak of the distribution curve; sometimes absent, sometimes multiple; completely independent of extreme outliers; often superior to the mean (p.69).
- [definition/analysis] Dividers: 3 quartiles (4 equal areas), 9 deciles (10 areas), 99 percentiles (100 areas); 50th percentile = median; 25th/50th/75th percentiles = quartiles; a quantile = any of the N−1 variate-values dividing total frequency into N equal parts (p.69).
- [formula/analysis] (2.02) Geometric mean G = (Π(i=1..N) Xi)^(1/N); unusable if any variate-value is zero or negative (p.69).
- [formula/analysis] (2.03) Harmonic mean: 1/H = (1/N) * Σ(1/Xi) — reciprocal of the mean of reciprocals (p.69).

### p.70 (actionable)
- [formula/analysis] (2.04) Quadratic mean (root mean square): R² = (1/N) * Σ(Xi²); R = the RMS (p.70).
- [rule/analysis] (2.05) Ordering: H ≤ G ≤ A — harmonic mean ≤ geometric mean ≤ arithmetic mean (p.70).
- [definition/analysis] Moments: 1st moment = central tendency (location); 2nd moment = dispersion of the data about the 1st (p.70).
- [definition/analysis] Seven dispersion measures: range (max−min); 10–90 percentile range; semi-interquartile range (quartile deviation = ½ the distance between 25th and 75th percentiles); half-width; mean absolute deviation; variance; standard deviation (p.70-71).

### p.71 (actionable)
- [definition/analysis] Half-width: at half the peak (modal) height, the length of the horizontal chord across the distribution (p.71).
- [formula/analysis] (2.06) Mean absolute deviation M = (1/N) * Σ ABS(Xi − A); population form shown; sample form swaps 1/N → 1/(N−1) (use the sample form when inferring the population from a sample) (p.71).

### p.72 (actionable)
- [formula/analysis] (2.07) Variance V = (1/N) * Σ(Xi − A)²; sample form swaps 1/N → 1/(N−1); squared distances amplify outliers relative to the MAD (p.72).
- [definition/analysis] Standard deviation = square root of the variance (p.72).
- [definition/analysis] Skewness = 3rd moment; nondimensional (pure number); positive ⇒ thicker tails on the positive side; 0 ⇒ perfectly symmetrical (p.72).
- [figure/analysis] Figure 2.2: skewness (p.72).

### p.73 (actionable)
- [rule/analysis] Symmetric distribution ⇒ mean = median = mode; for any distribution with nonzero skewness: (2.08) Mean − Mode = 3 * (Mean − Median) (p.73).
- [formula/analysis] (2.09) Pearson's first skewness coefficient S = (Mean − Mode)/SD; (2.10) Pearson's second coefficient S = 3*(Mean − Median)/SD (p.73).
- [formula/analysis] (2.11) Moment skewness S = (1/N) * Σ((Xi − A)/D)³; D = population standard deviation (p.73).
- [figure/analysis] Figure 2.3: skewness alters location (p.73).

### p.74 (actionable)
- [definition/analysis] Kurtosis = 4th moment; peakedness/flatness vs the Normal; platykurtic = less peaked (negative kurtosis), leptokurtic = more peaked (positive), mesokurtic = Normal-like peak (zero); nondimensional (p.74).
- [formula/analysis] (2.12) K = Q/P; Q = semi-interquartile range, P = 10–90 percentile range (p.74).
- [formula/analysis] (2.13) K = (1/N) * Σ((Xi − A)/D)⁴ − 3; D = population standard deviation (p.74).
- [figure/analysis] Figure 2.4: kurtosis (p.74).

### p.75 (actionable)
- [definition/analysis] Normal Distribution = Gaussian = de Moivre's distribution; the most useful modeling distribution; the limiting form of the Binomial (as N→∞), the Poisson, and Student's T (p.75).
- [example/analysis] Galton's board: pegs deflect balls 50/50 left/right; trough counts form a Normal; the deeper the board and the more balls, the closer to Normal (p.75).
- [principle/analysis] Central Limit Theorem (setup): averages of samples whose items are independently selected yield a distribution close to Normal — you can generalize about a random process from sample averages (p.75-76).

### p.76 (actionable)
- [figure/analysis] Figure 2.5: Galton's board (p.76).
- [principle/analysis] CLT stated: sums (or averages) of N random samples are approximately Normally distributed regardless of the population's distribution; closeness to Normal improves as N increases (p.76).

### p.77 (actionable)
- [principle/analysis] CLT extensions: sample means are Normally distributed even when drawn from a uniform population; if the population itself is Normal, sample means are exactly (not approximately) Normal (p.77).
- [parameter/analysis] CLT sample-size rules of thumb: N = 20 sufficient for unimodal (convex) or uniform populations; N = 10 probably sufficient; N ≈ 100 when the population is Exponential (p.77).
- [formula/analysis] (2.14) Normal curve N'(X) = 1/(S * sqrt(2 * 3.1415926536)) * EXP(−(X − U)²/(2 * S²)) [radical lost in text layer — verify against print]; U = mean, S = SD, X = observed data point; gives the curve height (Y) at X (p.77).
- [definition/analysis] Calculus framing: N(X) = area under the curve (probability); N'(X) = the curve itself (height); primes denote derivatives (p.77).

### p.78 (actionable)
- [definition/analysis] Standardization: subtract the mean from all data points, then divide by the SD ⇒ standardized normal (mean 0, variance 1); points become "standard units" from the mean (p.78).
- [figure/analysis] Figure 2.6: the Exponential Distribution vs the Normal (p.78).

### p.79 (actionable)
- [formula/analysis] (2.15a) N'(Z) = .398942 * EXP(−(Z²/2)); peak height N'(0) = .398942 (p.79).
- [formula/analysis] (2.16) Z = (X − U)/S — number of standard deviations (standard units / sigmas) from the mean; a "five sigma event" = beyond 5 SDs (p.79).
- [rule/analysis] Normal curve properties: continuous from −∞ to +∞ (no breaks); symmetrical about the peak (p.79).
- [example/analysis] Setup: mean 11, SD 20, data point −9 → Z = (−9 − 11)/20 = −1 (1 SD left of peak) (p.79).

### p.80 (actionable)
- [example/analysis] Curve height at Z = −1: N'(−1) = .398942 * EXP(−.5) = .398942 * .6065307 = .2419705705 (p.80).
- [figure/analysis] Figure 2.7: the Normal probability density function (p.80).

### p.81 (actionable)
- [formula/analysis] (2.15b) N'(Z) = EXP(−(Z²/2)) / sqrt(8 * ATN(1)) = EXP(−(Z²/2))/2.506629, with ATN(1) = .7853983 [radicals lost — verify against print] (p.81).
- [formula/analysis] (2.17) MAD ↔ SD conversion (Normal): M = S * sqrt(2/π) = S * .7978845609 (p.81).
- [formula/analysis] (2.18) S = M * 1.253314137 (Normal distribution) (p.81).
- [principle/analysis] MAD is more intuitive than SD/variance; the conversions above let you move between them in the Normal equations (p.81).

### p.82 (actionable)
- [formula/analysis] (2.19) M = sqrt(V) * .7978845609; (2.20) V = (M * 1.253314137)²; in the standard normal, MAD = .7979 (p.82).
- [rule/analysis] For most bell-shaped curves (not just the Normal): semi-interquartile range ≈ 2/3 of the SD; SD ≈ 1.5 × the semi-interquartile range (p.82).
- [definition/analysis] Probabilities = AREAS under N'(Z) (the integral N(Z)), not curve heights; the Normal integral has no closed form — Equation (2.21) closely approximates it (footnote) (p.82).

### p.83 (actionable)
- [formula/analysis] (2.21) One-tailed Normal probability: N(Z) = 1 − N'(Z) * ((1.330274429*Y⁵) − (1.821255978*Y⁴) + (1.781477937*Y³) − (.356563782*Y²) + (.31938153*Y)); Y = 1/(1 + .2316419*ABS(Z)) [text drops the decimal: "1 + 2316419 * ABS(Z)" — verify against print]; if Z < 0, use N(Z) = 1 − N(|Z|) (p.83).

### p.84 (actionable)
- [example/analysis] N(+2) worked: Y = 1/(1 + .2316419*2) = .68339443311; N'(2) = .398942*EXP(−2) = .05399093525; N(2) = .9772499478 → 97.72% of outcomes fall shy of +2 sigma (p.83-84).
- [figure/analysis] Figure 2.8: (2.21) area under the curve at Z = +2 (p.84).

### p.85 (actionable)
- [formula/analysis] P(event ≥ +2 sigma): delete the leading 1− and the Z<0 provision → .02275005216 ≈ 2.275% (p.85).
- [figure/analysis] Figure 2.9: probability of exceeding +2 sigma (p.85).
- [definition/analysis] One-tailed = being less (more) than Z sigmas from the mean; two-tailed = being WITHIN Z sigmas of the mean (p.85).

### p.86 (actionable)
- [formula/analysis] (2.22) Two-tailed probability within ABS(Z) sigmas = 1 − ((1 − N(ABS(Z))) * 2); Z=2 → 1 − (.02275005216*2) = .9544998957 ≈ 95.45% (p.86).
- [formula/analysis] Two-tailed probability OUTSIDE ABS(Z) sigmas = (1 − N(ABS(Z))) * 2; Z=2 → .04550010432 (p.86).
- [figure/analysis] Figure 2.10: two-tailed probability of being +/− 2 sigma (p.86).

### p.87 (actionable)
- [formula/analysis] Area between two Z values = N(Z_upper) − N(Z_lower): N(+2) − N(−1) = .9772499478 − .1586552595 = .8185946883 (p.87).
- [figure/analysis] Figure 2.11: two-tailed probability of being beyond 2 sigma (p.87).

### p.88 (actionable)
- [formula/analysis] Equivalent computation: 1 − (P(≤ −1 tail) + P(≥ +2 tail)) = 1 − (.022750052 + .1586552595) = .8185946883 (p.88).
- [figure/analysis] Figure 2.12: area between −1 and +2 standard units (p.88).
- [formula/analysis] (2.23) N''(Z) = −Z/2.506628274 * EXP(−(Z²)/2) — instantaneous slope of N'(Z) at Z (p.88).

### p.89 (actionable)
- [example/analysis] N''(+2) = −2/2.506628274 * EXP(−2) = −.1079968336 — N'(Z) is falling .108 per unit run at Z=+2 (rise/run) (p.89).
- [figure/analysis] Figure 2.13: N''(Z) as the slope of the tangent to N'(Z) at Z = +2 (p.89).
- [formula/analysis] Higher derivatives (completeness only, not needed later): (2.24) N'''(Z) = (Z² − 1)/2.506628274 * EXP(−(Z²)/2); (2.25) N''''(Z) = (3Z − Z³)/2.506628274 * EXP(−(Z²)/2); (2.26) N'''''(Z) = (Z⁴ − 6Z² + 3)/2.506628274 * EXP(−(Z²)/2) [exponents partially lost — verify against print] (p.89).

### p.90 (actionable)
- [figure/analysis] Figure 2.14: real shape of the Normal Distribution — nowhere near as peaked as the chapter's graphics imply (equal axis scales) (p.90).
- [definition/analysis] Lognormal motivation: a freely traded price has zero as a theoretical lower limit, so absolute-price Normality fails as price approaches 0 (p.90).
- [exception/risk] Footnote: zero is not always the absolute floor — during the 1929 crash and ensuing bear market, failed-bank shareholders were held liable beyond their investment (p.90).

### p.91 (actionable)
- [definition/analysis] Lognormal = Normal applied to percentage (not absolute) changes: $10→$5 about as probable as $5→$2.50; $10→$20 about as probable as $5→$10 (p.90-91).
- [figure/analysis] Figure 2.15: the Normal and Lognormal distributions (p.91).
- [rule/analysis] Use the Lognormal whenever the Normal would apply but the variable is bounded at zero on the low end — i.e., price moves (p.91).

### p.92 (actionable)
- [process/analysis] Lognormal procedure: divide each closing price by the previous close; convert the quotients to natural logs; the ln-converted data is Normally distributed if the raw data was Lognormal; example $10, $5, $10, $10, $20 → quotients .5, 2, 1, 2 → ln: −.6931473, .6931471, 0, .6931471 (p.92).
- [parameter/analysis] Log conventions/converters: natural log = base e (e = 2.7182818285), written ln(X); convert natural→common by multiplying by .4342917; common→natural by multiplying by 2.3026 (p.92).
- [definition/analysis] Uniform (Rectangular) Distribution: all population items equally frequent (e.g., digits 0–9); models truly random events; Standard Uniform (A=0, B=1) is used extensively for random-number generation (p.92).

### p.93 (actionable)
- [figure/analysis] Figures 2.16/2.17: Uniform probability density and cumulative probability functions (A=2, B=7) (p.93).

### p.94 (actionable)
- [formula/analysis] (2.27) Uniform pdf: N'(X) = 1/(B−A) for A ≤ X ≤ B, else 0; (2.28) cdf: N(X) = 0 for X<A, (X−A)/(B−A) for A≤X≤B, 1 for X>B; A, B = leftmost/rightmost limits of interval AB (p.94).
- [formula/analysis] (2.29) Uniform Mean = (A + B)/2; (2.30) Variance = (B − A)²/12 (p.94).
- [definition/analysis] Bernoulli Distribution: random variable takes exactly two values (heads/tails, hit/miss, success/failure); discrete; fully described by one parameter P = probability of the first event (p.94).

### p.95 (actionable)
- [formula/analysis] (2.31) Bernoulli Variance = P*Q; (2.32) Q = 1 − P [text prints "Q=P−1" — verify against print] (p.95).
- [figure/analysis] Figures 2.18/2.19: Binomial pdf (P=.5) and Bernoulli cdf (P=.5) (p.95-96).
- [definition/analysis] The Binomial arises naturally from sampling a Bernoulli — probability of X successes (or defects, or heads) in N trials (p.95).

### p.96 (actionable)
- [formula/analysis] (2.33) Binomial pdf: N'(X) = (N!/(X! * (N−X)!)) * P^X * Q^(N−X); N = number of trials, X = number of successes, P = single-trial success probability, Q = 1 − P (p.96).
- [formula/analysis] (2.34) X! = X*(X−1)*(X−2)*…*1; (2.34a) X! = Π(J=0..X−1)(X−J); (2.34b) 0! = 1 by convention (p.96).

### p.97 (actionable)
- [formula/analysis] (2.35) Binomial cdf: N(X) = Σ(J=0..X) (N!/(J! * (N−J)!)) * P^J * Q^(N−J) (p.97).
- [formula/analysis] (2.36) Binomial Mean = N*P; (2.37) Binomial Variance = N*P*Q (p.97).
- [figure/analysis] Figure 2.20: Binomial pdf (N=5, P=.5) (p.97).

### p.98 (actionable)
- [figure/analysis] Figure 2.21: Binomial cumulative probability functions (N=5, P=.5) (p.98).
- [rule/analysis] The Normal may substitute for the Binomial when N*P > 5 and N*Q > 5 (the Normal is the Binomial's limiting form) (p.98).
- [formula/validation] (2.38) Binomial lower boundary: L = P − Z * sqrt((P*(1−P))/(N−1)) [radical lost in text — verify against print]; L = lower boundary for P at Z standard deviations; P = variable of interest (probability of membership in one of two mutually exclusive groups, not necessarily a win rate); Z = selected number of SDs; N = total events in the sample (p.98).

### p.99 (actionable)
- [example/validation] System validation example: 51% historical win rate, N=100, Z=3 → L = .51 − 3*sqrt(.51*.49/99) = .51 − .1507255181 = .3592744819 — a 3-sigma event is required for the asymptotic win rate to fall below 35.93% (p.98-99).
- [rule/validation] Confidence via (2.21) one-tailed Normal (avoids clumsy factorials of (2.35) for large N): 3 SD ⇒ 99.865% confident the win rate stays ≥ 35.92744819% (p.99).
- [condition/validation] Technique validity requires: (1) N events independent and randomly selected; (2) events classifiable into two mutually exclusive groups; (3) probability of group membership constant event-to-event — condition (3) is generally false in trading, degrading accuracy to that degree (p.99-100).

### p.100 (actionable)
- [principle/validation] Despite the assumption violations, the binomial technique retains value for traders — for system profitability AND for market-indicator reliability (correct vs incorrect forecasts → express reliability to a confidence level) (p.100).
- [example/validation] Trials-needed problem statement: "how many trials must be witnessed to be certain to a given confidence level the system is profitable" — for 51% wins on a 1:1 game at 3 SD (99.865%): need P − Z*sqrt(P*(1−P)/(N−1)) > .5 (p.100).

### p.101 (actionable)
- [formula/validation] Solving (2.38) for required N: P*(1−P)/(N−1) = ((P_target − P)/Z)²; example: (.51*.49)/(N−1) = .00001111 → N−1 = 22,491 → N = 22,492 trials (p.100-101).
- [example/validation] Answer: witness a 51% win rate over 22,492 trials to be 99.865% certain of at least 51% wins asymptotically (p.101).
- [formula/analysis] (2.39) Geometric pdf: N'(X) = Q^(X−1) * P — number of trials until the first success; (2.40) cdf: N(X) = Σ(J=1..X) Q^(J−1) * P; P = per-trial success probability, Q = per-trial failure probability (p.101).
- [formula/analysis] (2.41) Geometric Mean = 1/P; (2.42) Geometric Variance = Q/P² (p.101).

### p.102 (actionable)
- [figure/analysis] Figures 2.22/2.23: Geometric pdf and cdf (P=.6) (p.102).

### p.103 (actionable)
- [example/analysis] Geometric mean in use: P(throwing a 5) = 1/6 = .1667 → expect 6 tosses on average to get a 5 (p.103).
- [definition/analysis] Hypergeometric = Binomial without replacement (sampling without replacement ⇒ dependency between trials); same pdf/cdf functions as Binomial, (2.33)/(2.35), except P changes from trial to trial; Hypergeometric → Binomial as N → ∞ (p.103).

### p.104 (actionable)
- [parameter/analysis] Binomial approximation of the Hypergeometric is generally acceptable at a population-to-sample ratio of 100 to 1 (p.104).
- [definition/analysis] Poisson models arrival distributions — haphazard repeated events in time, along a line/plane, or any N-dimensional construct; originally switchboard calls; also equipment breakdown, repair completion, typing errors, bacterial colony growth, ribbon defects (p.104).
- [figure/analysis] Figure 2.24: sequence of haphazard events in time (p.104).

### p.105 (actionable)
- [rule/analysis] Poisson vs Binomial: the Binomial cannot handle events occurring more than once per period (e.g., multiple accidents in 6 months); the Poisson can (p.105).
- [formula/analysis] (2.43) Poisson pdf: N'(X) = (L^X * EXP(−L))/X!; X must take discrete values; L = the distribution parameter (mean arrival rate per interval) (p.105).
- [example/analysis] L=4 calls/min: P(exactly 3 calls next minute) = (4³*EXP(−4))/3! = .1953668267 ≈ 19.5% — exact, not cumulative (p.105).
- [formula/analysis] (2.44) Poisson Mean = L; (2.45) Poisson Variance = L (so SD = sqrt(L)) (p.105).

### p.106 (actionable)
- [rule/analysis] Poisson shape: small L ⇒ reversed-J; large L ⇒ Binomial-like; the Poisson is the limiting form of the Binomial as N→∞ and P→0 (p.106).
- [formula/analysis] (2.46) Poisson cdf: N(X) = Σ(J=0..X) (L^J * EXP(−L))/J! (p.106).
- [figure/analysis] Figure 2.25: Poisson pdf (L=.5) (p.106).

### p.107 (actionable)
- [figure/analysis] Figures 2.26/2.27: Poisson cdf (L=.5) and pdf (L=4.5) (p.107).

### p.108 (actionable)
- [figure/analysis] Figure 2.28: Poisson cdf (L=4.5) (p.108).
- [definition/analysis] Exponential (Negative Exponential) Distribution: models interarrival times in queuing systems, service times, sudden failures (defect-driven equipment failure, bulb burnout, radioactive decay) (p.108).
- [rule/analysis] Poisson-Exponential pairing: arrivals Poisson with rate L ⇒ interarrival times Exponential with parameter A = 1/L (p.108).
- [formula/analysis] (2.47) Exponential pdf: N'(X) = A * EXP(−A*X); A = the single parametric input, must be > 0 (p.108).

### p.109 (actionable)
- [formula/analysis] (2.48) Exponential cdf: N(X) = 1 − EXP(−A*X) (p.109).
- [formula/analysis] (2.49) Exponential Mean = 1/A; (2.50) Exponential Variance = 1/A² (p.109).
- [rule/analysis] Knowing A alone completely determines the Exponential distribution (p.109).
- [figure/analysis] Figure 2.29: Exponential pdf (A=1) (p.109).

### p.110 (actionable)
- [figure/analysis] Figure 2.30: Exponential cumulative probability functions (A=1) (p.110).
- [definition/analysis] Forgetfulness (memoryless) property: the probability of an event in an interval is unaffected by whether events occurred in preceding intervals (switchboard framing) (p.110).
- [definition/analysis] Chi-Square (χ², from Greek chi) Distribution: used extensively in goodness-of-fit testing; if K is a standard normal random variable (mean 0, variance 1) and J = K², the Chi-Square gives the density of K (p.110).
- [formula/analysis] (2.51) Chi-Square pdf: N'(K) = K^(V/2−1) * EXP(−V/2) / (2^(V/2) * GAM(V/2)) [badly mangled in text layer — verify against print]; GAM = gamma function (p.110).

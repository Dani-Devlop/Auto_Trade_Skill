# chunk_1 pages 1-176

## Coverage
- actionable: 166 pages (10-20, 22-176)
- skipped: 10 pages (1-5 front matter: half-title/title/copyright/dedication; 6-7 table of contents; 8-9 acknowledgments and author bio; 21 Part I divider page)

## Distilled notes

### p.10 (actionable)
- [principle/analysis] TA is the study of recurring market patterns used to forecast price; popular TA stands where medicine stood before science — claims supported by colorful narratives and cherry-picked anecdotes rather than objective statistical evidence.
- [principle/psychology] Book's core contentions: TA must evolve into a rigorous observational science (EBTA = objective observation + statistical inference), charting a course between the true believer's magical thinking and the random walker's relentless doubt; informal intuition is most error-prone exactly where phenomena are complex and highly random — market behavior is both.

### p.11 (actionable)
- [definition/validation] Declarative statement (claim/proposition) is the only utterance type with truth value (vs exclamations, questions, commands); to believe X is to expect to experience X when positioned to check; only statements asserting an expectable state of affairs have cognitive content and are candidates for belief.
- [definition/validation] Pseudo-declarative statements look like claims but set up no expectation — meaningless claims/empty propositions; their lack of cognitive content is often non-obvious and can fool believers.

### p.12 (actionable)
- [definition/validation] Discernible-difference test (Hall): a claim has cognitive content only if the world implied by its truth is recognizably different from the world implied by its falsity; predictions too vague to ever be judged wrong (most popular TA forecasts) fail it.
- [principle/psychology] Freudian constructs and Intelligent Design are unfalsifiable because every possible observation is consistent with them — the same defect as subjective TA propositions.

### p.13 (actionable)
- [definition/validation] Knowledge = justified true belief: a claim must have cognitive content, be true (or probably true), and be held via sound inference from solid evidence; a true belief without justification is not knowledge (prehistoric heliocentrist example).
- [figure/validation] Fig I.1 (p.13): Knowledge: justified true belief — nested-set diagram: all statements ⊃ meaningful declarative statements (true/false) ⊃ true statements; beliefs justified by evidence and inference within the true set = knowledge; empty claims sit outside.

### p.14 (actionable)
- [principle/validation] Even flawless inference from sound evidence can land on falsehood, so scientific knowledge is inherently uncertain and provisional — still less uncertain than informally acquired knowledge, and self-improving over time; EBTA's goal is the best body of market knowledge obtainable given evidence-gathering and inference limits.
- [definition/validation] Two forms of TA: objective methods are well-defined repeatable procedures issuing unambiguous signals, computerizable and back-testable with rigorously evaluable results; subjective methods are vague, need private interpretation, thwart back testing, and are impossible to confirm or deny — insulated from evidentiary challenge.

### p.15 (actionable)
- [principle/psychology] Subjective TA (classical chart patterns, hand-drawn trendlines, Elliott Wave, Gann, Magic T's) gives the illusion of cognitive content and is "religion — based on faith"; no amount of cherry-picked successes can cure the deficiency; fervent belief despite no evidence is a psychological phenomenon (Ch 2).
- [principle/validation] Objective TA errs differently — via faulty inference: a profitable back test is necessary but not sufficient evidence of merit, since luck or data-mining bias can produce it; only rigorous statistical inference separates good method from good luck; data mining done correctly is the modern technician's best discovery method but demands specialized bias-aware tests.

### p.16 (actionable)
- [principle/validation] EBTA differs by (1) restricting itself to meaningful claims — objective methods testable on historical data — and (2) applying advanced statistical inference to back tests; subjective TA is "not even wrong... worse than wrong": empty propositions with no cognitive content, like New-Age copper-bracelet claims; meaningful claims make measurable promises open to empirical contradiction.
- [principle/operations] Ethical/legal duty: analysts must have a reasonable basis (objective evidence) for recommendations and make no unwarranted claims; subjective methods can never meet this standard, EBTA-compliant objective methods can. Profitable back tests may be a "data miner's fool's gold" — often why good back tests degrade on new data.

### p.17 (actionable)
- [analysis/validation] Academic EBTA evidence roundup: expert chartists cannot distinguish actual price charts from random-process charts; trends in commodities and FX are exploitable with simple objective trend indicators, with trend-follower profits justified economically (risk transference from hedgers to speculators); simple technical rules, alone and combined, yield statistically and economically significant profits on averages of young companies (Russell 2000, NASDAQ Composite).
- [analysis/validation] More academic findings: neural nets combining buy/sell signals of simple MA rules predicted the Dow over 1897-1988; industry-group/sector trends persist long enough after simple momentum detection to earn excess returns; relative strength/weakness persists 3-12 months; stocks near their 52-week high outperform, the price-vs-52-week-high differential being a useful (and in Australia, more potent) relative-performance predictor.

### p.18 (actionable)
- [analysis/entry] Objectively tested head-and-shoulders has limited forecasting power in currencies (beaten by simpler filter rules) and provides no useful information on stocks — traders acting on its signals would do as well following a random signal; trading volume statistics do contain predictive information and improve profitability of large-price-change post-announcement signals; neural nets, genetic algorithms and statistical learners have found profitable patterns in technical indicators.
- [analysis/psychology] Author credentials and conversion: TA user since 1960, Chartcraft point-and-figure, CMT 1988, prop trader at Spear Leeds & Kellogg; a mediocre 5-year track record plus Gilovich ("How We Know What Isn't So") and Shermer ("Why People Believe Weird Things") crystallized full skepticism — "technical analysts... know a lot of stuff that isn't so."

### p.19 (actionable)
- [principle/psychology] The art-vs-science debate is misframed: the real question is superstition vs science; TA that is untestable may sound like knowledge but is superstition of the astrology/numerology class. Science is defined not by physics-grade predictive precision (market complexity, randomness and no controlled experiments preclude it) but by uncompromising openness to recognizing and eliminating wrong ideas.

### p.20 (actionable)
- [process/validation] Book roadmap: Part I builds the methodological, psychological, philosophical and statistical foundations of EBTA; Part II is a case study testing 6,402 binary buy/sell rules on 25 years of S&P 500 data, evaluated for statistical significance with tests designed to cope with the data-mining bias.

### p.22 (actionable)
- [definition/entry] The great divide: subjective TA methods are not precisely defined, so conclusions reflect the analyst's private interpretation — two analysts applying the same method to the same data can reach entirely different conclusions; hence untestable, exempt from empirical challenge, fertile ground for myths. Objective methods issue unambiguous signals, making back testing a repeatable experiment whose profitability claims can be tested and possibly refuted with statistical evidence.

### p.23 (actionable)
- [definition/entry] Acid test — the programmability criterion: a method is objective if and only if it can be implemented as a computer program producing unambiguous market positions (long, short, neutral); all methods that cannot be so reduced are subjective by default. A rule is a function mapping input market time series through mathematical/logical operators into an output time series of recommended positions, conventionally +1 (long) / −1 (short); a signal is a change in output value; outputs may span ranges (e.g., +10 to −10) to encode position size (sell 5 = move +10→+5).

### p.24 (actionable)
- [definition/entry] Binary long/short rules are "reversal rules": always in the market, outputting an alternating +1/−1 sequence. A threshold is a critical level that separates informative input changes from irrelevant fluctuations — the premise being the input mixes information with noise, so the threshold acts as a filter; signals fire when the series crosses the threshold, detected with inequality operators (> and <).
- [figure/entry] Fig 1.1 (p.24): TA rule transforms input time series into a time series of market position — market time series → mathematical & logical operators → +1/−1 position output over time.

### p.25 (actionable)
- [rule/entry] Variable thresholds suit trending series (asset prices, bond yields); moving average and the Alexander reversal (zigzag) filter are the standard variable-threshold operators. Moving-average-cross rule: output +1 when the series is above its moving average, otherwise −1.
- [figure/entry] Fig 1.2 (p.25): moving-average-cross rule — price versus its moving average with rule output flipping between +1 and −1 at each crossing.
- [principle/entry] A single-threshold rule's two conditions (above/below) are mutually exclusive and exhaustive by definition, so its signals can never be in conflict.

### p.26 (actionable)
- [definition/entry] Fixed-value thresholds fit stationary series — loose sense: stable average level with fluctuations confined to a roughly horizontal range (what practitioners call oscillators). Trending series can be detrended into stationary form (via differences or ratios, e.g., series/its moving average), after which fixed-threshold rules become usable.
- [figure/entry] Fig 1.3 (p.26): rule with a single fixed threshold — a stationary (oscillator) series crossing level 75 flips rule output +1/−1.

### p.27 (actionable)
- [rule/entry] Multiple thresholds create more than two conditions; binary rules then require flip-flop logic: one directional threshold-crossing event (e.g., upward pierce of upper band) sets +1 and holds it until the mutually exclusive opposite event (downward pierce of lower band) sets −1; works with variable or fixed thresholds (moving-average band rule; bands fixed-percent or volatility-scaled as in Bollinger Bands).
- [figure/entry] Fig 1.4 (p.27): moving-average-bands rule — upper/lower bands around the MA; upward piercing of the upper band holds +1 until downward penetration of the lower band flips it to −1.

### p.28 (actionable)
- [parameter/entry] Hayes' directional modes add a second dimension to threshold rules on stationary series (e.g., a diffusion indicator): zone (upper/lower thresholds like 40/60) × recent direction of change (5 weeks) yields six mutually exclusive conditions. On proprietary diffusion indicator "Big Mo," the mode ">60 and rising" was associated with ~50%/yr returns on the Value Line Composite (~20% of the time 1966-2000), while ">60 but falling" yielded ~0% annualized (~16% of the time).
- [rule/entry] Traditional vs inverse rules: since traditional TA interpretation may be wrong (patterns predicting rises may actually predict falls, or neither), each traditional rule gets an inverse twin with opposite output; inverse rules also handle inputs with no obvious polarity, e.g., BAA−AAA corporate yield spreads (both up- and down-trends treated as candidate buy signals).

### p.29 (actionable)
- [figure/entry] Fig 1.5 (p.29): traditional rules and inverse rules — identical price/MA chart with mirrored +1/−1 output traces for the traditional and inverse versions of the MA-cross rule.
- [principle/validation] Performance is a relative matter: a 10% back-test return is meaningless in isolation — inferior if other rules earned 30% on the same data, superior if all others barely profited; only comparison to a relevant benchmark is informative.

### p.30 (actionable)
- [definition/validation] The book's benchmark = performance of a rule with no predictive power (randomly generated signal), consistent with medicine's placebo standard; rational investors might pick higher standards (riskless rate, buy-and-hold, current rule) but not lesser ones. A rule must beat the benchmark by a margin wide enough to exclude luck — that margin is the question of statistical significance (Chs 4-6).
- [principle/validation] Back-test performance decomposes into two independent components: the rule's predictive power (the component of interest) and an unwanted conjoint component from (1) the rule's long/short position bias and (2) the market's net trend during the test window; this interaction can make a zero-skill rule profitable or a genuinely predictive rule look unprofitable — it must be removed for valid evaluation.

### p.31 (actionable)
- [definition/validation] Position bias = the fraction of back-test time a rule spends in the +1 state vs the −1 state; market net trend = the market's average daily price change over the test period. If trend ≠ 0 AND the rule has a bias, performance is distorted; if trend = 0 or bias = 0, past profitability is strictly due to predictive power (plus/minus random variation).
- [principle/entry] Bias can be induced by rule definition alone: if a rule's long condition is more easily satisfied than its short condition (lax vs restrictive), the rule will hold long disproportionately and get a free performance boost in an uptrending market — and vice versa for restrictive long conditions in downtrends.

### p.32 (actionable)
- [parameter/validation] Worked example: S&P 500 Jan 1976-Dec 2004 (≈7,000 days) averaged +0.035%/day compounded (+9.21897% annualized). Two zero-skill reversal rules simulated by roulette wheels — rule 1: 90 +1 slots/10 −1 slots; rule 2: 60/40 — will, by the Law of Large Numbers, be long ≈90% and ≈60% of days respectively, with equal (zero) predictive power but very different expected returns.
- [figure/entry] Example rule with restrictive short condition (p.32-33): short the S&P 500 only while the DJTA is below the lower −3% band of its moving average (a rare condition), long at all other times — such a rule inherits the uptrend's lift.

### p.33 (actionable)
- [parameter/validation] Expected return of a nonpredictive rule: ER = [p(L) × ADC] − [p(S) × ADC], where p(L)/p(S) are the proportions of time long/short and ADC is the market's average daily change. Rule 1 (90% long): ER = 0.028%/day ≈ 7.31%/yr; rule 2 (60% long): ER = 0.007%/day ≈ 1.78%/yr.
- [figure/validation] Fig 1.6 (p.33): rule with restrictive short condition and long position bias — DJTA below its lower band is the only short trigger, so the rule rides long through the trend.

### p.34 (actionable)
- [rule/validation] Benchmarking fix #1: subtract from each rule's observed back-test return the expected return of a nonpredictive rule with the same position bias (7.31−7.31=0; 1.78−1.78=0), which properly exposes zero predictive power. General statement: the benchmark for any rule = the expected return of a nonpredictive rule with an equivalent position bias.

### p.35 (actionable)
- [rule/validation] Simpler fix — detrend the market data before testing: compute the average daily price change over the test period and subtract it from each day's change; use detrended data ONLY for calculating daily rule returns, never for signal generation when the market series is also a rule input (signals come from actual prices). On zero-trend data a useless rule's ER is 0 regardless of bias, so any positive return reflects intelligent rather than random positioning; mathematical equivalence to bias-matched benchmarking is proved in the Appendix.
- [principle/validation] In the ER formula, if average daily change = 0 then ER = 0 whatever p(long)/p(short) are (e.g., [0.60×0] − [0.40×0] = 0) — detrending kills the trend-bias distortion.

### p.36 (actionable)
- [parameter/validation] Compute returns as logs of daily price ratios — log(current day's price / prior day's price) — rather than percentages to avoid percentage-return problems; detrend log returns identically (compute the mean log return over the back test and deduct it from each day).
- [definition/operations] Look-ahead bias ("leakage of future information") = a back test assumes information not truly available at the time the signal occurred; unrecognized, it can seriously overstate performance — e.g., a rule using the close cannot legitimately enter/exit at that same close.

### p.37 (actionable)
- [rule/operations] Execution-timing rule: all Part-Two rules use close-of-day data, so execution is assumed at the NEXT day's opening price; the rule's daily return = Pos0 × log(O+2/O+1) (detrended version subtracts ALR, the average log return), where Pos0 is the position as of the close of day0 and O+1/O+2 are the next two days' opening prices.
- [rule/operations] Look-ahead also infects tests using series reported with a lag or subject to revision (e.g., mutual-fund cash statistics released with a two-week delay) — signals must be lagged to reflect true data availability; none of Aronson's tested rules use lagged/revised data.

### p.38 (actionable)
- [rule/operations] Trading costs (broker commissions plus slippage = bid-asked spread + market impact of one's own orders) must be included when testing rules as stand-alone strategies, especially since frequent-reversal rules incur more cost; deliberately excluded in this book's predictive-signal studies, because imposing costs can obscure the informational value of frequently reversing rules.

### p.39 (actionable)
- [principle/psychology] Chapter 2's twin purposes: instill skepticism toward subjective TA (untestable for lack of cognitive content) and expose the human tendency to form and hold strong beliefs absent evidence or against it; most people wrongly assume their beliefs are justified by sound reasoning from good evidence — automatic cognitive errors, biases and illusions do the believing for us.
- [quote/psychology] Gardner epigraph: "the charlatan knows he is dealing in snake oil, the crank does not."

### p.40 (actionable)
- [principle/psychology] Erroneous beliefs persist even after being pointed out, like visual illusions: knowledge does not undo the illusion; sensory systems are evolutionarily well-adapted but fail under adverse conditions — and illusory knowledge likewise strikes in situations beyond those that shaped our cognitive evolution.
- [figure/psychology] Fig 2.1 (p.40): two equal line segments that appear unequal — measuring proves equality but the deception lasts. Fig 2.2 (p.40): Shepard's "Turning the Tables" — two identical tabletops that look differently elongated.

### p.41 (actionable)
- [principle/validation] Systematic errors (biases), unlike random errors, recur predictably in similar situations — so they can be anticipated and avoided; first step is realizing they are common. Subjective TA cannot even be called wrong: wrongness implies being tested and contradicted by objective evidence; untestable beliefs must rest on faith, anecdote, or authoritarian pronouncement, like New-Age medicine, astrology, numerology.

### p.42 (actionable)
- [analysis/validation] Parallel movements: evidence-based medicine and the Scientific Review of Mental Health Practice target unsubstantiated treatments, yet ingrained practitioners resist — change comes via new practitioners. Objective TA's failure mode is the mirror image of subjective TA's: subjective suffers a LACK of quantitative evidence; objective suffers FAULTY INFERENCES drawn from quantitative evidence (Ch 6).

### p.43 (actionable)
- [analysis/psychology] Author's believer arc: Darvas Box Theory (= repackaged support/resistance), Chartcraft point-and-figure, Edwards & Magee; early wins (Cubic etc.) were never attributed to luck because TA books never discussed randomness; losses were always explainable after the fact ("I misread the chart") — the unfalsifiable believer's escape hatch.

### p.44 (actionable)
- [process/psychology] At Spear Leeds (1996-2002) Aronson kept a daily journal: each trade pre-registered with a TA rationale and an objectively falsifiable prediction — a defined point of adversity where he would admit the trade wrong — plus post-mortems; this made rationalizing failures impossible and accelerated his fall from faith in subjective TA. Results were lackluster: he matched, not beat, the market (no significant alpha) and gave back gains after March 2000.
- [analysis/entry] "Obvious validity" is an inadequate standard: the same trends and patterns TA prizes appear regularly in purely random data, and studies show expert chart readers cannot reliably distinguish real charts from random-process fakes.

### p.45 (actionable)
- [principle/psychology] The mind is a natural pattern finder: evolution rewarded perceiving order (survival), but did NOT endow an equal ability to distinguish valid from invalid patterns; acquiring false ideas was cheaper than missing vital truths (ritual dance vs standing downwind), so we inherited a voracious but indiscriminate appetite for predictive patterns and causal relations; chance successes reinforced superstition and gave illusory control.

### p.46 (actionable)
- [analysis/psychology] 1990 Gallup survey (1,236 Americans): astrology 52%, ESP 46%, ghosts 35%, Atlantis 33%, aliens landed 22%, witches 19%, humans+dinosaurs coexisted 41%, talking to the dead 42%, personal psychic experiences 67% — an epidemic of weird belief; Sagan blamed >95% scientific illiteracy and noted pseudoscience thrives because it "speaks to powerful emotional needs that science often leaves unfulfilled."

### p.47 (actionable)
- [principle/psychology] Cognitive psychology (Kahneman, Slovic, Tversky): illusory knowledge originates two ways — biases/illusions that distort experience, and automatic judgment heuristics (quick-and-dirty mental shortcuts operating below awareness) that bias decisions under uncertainty; erroneous knowledge is especially problematic because it is resilient — beliefs survive contradicting evidence and even total discrediting of the evidence that formed them.
- [figure/psychology] Fig 2.3 (p.47): Illusion of validity — a web diagram: self-attribution, overconfidence/optimism, hindsight, confirmation bias, illusion of control, knowledge illusion, illusory correlation, biased secondhand knowledge, illusory trends & patterns, sample-size neglect, and representativeness-heuristic bias all feeding the central illusion of validity.

### p.48 (actionable)
- [principle/psychology] Bounded rationality (Simon): "the capacity of the human mind for formulating and solving complex problems is very small compared with the size of the problems"; working memory holds ~7±2 chunks; configural thinking — evaluating multiple variables jointly as an inseparable configuration — maxes out at about three factors (medical diagnosis is configural; isolated symptoms are uninformative).

### p.49 (actionable)
- [definition/psychology] Sequential/linear problems allow variables to be read independently and combined algebraically (7 binary variables summing to +3); subjective experts actually rely on linear combining rules but do it less consistently than formal linear regression models. Configural problems hide information in interactions: a high reading on A means different things depending on B and C; three binary variables have 8 distinct configurations but only 4 distinct linear-combination values.

### p.50 (actionable)
- [analysis/entry] Combinatorics overwhelm intuition: choosing among just 5 indicators requires evaluating 26 possible combinations (10 pairs, 10 triplets, 5 quadruplets, 1 quintuplet), and applying the chosen multi-indicator rule is itself configural (5 binaries = 32 configurations); subjective analysts who think they can do this unaided are overconfident "way too confident."
- [figure/psychology] Fig 2.4 (p.50): Configuration 1 (A-high, B-low, C-high) as a 3-D cube; Fig 2.5 (p.50): Configuration 2 (A-high, B-high, C-low) — eight cells showing 8 distinct configurations of three binary variables.

### p.51 (actionable)
- [definition/psychology] Overconfidence bias: documented tendency for self-assessments to err on the high side of truth — people see themselves as above average in knowledge and accuracy; likely inborn (mating-strategy speculation) and reinforced by self-attribution, confirmation, and hindsight biases. Metcalfe: people think they can solve what they can't, know answers they don't, and "knew it all along."

### p.52 (actionable)
- [analysis/psychology] Overconfidence findings: most extreme for difficult/impossible tasks (horse races, European vs American handwriting, rising vs falling stock prices); confidence rises with the NUMBER of inputs and with agreement among inputs while accuracy does not — redundant TA indicators with different names/calculations measuring similar attributes inflate unwarranted confidence; doctors 88% confident on pneumonia were 20% correct; company managers 90% confident, 50% right.

### p.53 (actionable)
- [checklist/psychology] The two calibrated professions (meteorologists, horse-race handicappers) share three conditions: they face similar problems every day, make explicit falsifiable probabilistic predictions, and get swift precise feedback; where these fail, expect overconfidence. Subjective TA fails all three — vague methods prevent feedback historically, though real-time falsifiable forecasts could supply it.
- [definition/psychology] Falsifiable forecast example: "The S&P 500 will be higher twelve months from today, and will not decline more than 20 percent from current levels within that time" — any breach clearly marks the forecast in error.

### p.54 (actionable)
- [principle/psychology] Optimism bias: generalized unwarranted hopefulness about the future; explains why Hulbert-tracked newsletter writers with dismal long-term ratings keep publishing (blaming Hulbert's translation assumptions rather than their records) and subscribers keep paying; a compelling story explains why the method "should" work and overrides statistical evidence because minds prefer stories to abstract facts.

### p.55 (actionable)
- [definition/psychology] Self-attribution bias: successes attributed to ability, failures to external circumstances; gamblers don't ignore losses — they devote great cognitive effort to recasting them as near-wins or bad luck, so wins AND losses both feed perceived competence; this short-circuits the learning that failure feedback should produce. Aronson's antidote: a trading log with objectively predefined exit/admission points.

### p.56 (actionable)
- [checklist/psychology] Knowledge illusion: more information raises confidence without raising accuracy (handicappers given more items) — and TA supplies a torrent of market series each transformable into far more indicator series, manufacturing false expertise; it stems partly from overconfidence in configural reasoning (the unaided mind handles only 2-3 variables jointly).
- [checklist/psychology] Illusion of control is induced by five factors (Nofsinger): high personal involvement, large range of choice, great information availability, task familiarity, early success — the first four describe subjective TA practice exactly; the fifth (early success) is chance, then self-attributed to skill.

### p.57 (actionable)
- [principle/psychology] Hindsight bias: once the outcome of an uncertain event is known, prior uncertainty becomes unrecoverable because memory stores events by associative category, not temporal sequence — pre-game doubt intermixes with post-game knowledge, manufacturing false confidence in predictive ability; this is why science rigidly defines prediction and evaluation procedures.
- [figure/psychology] Fig 2.6 (p.57): hindsight bias cartoon — pre-game "I wonder if I should bet on the Jets?" becomes post-game "I knew the Jets would win. It was so obvious!!"

### p.58 (actionable)
- [figure/entry] Fig 2.7 (p.58): bullish conjecture — the identical price history up to point A highlighted as a prior uptrend with a bullish flag consolidation; at A the outcome is genuinely unknown.

### p.59 (actionable)
- [figure/entry] Fig 2.8 (p.59): bearish conjecture — the same chart read as a head-and-shoulders top with neckline breach and a return rally offering an ideal short sale; same data, opposite forecast: real-time chart ambiguity.

### p.60 (actionable)
- [figure/psychology] Fig 2.9 (p.60): the true uncertainty of foresight — the un-highlighted chart at A supports both bullish and bearish readings, which is why chartists shown the same history give varying predictions. Fig 2.10 (p.60): the false certainty of hindsight — with the post-A uptrend visible, outcome knowledge makes the (correct) bullish flag "obvious in hindsight" and the failed H&S less noticeable.

### p.61 (actionable)
- [principle/psychology] Whichever path follows point A, the hindsight bias selectively surfaces the pattern that "predicted" it and hides the one that missed (Fig 2.11: a post-A downtrend makes the bearish H&S obvious); vague pattern definitions + no objective evaluation criteria + hindsight = illusion of validity for chart analysis.
- [analysis/psychology] Nixon-China experiment: 67% of students recalled their pre-trip predictions as more accurate two weeks later; 84% after several months — people cannot reconstruct their prior uncertainty; hindsight bias afflicts trial witnesses and makes historians see inevitability (Third Reich).

### p.62 (actionable)
- [analysis/psychology] Hindsight bias resists warnings and debiasing attempts (appears beyond rational control), operates in experts: doctors armed with the confirmed pathology report could not understand how diagnostic errors were made — outcome knowledge makes the past seem more predictable than it was.

### p.63 (actionable)
- [principle/psychology] Mechanism: memory actively deconstructs events into associative categories for storage and reconstructs them on recall; time-of-arrival of knowledge is not preserved, so post-outcome knowledge becomes indistinguishable from pre-outcome knowledge ("known all along"). Distinguishing pattern research (Dow/Elliott fitting history) from real-time forecasting: hindsight bias is UNAVOIDABLE in historical pattern research; only objective methods (signals from point-in-time information, objective evaluation) escape it.

### p.64 (actionable)
- [checklist/psychology] Real-time protection: falsifiable forecasts — specify at forecast time (1) outcomes that would constitute error, or (2) the evaluation procedure and when it will be applied; examples: "higher six months from now and not down more than 20% first"; "+20% before −20%"; "buy signal given — hold until sell signal" (evaluate gain/loss between signals). Few subjective forecasters comply, so feedback never arrives and overconfidence persists.
- [definition/psychology] Second-hand information bias: most knowledge is secondhand, and the narrative account is the dominant format (Gould's "story-telling primate") — much of what we know, even arithmetic, is stored in narrative form.

### p.65 (actionable)
- [principle/psychology] Good stories persuade more than objective facts because vivid, colorful, emotionally interesting tales activate pre-existing mental scripts; Russell: informal learning follows "the emotional interest of the instances, not their number"; scientists train themselves to do the opposite — discount dramatic stories and attend to objective, quantifiable facts.

### p.66 (actionable)
- [analysis/psychology] Truth-vs-tale conflict (Mencken: truth is "uncomfortable and often dull"): retellings sand off inconsistencies and amplify cohesion, robbing accounts of truth — scientific findings drift in significance with each retelling; causal narratives win jury verdicts, so plausible fallacious cause-effect stories (the 26,911-word cabbage-directive tale) survive all correction because irony and plausibility appeal.

### p.67 (actionable)
- [analysis/psychology] Elliott Wave Principle as story: price waves express a universal fractal order (8-segment waves nested from minutes to millennia) extending to shells, galaxies, civilizations and Prechter's own career, tied to Fibonacci/golden ratio; that which purports to explain everything explains nothing. Its loose rules and unlimited nested-wave postulation give the same retrofit freedom as pre-Copernican epicycles.

### p.68 (actionable)
- [principle/validation] Any sufficiently flexible model fits the past perfectly (a polynomial with one term per data point achieves perfect retrofit); a method with unlimited retrospective fit but no falsifiable future predictions is neither meaningful nor useful; self-interest also distorts storytelling, but objective evidence and repeatable procedures leave less leeway.
- [definition/psychology] Confirmation bias defined: the tendency to view new evidence as credible when it confirms prior beliefs and incredible when it contradicts them — it inhibits learning and preserves incorrect ideas.

### p.69 (actionable)
- [principle/psychology] Confirmation bias has a rational core (weighing well-supported priors was correct against cold fusion and tabloid headlines) but operates indiscriminately because people cannot tell which of their beliefs are unjustified; perception pipeline: beliefs shape expectations, expectations shape perceptions, perceptions shape conclusions — "I'll believe it when I see it" is really "I'll see it when I believe it."

### p.70 (actionable)
- [principle/psychology] Confirmation bias + chance predicts erroneous beliefs STRENGTHEN with time and familiarity: a useless method enjoys occasional chance successes that accumulate weight, so the most experienced practitioners of a flawed method are the least able to see its flaws — a vicious cycle of growing self-deception; motivational factors and Festinger's cognitive dissonance add pressure to reject dissonant evidence.
- [principle/validation] The bias also slants evidence search, and in objective TA it produces the unbounded data-mining search: keep testing altered rules until a good one appears — guaranteeing discovery of a good-looking rule and confirming the researcher's belief; past performance of a mined rule overstates future performance (the data-mining bias); mining per se is fine if the extent of the search is priced into the inference.

### p.71 (actionable)
- [figure/entry] Fig 2.12 (p.70-71): breakout failure — an upside breakout signal followed by the predicted uptrend NOT materializing. Fig 2.13 (p.71): prediction error obscured with pattern renaming — the failed breakout is relabeled a "successful bull-trap" signal, converting an error into an apparent hit.
- [exception/entry] Pattern renaming and vague endpoints are the two chief devices that hide subjective prediction errors; objective pattern definitions with pre-defined evaluation criteria forbid after-the-fact evidence fiddling.

### p.72 (actionable)
- [definition/validation] Endpoint = the future time or event that calls for a prediction to be evaluated; a forecast with no clear endpoint is effectively meaningless ("bullish for the intermediate term" gives post-prediction wiggle room), whereas "advance at least 5% before declining 5%" leaves none; objective signaling methods imply a clear endpoint — the subsequent exit signal. Science's dual personality: flexible toward testable ideas, rigidly orthodox about testing and evaluation.

### p.73 (actionable)
- [principle/psychology] Vague evidence is always taken as supportive because it is compatible with both confirmation and contradiction; weak evidence (consistent with several points of view, e.g., a chart portion readable as Elliott impulse, another pattern, or randomness) is the hallmark of subjective TA. With clearly contradictory evidence, holders apply double standards: confirming evidence need only have a "ring of plausibility," disconfirming evidence must be convincing beyond any possible doubt.

### p.74 (actionable)
- [analysis/psychology] Capital-punishment experiment: two opposing credible studies made both believer groups MORE polarized — each rated the agreeing study valid and the conflicting study flawed; dissonant evidence is not ignored but scrutinized for flaws. Gilovich's bettors: journals show more commentary devoted to losses, recast as near-wins or bad-luck near-misses, while gains are credited to acumen.

### p.75 (actionable)
- [principle/psychology] Belief can survive total discrediting of its forming evidence: subjects tricked into believing they could discriminate authentic suicide notes kept believing even after being told the feedback was fake; prediction — if Elliott, Gann or Dow returned confessing fraud, many practitioners would continue believing.
- [checklist/psychology] Subjective methods most prone to confirmation bias have three characteristics: (1) an elaborate causal explanation/compelling story of why the method works, (2) high retrofit power (ability to explain any past market behavior), (3) no ability to generate falsifiable predictions. Profile fits Elliott waves, Hurst cycles, astrology forecasting, Gann analysis.

### p.76 (actionable)
- [principle/psychology] Rationale-building cements belief: subjects asked to construct rationales for a false belief keep it even after learning of the manipulation, nearly as strongly as uninformed subjects. High retrofit power + unfalsifiability eliminates all possible contradiction: errors are blamed on misapplication, then the method is re-fit to the discordant outcome — no evidence can ever surface against it.
- [figure/validation] Fig 2.14 (p.76-77): how science eliminates bad theories — theory → prediction → prediction compared with new observation → conflict ⇒ revise or abandon; agreement ⇒ provisional acceptance.

### p.77 (actionable)
- [analysis/psychology] Perkins: the HIGHER a person's IQ, the better they construct articulate rationales and the less able they are to consider alternative explanations — intelligence amplifies belief defense; Snelson's "ideological immunity" is strongest in knowledgeable, successful adults — the smartest, most experienced subjective analysts will be least able to abandon a believed method.

### p.78 (actionable)
- [definition/validation] Illusory correlation = the false perception of a relationship between a pair of variables — the specific validity illusion afflicting subjective TA. All TA (subjective and objective) can be viewed as the search for correlations between a predictor (pattern/signal present or absent) and an outcome (predicted post-pattern move occurs or not), e.g., H&S top ⇒ downtrend.

### p.79 (actionable)
- [definition/validation] Why prone: people overweight instances that confirm the presumed correlation. For binary predictor/outcome there are four outcome types: (1) signal + outcome (correct prediction, confirmatory instance), (2) signal without outcome (false signal/false positive), (3) outcome without signal (failure to signal/false negative), (4) neither (correct non-event); types 2-3 are the errors that get under-weighted.

### p.80 (actionable)
- [figure/validation] Fig 2.15 (p.80): 2×2 contingency table — pattern/signal occurs or not × predicted outcome occurs or not, with cells for correct predictions, false signals, failures to signal; subjective TA's subjectivity precludes even obtaining the cell counts. Confirmatory instances (upper-left) are salient because they reward the analyst's initial conjecture — the conjecture itself makes confirmations noticeable (Elliott's 5-3 hunch example).

### p.81 (actionable)
- [principle/validation] Necessary vs sufficient: confirmatory instances are NECESSARY for a correlation but not SUFFICIENT — all four cell counts must be considered. Informal analysis makes two opposite errors: invisible correlations (failing to detect real relationships unless they exceed ~0.70 — far stronger than anything TA offers) and illusory correlations (perceiving nonexistent ones under prior belief or motivation).

### p.82 (actionable)
- [analysis/validation] Smedslund (1963) nurses experiment: 100 patient cards showing symptom present/absent × disease diagnosed; over 85% declared a correlation, persuaded by 37 salient confirmatory instances — yet proper analysis of all cells shows no correlation.
- [figure/validation] Fig 2.16 (p.82): Smedslund's data — cell A 37 (symptom+disease), B 17, C 33, D 13.

### p.83 (actionable)
- [rule/validation] Quick-and-dirty check of all cells: P(disease|symptom) = 37/54 ≈ 0.685 vs P(disease|no symptom) = 33/46 ≈ 0.717 — nearly equal, so the symptom predicts nothing; had there been a real correlation the proportions would differ sharply (e.g., 0.90 vs 0.40). The statistically correct detector for two binary variables is the chi-square test: do cell counts depart significantly from the counts expected under a random sprinkling?

### p.84 (actionable)
- [figure/validation] Fig 2.17 (p.84): evidence of valid correlation — altered data (47/7 vs 23/23) shown with expected counts under no-relationship (37.8/16.2/32.2/13.8); P(disease|symptom) 0.87 vs 0.50 demonstrates genuine predictive separation (false signals well below chance expectation).

### p.85 (actionable)
- [definition/psychology] Asymmetric binary variables: one value denotes absence of an attribute or nonoccurrence of an event (vs symmetric variables where both values denote presence of something); nonoccurrence/absence evidence is cognitively costly to process ("All humans are mortal" is obvious; the logically identical "All nonmortals are nonhumans" takes effort). Subjective TA propositions pair asymmetric binaries — pattern present/absent × outcome occurs/doesn't — so illusory-correlation susceptibility is maximal.

### p.86 (actionable)
- [table/entry] Table 2.1 (p.86): subjective patterns and expected outcomes — head-and-shoulders top ⇒ downtrend; completed 5th Elliott wave ⇒ corrective wave; strong uptrend then flag ⇒ continuation of uptrend; extremely bullish sentiment readings ⇒ bear market.
- [principle/validation] Hidden/missing data compounds illusory correlation: without objective pattern definitions and evaluation standards, the requisite cell counts (even the confirmatory cell) cannot be obtained, so true efficacy is unevaluable in principle; objective definitions are the only solution — until then TA "will continue to operate on the basis of magical thinking and myth."

### p.87 (actionable)
- [principle/psychology] Behaviorist account: among all reinforcement schedules, RANDOM reinforcement produces habits most resistant to extinction (pigeon randomly rewarded 60 seconds pecked 3.5 hours afterward — 210× longer); a believer in an illusory TA correlation is randomly reinforced by chance hits, so the belief is superstition-grade durable — like compulsive gambling, extremely hard to extinguish.

### p.88 (actionable)
- [analysis/psychology] Exchange-floor superstitions (the soup-stained lucky tie, the one true door, no red pen) illustrate chance-initiated, randomly reinforced habits. Chart analysis: charts are legitimate as inspiration for testable hypotheses, but until those conjectures are vigorously and objectively tested they remain suppositions, not trustworthy knowledge.

### p.89 (actionable)
- [principle/psychology] An informal search for order is sure to find it — constellations in random stars, "bunnies in the clouds" (Elder); obvious first-blush explanations (sun circles earth; prices form patterns) are not necessarily valid. Statistician Roberts: plotting price LEVELS rather than price changes gives an artificial appearance of pattern/trend, and chance behavior itself produces pattern-inviting sequences.
- [analysis/validation] Markets may indeed contain authentic predictive patterns, but visual inspection cannot discover or verify them: an analyst who cannot distinguish authentic charts from random fakes (like a jeweler fooled by costume gems) is in no position to appraise real charts.

### p.90 (actionable)
- [analysis/validation] Coin-flip random-walk charts (starting $100, ±$1 per toss) display head-and-shoulders, triangles, triple tops, trend channels; expert chartists tested by Arditti, Wharton's Siegel (top Wall Street brokers shown 4 real + 4 random charts), and Aronson (business students post-TA course) all identified real vs fake at chance levels.
- [figure/validation] Fig 2.18 (p.91): real and randomly generated stock charts — eight charts, four real (marked X), indistinguishable to expert chart readers.

### p.91 (actionable)
- [definition/validation] Valid trend = a streak of duration RARER than chance produces; the sports "hot hand" (batting slumps, shooting streaks) is a statistical illusion — fans expect random processes to alternate, when in fact random data streaks.

### p.92 (actionable)
- [principle/psychology] Skill determines each shot's outcome but the player's RECENT HIT RATE does not influence or predict the next shot. Two thought modes: intuition is automatic, perception-like, rapid, effortless; controlled thinking is reasoning-like, critical, analytic (prototype: scientific reasoning); subjective technicians rely primarily on intuition — to their detriment, since the mind is ill-suited to probabilistic judgment under uncertainty.

### p.93 (actionable)
- [principle/psychology] Heuristic judgment errs CONSISTENTLY (hence "bias") and predictably — direction of error can be known; heuristics fail in situations of uncertainty, and financial markets are highly uncertain, so intuitive judgments there are likely biased toward perceiving order where only randomness exists. Malkiel: people refuse to believe streaking patterns could come from coin tosses; Aronson rejects Malkiel's extreme market-randomness claim but accepts that we misperceive order in random data — hence visual chart inspection cannot be trusted.

### p.94 (actionable)
- [definition/psychology] Availability heuristic: judged likelihood of an event class = ease of bringing it to mind; recency and vividness inflate availability without touching true frequency, so the bias is always overestimation (post-crash flying fear). Representativeness heuristic (Tversky & Kahneman): intuitive classification by degree of match between an object's salient attributes and the class stereotype's attributes.

### p.95 (actionable)
- [analysis/psychology] Representativeness fails when an object's most NOTICEABLE features are not reliable indicators of its class — intuition keys on the obvious regardless of diagnostic relevance (the airline-passenger-terrorist example: salient profile vs statistically minuscule base rate).

### p.96 (actionable)
- [figure/psychology] Fig 2.19 (p.96): classification by number of matching attributes — object of uncertain class vs stereotypical class member; more matching attributes = higher judged probability of class membership.
- [principle/validation] The probabilistically correct classification tool is Bayes' theorem: it weighs the base rate of the class (how rare terrorists are), the base rate of the pattern (how common the features are), and the conditional probability of the features given class membership; representativeness ignores all three.

### p.97 (actionable)
- [definition/psychology] Base-rate fallacy: ignoring how rare the class is — among millions matching the 9/11 profile, only ~1 in 1,000,000 is a terrorist. The 1987-crash analysts who predicted a 1929-style deflationary depression keyed on the salient crash similarity while ignoring predictive dissimilarities; 100 years of crash data shows crashes do not reliably predict deflationary depressions. Conjunction fallacy: a proper subset cannot contain more members than its parent set, yet added salient detail raises subjective probability (Linda: 85% chose "bank teller AND feminist" over "bank teller").

### p.98 (actionable)
- [figure/psychology] Fig 2.20 (p.98): conjunction fallacy — "bank tellers who are feminists" nested inside "bank tellers"; each added descriptive detail reduces real probability but increases felt probability via stereotype matching.
- [principle/psychology] Courtroom form: "left the scene for fear of being accused" is a subset of "left the scene" and thus less probable, yet the added detail lends a ring of plausibility that sways judgment.

### p.99 (actionable)
- [principle/psychology] Representativeness is also behind a more abstract classification judgment central to subjective TA: deciding whether a data sample evidences exploitable trends/patterns or is a random hodgepodge — made automatically and unconsciously, like face recognition, never as a posed statistical question; heuristic thinking ignores features (like sample size) that matter for the judgment.

### p.100 (actionable)
- [figure/psychology] Fig 2.21 (p.100): data from a random process that appears ordered — a coin-flip price path showing plausible-looking trends and formations.
- [principle/psychology] Bottom line: "that which appears to be nonrandom is not necessarily nonrandom"; representativeness builds a FALSE stereotype of what randomness should look like, so any deviation from it is wrongly read as structure and the structure as predictive.

### p.101 (actionable)
- [figure/psychology] Fig 2.22 (p.101): intuitive stereotype of random data — a haphazard, disordered, nontrending trace; real random data rarely looks like this.
- [principle/psychology] Representativeness also assumes an effect should resemble its cause (usually true — big Earth/big gravity — but not always: the 1918 flu pandemic from a submicroscopic virus); applied to charts: a random process "should" leave random-looking data, so orderly-looking price histories are presumed nonrandom and predictable — the real issue is whether nonrandom structure can be detected visually at all.

### p.102 (actionable)
- [process/psychology] The chart believer's flawed five-step chain: (1) random data should LOOK random (formless, haphazard); (2) the stereotype holds for every sample regardless of size; (3) a small sample fails to match it; (4) therefore the data is nonrandom; (5) therefore mine it for predictive patterns. Principal flaw = step 2's sample-size blindness — a violation of the Law of Large Numbers ("the crime of small numbers"/sample-size neglect), earning membership in the Fools of Randomness club.

### p.103 (actionable)
- [principle/validation] Law of Large Numbers (Law of Averages): only samples of large size reliably reflect the generating process — larger samples warrant proportionally more confidence; small samples can manifest characteristics wildly unlike their process, which is why small chart segments show "authentic-looking" patterns and no reliable random/nonrandom verdict is possible from them.
- [figure/validation] Fig 2.23 (p.103): data presumed amenable to prediction because it does not match the intuitive stereotype of randomness — branch between random and nonrandom generating process.

### p.104 (actionable)
- [figure/validation] Fig 2.24 (p.104): the illusion of trends and patterns in small samples — small samples of one random process rendered as an illusory uptrend, illusory H&S pattern, illusory downtrend. Fig 2.25 (p.104): if small parts of a chart look orderly, the whole chart acquires a nonrandom look.
- [analysis/validation] Coin-toss magnitudes: in 100,000 tosses the heads proportion stays within ~0.497-0.503; in 10 tosses 0.30 or 0.70 happens easily — sample size alone governs how far chance may stray from the 0.50 expectation.

### p.105 (actionable)
- [principle/psychology] Random sequences alternate LESS and streak LONGER than intuition expects — HTHTHT and HHHHHH are exactly equally probable; random streaks manufacture "hot hands." Two mirrored illusions, chosen by prior belief: the clustering illusion (believer in nonrandom trends sees momentum in a chance cluster) and the gambler's fallacy (believer in randomness expects a reversal after a streak — a tail "due" after heads).

### p.106 (actionable)
- [analysis/psychology] Both illusions get "confirmed" on truly random data because random walks have no memory — prior outcomes have no effect on subsequent events. Spatial clustering illusions: Londoners read V-1/V-2 impact maps as deliberately patterned (spy theories) though formal analysis showed randomness; California cancer-cluster hysteria — with 5,000 census tracts and 80 environmental cancers, some extreme tracts are guaranteed by chance.

### p.107 (actionable)
- [principle/psychology] Chapter verdict: people cannot reliably tell random from nonrandom data, and the mind is both predisposed to perceive order and adept at inventing stories explaining it — so TA's pioneers finding patterns and inventing theories was inevitable. Methods more rigorous than visual inspection and intuition are required to find whatever exploitable order exists; the antidote to illusory knowledge is the scientific method.

### p.108 (actionable)
- [definition/validation] TA's central problem is erroneous knowledge — dogma and myth founded on faith and anecdote, "practiced without discipline." The scientific method (Shermer): "a set of methods designed to describe and interpret observed or inferred phenomena... aimed at building a testable body of knowledge open to rejection or confirmation" — a specific way of analyzing information to test claims, NOT a cookbook that automates discovery.

### p.109 (actionable)
- [analysis/psychology] The scientific method (invented ~1550-1700) is the West's most valuable knowledge-export and unsurpassed at separating fact from falsehood; quants and some of the most successful hedge funds already practice scientific TA; traditional-practitioner resistance is expected and historically doomed — astrologers, alchemists, witch doctors still practice but are no longer taken seriously.

### p.110 (actionable)
- [analysis/psychology] Greek legacy mixed: Aristotle's invention of formal logic endures, but his theories were deduced from metaphysical first principles and facts were bent to conserve the theory — the opposite of modern science; his empirical inferences were biased by dogma and inadequate evidence. TA parallels: the teachings of Dow, Schabacker, Elliott, Gann were transmitted unquestioned and untested — no more room for dogma in TA than in science.

### p.111 (actionable)
- [figure/validation] Fig 3.1 (p.111): prediction versus observation — cannonball/catapult arcs as actually observed vs the straight-drop path predicted by Aristotelian physics; comparing prediction with observation is the seed of the scientific method.
- [analysis/psychology] Epicycles were ad hoc fixes stacked on a wrong geocentric theory, turning it into an unwieldy monstrosity; Galileo's telescope (Jupiter's moons) contradicted orthodoxy and earned house arrest — authority resisting falsification.

### p.112 (actionable)
- [principle/validation] Faith in objective reality: science assumes an observer-independent external reality — unprovable by experiment or logic, but adopted for the principle of simplicity (Occam's Razor): among equally-fitting theories accept the one with fewest assumptions; Copernicus beat epicycles the same way. Applied to markets: if a price segment fits either a random walk (few assumptions) or an Elliott wave count (waves-in-waves, Fibonacci, golden ratios), prefer the random walk unless EWP predicts more accurately.

### p.113 (actionable)
- [principle/validation] Objective observations can be shared and confirmed by other observers; subjective thoughts/feelings cannot — and that flaw alone disqualifies subjective TA as legitimate knowledge. Einstein: "all our science, measured against reality, is primitive and childlike — and yet it is the most precious thing we have"; scientific knowledge differs from common-sense, faith-, authority-, and intuition-based wisdom.

### p.114 (actionable)
- [principle/validation] Scientific knowledge is objective (confined to facts of the world-out-there), public (shared and verified by as many qualified people as possible), and empirical/observation-based — distinct from mathematical/logical propositions derived from axioms (Pythagorean theorem needs no triangles surveyed). It is QUANTITATIVE: wherever mankind could measure, it made progress; statistics — science's power tool — requires numbers; "if you cannot describe what you are doing in mathematical terms, you are not doing science."

### p.115 (actionable)
- [definition/validation] Science's purpose: predictive rules (scientific laws — "event A tends to predict event B," without why) and explanatory theories (why B follows A; behavioral finance may supply TA's missing theories, Ch 7). Laws/theories are valued by generality (a rule effective on all markets/time frames outranks one that works only on hourly copper) and consistency (70% success beats 52%).
- [definition/validation] The most important scientific law type is the functional relationship Y = ƒ(Xi): known predictor values → unknown (typically future) dependent variable. Functional relationships can be deduced from theories or estimated from data by function fitting (regression); TA is currently limited to the latter because TA theories are only now being formulated.

### p.116 (actionable)
- [principle/validation] Science grounds conclusions in logic + evidence, thereby avoiding the two great informal-reasoning fallacies: appeal to authority and appeal to tradition — popular TA is justified on precisely these grounds, with modern authorities quoting earlier authorities back to intuitive originals; the two fallacies are mutually reinforcing.
- [principle/validation] First rule of logic = consistency, via two laws: the Law of the Excluded Middle (a thing either possesses or lacks an attribute — true or false, no middle; only valid for genuinely binary situations) and the Law of Noncontradiction (a thing cannot both be and not be at the same time; arguments allowing their conclusion to be both true and untrue are self-contradictory).

### p.117 (actionable)
- [principle/validation] Method of indirect proof (proof by contradiction) = the logical basis of the scientific method: back-test evidence cannot PROVE a rule has predictive power, but it can DISPROVE the assertion that the rule lacks predictive power — which by noncontradiction indirectly proves it does have it.
- [definition/validation] Proposition = declarative statement with truth value (only propositions may be affirmed or denied); argument = a group of propositions in which a conclusion is claimed to follow logically from the premises.

### p.118 (actionable)
- [definition/validation] Categorical syllogism: two premises + conclusion dealing with category relations (All humans are mortal; Socrates is a human; ∴ Socrates is mortal). Deduction delivers certainty IF AND ONLY IF premises are true AND the form is valid; a valid argument is one whose conclusion must be true if its premises are true — impossible to have true premises with a false conclusion.

### p.119 (actionable)
- [definition/validation] Truth vs validity: truth/falsity are properties of individual propositions (conformity to fact); validity is a property of argument FORM — logical linkage, with no reference to factual truth; an argument can be perfectly valid with false propositions (All humans are immortal; Socrates is a human; ∴ Socrates is immortal).
- [figure/validation] Fig 3.2 (p.119): Euler circles — category subset containment (sports cars circle inside cars circle) demonstrating validity without factual content.

### p.120 (actionable)
- [figure/validation] Fig 3.3 (p.120): valid vs invalid categorical syllogisms — Argument 1 (All A's are B's; X is an A; ∴ X is a B) compels its conclusion; Argument 2 (…; X is a B; ∴ X is an A) does not, because X may sit inside B but outside A.
- [definition/validation] Conditional syllogism = the logical basis of scientific argument and knowledge discovery: If (antecedent clause), then (consequent clause); the second premise affirms or denies one clause and the conclusion disposes of the other.

### p.121 (actionable)
- [definition/validation] Conditional proposition examples: "If it is a dog, then it has four legs"; the TA form: "If the TA rule has predictive power, then its back-tested rate of return will exceed zero" — the goal is establishing the truth of the antecedent, and the route to it is indirect.

### p.122 (actionable)
- [rule/validation] Two VALID forms of the conditional syllogism: affirming the antecedent (If A then B; A; ∴ B) and denying the consequent (If A then B; not-B; ∴ not-A) — in both, the conclusion is logically compelled when premises are true.

### p.123 (actionable)
- [rule/validation] Denying the consequent is the engine of science: the hypothesis plays the antecedent, the predicted observation the consequent; when observation contradicts prediction, the hypothesis is validly deduced false. Two INVALID forms preview: affirming the consequent and denying the antecedent — people commit both systematically in informal reasoning.

### p.124 (actionable)
- [principle/validation] Affirming the consequent is TA's signature fallacy: "If TA rule X has predictive power, then it should produce profits in a back test; the back test was profitable; ∴ the rule has predictive power" — invalid, because luck is equally consistent with the evidence. Therefore empirical evidence can never prove a hypothesis true; Popper: science must rest on denial (falsification) of the consequent, a valid form.

### p.125 (actionable)
- [principle/validation] Deduction's weakness: it can never reveal new world-knowledge — only truths already implicit in its premises (which may be far from obvious: Fermat's Last Theorem hinted 1665, proven 1994 by Wiles/Taylor).
- [figure/validation] Fig 3.4 (p.125): conditional syllogisms, general form — valid quadrant (affirm antecedent / deny consequent) vs invalid quadrant (deny antecedent / affirm consequent). Fig 3.5 (p.126): same in dog/four-legs example form.

### p.126 (actionable)
- [definition/validation] Induction = the logic of discovery: it reaches beyond its premises toward unobserved instances, buying new knowledge at the price of inherent uncertainty — conclusions only probably true, binding probability to induction from the start; it leaps from limited observed instances to unlimited similar unobserved ones (inductive generalization).

### p.127 (actionable)
- [definition/validation] Universal generalizations ("All X's are Y's"; 100% of X's have attribute Y) vs nonuniversal/probabilistic generalizations ("P percent of X's are Y's"; X's have attribute Y with probability P) — the latter convey genuinely useful knowledge (bulldogs vs poodles temperament); Aristotle's scientific defeat was partly his fixation on universal deductive certainty, blinding him to inherently probabilistic regularities.

### p.128 (actionable)
- [rule/validation] Induction by enumeration: 1,000 rule-X buy signals with 700 followed by a higher market in 10 days ⇒ 0.7 probability of a higher market after future signals. Argument strength scales with evidence QUANTITY (10 instances instead of 1,000 = at least 10× the uncertainty) and QUALITY: the controlled experiment is the gold standard but TA permits no controlled experiments, so systematic error (data-mining bias) and sample representativeness matter — a long/neutral rule back-tested only in rising markets says nothing about bear performance.
- [principle/validation] Evidence must be representative of future observation conditions, or the generalization misleads even with no predictive power (position bias again).

### p.129 (actionable)
- [definition/validation] Hasty generalization = the most common fallacy of induction: an inference drawn from too little evidence or evidence of poor quality; rule studies citing a small number of successful signals as proof of predictive power are its TA form.

### p.130 (actionable)
- [analysis/psychology] Philosophy of science explains how/why science works — what separates scientific from pseudoscientific propositions and how knowledge is produced and validated. Bacon: founder of empiricism — nature "an open book that could not possibly be misread by an unprejudiced mind"; observation + induction (Novum Organum) as the route to conclusive confirmation/falsification; revolt against the Greek metaphysical worldview (Plato's Forms).

### p.131 (actionable)
- [analysis/validation] Empiricism's two cracks: it rests on the unobservable, faith-based assumption that nature is uniform across all time and space, and it cannot reach unobservables — atomic structure, gravity, fields are human inventions that explain and predict rather than observable realities. Bacon's durable contributions: the idea of experiment and making room for doubt via discordant observations. Descartes: doubt everything except the doubter, build knowledge purely by deduction; his lasting gifts were skepticism and analytic geometry (enabling Newton's calculus).

### p.132 (actionable)
- [principle/validation] Hume's problem: induction has no logical warrant — perceived cause-effect is a habit of mind, and NO rule of induction can specify when evidence suffices without requiring a prior inductive justification of itself (infinite regress, a logical absurdity); the probabilistic retreat also fails because any finite count divided by the infinite future instances is zero. Paradox: a logically flawed method yet stunning scientific success.

### p.133 (actionable)
- [principle/validation] Whewell (1840, History and Philosophy of Inductive Sciences) resolved the paradox: discovery begins with a "happy guess" — an inductive leap to a hypothesis ("X predicts Y"; "X brings about Y") born of prior experience and insight — after which DEDUCTION takes over: a prediction is deduced from the hypothesis and compared with observations whose outcomes are not yet known.

### p.134 (actionable)
- [rule/validation] Hypothesis-testing template: IF X predicts Y, THEN future instances of X will be followed by Y; IF X causes Y, THEN removing X should eliminate Y. Test observations must have UNKNOWN outcomes — not necessarily future events (historical sciences like geology qualify); confirmed predictions give only tentative confirmation (affirming the consequent is invalid); contradicted predictions falsify validly (denying the consequent).

### p.135 (actionable)
- [principle/validation] Popper (Logic of Scientific Discovery; Conjectures and Refutations): scientific inquiry cannot prove hypotheses true — it can only identify false ones, using observed evidence combined with the valid deductive form falsification-of-the-consequent. (Whewell's "unteachable inventive talent" for the happy guess echoed in Aronson's composer anecdote: 99% discipline surfacing the 1% talent for knowing which musical conjectures are melodies.)

### p.136 (actionable)
- [principle/validation] Popper vs logical positivism (Vienna Circle): observations cannot VERIFY hypotheses because infinitely many hypotheses are consistent with any data set (the missing shoe: disorganized housekeeper vs one-legged burglar); attempts to verify commit affirming-the-consequent; only DISCONFIRMING evidence validly deduces falsehood (finding the shoe kills the one-legged-thief hypothesis) — science is a baloney detector, not a truth detector.

### p.137 (actionable)
- [principle/validation] The asymmetry: confirmatory evidence is a NECESSARY but not sufficient condition of a hypothesis's truth; absence of necessary evidence IS sufficient for falsity (four legs necessary for dogdom; no four legs falsifies). Black swan (Mill): no quantity of white swans proves "all swans are white"; one nonwhite swan falsifies it — the general hypothesis-test argument form Popper specified.

### p.138 (actionable)
- [principle/validation] Scientific knowledge is provisional and cumulative: accepted theories are permanent targets for empirical challenge; replacement is usually for incompleteness rather than falsity — Einstein's relativity subsumed Newton within a wider domain; science is the only intellectual discipline in which newer is reliably better (vs art, music, philosophy). Implication: science restricts itself to testable statements — propositions that generate predictions about yet-to-be-made observations.

### p.139 (actionable)
- [definition/validation] "Prediction" in hypothesis testing = an observation whose outcome is not yet known — not necessarily a future event; e.g., plate tectonics predicts what an investigation of a geologic formation would find tomorrow; EMH predicts that if a TA rule were back tested, its risk-adjusted profits would not exceed the market index's. Comparing prediction with observation, and deciding agreement/disagreement, is what statistical analysis is about; observations with known outcomes cannot test anything (post-hoc explanations are always available).
- [definition/validation] Demarcation problem solved by Popper: science = falsifiable (meaningful) propositions; unfalsifiable propositions are meaningless — they say nothing specific, and falsifiability tracks information content.

### p.140 (actionable)
- [principle/validation] Unfalsifiable claims hide their emptiness behind vagueness: the astrologer's "tall dark stranger" and the infomercial's "improve your golf game" invite confirmatory anecdotes while blocking objective refutation ("improve" — measured how, when?); a claim that allows all possible outcomes ("cloudy or sunny, wet or dry...") carries zero information.

### p.141 (actionable)
- [rule/validation] The meaningful version invites its own execution: "copper bracelet increases drive length by 25 yards" — test protocol: 100 drives without bracelet, then alternating 10 days with/without; if bracelet-day drives aren't ≥25 yards better, the claim is refuted.
- [exception/validation] Popper's limits: real hypotheses rest on auxiliary hypotheses, so a falsified prediction doesn't cleanly indict the main hypothesis (Uranus's aberrant orbit indicted the seven-planets assumption, not Newton — Neptune discovered; later a true failure did indict Newton); and because scientific hypotheses are often probabilistic, no single contradicting observation proves falsity — statistics quantifies the probability of wrongly rejecting.

### p.142 (actionable)
- [definition/validation] Information content and falsifiability come in degrees: a BOLD conjecture makes many precise, narrow-ranged predictions (a rule claiming profitability on any instrument in any time frame is falsified by one unprofitable market/time frame); a TIMID hypothesis makes few or vague claims (marginally profitable on S&P futures weekly bars only — nearly unfalsifiable). EWP looks bold ("all price movement, all markets, all time scales") but is timid to the point of meaninglessness: zero falsifiable predictions of future motion. EMH comes in three flavors, descending in boldness.

### p.143 (actionable)
- [definition/validation] EMH strong: markets efficient even to private inside information — predicts all strategies (including insider tips) fail to earn excess returns; practically untestable since private information can never be confirmed. EMH semistrong: efficient to public information — falsifiable by any market-beating returns from fundamental (P/E, book value) or technical (relative strength, volume turnover) strategies. EMH weak: efficient only to past price/volume/technical data — denies TA alone; smallest, hardest-to-hit target, so its falsification would produce the biggest surprise and knowledge gain.

### p.144 (actionable)
- [principle/validation] Knowledge economics: the gain from FALSIFYING a hypothesis is inversely related to its information content (falsifying timid claims surprises and teaches most); the gain from CONFIRMING is directly related. The most timid possible hypothesis — "nothing new has been discovered; current knowledge is all there is" — is the NULL HYPOTHESIS, the mandatory starting assumption for any claimed discovery (new vaccine, antigravity, or a TA rule with predictive power); falsifying it yields the largest knowledge jump (Salk's vaccine beat the placebo). By the Law of the Excluded Middle there is no middle ground: falsify the timid null and the bold alternative stands indirectly proven.

### p.145 (actionable)
- [process/validation] Proper responses to dissonant evidence: (1) retain the hypothesis by predicting NEW previously-unknown facts that both confirm and explain why the conflict is no longer a conflict, or (2) discard it for a new hypothesis that explains everything the old one did plus the discordant observations; either way, do whatever advances knowledge most. Improper response: explain away discordance, reducing the hypothesis's information content and falsifiability — moving knowledge backward; the scientific community polices this.

### p.146 (actionable)
- [analysis/validation] Adams & Leverrier's Neptune (1846) = the kosher save: instead of junking Newton's laws over Uranus's deviant orbit, they predicted an eighth planet and the exact sky position where it would be visible — an audacious, falsifiable, confirmed prediction. Newton eventually WAS falsified by more precise observations and properly replaced by Einstein's more general theory (1921): "longevity and seniority mean nothing; predictive accuracy and explanatory power are everything."

### p.147 (actionable)
- [exception/validation] The improper response in finance: when studies showed TA strategies earning risk-adjusted excess returns, EMH defenders invented risk factors AFTER the fact, recasting excess returns as compensation for strategy-specific risk — unscientific because a kosher save requires the risk factor to be defined and its consequences predicted BEFORE the test; post-hoc risk factors rendered EMH unfalsifiable and drained it of information content.

### p.148 (actionable)
- [definition/validation] Ad-hoc hypothesis = an explanation invented after the fact specifically to save a theory from falsification; precedent: low P/B and low P/E were rebranded as risk factors only after studies showed excess returns from them (circular reasoning). Popper's name for the save-the-theory-at-any-cost behavior: falsification immunization. Behavioral finance took the high road: testable hypotheses explaining TA profitability via investors' cognitive biases — ironically, subjective TA's illusory validity and objective TA's real profits may both stem from cognitive foibles.

### p.149 (actionable)
- [process/validation] The scientific attitude: openness during the proposal phase, skepticism during the refutation phase — a "quasi-schizoid" tension between speculative curiosity and hard-nosed disbelief that yields only to persuasive evidence; plus a second skepticism directed at the mind itself (awareness of hasty generalization). The hypothetico-deductive method, commonly described in five stages — observation, hypothesis, prediction, verification, conclusion — in real work has stages that merge, blur and reorder; it is a lens, not a rigid recipe. (Some deny any "scientific method" exists beyond doing one's damnedest with one's mind, no holds barred.)

### p.150 (actionable)
- [process/validation] Five stages unpacked: (1) Observation — notice a possible pattern; (2) Hypothesis — inductive leap that the pattern is real (law) plus possibly why (theory); (3) Prediction — deduce a conditional proposition whose consequent specifies which future observations confirm and which conflict; (4) Verification — new observations via controlled experiment or observational study; (5) Conclusion — statistical inference (confidence intervals, hypothesis tests). TA example begins: index rising above its 200-day MA tends to precede months of appreciation → hypothesis 200-H (upward penetrations produce profitable longs over three months).

### p.151 (actionable)
- [rule/validation] The logical trick at the core of statistical hypothesis testing: testing 200-H directly can only falsify it (a profitable back test cannot prove it — affirming the consequent), so formulate the NULL (Null-200: upward penetrations do NOT generate profits) whose conditional predicts an unprofitable test; a profitable test falsifies the null, and by the Law of the Excluded Middle (either 200-H or Null-200, no other option) 200-H is indirectly established.

### p.152 (actionable)
- [principle/validation] Observed evidence is never taken at face value: the obvious implication may not be the true one; per Occam's preference for simpler explanations, an extraordinarily profitable back test must first have mundane explanations REJECTED — good luck due to sampling error (Chs 4-5) and systematic error due to data-mining bias (Ch 6) — before a significant TA discovery is credited (UFO sightings analogy: ball lightning and weather balloons get disqualified first).

### p.153 (actionable)
- [checklist/validation] Key aspects of the scientific method, summarized: no volume of evidence can conclusively prove a hypothesis; evidence + falsification-of-the-consequent disproves with specified probability; science is restricted to testable hypotheses (predictable yet-unmade observations); hypotheses that only explain the past are unscientific; agreement = tentative confirmation only; disagreement = false/incomplete; all accepted knowledge is provisional; knowledge is cumulative — science is the only discipline where newer is better; infinitely many hypotheses (Elliott, Gann, chart patterns) explain any past data and are empirically equal — only testable predictions displaying genuine predictive power earn retention in TA's body of knowledge.

### p.154 (actionable)
- [principle/validation] If TA adopted the scientific method: subjective TA would be eliminated — by transformation into objective methods or by abandonment (Gann lines, subjective divergences, trend channels may embody valid market behavior, but in subjective form we are denied that knowledge); objectification is non-trivial but demonstrably possible (C&O's H&S example follows).
- [rule/psychology] For subjectivists who remain: issue ONLY falsifiable forecasts — informative means the forecast states which outcomes would show it wrong; most current market calls ("I am bullish") are meaningless because no outcome or timing is precluded; "the market will either go up an infinite percentage, down 100 percent, or something in between" is transparently unfalsifiable.

### p.155 (actionable)
- [checklist/psychology] Three upgrades that make subjective market calls meaningful: (1) define the future evaluation date; (2) define the maximum adverse movement allowed before declaring the prediction wrong; (3) predict a specified favorable magnitude before a specified adverse one (e.g., +10% before −5%); real-time transaction recommendations also build meaningful track records. Interrogation kit for suspected meaningless predictions: "How much adverse movement would make you admit this forecast is mistaken?" / "What outcomes are precluded?" / "When and under what conditions can it be evaluated?"
- [exception/psychology] Remaining limitation: even a meaningful subjective track record can't prove a repeatable procedure, because expert subjective judgment is randomly inconsistent (fatigue, boredom) — the same market data at different times may produce different forecasts.

### p.156 (actionable)
- [analysis/psychology] Kuhn (Structure of Scientific Revolutions): sciences evolve through paradigms — worldviews that confine practitioners' questions; TA is indoctrinated in the subjective, intuitive paradigm of Dow, Gann, Schabacker, Elliott, Edwards & Magee (the CMT exam exemplifies it); an evidence-based shift would challenge most inherited doctrine as meaningless or statistically unsupported, though some objectified methods will survive testing.
- [exception/psychology] Fairness clause: nascent, prescientific ideas (e.g., socionomics, which cannot yet make testable predictions until social mood is quantified) should not be cut off by the falsifiability criterion — many great theories began half-baked.

### p.157 (actionable)
- [figure/validation] Fig 3.6 (p.157): subjective patterns — no definitive exclusion rules: H&S dissolves into "?" zones blending with double bottoms and everything else. Fig 3.7 (p.158): objective patterns — definitive exclusion rules carving clean "H&S / not-H&S" and "DB / not-DB" subsets.
- [process/entry] Objectification = defining the pattern as a clear SUBSET of all possible TA price patterns; without objective rules deciding what qualifies and what does not, a pattern's profitability/predictive power is impossible to evaluate; Chang & Osler's (C&O) head-and-shoulders is the worked example.

### p.158 (actionable)
- [definition/entry] C&O pattern anatomy: five pivot (price reversal) points A-E defining three peaks and two troughs; the head (C) must exceed both shoulders (A, E) — the one rule all eight consulted TA texts agree on; disputed auxiliaries (Adam's apple, double chin, cowlick) were excluded because manuals disagreed. Fractal scaling means peaks/troughs exist at many oscillation scales — the analyst must filter to one scale, easy retrospectively, hard in real time.
- [figure/entry] Fig 3.8 (p.158): head and shoulders — pivots A-E, prior peak/trough, neckline with sell signal at neckline cross.

### p.159 (actionable)
- [parameter/entry] Zigzag (Alexander) filter / Merrill's filtered waves: a trough is identified only after prices rise more than a threshold percentage off a recent low; a peak after prices fall more than the threshold off a recent high — identification always lags the actual turn by the time the threshold move takes. C&O ran 10 filters per instrument to capture multiple pattern scales, with thresholds = V × k for k ∈ {1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0}, where V = standard deviation of daily percentage price changes over the most recent 100 trading days — volatility scaling makes the definition portable across instruments; chartists visually confirmed the filter set was reasonable.

### p.160 (actionable)
- [rule/entry] Basic qualifying rules: the head must be higher than both shoulders; the instrument must be in an uptrend before the pattern (left shoulder A above the prior peak PP; left trough B above the prior trough PT). Vertical symmetry rules use midpoint X of segment AB and midpoint Y of segment DE: A > Y, E > X, B < Y, D < X — excluding patterns whose necklines slope too steeply.
- [figure/entry] Fig 3.9 (p.160): good vertical symmetry — pivots A-E with X/Y midpoints and the four inequalities annotated.

### p.161 (actionable)
- [figure/entry] Fig 3.10 (p.161): poor vertical symmetry — neckline slope too steep; the shoulder/trough inequality constraints are violated, so the pattern is excluded.

### p.162 (actionable)
- [parameter/entry] Horizontal symmetry rule: the head must be roughly equidistant from the two shoulder peaks — distance head-to-one-shoulder ≤ 2.5 × distance head-to-other (D1 < 2.5·D2 AND D2 < 2.5·D1); nothing magical about 2.5, "other than it seemed reasonable."
- [figure/entry] Fig 3.11 (p.162): poor vertical symmetry variant (neckline slope too steep, second case); Fig 3.12 (p.162): good horizontal symmetry with D1/D2 annotation; Fig 3.13 (p.163): poor horizontal symmetry — right shoulder stretched too far (D2 > 2.5·D1).

### p.163 (actionable)
- [rule/entry] Pattern-completion rule (maximum time to neckline penetration): once the right shoulder E forms, the time from E to neckline penetration must NOT exceed the temporal distance separating the two shoulders (D4 < D3) — defined in the pattern's internal proportions, so it applies at every scale/time frame.

### p.164 (actionable)
- [rule/operations] Look-ahead bias specific to zigzag-defined patterns: if the zigzag threshold exceeds the right-shoulder-to-neckline percentage distance, prices can cross the neckline BEFORE the right shoulder is confirmable (right shoulder 4% above neckline vs 10% filter) — assuming a short entry there leaks future information; C&O assumed entry only after E was objectively identified by the filter — worse fills in some cases, but an unencumbered back test.
- [figure/entry] Fig 3.14 (p.164): pattern-completion rule satisfied (D4 < D3); Fig 3.15 (p.164): not satisfied (D4 > D3).

### p.165 (actionable)
- [analysis/entry] Sanity check: chartists agreed the algorithm's identified patterns conformed to subjective H&S criteria — yet the results: the pattern "hailed as a cornerstone of charting is a bust." Worthless on stocks; on currencies profitable in only 2 of 6 markets, and the complicated H&S algorithm was far outperformed by a much simpler objective zigzag-filter signal; combining H&S with the zigzag rule as confirming or disconfirming signal added no value in either direction.

### p.166 (actionable)
- [analysis/validation] Stock back-test details: 100 randomly selected equities, July 1962-December 1993, ≈1 signal per stock per year (>3,100 signals); benchmark = same algorithm run on pseudo-price histories built from the stocks' actual daily price changes randomly reordered — identical statistical profile, zero temporal structure, and H&S patterns still emerged (confirming Roberts). Real-chart H&S signals lost ≈0.25% over a 10-day hold vs ≈0.03% loss on pseudo-data — WORSE than random; C&O called H&S traders "noise traders." Lo et al. (kernel regression objectification) also failed to unseat the null; Bulkowski's profitable finding lacks an objective back-testable definition and market-trend adjustment — subjective TA.

### p.167 (actionable)
- [definition/validation] Four subsets of TA: (1) subjective TA (not reducible to a back-testable algorithm); (2) objective TA with statistical significance unknown (just needs Chs 4-6 applied); (3) objective TA comprehensively tested and found valueless standalone or combined ("useless TA" — likely the majority, as in all science where most ideas fail and failures go unreported); (4) objective TA with statistically (better: economically) significant results ("useful TA"). What matters is having a procedure for getting rid of methods that do not work.
- [figure/validation] Fig 3.16 (p.167): Subsets of Technical Analysis — decision tree: testable? → rigorous evaluation? → statistically significant? sorting subjective / objective-value-unknown / objective-no-value / EBTA.

### p.168 (actionable)
- [definition/validation] EBTA = subsets (3) + (4): objective TA that has been back tested AND subjected to statistical analysis. Given market complexity and randomness, most useful rules will add value in COMBINATION with other rules (complex rules) rather than stand-alone.

### p.169 (actionable)
- [principle/validation] Statistics = the science of data; needed exactly when data's implications are uncertain (the poisoned-well case needs none); identifying TA methods with genuine predictive power is highly uncertain because even potent rules vary widely across data sets — statistical analysis is the only practical discriminator.
- [principle/validation] Whether acknowledged or not, the essence of TA IS statistical inference: generalize from historical data (patterns, rules) and extrapolate to the future — extrapolation is inherently uncertain and uncomfortable; the choice is to pretend otherwise or to quantify the uncertainty and decide anyway (Russell: uncertainty "must be endured if we wish to live without the support of comforting fairy tales").

### p.170 (actionable)
- [principle/psychology] Stance toward statistics: neither indiscriminate trust nor indiscriminate distrust — "an open-minded skepticism" that can interpret data skillfully; statisticians are derided because "we deride what we do not understand." Preview of the statistical frame: start by assuming every TA rule lacks predictive power and every profitable back test was luck (favorable accidental correspondence of signals to subsequent trends in the tested sample) — the null hypothesis — then let evidence attack it.

### p.171 (actionable)
- [definition/validation] Refuting the null requires a back-tested return too high to attribute to luck. A zero-skill rule's expected return is zero on detrended data, but in any small sample chance deviations from zero can be large (coin-flip analogy); the probability density function specifies the probability of every possible positive or negative chance deviation — centered at zero because the null asserts expected return zero.
- [figure/validation] Fig 4.1 (p.171): probability density of chance performance — the range of possible performance for a useless TA rule, bell centered at 0.

### p.172 (actionable)
- [figure/validation] Fig 4.2 (p.172): probability of chance performance for a useless rule — observed return sits well inside the chance range; the fractional density area at-or-beyond it is large, so a large probability exists that this performance was luck — no justification for rejecting the null; conservative verdict: no predictive power.

### p.173 (actionable)
- [figure/validation] Fig 4.3 (p.173): probability of chance performance for a good rule — observed return lies in the extreme right tail; the area at-or-beyond it (the probability of a return this high or higher under the null) is small, refuting the null.
- [principle/validation] Crucial caveat: this probability says NOTHING about the probability that the null or alternative hypothesis is true — it is the probability of the EVIDENCE given the null, not of the hypothesis given the evidence; highly improbable evidence under the null merely permits the inference that the null is false.

### p.174 (actionable)
- [principle/validation] Logic recap in statistical dress: "profitable back test, therefore predictive power" commits affirming-the-consequent (four-legs ≠ dog); "back test far above zero, therefore the expected-return-is-zero claim is likely false" uses denial-of-the-consequent — valid, though in stochastic science one never conclusively falsifies; instead, evidence that would be highly improbable under a hypothesis grounds a challenge to it.

### p.175 (actionable)
- [parameter/validation] Significance convention: scientists reject a hypothesis only when observed performance has probability 0.05 or less of occurrence under the true-null assumption — this is the statistical significance of the observation. Data mining (testing many rules and keeping the best) raises the chance of a lucky performer, so the rejection threshold must be set higher, perhaps much higher, to compensate.
- [figure/validation] Fig 4.4 (p.175): great performance in a single-rule back test is only mediocre when 1,000 rules are tested — the single-rule density makes the champion look significant; the best-of-1,000 density shows it does not.

### p.176 (actionable)
- [principle/validation] Best-of-1,000 verdict: judged against the wrong (single-rule) density the mined champion appears significant; judged with the correct data-mining-aware density it does not — no warrant for concluding predictive power or positive expected return. Tools limit discovery (astronomy's telescope gave 10× the eye's resolving power): TA must replace informal data analysis — which drowns valid patterns in noise while blooming with illusory ones — with rigorous statistical analysis (well-defined procedures for collection, analysis, interpretation of data).

## Recall audit
1. (p.23) Programmability criterion: a TA method is objective iff it can be coded into a program that outputs unambiguous long/short/neutral positions; everything else is subjective by default. — checked vs notes: match.
2. (p.33) Expected return of a zero-skill rule: ER = [p(L)×ADC] − [p(S)×ADC]; on S&P 1976-2004 (+0.035%/day, +9.21897%/yr) a 90%-long rule earns ≈7.31%/yr and a 60%-long rule ≈1.78%/yr with zero predictive power. — checked vs notes: match.
3. (p.35) Detrending fix: subtract the average daily change from each day's change and compute rule returns on the detrended series only; signals still generate from raw prices; on zero-trend data every zero-skill rule earns 0 regardless of position bias; equivalence to bias-matched benchmarking proved in Appendix. — checked vs notes: match.
4. (p.36-37) Look-ahead bias: close-derived signals must fill at next day's open; daily return = Pos0 × log(O+2/O+1), detrended minus ALR; lagged/revised series (mutual-fund cash, two-week delay) must be lagged. — checked vs notes: match.
5. (p.53) Calibration conditions that eliminate overconfidence (meteorologists, horse-race handicappers): similar problems faced daily, explicit falsifiable probabilistic predictions, swift precise feedback — subjective TA satisfies none. — checked vs notes: match.
6. (p.82-83) Smedslund (1963) nurses: 100 patient cards; >85% called the symptom-disease pair correlated from 37 confirmatory hits; correct all-cell ratios 37/54 ≈ 0.685 vs 33/46 ≈ 0.717 show no correlation; chi-square is the formal detector. — checked vs notes: match.
7. (p.122-124) Conditional syllogisms: valid = affirming the antecedent and denying the consequent; invalid = affirming the consequent (profitable back test ⇒ predictive power) and denying the antecedent. — checked vs notes: match.
8. (p.144, 175) Null hypothesis = the most timid claim ("no new discovery"), assumed first, biggest knowledge gain when falsified (Salk); rejection convention = observed performance with ≤0.05 probability under the null, threshold raised for mined best-of-N searches. — checked vs notes: match.
9. (p.158-163) C&O objectified H&S: five pivots A-E (head above both shoulders, uptrend precondition, left shoulder > prior peak); 10 zigzag filters per instrument with threshold = V×k, k ∈ {1.5…6.0}, V = stdev of daily % changes over 100 days; vertical symmetry A>Y, E>X, B<Y, D<X; horizontal D1<2.5·D2 and D2<2.5·D1; completion deadline D4<D3. — checked vs notes: match (one memory slip fixed: coefficient list initially recalled as ending at 5.5; digest shows 6.0).
10. (p.165-166) H&S verdict: bust on stocks (real-chart signals ≈ −0.25% per 10-day hold vs ≈ −0.03% loss on pseudo-price histories; >3,100 signals across 100 stocks, Jul 1962-Dec 1993), modest on currencies (profitable in 2 of 6), and the pattern algorithm underperforms the bare zigzag rule with no confirmatory value added. — checked vs notes: match.

Diff summary: two memory slips caught and corrected during the audit — (a) C&O zigzag coefficient list recalled as {1.5…5.5}, digest shows {1.5, 2.0, …, 6.0}; (b) nurse-study ratios recalled as 0.68/0.72 round numbers, tightened to 37/54 ≈ 0.685 vs 33/46 ≈ 0.717. All other cites verified against the distilled notes. drift=0 after 2 corrections over 10 summaries.

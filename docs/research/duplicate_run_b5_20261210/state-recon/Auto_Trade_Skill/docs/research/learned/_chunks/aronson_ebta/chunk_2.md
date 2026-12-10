# chunk_2 pages 177-352

## Coverage
- actionable: 176 pages (177-352)
- skipped: 0 pages (none)

## Distilled notes

### p.177 (actionable)
- [principle/analysis] Statistical inference = extrapolating from samples: a pattern observed in a sample of history (e.g., a rule's back-tested profit) is projected onto unobserved cases.
- [setup/analysis] Wallis & Roberts box-of-beads model: unknown fraction-grey of the whole box (F-G); draw 50 random samples of 20 beads each and record the sample fraction f-g — the ban on seeing the whole box is what creates the need for inference.

### p.178 (actionable)
- [figure/analysis] Fig 4.5 (p.178): sliding panel capturing a 20-bead sample — the mechanical analogue of random sampling with replacement, which keeps the box's composition (F-G) constant across samplings.
- [definition/analysis] Stationary = statistical characteristics stable over time; nonstationary = changing (real markets may be nonstationary; the bead box is deliberately stationary).
- [definition/analysis] Population = all observations of interest; sample = subset; keep distinct the sample size (20 beads) from the number of samples (50).

### p.179 (actionable)
- [definition/analysis] Probability experiment = act with uncertain outcome; random variable = the chance-affected quantity observed; single observations are unpredictable but large aggregates are highly predictable (coin toss vs 1,000 tosses).
- [definition/analysis] Sampling is the most important probability experiment; a sample statistic is any computable characteristic of the sample; samples must be random and independent — every candidate observation equally likely to be selected.

### p.180 (actionable)
- [exception/validation] Non-random subject selection biases conclusions (a drug trial of hand-picked responders overstates efficacy) — same flaw as cherry-picked back tests.
- [principle/analysis] One 20-bead sample (f-g = 0.65) proves neither everything nor nothing: perfect knowledge is impossible, yet F-G = 0 and F-G = 1.0 are eliminated with certainty, so a sample does convey information.

### p.181 (actionable)
- [principle/analysis] Sampling variation: f-g fluctuates unpredictably sample to sample; it is the source of uncertainty in all statistical conclusions — and a "huge blind spot" for rule researchers who only ever see one historical sample.
- [analysis/analysis] Common sense alone eliminates extreme parameter claims (F-G = 0.10 or 0.95 are implausible given observed 0.65) — samples inform even without formal machinery.

### p.182 (actionable)
- [table/analysis] Table 4.1 (p.182): the 50 observed f-g values (0.35–0.90) — raw evidence of chance operating around a stable center.
- [principle/analysis] Each observed f-g = true value (F-G, a "center of gravity") plus randomness; a 200-bead sample's random deviation is about one third of a 20-bead sample's — bigger samples dampen luck.

### p.183 (actionable)
- [principle/analysis] Law of Large Numbers: larger samples reduce chance's role; f-g clusters ever tighter around F-G — called one of the most important principles in statistics.
- [definition/analysis] Frequency distribution (histogram): horizontal axis bins the possible values; each bar's height counts how often that value occurred.

### p.184 (actionable)
- [figure/analysis] Fig 4.6 (p.184): frequency distribution of the 50 f-g values — hump centered near 0.5–0.6, extremes nearly absent.
- [principle/analysis] Frequency–area equivalence: a bar's fractional area equals its fraction of total observations (the 0.60 bar holds 10/50 of counts and 0.20 of area).

### p.185 (actionable)
- [figure/analysis] Fig 4.7 (p.185): visual proof that proportion of observations equals proportion of the distribution's total area.
- [principle/validation] This equivalence is the tool later used to measure the probability that a rule's back-test profit arose by chance if the rule has no predictive power.

### p.186 (actionable)
- [definition/analysis] Relative frequency distribution: bar heights are counts divided by total observations; all bars sum to 1.0 (Fig 4.8).
- [definition/analysis] Tail-area reading: relative frequency of f-g ≥ 0.65 is 0.10+0.06+0.02+0.02 = 0.20 — "probability of a value this large or larger."

### p.187 (actionable)
- [figure/analysis] Fig 4.9 (p.187): the right tail (f-g ≥ 0.65) shaded as 0.20 of the distribution's area.
- [analysis/analysis] Fifty samples produce an organized hump centered near 0.55 → reasonable conjecture that F-G lies in 0.40–0.65: much learned without ever seeing the box.

### p.188 (actionable)
- [figure/analysis] Fig 4.10 (p.188): second box's relative frequency distribution — same hump shape, center near 0.15.

### p.189 (actionable)
- [figure/analysis] Fig 4.11 (p.189): boxes 1 and 2 overlaid — box 2's narrower spread means less sampling variation, hence more certainty about F-G 2.
- [principle/psychology] Statistics cannot eliminate uncertainty but quantifies it, tempering overconfidence — "a powerful antidote to the tendency to be overconfident."

### p.190 (actionable)
- [checklist/analysis] Six elements of any statistical inference problem: population, random sample, population parameter, sample statistic, inference, reliability statement.
- [definition/analysis] For a TA rule the population is all conceivable daily returns from the rule's signals over the immediate practical future.

### p.191 (actionable)
- [definition/analysis] Immediate practical future: finite horizon over which a useful rule's profitability can plausibly persist despite nonstationarity; assumes some persistence of predictive power — otherwise all TA is pointless (consistent with Grossman–Stiglitz and risk-premium reasoning).
- [figure/analysis] Fig 4.12 (p.191): infinitely many parallel universes share the pattern but differ in randomness — the population is all those realizations after "now."

### p.192 (actionable)
- [definition/analysis] A back test = one sample; its daily returns reduce to a single sample performance statistic; the population parameter is the rule's expected performance (book's measure: annualized average daily return on detrended, zero-centered data).
- [condition/validation] Default stance: assume any tested rule has zero expected return (parameter = 0) until evidence compels otherwise.

### p.193 (actionable)
- [principle/analysis] A sample statistic matters only as a light on the population parameter — beyond that it is "a fact of no particular importance" (some market historians unmindful).
- [figure/analysis] Fig 4.13 (p.193): observed +10% sample return vs unknown expected return — is the deviation luck or genuine predictive power?

### p.194 (actionable)
- [definition/risk] Two inference errors: declaring a worthless rule profitable (uncompensated market risk) vs declaring a good rule worthless (missed opportunity); statistics quantifies reliability rather than merely admitting uncertainty.
- [definition/analysis] Descriptive statistics = data reduction (forest, not trees) via frequency distributions, central-tendency measures, and variation measures.

### p.195 (actionable)
- [definition/analysis] Central tendency measures: mean (the book's statistic), median, mode; distinguish the sample mean (known, varies randomly) from the population mean (unknown, fixed in stationary problems).
- [figure/analysis] Fig 4.14 (p.195): sample mean formula x̄ = Σxi / n in two notations.

### p.196 (actionable)
- [definition/analysis] Dispersion measures: variance, mean absolute deviation, standard deviation = square root of the average squared deviation from the mean.
- [figure/analysis] Fig 4.15 (p.196): sample standard deviation formula s = √(Σ(Xi−X̄)²/n).

### p.197 (actionable)
- [figure/analysis] Fig 4.16 (p.197): rows of idealized distributions showing central tendency and dispersion are independent attributes of a distribution.
- [definition/analysis] Probability quantifies the chance an inference is wrong; everyday synonyms (risk, chance, luck, likelihood, random) cluster informally around the formal concept.

### p.198 (actionable)
- [definition/analysis] Working definition: probability = an event's relative frequency over the very long run, a number between 0 and 1; relative frequency = occurrences ÷ opportunities (f-g = 0.65 hit 5/50 → 0.10).
- [figure/analysis] Fig 4.17 (p.198): informal probability terms arranged around the formal concept.

### p.199 (actionable)
- [principle/analysis] Law of Large Numbers: relative frequency converges to theoretical probability as observations grow; small samples deviate wildly (three tosses can give heads fraction 1.0).
- [figure/analysis] Fig 4.18 (p.199): fraction-heads vs tosses (log scale) converging to 0.50 — warning for the researcher whose rule went 5-for-5, especially if it was the best of many back-tested rules.

### p.200 (actionable)
- [definition/analysis] Theoretical probabilities (coins, cards, dice — deduced from symmetry/logic) vs empirical probabilities (TA's world — observed frequencies of specified conditions).
- [condition/validation] Empirical probabilities demand identical conditions across instances; TA can never control all variables, and each added conditioning variable shrinks the comparable sample — the plight of nonexperimental science.

### p.201 (actionable)
- [definition/analysis] Probability distribution = relative frequency distribution built from infinitely many observations with infinitely narrow bins → the probability density function.
- [figure/analysis] Fig 4.19 (p.201): 5-bin relative frequency histogram — first step in the morph toward a smooth density.

### p.202 (actionable)
- [figure/analysis] Figs 4.20–4.21 (p.202): 7 and 15 intervals — more observations permit finer bins.

### p.203 (actionable)
- [figure/analysis] Figs 4.22–4.23 (p.203): 29 bins, then the limit — a continuous probability density function with zero-width intervals.
- [exception/analysis] Paradox: any single exact value of a continuous variable has probability zero; only ranges are meaningful — rule testing therefore asks P(return ≥ +10% | no predictive power), never P(return = +10%).

### p.204 (actionable)
- [principle/analysis] Probability that a continuous variable lands in a range = the fraction of the PDF's area above that range (recap of the three building blocks).
- [figure/analysis] Fig 4.24 (p.204): bars covering 0.344 of area ↔ relative frequency 0.344 for that value range.

### p.205 (actionable)
- [figure/analysis] Fig 4.25 (p.205): P(X within A–B) = 0.70 rendered as area; the tail case follows (Fig 4.26: P(X ≥ B) = 0.15).
- [principle/analysis] Individual future observations are unpredictable, but many form a highly predictable pattern — the PDF; the special PDF used to test rules is the sampling distribution.

### p.206 (actionable)
- [figure/analysis] Fig 4.26 (p.206): right-tail probability shown as fractional area beyond B.
- [definition/analysis] Sampling distribution = the probability distribution of a sample statistic: all values it can take and their probabilities — the most important concept in statistical inference.

### p.207 (actionable)
- [definition/validation] For rule testing the statistic is the back-tested mean return; its exact sampling distribution would need infinitely many independent historical samples, so it must be approximated from the one available sample (classical and computer-intensive methods).
- [principle/validation] The sampling distribution quantifies uncertainty due to sampling randomness; the well-behaved (non-chaotic) pattern of statistic variation is what makes inference possible.

### p.208 (actionable)
- [principle/validation] Distribution center = best guess of the parameter; distribution width = reliability of that guess — wider means less certain (F-G pinned at 0.40–0.65, then 0.50–0.60 with less confidence).
- [principle/validation] Reject a hypothesized parameter value when the observed statistic deviates far relative to the sampling distribution's width.

### p.209 (actionable)
- [figure/analysis] Figs 4.27–4.28 (p.209): two sampling distributions with the same center (~0.55) but narrow vs wide dispersion — identical best guess, very different confidence.

### p.210 (actionable)
- [definition/validation] Three distributions of inference: population data distribution (infinite, all possible daily rule returns), sample data distribution (finite N daily returns), sampling distribution (infinite, of sample means).
- [exception/analysis] Ratio statistics (Sharpe, profit factor, mean/Ulcer) have different, right-skewed sampling distributions; taking the log of the ratio tames the elongated right tail.

### p.211 (actionable)
- [figure/analysis] Fig 4.29 (p.211): parent population → 50 samples of n daily returns → 50 means → sampling distribution of the mean.

### p.212 (actionable)
- [figure/analysis] Fig 4.30 (p.212): real world — one sample, one known mean; population mean unknown; no direct view of the statistic's variability.
- [definition/validation] Two routes to a sampling distribution from one sample: classical (Fisher/Neyman, probability theory) and computer-intensive (used for this book's rule tests).

### p.213 (actionable)
- [principle/analysis] Classical facts: (1) a large-sample mean estimates the population mean; (2) sampling dispersion shrinks as sample size grows; (3) it grows with parent-population variation; (4) its shape tends toward normal.

### p.214 (actionable)
- [parameter/analysis] SD of the sampling distribution of the mean ∝ 1/√n: multiplying sample size by 10 cuts width by 3.16 (Fig 4.31: σ=100 population; SE 31.62 at n=10; SE 10 at n=100).
- [definition/analysis] The standard deviation of the sampling distribution of the mean has a special name: standard error of the mean.

### p.215 (actionable)
- [principle/analysis] Sampling dispersion mirrors population variation: a zero-variation population yields a zero-width sampling distribution.
- [principle/analysis] Central Limit Theorem: however weird the parent distribution, the sampling distribution of the mean approaches the normal (Gaussian) shape as n grows.

### p.216 (actionable)
- [parameter/analysis] Normal distribution: fully specified by mean and SD; ~68% of observations within ±1σ, ~95% within ±2σ; tails thin rapidly beyond.
- [figure/analysis] Fig 4.32 (p.216): bell curve with 68%/95% areas — the shape produced by additive effects of many independent factors.

### p.217 (actionable)
- [figure/analysis] Fig 4.33 (p.217): four bizarre parent distributions → sampling distributions at n=2/5/30 converge to normal; no magic in 30 — convergence speed depends on parent shape.

### p.218 (actionable)
- [parameter/analysis] SEM = population SD ÷ √n; since σ is unknowable, estimate it from the sample using an n−1 divisor (σ̂, Fig 4.34) — the correction offsets the sample SD's tendency to understate population SD.

### p.219 (actionable)
- [figure/analysis] Fig 4.35 (p.219): standard error of the mean = σ̂/√n — with normality assumed, one sample now yields a complete estimated sampling distribution.
- [exception/validation] Classical approach's flaw: it assumes a normal-shaped sampling distribution; Aronson instead uses computer simulation (bootstrap and Monte Carlo permutation) for the rule tests.

### p.220 (actionable)
- [definition/validation] Preview of hypothesis testing and confidence intervals: a CI is a range containing the true parameter value at a stated confidence (observed 15% return → 95% CI 5–25%); CI width derives from the same sampling distribution used for tests.

### p.221 (actionable)
- [definition/validation] Two inference types: hypothesis testing (is the effect present — accept/reject a claim) vs parameter estimation (how big is it — point and interval estimates); estimation is bolder and more informative.

### p.222 (actionable)
- [principle/psychology] Informal inference favors confirmatory evidence; confirmation is necessary but never sufficient to establish truth (four legs don't prove "creature is a dog").
- [definition/analysis] Fallacy of affirming the consequent — "if p then q; q; therefore p" — the implicit logic of popular TA articles citing successful predictions.

### p.223 (actionable)
- [principle/validation] Valid inference = denial of the consequent — "if p then q; not q; therefore not p": evidence inconsistent with a hypothesis falsifies it; the hypothesis test is institutionalized falsification, an antidote to confirmation bias.

### p.224 (actionable)
- [definition/validation] Statistical hypothesis = a conjecture about a population parameter's value (for rules: expected return ≤ 0); the test outputs the probability the observed statistic would occur by chance if the hypothesis were true (example: +20% back test, p = 0.03 → unlikely pure luck).

### p.225 (actionable)
- [principle/validation] Falsification via improbable evidence: deduce predictions from the hypothesis, then treat low-probability outcomes as falsifying (tennis win-rate example); statistics separates random prediction error from genuine hypothesis failure.

### p.226 (actionable)
- [definition/validation] Null (H0: nothing new — rule return ≤ 0) vs alternative (HA: rule return > 0); they must be mutually exclusive and exhaustive so falsifying one establishes the other (indirect proof).
- [figure/analysis] Fig 5.1 (p.226): the two hypotheses partitioning all possibilities.

### p.227 (actionable)
- [principle/validation] H0 is the test's target because it reduces to a single claim (return = 0) — one falsification suffices; HA spans infinitely many positive values and would need infinitely many tests.

### p.228 (actionable)
- [figure/analysis] Figs 5.2–5.3 (p.228): HA's infinite positive claims vs H0's claims — all of H0's lesser (negative) claims are contradicted even more strongly once the single claim "return = 0" falls.

### p.229 (actionable)
- [principle/psychology] H0 is assumed true on two grounds: scientific skepticism (burden of proof on the claimant; criminal-justice presumption-of-innocence analogy) and simplicity (Occam's razor).

### p.230 (actionable)
- [principle/validation] Simpler explanations fit data by chance less often: a 2-parameter line vs a 10-coefficient polynomial that threads every point — the complex curve mostly memorizes noise (Fig 5.4).

### p.231 (actionable)
- [condition/validation] Complex models are justified only with ample data from a genuinely complex process; otherwise prefer the simple one.
- [principle/validation] Rejecting H0 is a strong decision (forced by improbable evidence); retaining H0 is weak — absence of compelling evidence does not mean the null is true, only that it could be.

### p.232 (actionable)
- [checklist/validation] Hypothesis-test ingredients: (1) hypothesis (H0: expected return ≤ 0), (2) test statistic (the back-tested mean return), (3) a way to generate the statistic's sampling distribution under H0 (classical, Monte Carlo, bootstrap).
- [setup/validation] MA50 example rule: long the S&P 500 above its 50-day moving average, short otherwise; judged on detrended data where zero = no-predictive-power return.
- [figure/validation] Fig 5.5 (p.232): H0's asserted parameter value — return ≤ 0.

### p.233 (actionable)
- [figure/analysis] Fig 5.6 (p.233): back-tested performance plotted above the hypothesized zero — a positive deviation needing judgment.
- [analysis/validation] Two rival explanations for the deviation: sampling luck in this particular sample, or a wrong H0 (the rule really has predictive power).

### p.234 (actionable)
- [figure/analysis] Fig 5.7 (p.234): observed return well inside the range of sampling variation → unsurprising → retain H0; the distribution's width is set by population variation and sample size.

### p.235 (actionable)
- [figure/analysis] Fig 5.8 (p.235): narrow sampling distribution puts the observed return in the outer right tail → improbable/surprising → reject H0.
- [definition/validation] p-value = conditional probability of a deviation at least as large as observed, given H0 is true; reject when it falls below a pre-set threshold; graphically, the fraction of sampling-distribution area at or beyond the observed statistic.

### p.236 (actionable)
- [figure/analysis] Fig 5.9 (p.236): +3.5% back-tested return, p-value 0.10 — the sampling-distribution area at or above the statistic.
- [definition/validation] Statistical significance = a p-value low enough to justify rejecting H0; smaller p means less conformity with the null worldview and more confidence the rejection is correct.

### p.237 (actionable)
- [parameter/validation] Significance conventions: 0.10 possibly significant, 0.05 statistically significant (usual license to reject), 0.01 very significant, 0.001 highly significant; the exact cutoff is problem-specific (cost of an erroneous rejection).
- [figure/risk] Fig 5.10 (p.237): outcome matrix — test conclusion × truth gives correct rejection, correct acceptance, Type I error (use a worthless rule: uncompensated risk), Type II error (discard a good rule: opportunity loss).

### p.238 (actionable)
- [principle/risk] Type I error is the more serious: lost capital ends the game, whereas missed opportunities always recur — only God knows at test time which error, if any, occurred.

### p.239 (actionable)
- [process/validation] Computer-intensive methods resample the original sample to manufacture thousands of statistic values → an empirical sampling distribution grounded in sound theory.
- [definition/validation] Bootstrap vs Monte Carlo permutation: different nulls (bootstrap: the population of rule returns has EV ≤ 0; MCP: rule outputs are randomly paired with market changes); bootstrap resamples rule returns with replacement, MCP pairs outputs with returns without replacement; both agree on detrended data; MCP is public domain, the rule-testing bootstrap is patented (Quantmetrics).

### p.240 (actionable)
- [principle/validation] Bootstrap theorem (Efron 1979): resampling with replacement converges to the correct sampling distribution as sample size → ∞, so one sample suffices in practice.
- [figure/validation] Fig 5.11 (p.240): 1,231 zero-centered daily rule returns → 5,000 resamples of equal size → bootstrapped sampling distribution of the mean.

### p.241 (actionable)
- [condition/validation] Bootstrap requirements: every resample must equal the original sample size (bootstrap theorem), sampling is with replacement, and the rule's daily returns must first be zero-centered (subtract the rule's mean daily return — distinct from detrending) to conform to H0.
- [checklist/validation] Bootstrap sequence: compute mean → zero-center → bucket → draw/replace N times → resample mean → repeat 5,000× → form distribution → p-value = fraction of resampled means ≥ observed return.

### p.242 (actionable)
- [figure/analysis] Fig 5.12 (p.242): rule's mean return set against the bootstrapped distribution; p-value = right-tail fraction (0.04 in the illustration).
- [definition/validation] Monte Carlo permutation method for rule testing devised by Timothy Masters — presented as a public-domain alternative to White's Reality Check.

### p.243 (actionable)
- [definition/validation] Noise rule: the rule's ordered output series (+1/−1) paired with a scrambled (permuted) detrended market history — random pairing destroys any predictive power, simulating a worthless rule.
- [figure/validation] Fig 5.13 (p.243): three permutations pairing rule outputs with randomized S&P returns and each resulting noise-rule mean return.

### p.244 (actionable)
- [checklist/validation] 10-step MCP: detrended price changes into a bin → draw without replacement → pair with each output value in original order → multiply (+1/−1 × change) → average → repeat ~5,000× → form the sampling distribution → p-value = fraction of noise-rule means ≥ the tested rule's return.

### p.245 (actionable)
- [setup/validation] Worked test: TT-4-91 = 91-day channel breakout (DJ Transports as input series 4) generating S&P 500 signals Nov 1980–Jun 2005; annualized +4.84% on detrended data vs 0% expected for a no-power rule — is that enough to reject H0?

### p.246 (actionable)
- [figure/analysis] Fig 5.14 (p.246): bootstrapped sampling distribution with TT-4-91's +4.84% at p = 0.069 — "possibly significant": ~7-in-100 chance of a return this good by luck if EV were truly zero.
- [condition/validation] The p-value assumes this was the only rule proposed; the amount of prior searching (data mining) inflates significance — the subject of Chapter 6.

### p.247 (actionable)
- [checklist/validation] MCP on TT-4-91: 6,800 output values paired without replacement with 6,800 detrended S&P changes; multiply, average, repeat 5,000×; p-value = fraction of permuted means ≥ 4.84% — result matched the bootstrap.

### p.248 (actionable)
- [definition/analysis] Point estimate = single-value approximation of a parameter (any sample statistic: mean, median, SD); interval estimate adds a probability range.
- [parameter/analysis] Good estimators are unbiased, consistent, efficient, sufficient — the sample mean excels on all four criteria (Fig 5.15 repeats the mean formula).

### p.249 (actionable)
- [principle/validation] Unbiasedness means a back-tested mean return is an unbiased estimate of expected future return; consistency = convergence with sample size; efficiency = narrowest sampling distribution (the mean's standard error is ~80% smaller than the median's for large samples).
- [definition/analysis] Sufficiency: an estimator that uses all sample information so no other estimator could add anything about the parameter.

### p.250 (actionable)
- [definition/validation] Confidence interval = range around the point estimate with a stated probability of enclosing the true parameter; across independent samples, ~90% of 90% CIs capture μ.
- [figure/analysis] Figs 5.16–5.17 (p.250): 90% vs 99% intervals — higher confidence is bought with wider (less precise) bounds.

### p.251 (actionable)
- [figure/analysis] Fig 5.18 (p.251): rule earning 7% in a back test → 90% CI 2–12%; with probability 0.90 the true expected return lies inside.

### p.252 (actionable)
- [principle/analysis] Sample mean = population mean ± sampling error, rearranged as μ = sample mean ± sampling error (Fig 5.19); CI width comes straight from the sampling distribution, positioned at the sample mean for CIs but at the hypothesized value for tests (Figs 5.20–5.21).

### p.253 (actionable)
- [definition/validation] Bootstrap percentile method builds confidence intervals; the Monte Carlo permutation method cannot — its H0 concerns signal information content, not a parameter value, so there is nothing to bracket.

### p.254 (actionable)
- [parameter/validation] Percentile CI recipe: rank the 5,000 resampled means and trim (100 − CI)/2 percent off each end — a 90% CI drops the 250 highest and 250 lowest; a 99% CI drops 25 each way.

### p.255 (actionable)
- [exception/validation] A test and a CI can disagree when the sampling distribution is skewed: the test reads the right tail, the CI's lower bound reads the left (Fig 5.22) — in theory they should agree.

### p.256 (actionable)
- [principle/validation] CLT protects the mean: for large samples its sampling distribution is symmetric, aligning test and CI conclusions — a key reason mean return is the chosen performance statistic; skewed statistics need (imperfect) pivoting techniques.
- [figure/analysis] Fig 5.23 (p.256): 80% CI superimposed on TT-4-91's bootstrapped sampling distribution.

### p.257 (actionable)
- [analysis/validation] TT-4-91's 80% CI spans +0.62% to +9.06% around the observed +4.84%: across ~100 independent back tests the interval would capture the true expected return in ~80.

### p.258 (actionable)
- [definition/validation] Data-mining bias: the systematic amount by which the best rule's observed (back-tested) performance overstates its expected (future) performance; data mining still pays because, given enough observations, the best-observed rule is the likeliest best future performer (White's proof).
- [checklist/validation] Chapter 6 vocabulary: expected performance (true, from legitimate predictive power), observed performance (back test), data-mining bias, best rule, in-sample data (mined), out-of-sample data (never mined), rule universe, universe size.

### p.259 (actionable)
- [analysis/psychology] Bard-the-monkey parable setup: an impresario sells $50k shares in a "literate" monkey, offering only a cold-comfort letter instead of a live demonstration — a fine analogue of evidence-without-context.

### p.260 (actionable)
- [analysis/psychology] The Bard was chosen from 1,125,385 monkeys typing for 11 years: with that much searching, a Shakespearian quote was virtually certain by chance — the promoter, deluded by data-mining bias, now sells TA systems built the same way.

### p.261 (actionable)
- [analysis/psychology] Norman Bloom "proved" God via baseball stats (Brett's third HR in game three tying 3-3; DJIA crossing 1,000 thirteen times in 1976 ~ 13 colonies in 1776): his errors were ignoring randomness in mass searches and defining "important pattern" after the fact — undisciplined search guarantees interesting finds.

### p.262 (actionable)
- [analysis/psychology] Bible Codes: equal-letter sequences (ELS) with unconstrained spacing and post-hoc "compactness" criteria; one Torah book alone yields ~3 billion candidate words ("excessive burning of degrees of freedom"); the same method finds "codes" in Moby Dick and the Sears catalogue — an artifact of search, not of text.

### p.263 (actionable)
- [parameter/psychology] Evelyn Adams double-lottery story: a priori 1-in-17-trillion for a named person, but Diaconis & Mosteller put the after-the-fact probability of finding some double winner at about 1-in-30 — searching changes everything.
- [analysis/validation] Leinweber: the best S&P 500 predictor among hundreds of UN economic series was Bangladesh butter production (r ≈ 0.70) — impressive correlations evaporate once the size of the search is accounted for.

### p.264 (actionable)
- [principle/validation] Bottom line: data mining without bias correction yields false conclusions in any domain — sports stats, scripture, lotteries, markets.
- [definition/validation] Erroneous knowledge in objective TA manifests as out-of-sample performance deterioration (Fig 6.1): 50% in-sample ROI collapsing once real trading begins.

### p.265 (actionable)
- [figure/analysis] Fig 6.1 (p.265): cumulative-gains curve rising in-sample, falling out-of-sample.
- [analysis/validation] Weak explanations of OOS failure: pure random variation (contradicted — OOS is worse far more often than better) and "market dynamics changed" (implausibly frequent).

### p.266 (actionable)
- [analysis/validation] A third story — the rule's own traders crowding out the pattern — also lacks plausibility given near-infinite rule supply; trend-fund performance decay traces to volatility changes, not adoption.
- [principle/validation] Better explanation: part of in-sample profit is luck that fit nonrecurring noise; Occam's razor favors the data-mining-bias account because it needs no extra assumptions.

### p.267 (actionable)
- [principle/validation] Observed performance = true predictive power ± luck, with luck the dominant term; the best-observed rule is usually the luckiest, so OOS "deterioration" is mostly a fall from luck back to true ability, not skill decay (the monkey never lost literacy).

### p.268 (actionable)
- [definition/analysis] Data mining = computerized knowledge extraction from large databases — unaided human intelligence fails at multivariate, nonlinear, noisy search.
- [checklist/validation] Multiple-comparison procedure (MCP) needs three elements: a well-defined problem, a universe of candidate solutions, and a figure of merit; TA instantiation = timing problem, rule set, performance measure.

### p.269 (actionable)
- [definition/analysis] A rule is a specification: math operators (ratio, moving average), logical operators (>, if/then/else), constants (50), and data series — data mining hunts the best-performing specification.
- [definition/analysis] Narrowest search: parameter optimization — same rule form, different parameter values; brute-force exhaustive search or intelligent methods (genetic algorithms shine when noise makes calculus-based search useless).

### p.270 (actionable)
- [definition/analysis] Broader: rule searching across conceptual forms (trend-following, counter-trend/mean-reversion, extreme value, divergence, diffusion) with fixed complexity; broadest: rule induction with variable complexity via machine learning (genetic algorithms, neural networks, recursive partitioning, kernel regression, SVMs, boosted trees).

### p.271 (actionable)
- [principle/analysis] Objective TA's essence is statistical inference; refusing to data mine is untenable: it demonstrably works (more rules → better chance of a good one), technology made it cheap, and TA lacks the theory for single-hypothesis deductive science.

### p.272 (actionable)
- [figure/analysis] Figs 6.2–6.3 (p.272): single-rule back-test flow (stop at failure) vs the data-mining loop (refine or redefine, retest, repeat until satisfactory) — the loop is what injects the bias.

### p.273 (actionable)
- [principle/validation] Observed performance is legitimate as an estimator (single rule: unbiased ± sampling error, Fig 6.4) or as a selection criterion (data mining) — illegitimate when asked to serve both roles at once.

### p.274 (actionable)
- [figure/validation] Fig 6.5 (p.274): the best data-mined rule's expected performance sits below its observed performance — the gap is the false expectation (the data-mining bias).

### p.275 (actionable)
- [definition/analysis] Error = observed − true; unbiased error has expected value zero (observations scatter symmetrically around truth); systematic error (bias) pushes observations to one side (scale imperfection vs humidity in a chemist's weighings).

### p.276 (actionable)
- [figure/analysis] Figs 6.6–6.7 (p.276): distributions of observed values — centered on the true value (unbiased) vs offset from it (positively biased).

### p.277 (actionable)
- [principle/validation] Single-rule back-test means carry only unbiased sampling error; the best-of-N mean is positively biased, so conventional significance tests reject H0 far more often than the nominal rate implies → worthless rules get traded.

### p.278 (actionable)
- [figure/analysis] Fig 6.8 (p.278): 50 useless rules' observed means scattered around 0 with max +37% — the data miner observes the maximum of many means, a fundamentally different statistic from a single sample mean.

### p.279 (actionable)
- [principle/validation] Sound inference demands the correct sampling distribution: the maximum-mean-among-N distribution (centered at luck-inflated values), not the single-sample-mean distribution centered at zero.

### p.280 (actionable)
- [figure/validation] Fig 6.9 (p.280): traditional test of best-of-50 (+37%) against a zero-centered single-mean distribution → p < 0.05 → wrongly "significant."

### p.281 (actionable)
- [figure/validation] Fig 6.10 (p.281): the same +37% against the correct sampling distribution of the maximum of 50 means (centered +33%) → p ≈ 0.45 → not significant; randomness plus best-of selection jointly create the bias.

### p.282 (actionable)
- [principle/validation] Observed performance = expected performance ± randomness (Fig 6.11) — the randomness component cannot be expected to repeat.
- [figure/analysis] Fig 6.12 (p.282): spectrum of randomness from merit-dominated (mathematical proofs, laws of physics, concert musicians) to luck-dominated (monkeys as authors, lottery players); TA rules sit toward the random end.

### p.283 (actionable)
- [principle/validation] The larger luck's share of observed performance, the larger the data-mining bias; markets' complexity keeps even potent rules weakly predictive, placing TA squarely in the large-bias zone (Fig 6.13).

### p.284 (actionable)
- [principle/validation] MCP promise check: (1) the best-observed candidate is the likeliest best future performer — proven by White as sample size → ∞ (probability → 1.0); (2) the observed performance reliably estimates future performance — false whenever randomness matters (Jensen & Cohen).

### p.285 (actionable)
- [principle/analysis] In low-randomness contests (first-violinist audition via sightreading) merit distributions barely overlap, so luck cannot flip the choice — observed performance reliably reveals merit.

### p.286 (actionable)
- [figure/analysis] Fig 6.14 (p.286): two musicians' narrow merit distributions with no overlap — "true merit shines through thin fog of randomness."
- [figure/analysis] Fig 6.15 (p.286): a zero-expected-return rule's return distribution — zero most likely, big positive/negative returns possible but rare via luck.

### p.287 (actionable)
- [analysis/analysis] As more rules are back tested, the chance that one enjoys an extraordinarily lucky observed performance rises (same logic as more lottery players → more double winners) — and that lucky rule is the one the miner picks.

### p.288 (actionable)
- [figure/analysis] Figs 6.16–6.17 (p.288): 12 zero-merit rules → lucky one posts +60%; 30 rules → one posts +100% — more mining raises the luck ceiling the winner enjoys.

### p.289 (actionable)
- [figure/validation] Figs 6.18–6.19 (p.289): with overlapping merit distributions an inferior rule can win; when the best rule's expected-return edge is large (+20%), superiority overcomes randomness.
- [condition/validation] The miner never sees true merit, so the risk of picking an inferior rule is invisible until "the future is past."

### p.290 (actionable)
- [definition/validation] Recap: the bias is the expected gap between the winner's observed performance and its expected performance; observed performance = predictive power ± randomness, luck dominating in markets.

### p.291 (actionable)
- [figure/validation] Fig 6.20 (p.291): data-mining bias grows from ~zero (merit end) to large (luck end) along the randomness spectrum.
- [checklist/validation] Five factors set the bias magnitude: (1) more rules back tested → bigger; (2) more observations per performance statistic → smaller; (3) lower correlation among rule returns → bigger; (4) positive outlier returns present → bigger (diluted by more observations); (5) less variation in true expected returns → bigger.

### p.292 (actionable)
- [figure/validation] Figs 6.21–6.23 (p.292): bias rises with log(number of rules), falls as observations increase, and falls only near-perfect correlation.
- [condition/validation] These curves are measurable only on artificial rules whose expected return is under experimental control — for real rules the bias is unknowable directly.

### p.293 (actionable)
- [figure/validation] Figs 6.24–6.25 (p.293): bias grows with the number/magnitude of positive outliers and shrinks as expected-return variance across the universe rises.
- [definition/analysis] Artificial trading rule (ATR): a computer-simulated trading signal whose accuracy (and thus expected return) is set experimentally — the calibration instrument for bias experiments.

### p.294 (actionable)
- [process/validation] Calibration logic: measure a procedure's error on problems with known answers; for objective technicians the procedure is back testing, so ATRs (with known EV) expose back-testing's random and systematic error.
- [definition/analysis] ATR performance histories are monthly return series of any specified length; the Law of Large Numbers makes the set PPM manifest over many months while small samples wander.

### p.295 (actionable)
- [parameter/validation] ATR expected-value engine: S&P 500 absolute monthly changes Aug 1928–Apr 2003 (mean 3.97%/mo) sampled with replacement, sign assigned by a p-controlled roulette: ER = ppm×3.97 − (1−ppm)×3.97.
- [process/validation] Generation loop: draw an absolute monthly return, roll the profit/loss wheel, repeat M months, summarize with the annualized mean monthly return (Fig 6.26 shows the scheme).

### p.296 (actionable)
- [parameter/validation] Four calibration points: PPM 1.0 → +47.6%/yr; 0.63 → +12.4%; 0.50 → 0%; 0.0 → −47.6% — expected values that only manifest over many months.
- [process/validation] Bias measurement: pick the best-observed ATR of N, record its return, repeat 10,000× → the sampling distribution of the best-of-N statistic.

### p.297 (actionable)
- [setup/validation] Experiment Set 1: all ATRs equal merit (PPM 0.50, EV = 0), independent returns; single-rule baseline first — no mining, no bias.
- [figure/analysis] Fig 6.27 (p.297): 1,000 single-ATR 24-month histories — distribution centered on 0 but wide (roughly ±48%/yr tails).

### p.298 (actionable)
- [figure/validation] Fig 6.28 (p.298): best-of-2 ATRs → sampling distribution centered +8.5%/yr — a two-rule "competition" already manufactures an 8.5-point false expectation.

### p.299 (actionable)
- [figure/validation] Figs 6.29–6.30 (p.299): best-of-10 (+22%/yr bias) and best-of-50 (+33%/yr) — the winner's observed return climbs far above the 0% truth as the universe grows.

### p.300 (actionable)
- [figure/validation] Figs 6.31–6.32 (p.300): best-of-400 → +48%/yr bias; bias nearly linear in log(rule count).
- [condition/validation] Absolute bias numbers are specific to the test particulars (24-month histories, independent zero-EV rules); the monotonic relationship generalizes.

### p.301 (actionable)
- [analysis/validation] Longer histories shrink the winner's luck (48 months clusters tighter around 0 than 24) — the number of observations behind the performance statistic is a first-class lever on bias.
- [parameter/validation] Sample-size preview: best-of-1,024 bias ≈ 84%/yr with 10 months of data but < 12%/yr with 1,000 months (Fig 6.33).

### p.302 (actionable)
- [figure/validation] Fig 6.33 (p.302): bias vs rule count at 10/24/100/1,000-month histories — every curve rises with rule count; every curve drops with sample size.
- [principle/validation] Factor 2 (observations) may be the most important: few observations → wide sampling distribution → lucky rules look spectacular.

### p.303 (actionable)
- [figure/validation] Figs 6.34–6.35 (p.303): wide vs narrow sampling distributions (lucky rule appears highly vs modestly profitable); bias collapses steeply as months used to compute mean return rise for best-of-10 and best-of-100 alike.

### p.304 (actionable)
- [rule/validation] Be skeptical of performance statistics computed from few signals or intervals; beyond ~600 observations the bias gap between best-of-10 and best-of-100 becomes tiny — adequate sample size lets you mine many rules cheaply ("the Law of Large Numbers rules").
- [principle/validation] Factor 3: correlated rule returns shrink the effective rule count (perfectly correlated rules = one rule = zero bias); parameter optimization naturally produces high correlation.

### p.305 (actionable)
- [figure/validation] Fig 6.36 (p.305): bias vs correlation at 10/100/1,000 rules — bias stays high until correlation approaches 1.0.
- [process/validation] Correlation simulation: each new ATR copies the prior month's return with probability equal to the desired correlation (biased coin).

### p.306 (actionable)
- [figure/validation] Fig 6.37 (p.306): light-tailed (normal-like) vs heavy-tailed return distributions — extremes are rare in both but far more frequent with heavy tails.
- [principle/validation] Factor 4: a few huge positive returns can inflate a small-sample mean dramatically; more observations dilute the effect.

### p.307 (actionable)
- [principle/validation] Heavy-tailed return distributions produce heavy-tailed sampling distributions of the mean, though averaging always lightens tails versus the raw distribution (Fig 6.38); sample size is held apart as a separate factor.

### p.308 (actionable)
- [figure/validation] Fig 6.39 (p.308): larger samples lighten the sampling distribution's tails — the sample-size lever again.
- [principle/validation] A heavy-tailed sampling distribution announces that randomness dominates the mean return — always bad news for the miner.

### p.309 (actionable)
- [figure/validation] Fig 6.40 (p.309): light- vs heavy-tailed sampling distributions — the heavy-tailed one makes a >30% lucky back test plausible where the light-tailed one makes it near-impossible.
- [analysis/validation] Market returns are empirically heavy-tailed: a rule that happened to be short in a crash can win the competition for the wrong reason.

### p.310 (actionable)
- [analysis/validation] Factor 5: with all rules of equal merit, observed differences are pure luck → the luckiest wins → big bias; one genuinely superior rule (+20% vs zeros) usually wins on merit → small bias.
- [setup/validation] Experiment 2 builds a variable-merit universe: mostly zero-EV ATRs with rare superior ones sprinkled in — the world a miner can reasonably hope for ("some TA gold in the mountains of data, though it is rare").

### p.311 (actionable)
- [figure/validation] Figs 6.41–6.42 (p.311): ATR expected return as a function of probability-of-profitable-month; merit distribution is wealth-like (long right tail) — expected return ≥ 19%/yr occurs ~1-in-10,000; universe average +1.4%/yr.

### p.312 (actionable)
- [principle/validation] Is data mining sound? Two questions: does the best-observed rule beat a random pick, and does testing more rules raise the winner's expected return? Answer: qualified yes to both — the qualification is sample size.

### p.313 (actionable)
- [figure/validation] Fig 6.43 (p.313): winner's expected return vs rules tested (1→256) at 2/100/1,000-month histories — curves rise for 100 and 1,000 months (more mining finds better rules); flat at the universe average (+1.4%) for 2 months (mining buys nothing).

### p.314 (actionable)
- [analysis/validation] With 1,000 months, best-of-256's expected return ≈ +10%/yr vs the +1.4% random-pick baseline — mining works; with too few observations the observed return is "virtually useless."

### p.315 (actionable)
- [figure/validation] Figs 6.44–6.45 (p.315): bias vs rule count in the variable-merit universe — 2-month histories: >200%/yr bias at best-of-256; 100-month histories: ~18%.

### p.316 (actionable)
- [figure/validation] Figs 6.46–6.47 (p.316): 1,000-month histories: <3% bias, flat after a modest rule count; the overlay dramatizes sample size's dominance.

### p.317 (actionable)
- [figure/validation] Fig 6.48 (p.317): magnified 100-month curve — after ~30 ATRs the bias barely moves: the penalty for mining more rules drops to nearly nothing once sample size is adequate.

### p.318 (actionable)
- [figure/validation] Figs 6.49–6.50 (p.318): bias vs number of observations (1→1,024 months) for best-of-2 and best-of-10 — steep decay; "heed the Law of Large Numbers."

### p.319 (actionable)
- [figure/validation] Figs 6.51–6.52 (p.319): best-of-100's bias curve and the best-of-2/10/100 overlay — larger searches carry bigger biases at every sample size.

### p.320 (actionable)
- [figure/validation] Figs 6.53–6.54 (p.320): observed vs expected performance of the winner vs observations — curves converge as observations grow but observed always stays above expected: best-of selection guarantees some positive bias whenever luck plays a role.

### p.321 (actionable)
- [figure/validation] Fig 6.55 (p.321): winner's expected return vs rules tested at correlations 0/0.3/0.6/0.9 — at 0.9, best-of-256 ≈ +1.4% (random-pick level); at 0, ≈ +4%: correlation shrinks the effective search, trading discovery power for bias reduction.

### p.322 (actionable)
- [checklist/validation] Findings recap: (1) the best data-mined rule's observed performance is positively biased; (2) sample size shrinks bias via narrower, lighter-tailed sampling distributions; (3) more rules searched → bigger bias; (4) equal-merit universes → bigger bias; (5) data mining works only with adequate sample size.

### p.323 (actionable)
- [checklist/validation] Three bias remedies: out-of-sample testing (virgin data gives unbiased estimates), randomization methods (WRC/MCP — no data withheld, permits significance tests and sometimes approximate CIs), and the Markowitz/Xu shrinkage correction.
- [condition/validation] Worst case: when every tested rule is worthless, the bias can crown a zero-EV rule as tradable — the objective technician's fool's gold.

### p.324 (actionable)
- [principle/validation] OOS data's virtue is perishable — one use consumes its virginity; withholding data also starves mining (costly when noise is high), and split fractions are arbitrary with results sensitive to them.
- [figure/analysis] Fig 6.56 (p.324): segmentation schemes — simple early/late split, checkerboard interleave (I-S/O-S alternating), each trading data coverage against contamination risk.

### p.325 (actionable)
- [process/validation] Walk-forward testing: a moving window split into training set (learn best parameters) and testing set (evaluate them); each window is a fold, and folds are advanced so test segments never overlap → independent OOS estimates → computable variance and confidence interval; adaptive re-specification suits nonstationary markets (Hsu & Kuan: 36,000 rules, learning strategies effective).

### p.326 (actionable)
- [figure/validation] Fig 6.57 (p.326): walk-forward folds stepping train/test windows forward through time.
- [parameter/validation] Markowitz/Xu correction: H′ = R + B(H − R), where H = best rule's observed return, R = average return of all tested rules, B ∈ [0,1] a shrinkage factor; B = 0 → expected return = universe average; B → 1 → no correction.

### p.327 (actionable)
- [parameter/validation] B depends on the variation of daily returns around the grand mean, variation of rule means, number of rules, and number of intervals; MX is very approximate — sometimes surprisingly good, sometimes badly wrong; use as a rough guideline only.

### p.328 (actionable)
- [definition/validation] White's Reality Check (WRC): bootstrap-derived sampling distribution for the best-of-N statistic under H0 "all rules in the universe have EV ≤ 0"; requires saving every tested rule's interval returns (rarely done).
- [checklist/validation] Simplified WRC walk-through (2 rules, 10 days): sample dates with replacement, build each rule's pseudo-track record, zero-center each rule's returns (subtract its own mean), compute means, keep the max, repeat ≥500×, p-value = fraction exceeding the real best rule's return.

### p.329 (actionable)
- [condition/validation] Zero-centering in WRC is per-rule — each rule's distribution is shifted to mean zero so the resampled world matches the all-useless null even when some real rules are good.

### p.330 (actionable)
- [process/validation] MCP for data mining: permute each rule's output series against the same scrambled market history (sampling without replacement), take the max mean of N rules per permutation, repeat >500× — no zero-centering needed because random pairing already simulates uselessness.
- [condition/validation] The same permutation must be applied to all competing rules in a given iteration to preserve the correlation structure among rules (one of the five bias factors).

### p.331 (actionable)
- [exception/validation] MCP cannot generate confidence intervals (its H0 concerns signal information, not a parameter); the p-value is the right-tail fraction at or beyond the rule's observed mean return.
- [checklist/validation] MCP recap steps: collect all N rules' daily outputs → pair with one scrambled return series → compute N means → keep the max → repeat M times → form distribution → p-value.

### p.332 (actionable)
- [definition/validation] Test power = ability to detect a false H0 (avoid Type II errors); Hansen's critique: WRC/MCP lose power when the universe contains rules worse than the benchmark (e.g., inverted rules with negative EV) — relevant since ~half of Part Two's rules are inverses.
- [analysis/validation] Masters' simulations on such a universe: the power loss is severe only when bad rules combine negative EV with huge return variance; in typical TA mining both methods retain reasonable power to detect superior rules.

### p.333 (actionable)
- [principle/validation] Romano & Wolf stepwise enhancement boosts WRC/MCP power (reduces Type II error); the enhanced MCP was released to the public domain at evidencebasedta.com; no commercial enhanced WRC exists yet.

### p.334 (actionable)
- [principle/analysis] TA is justified if and only if price motion is nonrandom some of the time; nonrandomness is necessary but not sufficient — every method must still demonstrate, with objective evidence, that it captures some of it.

### p.335 (actionable)
- [principle/validation] Theory matters: a statistically clean back test without theoretical support is an isolated, possibly lucky result; theory + fact form a cohesive picture (trend-following profits in futures as a risk premium paid for risk transference to hedgers).

### p.336 (actionable)
- [definition/analysis] Scientific theory = succinct explanation of a broad range of prior observations + specific testable predictions later confirmed (Kepler → Newton's broader scope).
- [quote/psychology] Popular TA's "why" deficit: Magee — "we can only aspire to understand how"; Murphy's discounting premise ("everything is reflected in price") is typical and, Aronson argues, self-contradictory.

### p.337 (actionable)
- [exception/psychology] Logical flaw in TA's cornerstone premise: if price truly reflected all information it would contain no predictive information — and the premise is identical to EMH's, TA's mortal enemy; behavioral finance's underreaction effect (conservatism bias, anchoring) empirically contradicts it.
- [analysis/psychology] Shiller: pop-psychology herd/panic narratives lack scientific support — during major financial events most people are preoccupied elsewhere.

### p.338 (actionable)
- [definition/analysis] Efficient market = unbeatable on a risk-adjusted basis; prices properly reflect known and knowable information through wealth-maximizing rational investors who update beliefs probabilistically correctly.

### p.339 (actionable)
- [principle/analysis] Under EMH prices jump instantly to new rational levels on news (step function, Fig 7.1) — no gradual trends to ride; without news, prices oscillate randomly and unbiasedly around rational value (Fig 7.2).
- [quote/analysis] Samuelson: a blindfolded dart-throwing monkey picks stocks as well as experts; EMH forbids systems with excess risk-adjusted returns — buy-and-hold the index is the ceiling.

### p.340 (actionable)
- [exception/analysis] False EMH notions corrected: efficiency requires only unbiased (not zero) pricing errors — deviations from rational value are symmetric and random; ~50% of investors beat the benchmark in any period, and with 10,000 coin-flip managers ~312 will beat it five years straight by luck (Taleb) — the ones who send salesmen calling.

### p.341 (actionable)
- [definition/analysis] Semistrong EMH: no public information (fundamental or technical) can beat the market; its specific testable prediction: prices react to news quickly and accurately — neither over- nor underreaction (Fig 7.3).

### p.342 (actionable)
- [figure/analysis] Figs 7.4–7.5 (p.342): overreaction implies a predictable corrective move back to rational value; underreaction implies a predictable trend toward the new rational level — either would falsify EMH.
- [analysis/analysis] Fama's event studies support EMH: after an instantaneous, nonexploitable news reaction, no further predictable movement occurs.

### p.343 (actionable)
- [exception/analysis] Empirics against EMH: large price moves without news (1987 crash; Cutler's 50 biggest post-war one-day moves, many without significant news; Roll's OJ futures and individual stocks) — prices change dramatically absent information.
- [principle/analysis] EMH's TA-relevant core prediction: stale (public) information must have zero risk-adjusted predictive power; mere profits don't rebut EMH — only risk-adjusted excess returns do.

### p.344 (actionable)
- [definition/analysis] Judging "beating the market" requires a risk model: CAPM prices risk as relative volatility (2× market volatility must earn 2× market return); APT extends to multiple independent factors.
- [exception/analysis] Inventing new risk factors after a stale-info strategy beats the market is ad hoc immunization — it drains EMH of falsifiable content and thus of information content.

### p.345 (actionable)
- [principle/analysis] Weak-form EMH evidence rests on autocorrelation studies (returns linearly independent → "random walk" concluded); but autocorrelation detects only linear dependence — Peters and Lo–MacKinlay's variance-ratio tests expose nonlinear nonrandomness invisible to it.

### p.346 (actionable)
- [exception/analysis] Smart-vs-dumb paradox: efficiency says knowledge earns nothing, yet EMH's arbitrage mechanism requires smart capital to have out-earned dumb capital — both cannot hold.
- [principle/analysis] Grossman–Stiglitz cost-of-information paradox: markets cannot be informationally efficient because investors need excess returns to pay for research; noise traders and liquidity traders are the counterparties funding rational profits.

### p.347 (actionable)
- [checklist/analysis] EMH rests on three successively weaker assumptions: (1) investors are rational; (2) investors' pricing errors are uncorrelated and self-canceling; (3) rational arbitrageurs correct any biased errors; textbook arbitrage = riskless, capital-free, guaranteed profit.

### p.348 (actionable)
- [definition/psychology] Fischer Black's noise traders: investors trading on noise signals earn coin-flip returns; guru followers are noise traders by proxy; investor irrationalities (under-diversification, overtrading, tax-inefficient selling, high-fee funds) are pervasive and systematic.
- [definition/psychology] Prospect Theory (Kahneman & Tversky 1979): loss aversion (hold losers, sell winners to dodge the psychic pain of realizing losses) and overvaluation of low-probability long shots — deviations cluster into risk misassessment, bad probability updating, and irrational framing.

### p.349 (actionable)
- [definition/psychology] Investors violate Bayes — the crime of small numbers (three good quarters → overpriced "growth stock"); framing flips choices: sure small gains when gains-framed, gambles to avoid sure small losses when losses-framed (the disposition effect).
- [exception/psychology] Errors are correlated, not random: shared heuristics plus herding; professionals benchmark-hug, herd into the same stocks, and window-dress year-end portfolios.

### p.350 (actionable)
- [exception/risk] Arbitrage limits: rational value itself is uncertain (no bell rings when mispricing appears); noise-trader risk — mispricing can widen before converging, and overleveraged arbitrageurs get wiped out first (LTCM 1998: right idea, no staying power); an optimal leverage exists for positive-expectancy bets, beyond which ruin probability rises despite the edge.

### p.351 (actionable)
- [parameter/sizing] Kelly criterion (Bell Labs, 1950s): the optimal fraction of capital per favorable bet depends on win probability and the win/loss ratio; in the Casino Night coin game (heads pays 2:1) the optimum is 0.25 of capital per flip — betting 0.58 likely ruins the bettor despite the favorable expectancy.
- [exception/risk] More arbitrage constraints: no perfect substitutes (in spring 2000 the whole stock market was overpriced with nothing to short against), idiosyncratic risk in near-substitutes (GM vs Ford pairs), limited funds and management-contract restrictions.

### p.352 (actionable)
- [exception/analysis] Empirical challenges to EMH: prices far more volatile than fundamentals (dividend-NPV studies; 1987 crash; Cutler; Roll) — bubbles in tech 2000 and Japan 1980s unexplained by fundamentals.
- [analysis/analysis] The most damning evidence: cross-sectional predictability studies (Journal of Finance, April 2001) show publicly available (stale) information predicts — method: rank all stocks by an indicator (P/E, P/B, six-month momentum), form ~10 decile portfolios, compare top vs bottom decile forward returns.

## Recall audit
- 1. FROM MEMORY: The sampling distribution is the probability distribution of a sample statistic; its center estimates the parameter and its width quantifies uncertainty (pp. 206–208). — Diff vs notes: matches (p.206 definition; p.208 center/width). OK.
- 2. FROM MEMORY: p-value = fraction of the sampling distribution's area at or beyond the observed test statistic, conditional on H0 true; reject H0 when below a pre-set threshold; 0.05 = significant, 0.10 possibly significant, 0.01 very significant, 0.001 highly significant (pp. 235–237). — Diff vs notes: matches (p.235 definition; p.236 significance; p.237 conventions). OK.
- 3. FROM MEMORY: Bootstrap procedure: zero-center the rule's daily returns, resample with replacement at exactly the original sample size, take 5,000 resample means, p-value = fraction ≥ observed return (pp. 240–242). — Diff vs notes: matches (p.241 requirements/steps; p.242 completion). OK.
- 4. FROM MEMORY: Monte Carlo permutation pairs the rule's ordered output series (+1/−1) with scrambled detrended price changes without replacement; for data mining, keep the max mean of N rules per permutation and repeat >500×; same permutation for all rules to preserve correlation structure (pp. 243–244, 330–331). — Diff vs notes: matches. OK.
- 5. FROM MEMORY: Data-mining bias = expected difference between the best rule's observed performance and its expected performance; two joint causes: randomness and best-of-N selection; correct sampling distribution is that of the maximum mean, not the single mean (pp. 258, 281–282, 279). — Diff vs notes: matches. OK.
- 6. FROM MEMORY: Five bias factors — more rules ↑; more observations ↓; lower correlation among rule returns ↑; positive outliers ↑ (diluted by more observations); lower variance in expected returns ↑ (pp. 291–293). — Diff vs notes: matches. OK.
- 7. FROM MEMORY: ATR experiments, all EV=0, 24-month histories: best-of-2/10/50/400 biases = +8.5/+22/+33/+48 % per year, roughly linear in log rule count (pp. 298–300). — Diff vs notes: matches. OK.
- 8. FROM MEMORY: Standard error of the mean = σ̂/√n; sampling-distribution width ∝ 1/√n, so 10× the sample narrows the width ~3.16×; SEM uses n−1 divisor estimate of population SD (pp. 214, 218). — Diff vs notes: matches. OK.
- 9. FROM MEMORY: White's Reality Check tests H0 that ALL data-mined rules have EV ≤ 0 and needs every rule's interval returns; MCP tests random pairing of outputs with returns and cannot produce confidence intervals; MC's sampling distribution needs no zero-centering (pp. 328–331). — Diff vs notes: matches. OK.
- 10. FROM MEMORY: Type I error (trade a worthless rule — uncompensated risk) is worse than Type II (miss a good rule — opportunity loss) because lost capital ends the game (p. 238). — Diff vs notes: matches. OK.
- End: drift=0 after 0 corrections over 10 summaries.

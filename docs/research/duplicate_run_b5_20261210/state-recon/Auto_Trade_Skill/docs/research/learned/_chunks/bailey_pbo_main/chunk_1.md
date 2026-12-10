# chunk_1 pages 1-34

## Coverage
- actionable: 32 pages (2-33)
- skipped: 2 pages (1: title page, author names and affiliations only; 34: references [28]-[36] only)

## Distilled notes

### p.1 (skipped: title page, author names and affiliations only)
- [analysis/operations] Metadata only: "The Probability of Backtest Overfitting" by David H. Bailey, Jonathan M. Borwein, Marcos Lopez de Prado and Qiji Jim Zhu, revised February 27, 2015 — this 34-page digest is the SSRN working revision, not the JCF 2017 published version.

### p.2 (actionable)
- [principle/validation] Abstract: standard statistical devices against regression overfitting (e.g. hold-out) are unreliable and inaccurate for investment backtests; the paper contributes (1) a general framework to assess the probability of backtest overfitting (PBO) and (2) combinatorially symmetric cross-validation (CSCV), a generic, model-free, non-parametric implementation that produces reasonable PBO estimates across several useful examples.
- [definition/validation] Keyword map of the toolset: probability of backtest overfitting, Sharpe ratio, minimum backtest length, performance degradation — the framework quantifies how likely a selected backtest capitalizes on noise rather than signal.
- [analysis/operations] Version note: this Feb-2015 revision contains NO strategies A-J with their PBOs, NO Hartigan dip-test stationarity analysis and NO MinBTL derivation (those belong to the 2017 JCF text); MinBTL appears here only as a closing mention (p.30).

### p.3 (actionable)
- [quote/psychology] Epigraph (Wittgenstein, Philosophical Investigations): "No course of action could be determined by a rule, because every course of action can be made to accord with the rule" — any backtest outcome can be rationalized post hoc, hence the need for a formal overfit probability.
- [setup/analysis] Backtest defined: a historical simulation of how an algorithmic strategy would have performed, used to evaluate risk/reward before committing funds; cheap HPC makes testing millions/billions of configurations trivial, producing an alarming rise of false positives in academic publications (The Economist).
- [setup/analysis] Motivating example: a CTA-style crossing-moving-average trend strategy has at least five fittable parameters — two MA sample lengths, entry threshold, exit threshold, stop-loss — so combinations across thousands of securities number in the billions (MACD-type indicators rest on the same principle).
- [rule/validation] A 5% false-positive probability holds only when the Neyman-Pearson test is applied exactly once; re-applying it billions of times to the same data makes false positives almost certain.

### p.4 (actionable)
- [principle/analysis] Financial discoveries live in low signal-to-noise regimes (driven lower by competition), so hypothesis tests need large samples — unlike classical mechanics, where signal dominates noise and Newton needed no statistics.
- [principle/analysis] The probability of false positives rises with the number of tests on the same data (Miller); researchers run millions of regressions on a finite number of datasets without multiplicity control (Sala-i-Martin), supporting Ioannidis's "most published research findings are false".
- [analysis/entry] Calibrating parameters to maximize backtest performance under weak SNR selects past noise rather than future signal — an overfit backtest; the LBNL online tool (datagrid.lbl.gov/backtest) demonstrates it: pseudo-random returns plus search over monthly long/short day calendars yields highly profitable IS strategies within a few hundred iterations, with disappointing OOS.
- [rule/operations] Published backtests almost never declare the number of trials behind a discovery; unreported and uncontrolled trials mean published findings are probably false positives.

### p.5 (actionable)
- [principle/psychology] Incentive problem: researchers (tenure, fund-raising) have little reason to expose overfitting, and some feign control with inappropriate techniques exploiting sponsors' ignorance — hence editors and investors should demand a PBO estimate with every submitted backtest.
- [definition/validation] Event of backtest overfitting: the configuration that delivers maximum IS performance systematically underperforms the remaining configurations OOS — the IS "optimum" is tied so closely to training-set noise that further optimization becomes pointless or detrimental for extracting the signal.
- [setup/validation] Framework architecture (Sec 2.1): overfitting modeled on an abstract probability space whose sample space is pairs of IS/OOS test results; null hypothesis = overfitting HAS taken place; PBO = the conditional probability that the selected strategy underperforms the median OOS while remaining optimal IS; the same framework also yields performance decay, probability of loss and stochastic dominance.

### p.6 (actionable)
- [definition/analysis] PBO is Bayesian: overfitting is a deterministic fact, but given empirical evidence and priors one infers the posterior probability that it occurred — the sense in which a probability attaches to a non-random event (information theory / ML practice, e.g. MacKay).
- [principle/validation] Why CSCV: backtests come from many model families, so the test must be generic (no trading rule or forecasting equation required), model-free and non-parametric; it needs only time series of backtested performance, avoids the credibility problem of a fixed hold-out by swapping ALL IS/OOS datasets, outputs a bootstrapped distribution of the OOS performance measure, and works with any metric (the Sharpe ratio is only the example).
- [definition/validation] Hold-out ("test set") method defined: withhold part of the sample for OOS validation and "reject" the overfit hypothesis if IS and OOS performance are congruent — simple, but unsatisfactory (five-part critique on p.7).

### p.7 (actionable)
- [exception/validation] Hold-out flaws 1-2: if the data is public, the "hold-out" almost surely entered the IS set already; even with clean data, every seasoned researcher knows how the OOS period actually went and that knowledge leaks into design, consciously or not (Schorfheide and Wolpin).
- [exception/validation] Hold-out flaws 3-4: inadequate for small samples — Weiss and Kulikowski: do not apply below 1,000 observations (a weekly strategy needs 20+ years), and Van Belle and Kerr show high variance of hold-out estimation error (an unlucky split refutes valid or validates invalid strategies); also, a conclusive OOS must consume a large sample share, discarding either the most recent (most representative) observations (end-of-series OOS) or testing the least representative data (start-of-series OOS).
- [exception/validation] Hold-out flaw 5 (fatal): with more than one configuration tried, overfitting is always present (Bailey et al. proof), and hold-out ignores the number of trials — so "is this backtest overfit?" has no true/false answer, only a non-null probability that depends on the trials, exactly the input hold-out discards.
- [analysis/validation] Second practitioner approach: model the underlying variable with pseudorandom scenarios and score the strategy across them (Carr and Lopez de Prado give a valid application) — a distribution of outcomes instead of one OOS estimate.

### p.8 (actionable)
- [exception/operations] Pseudorandom-scenario drawbacks: the generator itself can be overfit, may miss relevant statistical features, and needs costly per-variable customization; some retail platforms imitate it with fractal-interpolated tick data.
- [analysis/validation] Econometric multiplicity literature (White's Reality Check, Romano et al. stepwise multiple testing, Harvey et al.) adjusts p-values of regression coefficients for trial multiplicity — valuable when the trading rule is an econometric specification, but investment strategies generally lack algebraic characterization (regression-tree decisions need graph-theoretic hierarchies); CSCV shares the same philosophy of assessing overfit probability.
- [setup/operations] Paper map: Sec 2 framework (2.1) + CSCV (2.2); Sec 3 other overfit statistics; Sec 4 CSCV features vs ML methods; Sec 5 limitations; Sec 6 practical application; Sec 7 conclusions; the MC and EVT accuracy studies live in the companion appendices (ssrn 2568435).

### p.9 (actionable)
- [setup/validation] Measure-theoretic frame (Sec 2.1): probability space (T, F, Prob) whose sample space T is the set of pairs of IS/OOS samples; N strategies ranked by a fixed performance measure (e.g. SR) through random vectors R (IS) and R_bar (OOS); for finite T one may take F = power set with uniform Prob, though no assumptions are forced at this stage.
- [definition/validation] Ranking space: Omega = the N! permutations of (1..N) representing rankings of the N strategies; r and r_bar map each sample to its IS/OOS rank vectors; example — N=3, R_c = (0.5, 1.1, 0.7), R_bar_c = (0.6, 0.7, 1.3) gives r_c = (1,3,2) and r_bar_c = (1,2,3).
- [definition/validation] Optimal-IS event: Omega*_n = {f in Omega | f_n = N} — the rankings in which strategy n is optimal IS.
- [definition/validation] Definition 2.1 (backtest overfitting): the selection process overfits when the IS-optimal strategy's expected OOS rank falls below the median — sum_{n=1..N} E[r_bar_n | r_bar in Omega*_n] * Prob[r_bar in Omega*_n] <= N/2 (digest prints r without the bar; the OOS ranking is meant).

### p.10 (actionable)
- [definition/validation] Definition 2.2 (probability of backtest overfitting): PBO = sum_{n=1..N} Prob[r_bar_n < N/2 | r_bar in Omega*_n] * Prob[r_bar in Omega*_n] — the non-null probability that the IS-optimal strategy ranks below the OOS median; a selection process that overfits is in fact detrimental.
- [condition/validation] Scope caveat: "IS" in these definitions is the subset of observations used to SELECT the best of N configurations — not the period on which the underlying model was calibrated (MA windows, forecasting regression); overfitting is thereby defined on the strategy-selection process, which is why it is model-free and non-parametric.
- [setup/validation] Sec 2.2 motivation: a researcher tries N model configurations (MA sample lengths, entry/exit thresholds, stop losses, holding periods, sampling frequencies...) and picks one by a performance criterion such as SR; turning the abstract PBO into a number requires a scheme for selecting IS/OOS sample pairs.

### p.11 (actionable)
- [process/validation] CSCV step 1 — build M: a real-valued (T x N) matrix, column n = P&L series of trial n over t=1..T; only two conditions: (i) a TRUE matrix (equal row counts, observations synchronous across all N columns per row) and (ii) the selection metric must be estimable on subsamples of each column (for SR the IID-Normal assumption must hold on slices; trials trading at different frequencies must be aggregated to a common index t=1..T).
- [process/validation] CSCV step 2 — partition: split M by rows into an EVEN number S of disjoint submatrices M_s, s=1..S, each of order (T/S x N).
- [process/validation] CSCV step 3 — combinatorics: form every combination C_S of the S submatrices taken S/2 at a time; count C(S, S/2) = S!/((S/2)!*(S/2)!) = prod_{i=0..S/2-1} (S-i)/(S/2-i) (Eq. 2.3); S=16 gives 12,780 combinations as printed (exact C(16,8) = 12,870 — typo repeated on p.22); each combination c consists of S/2 submatrices.
- [process/validation] CSCV step 4a — training set: for combination c, J = its S/2 submatrices joined in their ORIGINAL order, a (T/2 x N) matrix on which the IS optimum will be chosen.

### p.12 (actionable)
- [process/validation] CSCV step 4b — testing set: J_bar = every row of M not in J, again in original order; row order is irrelevant for SR but matters for path-dependent metrics (e.g. return/maximum-drawdown ratio).
- [process/validation] CSCV steps 4c-4d — ranks: compute the N-vector of performance statistics on J -> IS ranks r_c, and repeat on J_bar -> R_bar_c, OOS ranks r_bar_c (the digest's step 4c labels J "the testing set" — an OCR/typo swap; the coherent reading is J = training/IS, J_bar = testing/OOS, since r_c must be the IS ranking that selects n*).
- [parameter/validation] CSCV steps 4e-4g — logit: find n* with r_{n*} in Omega*_{n*} (best performing strategy IS); relative rank omega_bar_c = r_bar_{n*}/(N+1) in (0,1) — the OOS rank of the IS-chosen strategy normalized by N+1; logit lambda_c = ln(omega_bar_c/(1 - omega_bar_c)); HIGH lambda = consistency between IS and OOS performance = low overfitting.
- [process/validation] CSCV step 5 — logit distribution: f(lambda) = (sum_{c in C_S} chi_{lambda}(lambda_c)) / #(C_S), the relative frequency of each logit across all combinations, normalized so the integral over all lambdas is 1 — the deterministic OOS-rank distribution every overfit statistic reads off.

### p.13 (actionable)
- [figure/validation] Fig 1 (p.13): "Generating the CS symmetric combination" — with S=4 subsamples A,B,C,D the C(4,2)=6 combinations each split into a training pair and a testing pair; every training subset combination is re-used as a testing subset and vice versa (possible because the halves are equal size).
- [definition/validation] Sec 3: the framework yields four complementary overfit statistics — (1) PBO: probability the IS-optimal configuration underperforms the median of the N configurations OOS; (2) performance degradation; (3) probability of loss; (4) stochastic dominance.
- [parameter/validation] PBO estimate from CSCV: phi = integral_{-inf}^{0} f(lambda) dlambda — the negative-logit mass, i.e. the rate at which IS-optimal strategies underperform the OOS median.

### p.14 (actionable)
- [analysis/validation] Placebo analogy: the OOS ranking plays the role of the medical-trial placebo; a genuinely helpful backtest lets the IS optimum beat most of the N trials OOS (lambda_c > 0); phi ~= 0 means no significant overfitting, phi ~= 1 a high likelihood of overfitting.
- [checklist/validation] Three uses of PBO: (i) reject models with PBO > 0.05 (customary Neyman-Pearson threshold); (ii) use PBO as a prior probability in Bayesian applications (e.g. deriving the posterior probability of a model's forecasts); (iii) weight a portfolio of strategies by (1 - PBO), 1/PBO or a similar scheme.
- [rule/validation] Performance degradation: each combination yields the pair (R_{n*}, R_bar_{n*}); R_{n*} is the IS maximum but R_bar_{n*} is not necessarily the max of R_bar; the regression R_bar_{n*} = alpha + beta*R_{n*} + eps has NEGATIVE beta in most practical cases (compensation/memory effects) — the model is so fit to past noise that it is unfit for future signal, and the more overfit, the more memory accumulates against future performance.
- [definition/validation] Probability of loss: Prob[R_bar_{n*} < 0] across combinations; it can be high even when phi ~= 0 — OOS performance poor for reasons other than overfitting.

### p.15 (actionable)
- [figure/validation] Fig 2 (p.15): performance degradation scatter (SR_IS vs SR_OOS per combination) plus the distribution of logits for an overfit strategy — caption warns that even with phi ~= 0 the OOS probability of loss can be high (poor OOS performance for non-overfitting reasons).

### p.16 (actionable)
- [analysis/validation] Fig 2 numbers (upper plot): 100% of SR_IS positive but about 78% of SR_OOS negative; SR_IS spans 1-3 — high IS Sharpe says NOTHING about representativeness, and no SR_IS threshold escapes overfitting (higher SR_IS correlates with LOWER SR_OOS); the metric is generic (Sortino, Jensen's alpha, PSR, ...).
- [figure/validation] Fig 2 lower plot: distribution of logits with PBO = 74% for the same strategy.
- [analysis/validation] Fig 3 real-strategy contrast (numbers stated in p.16 text): OOS probability of loss about 3%, IS-selected configurations below the OOS median only 4%, a much shallower regression slope, printed PBO 0.04% (inconsistent with the 4% figure — OCR/typo suspect, likely 4%) — unlikely to be significantly overfit.

### p.17 (actionable)
- [figure/validation] Fig 3 (p.17): performance degradation and distribution of logits for the real investment strategy — graphic only in the text layer; all numbers are in the p.16 text.

### p.18 (actionable)
- [definition/validation] Sec 3.3 stochastic dominance: tests whether IS optimization beats RANDOM selection without strong utility assumptions (Hadar and Russell) — does the distribution of R_bar_{n*} across all combinations dominate the distribution of all R_bar?
- [definition/validation] First-order stochastic dominance: Prob[R_bar_{n*} >= x] >= Prob[Mean(R_bar) >= x] for all x, with strict inequality for some x; verify visually — the CDF of R_bar_{n*} is never above the CDF of R_bar and is strictly below somewhere; sufficient for any decision maker with a weakly increasing utility function.
- [definition/validation] Second-order stochastic dominance: SD2[x] = integral_{-inf}^{x} (Prob[Mean(R_bar) <= t] - Prob[R_bar_{n*} <= t]) dt >= 0 for all x, > 0 somewhere (digest evaluates both terms at x); sufficient for risk-averse decision makers with weakly increasing utility.
- [analysis/validation] Fig 4 reading (overfit example): at every OOS SR level the proportion of optimized configurations is greater than that of non-optimized — the probabilistic mass of the selected sits left of the overall; neither first-order nor second-order dominance holds, so the overall OOS distribution beats the selection procedure, a clear sign of overfitting.

### p.19 (actionable)
- [figure/validation] Fig 4 (p.19): stochastic dominance example 1 — red CDF (selected configurations), blue CDF (all configurations), green SD2 curve, computed on the same backtest as Fig 2.
- [analysis/validation] Fig 5 counter-example (same real strategy as Fig 3): the selection procedure added value — the selected configurations' OOS distribution clearly dominates the overall OOS distribution; first-order dominance is a sufficient condition for second-order, and the SD2 plot is consistent with that.
- [setup/operations] Sec 4 opening: CSCV combines machine learning (combinatorial optimization, jackknife, cross-validation) and decision theory (logistic function, stochastic dominance); the standard CV baselines are k-fold cross-validation (K-FCV) and leave-one-out cross-validation (LOOCV).

### p.20 (actionable)
- [figure/validation] Fig 5 (p.20): stochastic dominance example 2 graphic.
- [exception/validation] Why not K-FCV/LOOCV: the Sharpe ratio must be computed on each T/k test set, so k must be small enough for a reliable estimate — but small k collapses K-FCV into the rejected hold-out; LOOCV is K-FCV with k = T, and no reliable performance metric exists on a single OOS observation.
- [rule/validation] CSCV's difference, advantage 1: it generates C(S, S/2) testing sets of size T/2 by recombining the S slices — training and testing sets are EQUAL size, so IS and OOS estimates carry comparable accuracy (hold-out evaluates OOS with less accuracy than it used to pick the winner).

### p.21 (actionable)
- [rule/validation] CSCV advantages 2-6: (2) SYMMETRY — every training set is re-used as a testing set and vice versa, so any performance decline can only result from overfitting, not arbitrary train/test discrepancies; (3) TIME STRUCTURE — no random allocation of observations to subsamples, so time-dependence and seasonal features survive; (4) DETERMINISM — each logit derives from one combination, CSCV run twice gives identical results, and phi is a single independently replicable number (jackknife-like); (5) DISPERSION of the logit distribution measures the robustness of the selection procedure (robust selection -> consistent OOS rankings -> similar logits); (6) MODEL-FREE and NON-PARAMETRIC — no forecasting model or error definition, no distributional assumption, via the logit (log-odds of relative ranks), the inverse of the sigmoidal logistic CDF that resembles the cumulative Normal.
- [definition/validation] Informationless baseline: if the omega_c are near-uniform (the backtest carries no information), the logit distribution approximates the standard Normal; a good backtest shifts the logit mass significantly positive with only marginal left-tail coverage of negative values, phi ~= 0.
- [parameter/validation] Key parameter S: it sets both the number of (T/S x N) submatrices and the number of logits C(S, S/2); S must be large enough that the combination count suffices to draw inference.

### p.22 (actionable)
- [parameter/validation] S trade-off and examples: too small underrepresents the left tail; too large shreds seasonal/time structure across partitions; over 6 years of data, S=24 gives partitions longer than a quarter each (preserving daily/weekly/monthly effects) and 2,704,156 logits; for quarterly effects use S=12 (924 logits) and/or double T.
- [parameter/validation] Logit-count accuracy: f(lambda) is a proportion estimated on N logits with sigma[p_hat] = sqrt(p(1-p)/N) (Gelman and Hill), worst case p=1/2 -> sqrt(1/(4N)); S=16 gives 12,780 logits (printed; exact C(16,8) = 12,870), sigma[f(lambda)] < 0.0045 and less than 0.01 estimation error at 95% confidence; on 4 years of daily data S=16 equals quarterly partitions preserving the serial correlation structure — S=16 is a reasonable default.
- [parameter/validation] Key parameter N (trials/columns of M): must be large enough to give omega_c granularity; too few trials -> few discrete logits -> discontinuous f(lambda) and extra estimation error in phi; to resolve phi < 1/10 the logit range must exceed 10, so N >> 10 is required.
- [rule/validation] Key parameter T: PBO compares T/2-observation halves against their complements, so T should be DOUBLE the number of observations the investor would otherwise use to choose a model configuration or forecasting specification.

### p.23 (actionable)
- [exception/validation] Design limitation 1: CSCV's symmetry (equal-size, symmetric-method split) is not a one-size-fits-all solution — for some backtests K-FCV or other methods may fit better.
- [exception/validation] Design limitation 2: symmetric layering into S subsamples can obscure the characterization when the performance series has strong autocorrelation, especially for large S.
- [exception/validation] Design limitation 3: CSCV weights all sample statistics equally — natural and reasonable without priors, but with prior knowledge of the performance-measure distribution, model-specific splits and unequal strip weights would be more accurate (e.g. a PBO framework tailored to a known forecasting equation).

### p.24 (actionable)
- [rule/operations] Application limitation 1 (disclosure): report ALL trials actually conducted — the file-drawer problem; hiding trials biases every omega_c and UNDERESTIMATES the overfit (like dropping drug-trial subjects after seeing the drug failed); adding doomed filler trials to flatter one configuration biases too; for guided searches, columns of M must be each search's CONVERGED final outcome, not intermediate steps; rule of thumb — backtest as many theoretically reasonable configurations as is feasible.
- [exception/validation] Application limitation 2: CSCV does not evaluate the correctness of the backtest itself — bad assumptions (incorrect transaction costs, data not available at decision time) corrupt the assessment.
- [exception/validation] Application limitation 3: only structural breaks INSIDE the T-window are captured; a break outside the dataset leaves the whole sample in one regime, so a strategy overfit to that regime passes undetected — the backtest dataset must be representative of future states of the modeled variable.
- [exception/validation] Application limitation 4: a high PBO proves overfitting AMONG the N tested strategies, not the absence of skill — all N can carry high but similar Sharpe ratios, driving PBO up while skillful strategies coexist ("overfitting among many skillful strategies").

### p.25 (actionable)
- [rule/psychology] Misuse warning (limitation 5): never use CSCV to guide the search for an optimal strategy — "when a measure becomes a target, it ceases to be a good measure" (Strathern); ANY counter-overfitting technique adopted as a selection objective re-creates overfitting; CSCV evaluates the quality of a selection process, and PBO must not become its objective function.
- [setup/validation] Practical application (Sec 6): optimal monthly trading rule over four parameters — Entry day [1..22], Holding period [1..20], Stop loss [0..10], Side {-1,+1} — a four-dimensional mesh of 8,800 combinations; 1,000 daily prices (~4 years) drawn from a random walk.
- [analysis/validation] Case 1 (no real effect): optimum Entry=11, Holding=4, Stop loss=-1, Side=long; annualized SR 1.27 with PSR-Stat 2.83 (<1% probability the true SR is below 0) — significant at ANY confidence level, yet Fig 7 shows ~53% of SR_OOS negative (all SR_IS positive, 1-2.2) and Fig 8 a PBO as high as 55%.

### p.26 (actionable)
- [figure/validation] Fig 6 (p.26): backtested performance of the seasonal strategy, example 1.
- [analysis/validation] Case 1 verdict: Fig 9 shows the optimized OOS SR distribution does NOT dominate the overall OOS SR distribution — consistent with a random walk whose serial independence makes any "seasonality" coincidental; CSCV succeeded in diagnosing the backtest as overfit.
- [setup/validation] Case 2 (real effect planted): same random walk with the first 5 daily returns of each month re-centred at a quarter of a standard deviation; optimum Entry=1, Holding=4, Stop loss=-10, Side=long; annualized SR 1.54 (digest prints the comparison "1.54 vs. 1.3" for the overfit case, whose p.25 value was 1.27) and only 13% of OOS SR negative (Fig 11).

### p.27 (actionable)
- [figure/validation] Fig 7 (p.27): case 1 performance degradation scatter.
- [analysis/validation] Case 2 verdict: Fig 12 logit distribution gives a PBO of only 13% and Fig 13 shows the IS-optimal configurations' OOS SR clearly dominates the overall OOS SR — CSCV correctly recognized a valid backtest with minimal performance inflation.
- [rule/operations] Moral: overfit backtests are trivially easy to manufacture when answering ordinary questions (seasonality here; trend, momentum, mean-reversion, event effects similarly); stay critical of any backtest or researcher that does not report PBO results.

### p.28 (actionable)
- [figure/validation] Fig 8 (p.28): case 1 logit distribution graphic.
- [analysis/validation] Conclusions: extends the Bailey-Lopez de Prado PSR (probability that a Sharpe ratio is inflated) and MinTRL (minimum track record length for SR significance) program to backtests; PBO recapped as the probability that the IS-optimal strategy underperforms the OOS average (text prints "mean"; Definitions 2.1-2.2 use the median rank) — the CSCV estimate is generic, symmetric, model-free and non-parametric.

### p.29 (actionable)
- [figure/validation] Fig 9 (p.29): case 1 absence-of-dominance graphic.
- [analysis/validation] Conclusions continued: CSCV accuracy was validated two ways — on a single dataset it matches PBO computed over many independent samples (Monte Carlo), and it matches PBO derived directly from the Extreme Value distribution of IS-optimal performance (EVT), with relatively small errors; the framework also covers performance degeneration, probability of loss and stochastic dominance, while CSCV's limitations leave room for structured, model-specific implementations.

### p.30 (actionable)
- [figure/validation] Fig 10 (p.30): case 2 backtested performance graphic; references [1]-[4] begin (Notices of the AMS pseudo-mathematics paper, Sharpe Ratio Efficient Frontier, Deflated Sharpe Ratio, Stochastic Flow Diagrams).
- [rule/operations] Closing call: compute and control for PBO and MinBTL BEFORE reporting any backtest result — the only MinBTL mention in this text layer (no derivation here; see version note p.2).

### p.31 (actionable)
- [figure/validation] Fig 11 (p.31): case 2 performance degradation with monthly effect; page otherwise carries references [5]-[12] (Calkin-Lopez de Prado stochastic flows, Carr-Lopez de Prado, Doyle-Chen wandering weekday, Embrechts et al., Feynman, Gelman-Hill, Hadar-Russell, Harris).

### p.32 (actionable)
- [figure/validation] Fig 12 (p.32): case 2 logit distribution graphic; page otherwise carries references [13]-[20] (Harvey-Liu backtesting, Harvey-Liu-Zhu cross-section, Hawkins, Hirsch, Ioannidis, Leinweber-Sisk, Leontief, Lo).

### p.33 (actionable)
- [figure/validation] Fig 13 (p.33): case 2 dominance graphic; page otherwise carries references [21]-[27] (Lopez de Prado-Peijan, Lopez de Prado-Foreman EF3M, MacKay, Mayer et al. elephant, Miller, Resnick, Romano-Wolf).

### p.34 (skipped: references [28]-[36] only)
- [analysis/operations] Bibliography tail (Sala-i-Martin two million regressions; Schorfheide-Wolpin holdout; Stodden et al. reproducibility; Strathern; The Economist; Van Belle-Kerr; Weiss-Kulikowski; White Reality Check; Wittgenstein) — citation graph only.

## Recall audit
- 20 closed-book summaries written FROM MEMORY first, one line each with recalled page cites:
1. (p.2) Hold-out is unreliable and inaccurate for backtests; the paper gives a general PBO framework plus CSCV, a generic, model-free, non-parametric implementation.
2. (p.3) Wittgenstein epigraph; CTA crossing-MA example with five parameters (two MA lengths, entry threshold, exit threshold, stop-loss) -> billions of combinations; the 5% false-positive rate is valid only for a single test application.
3. (p.4) Repeated testing on the same data makes false positives almost certain (Miller, Ioannidis, Sala-i-Martin); financial SNR is low (unlike Newtonian mechanics); LBNL tool finds profitable monthly-calendar strategies in pure noise; published backtests rarely disclose trial counts.
4. (p.5) Overfitting event = IS-optimal configuration systematically underperforms the others OOS; probability space over IS/OOS pairs; null hypothesis = overfitting has occurred; PBO = conditional probability of sub-median OOS given IS-optimality; framework also yields performance decay, probability of loss, stochastic dominance.
5. (p.6) PBO read Bayesianly (posterior probability of a deterministic fact); CSCV needs only P&L time series, swaps ALL IS/OOS subsets instead of a fixed hold-out, works with any performance metric.
6. (p.7) Hold-out's five flaws: public data already used IS; researcher knows the OOS period; small samples (Weiss-Kulikowski <1,000 observations, weekly -> 20 years; Van Belle-Kerr high error variance); OOS placement loses the most recent or tests the least representative data; ignores the number of trials.
7. (p.8) Pseudorandom-scenario modeling: distribution of outcomes but generator may be overfit/incomplete/costly; econometric multiplicity fixes (White Reality Check, Romano-Wolf, Harvey) adjust p-values but assume algebraic specifications that strategies lack.
8. (p.9) Framework: probability space (T, F, Prob) of IS/OOS pairs; ranking space Omega = N! permutations; example N=3: R=(0.5,1.1,0.7), R_bar=(0.6,0.7,1.3) -> r=(1,3,2), r_bar=(1,2,3); Omega*_n = {f: f_n = N}; Def 2.1: overfit iff sum E[r_bar_n | Omega*_n]*Prob[Omega*_n] <= N/2.
9. (p.10) Def 2.2: PBO = sum Prob[r_bar_n < N/2 | Omega*_n]*Prob[Omega*_n]; "IS" = the selection subset, not the model-calibration window; definition is model-free and non-parametric.
10. (p.11) CSCV steps 1-3: M is (T x N) with synchronous columns and slice-estimable metric; even number S of (T/S x N) submatrices; all C(S, S/2) combinations (Eq. 2.3; S=16 -> 12,780 printed, exact 12,870); training set J = S/2 submatrices in original order.
11. (p.12) Steps 4-5: testing set J_bar = complement rows in order (order matters for drawdown-type metrics); R_c -> IS ranks r_c, R_bar_c -> OOS ranks r_bar_c; n* = IS optimum; omega_bar_c = r_bar_{n*}/(N+1) in (0,1); lambda_c = ln(omega_bar/(1-omega_bar)); f(lambda) = relative frequency over C(S, S/2), integrates to 1.
12. (p.13-14) Four statistics: PBO (phi = integral_{-inf}^0 f(lambda) dlambda), performance degradation, probability of loss, stochastic dominance; PBO uses: reject if > 0.05, Bayesian prior, weight by (1-PBO) or 1/PBO; degradation regression slope beta < 0 (memory effects); Prob[R_bar_{n*} < 0] can be high even with phi ~= 0.
13. (p.16) Fig 2 example: 100% SR_IS positive, ~78% SR_OOS negative, SR_IS in 1-3 (tells nothing), higher SR_IS <-> lower SR_OOS, PBO 74%; Fig 3 real strategy: ~3% loss probability, 4% below median, printed PBO 0.04% (vs the 4% — OCR suspect).
14. (p.18) FSD: Prob[R_bar_{n*} >= x] >= Prob[Mean(R_bar) >= x] for all x, strict somewhere; SSD: SD2[x] = integral (Prob[Mean <= t] - Prob[R_bar_{n*} <= t]) dt >= 0; Fig 4: no dominance -> overall distribution beats the selection (overfit sign); Fig 5: real strategy dominates (selection added value).
15. (p.20) vs K-FCV/LOOCV: reliable SR on T/k test sets forces small k, collapsing to hold-out; LOOCV (k=T) has no reliable single-observation metric; CSCV makes C(S, S/2) equal-size T/2 test sets (advantage 1: comparable IS/OOS accuracy).
16. (p.21) Advantages 2-6: symmetry (train sets re-used as test sets -> decline only from overfitting); time structure preserved (no random allocation); deterministic replicable logits; dispersion = robustness; model-free and non-parametric via the logit of relative ranks (inverse sigmoidal logistic).
17. (p.21) Baseline: near-uniform omega (informationless backtest) -> logits approximately standard Normal; good backtest -> logits centered significantly positive with marginal negative tail, phi ~= 0.
18. (p.22) S trade-off: too small underrepresents the left tail, too large shreds seasonality; S=24 -> 2,704,156 logits (partitions over a quarter on >6y data); S=12 -> 924; sigma[p_hat] = sqrt(p(1-p)/N), worst sqrt(1/(4N)); S=16 -> sigma[f(lambda)] < 0.0045, <0.01 error at 95%; S=16 default.
19. (p.22-25) N >> 10 to resolve phi < 0.1; T = double the selection window; limitations: symmetry not universal, autocorrelation hurts large S, equal weights vs informed weights; disclose ALL trials (file drawer; guided searches contribute converged outcomes only); no correctness check (costs, look-ahead); breaks outside T invisible; high PBO can coexist with skillful strategies; never optimize on PBO (Strathern: measure becomes target).
20. (p.25-30) Application: 8,800-combo monthly seasonal strategy; random-walk case (Entry 11, Hold 4, Stop -1, long): SR 1.27, PSR-Stat 2.83, yet ~53% OOS negative, PBO 55%, no dominance; planted effect (first 5 days of month +0.25 sd; Entry 1, Hold 4, Stop -10, long): SR 1.54, 13% OOS negative, PBO 13%, clear dominance; conclusions extend PSR/MinTRL and demand PBO + MinBTL control before reporting backtests.
- Diff pass: all 20 re-checked against the digest. 2 corrections: (1) summary 13 initially cited the "PBO 74%" figure to p.15 — that page holds only the Fig 2 graphic; the 74% statement is in the p.16 text, cite fixed; (2) summary 20 initially recalled the case-2 SR comparison as "1.54 vs 1.27" — the digest prints "(1.54 vs. 1.3)" on p.26, wording fixed (1.27 is the p.25 value; rounding flagged). Interpretation flags (not drift): Def 2.1 digest drops the bar on r (OOS ranking intended); CSCV step 4c swaps the J/J_bar labels (J = training/IS is the coherent reading); C(16,8) printed 12,780 twice vs exact 12,870; conclusions print "mean OOS" where Definitions 2.1-2.2 use the median rank; Fig 3's PBO prints 0.04% against a stated 4% below-median proportion.
- drift=0 after 2 corrections over 20 summaries.

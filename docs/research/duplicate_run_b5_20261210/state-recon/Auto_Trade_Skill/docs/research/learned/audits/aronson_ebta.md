# Recall audit S8: aronson_ebta

Book: *Evidence-Based Technical Analysis: Applying the Scientific Method and Statistical Inference to Trading Signals* (David R. Aronson). Method: per-chunk closed-book summaries (drafted from memory, then diffed against the committed digest slice); sections below are the committed per-chunk audits.

### chunk_1.md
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

### chunk_2.md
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

### chunk_3.md
## Recall audit
- 1. Closed book: Case study tested ~6,400 TA rules on the S&P 500 from 1980 to 2005 and found zero statistically significant rules at the 0.05 level after data-mining adjustment (p.390, p.442). — Verified: 6,402 rules, Nov 1, 1980-Jul 1, 2005; best rule E-12-28-10-30 10.25% annualized, WRC p=0.8164. No correction needed.
- 2. Closed book: The mining-aware sampling distribution for the best of N worthless rules is centered near 11% annualized, not 0%, so ~15%/yr was needed for significance (p.443-444). — Verified: distributions centered ~11%; >15% significant at 0.05, >17% at p<0.001. No correction needed.
- 3. Closed book: Trend rules = channel breakouts over 11 look-backs (3 to 205 days, ~1.5 ratio) applied to 39 series, traditional plus inverse versions (p.399, p.421). — Verified: 858 trend rules; spans 3, 5, 8, 12, 18, 27, 41, 61, 91, 137, 205. Correction applied during drafting: initially recalled "13 look-backs"; fixed to 11.
- 4. Closed book: E rules use CN(LMA(input,4),N) inputs with threshold displacements 10/20 around 50 and CN spans 15/30/60, giving 2,808 rules (p.422, p.430). — Verified: 12 types × 39 series × 2 displacements × 3 spans. No correction needed.
- 5. Closed book: Divergence indicator required double channel normalization, CN{CN(series1,n) − CN(SPX,n), 10n}, to standardize fluctuation ranges across 38 companion pairs (p.438-439). — Verified: second look-back = 10× first; 2,736 D rules. No correction needed.
- 6. Closed book: Walk-forward complexity search uses training/testing/validation; validation set, untouched by parameter and complexity searches, provides the unbiased performance estimate (p.459, p.462). — Verified: inner loop parameters, outer loop complexity. Correction applied during drafting: initially wrote "two data segments suffice for complexity search"; fixed — two segments suffice only for fixed-complexity parameter optimization.
- 7. Closed book: Cooper's liquidity-premium pattern — sharp two-week declines on falling volume predict next-week bounces — was validated walk-forward out-of-sample 1978-1993, 44.95%/yr vs 17.91% buy-and-hold (p.387). — Verified. No correction needed.
- 8. Closed book: MLM index = monthly 12-month MA crossover on 25 commodities back to the 1960s; Kestner found trend-following Sharpe 0.604 futures vs 0.046 stocks 1990-2001, supporting hedge risk-transfer premium (p.385-387). — Verified. No correction needed.
- 9. Closed book: Meehl/Sawyer/Camerer/Grove-Meehl line: statistical models match or beat clinical experts in ~96% of 136 studies; Camerer's nine-field mean correlation 0.64 vs 0.33 (p.467-469). — Verified. Correction applied during drafting: initially attributed the 3.76× figure to information ratio; fixed to r² comparison (0.64²/0.33²).
- 10. Closed book: Behavioral-finance hypotheses — BSV (conservatism then sample-size neglect), DHS (endowment/confirmation/self-attribution on private signals), HS (news watchers + momentum traders) — all predict systematic price motion and were confirmed where refutable (p.376-381). — Verified: DHS/BSV refutable prediction that reversal profits cluster at news releases was confirmed. No correction needed.
- End: drift=0 after 3 corrections over 10 summaries.

## Figure inventory (50 figures, all rendered in text layer; needs_ocr=0)
Figs 7.6-7.15 (pp.354-387), 8.1-8.30 (pp.396-439), 9.1-9.10 (pp.443-471).

**Book-level audit result: 30 closed-book summaries total, drift=0 after 5 corrections.**

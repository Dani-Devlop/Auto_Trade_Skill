# chunk_1 pages 1-8

## Coverage
- actionable: 8 pages (1-8)
- skipped: 0 pages (none)

## Distilled notes

### p.1 (actionable)
- [setup/validation] Scope note: these appendices validate the CSCV/PBO machinery of the main paper (the CSCV decomposition and lambda-logit derivations themselves live in the main paper, not here). A.1 design principle: build a matrix M of N-1 trials of length T with NULL Sharpe ratio; the Sharpe ratio assigned to the single added (Nth) trial calibrates the overfit regime — SR 0 = full overfit (selecting max-IS cannot improve OOS over the zero median), SR 1 = high overfit, SR 2 = low overfit (IS optimum likely improves over the median).
- [process/validation] Test case 1 (full overfit) recipe: T=1000, N=100; for each trial n=1..100 (a) draw T standard-Normal returns, (b) re-scale and re-centre the vector to Sharpe ratio 0; combine the N vectors into M.
- [analysis/validation] Case 1 outcome: choosing the max-IS trial cannot be expected to beat OOS, and CSCV indeed returns phi -> 1 (the IS "optimum" underperforms the trial median in virtually every case); robustness — raising T to 2000 has no effect and raising N to 200 still gives phi -> 1.

### p.2 (actionable)
- [condition/validation] Test case 2 (high overfit): same null matrix, Nth trial re-scaled/re-centred to SR=1; rationale — a random zero-SR sample over T observations is likely to print, IS, a Sharpe ratio above 1 over T/2 observations (as printed; Bailey et al. 2013), so the selection procedure often crowns a null trial that then underperforms the OOS median.
- [parameter/validation] Case 2 results: Monte Carlo overfit probability 0.7-0.8; N=200 lifts it to 0.75-0.85 (more trials => higher overfit risk => researchers must report every possibility truly tested); T=2000 cuts it to 0.4-0.5 (more observations make IS more informative) — consistent with Proposition 1 and Theorem 1 of Bailey et al. 2013.
- [parameter/validation] Test case 3 (low overfit): Nth trial SR=2 -> MC PBO 0.1-0.2; N=200 -> 0.2-0.3; T=2000 -> 0-0.04; the probability stays non-null because a subsample of the good trial can still underperform another trial's subsample IS, triggering the overfit.
- [analysis/analysis] Regression analogy: M is the analogue of the X matrix of explanatory variables (T rows x N factors) with degrees of freedom T-N — larger T (more dof) lowers overfit risk, larger N (fewer dof) raises it; phi behaves exactly as regression-overfitting intuition predicts.

### p.3 (actionable)
- [process/validation] A.2 accuracy protocol: does CSCV's PBO (estimated by resampling slices of ONE matrix M) equal the true probability that the IS optimum underperforms the OOS median? Two independent benchmarks — (a) Monte Carlo: 1,000 freshly generated (1000x100) matrices M, fraction of experiments whose IS optimum lands below the OOS median; (b) Extreme Value Theory: numerical integration of the max-IS-SR distribution. Ordinal sanity checks hold: raising the Nth trial's SR, cutting N, or raising T all lower PBO.
- [figure/validation] Snippet 1 (p.3-4): Python testAccuracy_MC(sr_base, sr_case) — the hold-out benchmark: length=1000, numTrials=100, numMC=1000; mu = SR/(365.25*5/7), sigma = 1/sqrt(365.25*5/7); per MC run build 99 re-scaled/re-centred null trials plus 1 SR_case trial (each: j *= sigma/std(j); j += mu - mean(j)), split every trial into IS/OOS halves, pick argmax IS SR, count probOverfit += 1 when the winner's OOS SR < median(sr_oos), report probOverfit/numMC.

### p.4 (actionable)
- [figure/validation] Snippet 1 tail (p.4): per-trial sr_is and sr_oos are computed on the two T/2 halves; the winner's OOS SR is accumulated in hist and probOverfit/numMC printed — the quantity a single-matrix CSCV estimate should reproduce.
- [definition/validation] EVT basis: Sharpe ratio estimates asymptotically follow a Gaussian distribution (Bailey et al. 2014); applying the Fisher-Tippet-Gnedenko theorem (the Gaussian belongs to the Gumbel Maximum Domain of Attraction), the maximum IS performance among N alternative backtests is approximated through a Gumbel distribution.
- [setup/validation] EVT experiment setup: N=100, T=1000, SR_n = 0 for n=1..N-1 and SR_N = SR~ > 0; the sample is split into two equal T/2 halves (IS, OOS); a null strategy is selected whenever its IS SR beats the SR~ trial's IS SR.
- [principle/validation] Global-constraint identity: because every trial is re-scaled/re-centred on the WHOLE sample and the halves are equal, SR*_IS + SR*_OOS ~= 2*SR* for the selected strategy with full-sample SR* (i.e. SR*_OOS ~= 2*SR* - SR*_IS; a selected null trial gives SR*_OOS ~= -SR*_IS). The digest prints "SR*_OOS ~= SR* - SR*_IS" — the factor 2 is OCR-dropped but is required by the 2*SR~ boundaries in proposition iii and Eq. 2.
- [condition/validation] Propositions used to compute PBO: (i) Me[SR_OOS] = 0; (ii) a selected null trial underperforms the median iff SR*_IS > 0 (its OOS SR ~= -max_N); (iii) the SR~ trial outperforms iff SR*_IS in (-inf, 2*SR~) and underperforms iff SR*_IS in [2*SR~, inf); (iv) SR*_IS fully determines SR*_OOS, with V[SR*_IS] = V[SR] = (1 + SR~^2/2)/T at unit frequency (code: sqrt((freq + SR~^2/2)/T), freq = 365.25*5/7) and V[SR*_OOS] = 0.

### p.5 (actionable)
- [process/validation] Gumbel calibration by method of moments: max_N = max({SR_n | n=1..N-1}) ~ Gumbel(alpha, beta) with E[max_N] = alpha + gamma*beta and sigma[max_N] = beta*pi/sqrt(6), gamma = Euler-Mascheroni ~ 0.5772; hence beta_hat = sigma_hat[max_N]*sqrt(6)/pi and alpha_hat = E_hat[max_N] - gamma*beta_hat — these parameters model the distribution of the max IS SR out of the N-1 null trials.
- [parameter/validation] PBO by integration (Eq. 2 locally, cross-referenced as "Eq. 16"): phi = phi1 + phi2, where phi1 = integral_{-inf}^{2*SR~} N[SR; (1 + SR~^2/2)/T] * (1 - Lambda[max(0, SR), alpha, beta]) dSR and phi2 = integral_{2*SR~}^{inf} N[SR; (1 + SR~^2/2)/T] dSR; N[.] = Normal density of the SR~ trial's IS SR, Lambda = Gumbel CDF of the null-trial max.
- [analysis/validation] Reading the split: phi1 accounts for selecting IS a null-trial strategy (SR~ trial's IS SR lands below the null max) which underperforms OOS iff SR*_IS > 0 — hence max(0, SR) inside the Gumbel tail; the upper boundary 2*SR~ exists because past it EVERY trial, including the Nth, leads to SR*_OOS below the OOS median, and phi2 absorbs exactly that residual mass (lower boundary 2*SR~).
- [figure/validation] Snippet 2 (p.5-6): Python testAccuracy_EVT(sr_base, sr_case) — "does the same as testAccuracy_MC, but through numerical integration of the base and case distributions" (implements Eq. 2/16).

### p.6 (actionable)
- [process/validation] Snippet 2 internals: parts=1e4, length=1000, freq=365.25*5/7, minX=-10, trials=100, emc=0.57721566490153286; SR distributions dist_base/dist_case = [SR, sqrt((freq + 0.5*SR^2)/length)]; the Gumbel fit is simulated — 10,000 draws of the max of 100 null-trial SRs, then sigma = std(maxList)*sqrt(6)/pi and alpha = mean(maxList) - emc*sigma (method of moments on simulated maxima).
- [process/validation] Snippet 2 integration: prob1 = Riemann sum over x from minX*sigma_case up to 2*SR~ - SR_base of norm.pdf(x; SR~, sigma_case) * (1 - gumbel_r.cdf(x; alpha, beta)), multiplied by the step width; prob2 = 1 - norm.cdf(2*SR~ - SR_base; SR~, sigma_case); output prob1, prob2, prob1+prob2.
- [setup/validation] A.2.3 accuracy-study design: Table 1 sweeps (SR~, T, N) with SR_n = 0 baseline — only the GAP SR~ - SR_n matters, not the absolute SR level; Prob_MC = fraction of 1,000 experiments whose IS optimum underperformed; Prob_EVT comes from the integral and is the more accurate benchmark (derived from the actual distribution of the max SR); EVT and MC never diverge by more than 4.2% absolute.

### p.7 (actionable)
- [process/validation] CSCV accuracy measurement: for every (SR~, T, N) combination CSCV is run on 1,000 independently generated matrices M, giving 1,000 independent PBO estimates summarized as Mean_CSCV and Std_CSCV — a distribution of estimates, explicitly NOT the Monte Carlo benchmark (which yields a single estimate from 1,000 matrices).
- [analysis/validation] Accuracy verdict vs EVT: Mean_CSCV vs Prob_EVT average absolute error 2.1% (std 2.9%); maximum absolute error 9.9% at (SR~, T, N) = (3, 500, 500), where CSCV sits on the conservative side (24.7% vs 14.8%); exactly one case of underestimation (0.1%); median error 0.7%, 5%-tile 0%, 95%-tile 8.51% — conclusion: CSCV estimates PBO accurately, with relatively small errors skewed to the conservative side.

### p.8 (actionable)
- [table/validation] Table 1 (p.8) "CSCV's accuracy": grid SR~ in {0,1,2,3} x T in {500,1000,2500} x N in {10,50,100,500} with columns Mean_CSCV, Std_CSCV, Prob_MC, Prob_EVT, CSCV-EVT. Landmarks: SR~=0 -> PBO 1.000 across the entire grid (Std 0.000-0.001); SR~=1 -> 0.993 (T=500,N=500) down to 0.123 (T=2500,N=10); SR~=2 -> 0.679 down to 0.000; SR~=3 -> 0.247 down to 0.000; CSCV-EVT mostly positive (conservative bias) with max 0.099 at (3,500,500); at every SR~ the PBO falls as T grows and rises as N grows.

## Recall audit
- 10 closed-book summaries written FROM MEMORY first, one line each with recalled page cites:
1. (p.1) A.1 design: N-1 null trials plus one added trial whose SR sets the regime — SR 0 full overfit, SR 1 high, SR 2 low; baseline T=1000, N=100.
2. (p.1) Case 1 (all null): phi -> 1, unchanged by T=2000 or N=200.
3. (p.2) Case 2 (SR=1): max IS SR among the nulls likely exceeds 1 over T/2 obs; MC PBO 0.7-0.8; N=200 -> 0.75-0.85; T=2000 -> 0.4-0.5.
4. (p.2) Case 3 (SR=2): PBO 0.1-0.2; N=200 -> 0.2-0.3; T=2000 -> 0-0.04; regression analogy dof = T-N.
5. (p.3) MC benchmark: 1,000 fresh 1000x100 matrices; fraction of IS optima below the OOS median; Snippet 1 splits each trial in halves, picks argmax IS SR, counts winners below the OOS median (mu = SR/(365.25*5/7)).
6. (p.4) EVT: asymptotically Gaussian SRs + Fisher-Tippet-Gnedenko -> Gumbel max; global constraint ties SR*_OOS to SR*_IS with V[SR*_OOS] = 0.
7. (p.4) Propositions: OOS median 0; null-trial selection underperforms iff SR*_IS > 0; the SR~ trial underperforms iff SR*_IS >= 2*SR~; V[SR] = (1 + SR~^2/2)/T.
8. (p.5) Gumbel MoM: E[max] = alpha + gamma*beta, sigma[max] = beta*pi/sqrt(6) -> beta_hat = sigma_hat*sqrt(6)/pi, alpha_hat = E_hat - gamma*beta_hat; phi = phi1 + phi2 split at 2*SR~ with max(0, SR) inside phi1's Gumbel tail.
9. (p.6) Snippet 2: Gumbel fit from 10,000 simulated maxima of 100 null draws; prob1 Riemann sum with (1 - Gumbel CDF); prob2 = 1 - norm.cdf(2*SR~ - SR_base); only the gap SR~ - SR_n matters; EVT vs MC max deviation 4.2%.
10. (p.7-8) CSCV vs EVT: mean abs error 2.1% (std 2.9%), max 9.9% at (3,500,500) conservative (24.7% vs 14.8%), one underestimate 0.1%, median 0.7%, tiles 0% / 8.51%; Table 1: SR~=0 -> 1.000 everywhere; SR~=1 -> 0.993 -> 0.123; SR~=2 -> 0.679 -> 0; SR~=3 -> 0.247 -> 0; PBO falls with T, rises with N.
- Diff pass: all 10 re-checked against the digest. 1 correction: summary 7 initially read the garbled nested fraction for V[SR] as 1/(T*(1 + SR~^2/2)); Snippet 2's code (sigma = sqrt((freq + 0.5*SR^2)/T)) fixes it to (1 + SR~^2/2)/T. Interpretation flags (not drift): digest line "SR*_OOS ~= SR* - SR*_IS" is missing the factor 2 (propositions ii-iii and the 2*SR~ integration boundaries require SR*_IS + SR*_OOS ~= 2*SR*); "Eq. 16" vs local "Eq. (2)" numbering mismatch; case-2 "above 1 over T/2 observations" read as the max null IS SR exceeding 1 (annualized); Nth-trial vectors in cases 2-3 are also re-scaled/re-centred, not merely added.
- drift=0 after 1 correction over 10 summaries.

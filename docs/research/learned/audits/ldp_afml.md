# Recall audit S8: ldp_afml

Book: *Advances in Financial Machine Learning* (Marcos López de Prado). Method: per-chunk closed-book summaries (drafted from memory, then diffed against the committed digest slice); sections below are the committed per-chunk audits.

### chunk_1.md
## Recall audit
Closed-book summaries written FROM MEMORY before re-checking the digest; each followed by a diff against the source and fixes applied to the notes above.

1. **Triple-barrier** (p.72-74): labels by first of three touched barriers — profit-take and stop-loss horizontal barriers scaled by estimated volatility plus a vertical expiration barrier; vertical-first labels = sign of return by default; 8 [pt,sl,t1] configurations, of which [1,1,1]/[0,1,1]/[1,1,0] useful and [0,1,0]/[0,0,0] illogical. Diff: confirmed verbatim; no fix.
2. **Meta-labeling** (p.77-81): secondary model decides take-or-pass ({0,1} bins) on a primary model's side, converting predicted probability to size; raises F1 by filtering the primary's false positives, limits overfitting (ML never picks side), enables separate long/short models — the quantamental bridge. Diff: confirmed; no fix.
3. **Uniqueness + sequential bootstrap** (p.87-95): concurrency c_t = Σ 1_{t,i}, average uniqueness ū_i = Σu/Σ1 with u_{t,i} = 1/c_t; sequential bootstrap redraws with probability proportional to the average uniqueness each candidate would add to φ; Monte Carlo medians 0.60 (standard) vs 0.70 (sequential). Diff: confirmed medians and ANOVA note; no fix.
4. **Return-attribution weights + time decay** (p.96-98): w̃_i = |Σ_{lifespan} r/c_t| scaled so Σw = I; piecewise-linear decay over CUMULATIVE UNIQUENESS (not chronology), c=1 none, c=0 →0, c<0 erases oldest. Diff: initially drafted chronological decay; digest p.97 explicitly warns chronological decay under-weights during redundancy — fixed.
5. **Fractional differentiation / FFD** (p.102-114): ω_k = −ω_{k−1}(d−k+1)/k; FFD truncates at |ω|<τ with a constant window (no drift); ES futures ADF −0.3387 → crossing −2.8623 near d≈0.35 with corr 0.995 (returns corr 0.03); all 87 futures stationary at d<0.6. Diff: confirmed all numbers; no fix.
6. **Purged K-fold + embargo** (p.133-136): purge 3 overlap conditions (train start in test / train end in test / train envelops test); embargo ≈0.01T of POST-test training bars only; PurgedKFold extends KFold with shuffle=False. Diff: initially unsure whether pre-test bars are also embargoed — digest p.134 states pre-test train labels are fine (information predates test); fixed to post-test only.
7. **MDI/MDA/SFI** (p.141-145): MDI in-sample impurity, sums to 1, max_features=1 + NaN zeros, halved on identical features; MDA OOS permutation importance, can be negative, identical features both look irrelevant, purged CV required; SFI single-feature OOS, no substitution effects but blind to joint effects. Diff: confirmed; no fix.
8. **CPCV** (p.190-194): N groups, k test groups per split, φ[N,k] = (k/N)·C(N,N−k) paths (k=2 → N−1 paths; rule of thumb N = φ+1); purge+embargo every split; output = Sharpe-ratio distribution with Var[μ] = φ^{-1}σ²(1+(φ−1)ρ̄). Diff: initially wrote "S=16 → 12,870 combos" from memory of the math; digest OCR prints 12,780 — kept C(16,8)=12,870 and flagged the OCR slip in the note.
9. **Bet sizing** (p.168-174): z = (p−1/2)/√(p(1−p)) → m = 2Z[z]−1; multiclass one-vs-rest with p̃ = max p_i; average active bets; discretize m* = round(m/d)·d; sigmoid target position q̂ = int[m[ω,f−p]Q] with breakeven limit price from the sigmoid inverse. Diff: initially drafted denominator √(2p(1−p)); Snippet 10.1 uses (prob−1/numClasses)/√(prob(1−prob)) — fixed to match the code.
10. **Bar types** (p.53-59): time bars bad (oversample quiet periods, serial correlation/heteroscedasticity/non-normality); tick/volume/dollar standard (dollar most stable vs corporate actions); imbalance bars TIB/VIB/DIB close at argmin{|θ_T| ≥ E0[T]·|expected imbalance|}; runs bars TRB/VRB/DRB count each side WITHOUT offsetting (sequence breaks allowed). Diff: initially wrote runs bars as longest-streak; digest p.58 explicitly allows sequence breaks — fixed.

End: drift=0 after 5 corrections over 10 summaries (items 4, 6, 8, 9, 10); items 1-3, 5, 7 verified without change.

### chunk_2.md
## Recall audit
Closed-book summaries drafted from memory, then diffed against the digest; fixes applied to the notes above.

1. [p.231] PSR[SR_hat,SR*] = Z[(SR_hat−SR*)·sqrt(T−1)/sqrt(1−gamma3·SR_hat+((gamma4−1)/4)SR_hat²)]; rises with T and positive skew, falls with kurtosis. — diff: matches source exactly.
2. [p.232] DSR benchmark SR* = sqrt(V[{SR_hat_n}])·((1−gamma)Z⁻¹[1−1/N]+gamma·Z⁻¹[1−e⁻¹]), gamma Euler-Mascheroni; expected max SR under H0: SR=0. — diff: matches.
3. [p.239-240] Symmetric binomial Sharpe theta = (2p−1)/sqrt(p(1−p))·sqrt(n); p=.55 needs 396 bets/year for Sharpe 2; weekly n=52 needs p=0.6336. — diff: matches (396, 0.6336 confirmed).
4. [p.241] Implied-precision quadratic: a=(n+theta²)(pi+−pi−)², b=[2n·pi−−theta²(pi+−pi−)](pi+−pi−), c=n·pi−². — diff: matches.
5. [p.199,201] O-U half-life tau = log[2]/(−log[phi]), inverse phi=2^(−1/tau); stationarity iff phi∈(−1,1). — diff: matches.
6. [p.257] HRP split factor alpha = 1 − V-tilde^(1)/(V-tilde^(1)+V-tilde^(2)); 0≤w≤1, Σw=1. — diff: matches.
7. [p.261] Monte Carlo OOS variances: CLA 0.1157, IVP 0.0928, HRP 0.0671; CLA 72.47% above HRP; ≈31.3% Sharpe improvement; IVP 38.24% above. — diff: matches (all three percentages confirmed).
8. [p.278] Chu-Stinchcombe-White: b_0.05=4.6; critical value c_alpha[n,t] = sqrt(b_alpha + log[t−n]). — diff: memory initially recalled the radical scope wrongly (b_alpha + log[t−n] without the outer sqrt); source shows the sqrt covers the whole expression — corrected (1 fix).
9. [p.318-319] PIN = alpha·mu/(alpha·mu+2·eps); under volume clock VPIN_tau = Σ|V^B−V^S|/(n·V) with bar size V. — diff: matches.
10. [p.372-373] CIFT: 10y S&P 500 records, HDF5 603.98 s vs ~3.5 h ASCII serial; 512 cores → 2.58 s (234x); VPIN ~1.5 s vs ~18 min per contract (720x, algorithmic gains alone). — diff: matches.

drift=0 after 1 correction over 10 summaries.

**Book-level audit result: 20 closed-book summaries total, drift=0 after 5 corrections.**

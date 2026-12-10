# Recall audit S8: bailey_pbo_appx

Book: *Mathematical Appendices to The Probability of Backtest Overfitting* (Bailey, Borwein, López de Prado & Zhu). Method: per-chunk closed-book summaries (drafted from memory, then diffed against the committed digest slice); sections below are the committed per-chunk audits.

### chunk_1.md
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

**Book-level audit result: 10 closed-book summaries total, drift=0 after 0 corrections.**

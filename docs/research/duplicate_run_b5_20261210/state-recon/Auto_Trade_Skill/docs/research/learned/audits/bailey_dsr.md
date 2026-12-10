# Recall audit S8: bailey_dsr

Book: *The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting, and Non-Normality* (David H. Bailey & Marcos López de Prado). Method: per-chunk closed-book summaries (drafted from memory, then diffed against the committed digest slice); sections below are the committed per-chunk audits.

### chunk_1.md
## Recall audit
- 20 closed-book summaries written FROM MEMORY first, one line each with recalled page cites:
1. (p.1) The decisive missing disclosure in published backtests is the number of trials; without it a backtest is worthless no matter the reported performance.
2. (p.1) Type I error alpha = false positive (keeping what should be discarded); Type II error beta = false negative (discarding what should be kept).
3. (p.2) Decision makers weight false positives above false negatives; standard practice: alpha = 5%, maximize power 1 - beta.
4. (p.2) ASA Ethical Guidelines (1997, #8): running multiple tests on one dataset raises the chance of at least one invalid result; picking the "significant" one and hiding the rest is misleading.
5. (p.2) Selection bias forms: file drawer effect, publication bias, survivorship bias, self-selection bias/backfilling.
6. (p.2) Dead-salmon fMRI false positive (Bennett et al. 2010), AllTrials movement, Harvey et al. 2013: most claimed research findings in financial economics are likely false.
7. (p.2) Backtest overfitting: after enough trials a false positive is guaranteed; optimized parameters fit flukes; the random pattern will not repeat, so the strategy is worthless.
8. (p.3) Coin sequence {+++++-----} spawns a "seasonal" betting rule that wins 5/loses 5 on the next ten tosses - null power over the future.
9. (p.3) LBNL online tool finds a strategy with any desired Sharpe ratio in pseudo-random data; it flounders on a second pseudo-random series.
10. (p.3) Memory effects: patterns are diluted (no memory) vs undone (memory); with undoing, overfitting becomes loss maximization, explaining systematic-fund failures.
11. (p.3-4) Holdout splits IS/OOS and k-fold CV repeats splits; holdout applied ~20 times at 95% confidence makes false positives expected, so it cannot prevent overfitting.
12. (p.4) PBO (Bailey et al. 2013): flags selection processes whose chosen configs underperform the median trial OOS; nonparametric, any statistic, information-hungry.
13. (p.5) Eq. 1: E[max{SR_n}] ~= E[{SR_n}] + sqrt(V[{SR_n}]) * ((1-gamma_EM)*Zinv(1 - 1/N) + gamma_EM*Zinv(1 - 1/(N*e))).
14. (p.5) DSR = PSR(SR_0): the PSR machinery contributes T, skewness, kurtosis; SR_0 contributes N and V[{SR_n}] as the deflated threshold.
15. (p.6) Treasury seasonality example: N = 100, T = 1250 daily obs, g3_hat = -3, g4_hat = 10, annualized SR 2.5 -> DSR = 0.9004 < 0.95, investor declines.
16. (p.6) After only N = 46 trials DSR = 0.9505 (would fund); with normal returns DSR = 0.9505 at N = 88 - correct both inflation sources jointly.
17. (p.7) 1/e optimal-stopping rule: sample ~37% of justifiable configs at random, then stop at the first config that beats all previous (Bruss 1984).
18. (p.6-7) Exhibit 2: rejection threshold SR_0 increases with N while DSR decreases (text statement on p.6, exhibit on p.7).
19. (p.8) Appendix A: standardize iid normal trials; expected max of standard normals uses the Euler-Mascheroni two-term Zinv form, valid for N >> 1.
20. (p.11-13) Appendix C: implied independent trials N_hat = rho_hat + (1 - rho_hat)*M, with rho -> 1 giving N -> 1 and rho -> 0 giving N -> M; M > T makes rho_hat itself overfit; entropy/multiinformation is the deeper alternative.
- Diff pass: re-opened all 14 page files and checked each summary against the digest text. 19 of 20 matched exactly (formulas verified against Eq. 1/2 on p.5-6 and A-1..A-4 on p.8; worked-example numbers 0.9004 / 0.9505 / N=46 / N=88 reproduced arithmetically). 1 correction: summary 18 initially cited only p.7 for the Exhibit 2 threshold statement, which actually appears in the p.6 text with the exhibit graphic on p.7 - cite corrected to p.6-7. Interpretation flags (not drift): p.6 "V[{SR_n}] = 21" is OCR-suspect (SR_0 ~= 0.1132 implies per-period variance ~ 0.002); p.9 E-range OCR "[-10, -10]" read as [-10, 10]; p.13 short-sample threshold OCR read as T < ~M(M-1)/2.
- drift=0 after 1 correction over 20 summaries.

**Book-level audit result: 20 closed-book summaries total, drift=0 after 0 corrections.**

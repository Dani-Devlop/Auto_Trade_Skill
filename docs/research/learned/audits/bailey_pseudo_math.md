# Recall audit S8: bailey_pseudo_math

Book: *Pseudo-Mathematics and Financial Charlatanism: The Effects of Backtest Overfitting on Out-of-Sample Performance* (Bailey, Borwein, Lopez de Prado, Zhu; SSRN author version 7 Oct 2013). Method: 22 closed-book summaries drafted FROM MEMORY first, then diffed against the committed chunk digest + the extracted text (inbox/raw/batch7/bailey_pseudo_mathematics.txt).

### chunk_1.md
## Recall audit
- 22 closed-book summaries written FROM MEMORY, one line each with recalled page cites:
1. (p.3) Epigraph is Feynman [1964]: a vague theory cannot be proven wrong; with indefinite consequence-computation, any result can be made to look expected.
2. (p.3) A backtest is realistic when IS performance is consistent with OOS performance; IS = training set, OOS = testing set.
3. (p.3) Crossing moving averages (own when m-average crosses above n-average, m<n) is the paper's example of a strategy family where the maximizing (m,n) pair is easy to find.
4. (p.4) ML anti-overfitting tools fail for trading for three reasons: no explicit forecasts/confidence bands from qualitative signals; other components (entry thresholds, risk sizing, profit-taking, stop-loss, cost of capital) can be overfitted; trial count is not controlled.
5. (p.4) AIC illustration: at a 5% false-positive rate, a researcher is expected to find a passing spec after only ~20 trials — and can also make it show SR>2.
6. (p.4) Harvey-Liu-Zhu [2013]: "most claimed research findings are likely false"; Leinweber-Sisk "model sequestration" publishes OOS results six months after announcing the strategy.
7. (p.5) Charlatanism vocabulary to search: stochastic oscillators, Fibonacci ratios, cycles, Elliott wave, Golden ratio, Hindenberg Omen, parabolic SAR, pivot points; "our silence is consent."
8. (p.6) Lo [2002]: estimated annualized Sharpe is asymptotically normal; increasing q (frequency) does not shrink the annualized SR variance; MinTRL (N=1 track record) is distinct from MinBTL (N>1 selection).
9. (p.7) Proposition 1: expected max of N skill-less trials ≈ (1−γ)Φ⁻¹(1−1/N) + γΦ⁻¹(1−1/(N·e)), γ = Euler-Mascheroni ≈ 0.5772156649; upper bound √(2 ln N); N=10 ⇒ expected best-IS SR 1.57.
10. (p.7) Hold-out cannot assess representativeness because it ignores how many trials preceded selection; any N>1 gives a non-null chance of picking a zero-OOS strategy.
11. (p.8) Theorem 1 MinBTL: years of backtest needed grows ~ln(N)/SR²; with 5 years of data and SR threshold 1, no more than 45 independent configurations should be tried.
12. (p.8) MinBTL is a "necessary, nonsufficient condition" — longer-than-MinBTL backtests can still be overfit; precise probability measure lives in Bailey et al. [2013] (PBO paper).
13. (p.9) Complexity arithmetic: 7 binomial parameters ⇒ N=2^7=128 ⇒ expected max Sharpe above 2.6; a Pflop machine is useless for brute force (N=2^100 ⇒ 2^42 supercomputer-years), yet perfect fitting is not needed.
14. (p.9) Key concept: unreported trial count makes overfitting risk unassessable; N is almost never reported ⇒ a large proportion of published backtests may be misleading.
15. (p.9) Mutual-fund groups discontinuing/replacing poor funds create survivorship + selection bias — same effect as hiding experiments, even if innocent.
16. (p.10-11) No-memory MC (N=1000 Gaussian walks, T=1000, 500/500 split): Fig 3 scatter shows no IS-OOS relation (p 0.6261/0.7469); Fig 5: IS 1.2-2.6 vs OOS −1.5..1.5 around zero (p 0.2146/0.2131) — overfitting neutral without memory.
17. (p.11-12) Re-centering (global constraint, Eq. 8) introduces memory: OOS turns NEGATIVE on a trendless process; Fig 6 slope p=0 (intercept p 0.5005) — "the more we optimize IS, the worse is OOS."
18. (p.12-13) AR(1) serial dependence (Prop 3-4): half-life ln(0.5)/ln(φ); φ=0.99 ⇒ ~138 observations; Fig 7 reproduces the significant negative IS-OOS relation (p 0.4513/0); hedge-fund returns are known serially correlated.
19. (p.13) Forecast-mailing fraud: email up/down to 2^n prospects, drop the wrong half, repeat n rounds ⇒ x=1 "infallible" witness; defense = require n uneconomic to fake (cf. Harris [2003, p.473]); hiding trials is the same fraud; alltrials.net is the disclosure standard.
20. (p.14) Seasonal-question trap: "time interval every ___ when I would have made money regularly" always finds an arbitrary optimum; Doyle-Chen weekday effect "wanders"; Hirsch 1987 / Almanac / Santa Claus Rally / best-six-months listed as mimicable claims.
21. (p.15) Worked example: Entry_day[1-22] × Holding[1-20] × Stop_loss[0-10] × Side[±1] = 8,800 nodes on a 1000-day random walk; optimum Entry_day=11, Holding=4, SL=−1, Side=1 ⇒ annualized SR 1.27 and PSR-Stat 2.83 (<1% true SR<0) — significance tests pass while the rule is pure overfit.
22. (p.16) Conclusions: von Neumann "four parameters fit an elephant, five make it wiggle its trunk" (via Fermi); overfitting "difficult indeed to avoid"; with memory, capital allocation to overfitted backtests can be significantly negative; more trials ⇒ demand higher IS Sharpe; suspected cause of systematic-fund underperformance.

- Diff pass: re-opened chunk_1 digest and grepped the extracted paper text for every checkable fact. 22 of 22 summaries matched the source (facts verified: 1.57 p.7; 0.5772156649 p.7; "no more than 45 independent model configurations" p.8; "necessary, nonsufficient condition to avoid overfitting" p.8 [initially recalled as "non-sufficient" — hyphenation only, same phrase]; 2^7=128/2.6 p.9; "42 supercomputer-years" p.9; 0.6261/0.7469 p.10; 0.2146 p.11; 0.5005 p.12; "138 observations" p.12-13; 0.4513 p.13; "p. 473" Harris p.13; alltrials.net p.13; PIMCO p.14; "wander" p.14; "8,800" p.15; "Entry_day = 11" p.15; SR 1.27 and PSR 2.83 p.15; "elephant" p.16; "likely false" p.4; "sequestration" p.4; "parabolic SAR" p.5).
- Interpretation flags (not drift): equations garbled in the SSRN text layer (missing math glyphs) — Prop 1/Theorem 1 formulas reconstructed in plain notation and flagged in learned doc open questions for symbolic re-derivation; Fig 1/2/4-8 described from captions + surrounding text (renders archived), Fig 3 verified visually.
- drift=0 (0 corrections over 22 summaries).

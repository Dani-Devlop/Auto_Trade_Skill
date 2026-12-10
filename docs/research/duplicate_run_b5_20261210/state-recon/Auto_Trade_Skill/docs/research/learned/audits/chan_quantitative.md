# Recall audit S8: chan_quantitative

Book: *Quantitative Trading: How to Build Your Own Algorithmic Trading Business* (Ernest P. Chan). Method: per-chunk closed-book summaries (drafted from memory, then diffed against the committed digest slice); sections below are the committed per-chunk audits.

### chunk_1.md
## Recall audit
10 closed-book summaries drafted from memory before re-checking the digest:
1. Sharpe rules of thumb: SR<1 unfit standalone; near-monthly profitability → annualized SR>2; near-daily → SR>3. (p.47)
2. Bailey minimum backtest length: 95% confidence true SR≥0 ⇔ backtest SR≈1 & 681 daily points (2.71y); SR≥2 ⇔ 174 points (0.69y); true SR≥1 ⇔ SR≥1.5 & 2,739 points (10.87y); same math sizes paper trading. (p.84-85)
3. Cost rules: one-way ≈ half avg bid-ask + commission; S&P stocks ~5bp/side, 10bp round trip, ES ~1bp; 5-min ES Bollinger mean reversion SR +3 → −3 after 1bp. (p.49-50)
4. GLD/GDX pair: OLS hedge ratio ≈1.64 on 252-day train; enter z=±2, exit ±1; train SR≈2.1-2.3, test≈1.5; ±1/±0.5 → 2.9/3.0; passed 60-day truncation check. (p.87-95)
5. Sharpe annualization: annualized SR = N_T × period-SR (12× monthly, 1,638× hourly NYSE-hours; mistake 252×24=6,048); dollar-neutral SR needs no risk-free subtraction (self-financing). (p.72-73)
6. Survivorship toy: 10 cheapest of top-1000 on 1/2/2001 → −42% true vs +388% with biased data. (p.69-70)
7. Look-ahead A/B test: full-data positions file A vs truncated rerun B (cut 10-100 days); any mismatch = future-data leak. (p.83)
8. Retail vs prop: Reg T 2× overnight / 4× intraday vs prop discretion up to 20×+; Series 7 for prop; SIPC covers retail only; LLC/S-corp caps liability (Swiss franc unpegging Jan 2015). (p.105-108)
9. Execution sizing: avoid <$5 stocks; order ≤1% ADV; weights ∝ fourth root of market cap with max/min ratio ≤10; Bel Fuse cap = 300 shares ≈ $3,000. (p.125-126)
10. Metalabeling: ML should predict the probability of profit of your own private strategy (with nonreflexive targets like earnings/payroll surprises and point-in-time features), not public returns everyone competes on. (p.14, 52-53)

Diff vs digest re-check: summary 5 initially recalled the annualization as a LINEAR multiplier (×12 monthly, ×1,638 hourly), as the digest prose renders it; the book's own code (SR = SQRT(252) × mean/std) contradicts a linear multiplier, so corrected to √N_T (k=1). Summary 3 initially recalled the ES cost as ~0.5bp; digest states about 1 basis point (k=2). All other facts/cites (681/174/2,739; 2.71/0.69/10.87y; 5bp/10bp; 1.64 hedge ratio; ±2/±1 → 2.1-2.3/1.5 and ±1/±0.5 → 2.9/3.0; −42%/+388%; 10-100-day cutoff with 60-day instance; Reg T 4×/2×, 20×+, Series 7, SIPC, Jan-2015 franc episode; $5 floor, 1% ADV, fourth root, ≤10 ratio, Bel Fuse 30k/300/$3k; metalabeling p.14 & 52-53) matched the digest exactly.

drift=0 after 2 corrections over 10 summaries.

### chunk_2.md
## Recall audit
- S1 Kelly allocation math: recalled F* = C⁻¹M with diagonal shortcut fi = mi/si², half-Kelly rationale, retail caps 2 (overnight) / 4 (intraday) with scaling by l/Σ|fi| (p.134-136). Diff vs digest: matches; retail cap and scaling formula confirmed at p.136.
- S2 Growth-rate identities: recalled g = r + S²/2 at Kelly optimum (p.136), g = m − s²/2 unlevered (p.135/137), SPY example f = 2.528, Sharpe 0.4275, growth 13.14%, Kelly f time-scale invariant (p.137). Diff: matches; SPY arithmetic mean 11.23%/sd 16.91%/rf 4% confirmed.
- S3 Kelly rebalancing behavior: recalled the $227,520→$188,892 deleveraging after a 10% loss, daily end-of-day rebalance, ~6-month lookback for 1-day holds, Kelly as max-capital guide (p.143-144). Diff: matches all figures.
- S4 Tail-risk leverage cap: recalled cap = tolerable one-period drawdown ÷ max historical loss, Black Monday 20.47% Oct 19 1987, cap ≈1 vs half-Kelly 1.26, min of the two (p.146-147). Diff: matches.
- S5 Stop-loss regime rule: recalled stops realize catastrophic losses in gaps, help only in momentum regimes; news/fundamentals → momentum, unexplained liquidity events → mean reversion; reversal models never stop out (p.147-148, 198-199). Diff: matches; added justified-stop via re-run entry signal at p.198.
- S6 Loss aversion rationality: recalled Kahneman $100/$110 coin gamble EV $5, expected growth −0.0005125/round on $1,000, Peters & Gell-Mann ensemble vs time series, "time average not ensemble average" (p.151-152). Diff: matches.
- S7 Cointegration workflow: recalled cadf t −3.18 vs cv −3.38/−3.08 → >90% cointegrated, hedge ratios 1.6766 (MATLAB) vs 1.631 (Python/R), Python test contradicting (t −2.36/p 0.34) and Chan's distrust ruling, KO/PEP counterexample t −2.14, correlation 0.4849 (p.174-181). Diff: matches; corrected hedge-ratio page cites (Python/R OLS gives 1.631 on 252-day trainset).
- S8 Half-life: recalled O-U dz = θ(μ−z)dt + dW, regress dz on spread deviation, half-life = ln(2)/θ, GLD-GDX θ −0.088423 → 7.84 days, robust because whole series used (p.194-197). Diff: matches; formula variant halflife = −log(2)/θ with negative theta confirmed in code.
- S9 CPO: recalled ML (random forest + GBDT) predicting strategy's next-day return from features (8 indicators × 2 ETFs × 7 lookbacks + 3 params = 115) and 400 daily parameter rows, argmax adoption after close, OOS Sharpe 2.325 vs 1.947 and cumulative 83% vs 73% (p.163-166, 170). Diff: matches; exit_threshold = −0.6×entry_threshold confirmed at p.165.
- S10 Seasonality + exits: recalled four exit types (p.193), January effect results −2.44/−0.68/+8.81 for 2006/07/08 (p.200-202), Heston-Sadka dead post-2002 (−1.27% ann, Sharpe −0.12, p.204-206), gasoline Apr 13→25 (19/21 yrs) and NG Feb 25→Apr 15 with OOS losses (p.207-210). Diff: matches; NG table runs to 2016 with 2008 start of OOS confirmed.

drift=0 after 2 corrections over 10 summaries

**Book-level audit result: 20 closed-book summaries total, drift=0 after 4 corrections.**

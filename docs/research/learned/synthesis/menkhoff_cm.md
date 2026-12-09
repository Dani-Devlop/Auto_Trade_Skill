# Synthesis: Currency Momentum Strategies (Menkhoff et al.)

Source: committed distillation docs/research/learned/menkhoff_cm.md (chunk 1, pdf p.1-89 = 100% accounting, 80 actionable, 167 entries, 13 figure notes). Input PDF = BIS Working Papers No 366 (Dec 2011; Menkhoff, Sarno, Schmeling, Schrimpf author block) — task metadata names the JFE article with Taylor; version flag recorded in Errata. Cites are pdf pages (printed page = pdf − 3). Native frame: cross-sectional FX momentum, monthly, end-of-month data, USD-based investor, Jan 1976 - Jan 2010, up to 48 currencies. This is the cross-sectional momentum parametrization source for the R4 rule battery (pair with moskowitz_tsmom for the time-series flavor).

## Book thesis (own words)
Ranking currencies on their past 1-12 month excess returns and going long winners / short losers earned up to ~10% p.a. (MOM(1,1) 9.46% [t 5.31], Sharpe 0.95 vs 0.82 for carry) across a shifting universe of up to 48 USD-quoted currencies over 1976-2010 — a spread that no conventional factor set (business-cycle proxies, carry HMLFX, FX volatility, FF3+UMD) explains, and that survives even after halving quoted transaction costs (p.3, p.18, p.31, p.33, p.52, p.61). Unlike equities, where the single-stock time-series effect is the classic object, FX individual-level momentum is the weaker form: a portfolio of per-currency trend rules earns 4.86% at SR 0.45-0.76 while the cross-sectional sort nearly doubles that to 9.46% at SR 0.95 — momentum in FX lives in the ranking, not in any one trending pair (p.76, p.23). The profits are spot-driven, not interest-driven (the f=12 strategy is entirely favorable spot moves, and its interest differential actually subtracts), essentially uncorrelated with carry (H−L ρ ≤ 0.07; +0.80% vs −0.05% per month in the 2007-09 crisis) and carry a slightly positive skew (+0.06) where carry's is −0.69 — so this is not carry in disguise (p.17, p.24-25). Fundamental anchoring kills the long horizon: post-formation returns peak 8-12 months out then reverse (f=12 drift heads toward ~−5% by month 60), long-formation/long-holding cells collapse (f=h=12 earns 1.89%), and the forward discount binds the cross-section (FD slopes always below 1 in absolute value) — exchange rates re-anchor to interest fundamentals before long-horizon momentum can compound (p.20, p.26-29, p.52, p.68). What remains exploitable concentrates exactly where limits to arbitrage bind — high idiosyncratic volatility (~8% vs ~4% p.a.), high country risk on both long and short sides, minor-currency trading costs an order of magnitude above majors, turnover above 70% per month, and strongly time-varying profits — a combination that deters myopic professional capital and keeps the anomaly alive (p.7, p.31, p.34, p.37, p.44-45, p.73-74).

## Doctrine mapping (S5)
### Momentum
- [15, 18] Signal = cumulative excess return over past f months, f ∈ {1,3,6,9,12}; NO skip — signal ends t−1, trade end-of-month t (rule)
- [15-16] Six equal sextiles rebuilt monthly; long top / short bottom; dollar-neutral by USD cancellation (setup)
- [13, 19] Universe up to 48 USD-quoted currencies, effective ≤40; return gains plateau near N=36 (parameter)
- [17, 52] Headline grid: MOM(1,1) 9.46 [5.31] annualized; 6-10% p.a. at h=1; monotone decay in h (table)
- [17] f=12 h=1 6.16 [3.40] is fully spot-driven; interest differential reduces it (empirical)
- [20, 52] f=h=12 earns 1.89% [1.04] — long-formation long-holding momentum is dead (empirical)
- [29, 68] Post-formation drift peaks months 8-12, then reverses; f=12 → ~−5% by month 60 (figure)
- [23, 76] Cross-sectional vs individual: 9.46/0.95 vs EW-of-single-pairs 4.86/0.76 vs average single-pair 0.45 (table)
- [20-21, 53] Momentum2 overlay: rank 144 (f,h) strategies, B−W long best 16 / short worst 16 → 7.67% [4.31], SR 0.73 at 1-month lag; 120-month window 2.70% (table)
- [26, 57] FD-double-sorts: momentum ~equal in both interest halves (f=1 Δ 0.30, t 0.17) (table)
- [26] Combined high-return + high-rate signal → 10.52% p.a., above either alone (empirical)
- [27-28, 58] FM slopes: lagged rx 0.16 [5.65] (ℓ=1) → 0.28 [3.97] (ℓ=12); lagged Δs predicts about as well → momentum originates in spot moves (table)
- [22, 54] Distinct from MA trend rules: max adj R2 26%; MOM alphas 6.90-7.80 survive (table)
- [25, 56] Momentum variants share a common component: H−L ρ(MOM1,1, MOM12,1) 0.28, ρ(6,1 vs 12,1) 0.73 (table)
- [21, 75] h=1 strategy ranking stable across four subperiods; final subperiod strongest (f=1 SR 1.28) (table)
- [32, 84] Recent period replicates: 1992-2010 gross 11.69 [4.54], net 7.27 [2.85] — higher than full-sample net (table)
- [39, 63] Chinn-Ito filters don't kill it: >0 → MOM(1,1) 9.22 [4.61]; ≥1 → 8.97 [4.61], MOM(6,1) 10.50 [5.45] (table)
- [40, 64] Investability dates: 8.76 [4.90] (f=1); ex-NDF 8.10 [4.69] (table)
- [41, 79] Base-currency invariant: GBP 9.44 / CHF 9.40 / CAD 9.27 / SEK 9.48 (table)
- [42, 82] IMF regime filters: managed+floating 13.19 [4.40]; free floats 9.50 [2.76] (table)
- [43, 89] EMS-exclusion raises 1990-1998 performance → main results conservative (figure)

### Backtest & validation
- [12] End-of-month data (last trading day), never averaged over the month (parameter)
- [13] Back-extension via Reuters-vs-GBP→USD for 16 currencies to 1976; 9,403 actual vs 19,584 theoretical currency-months (parameter)
- [13] Bid AND ask for spot and 1m forwards across the full sample → full-sample cost adjustment possible (parameter)
- [14-15] Cost accounting: forward leg always crosses spread; spot leg only on actual entry/exit (parameter)
- [15] Indicative quoted spreads too high → net results are a lower bound; report gross and net (warning)
- [15, 18] Positions opened January 1976, liquidated end of January 2010; all info lagged → real-time implementable (parameter)
- [19] Cross-section-size simulation: 5,000 random draws per N, ≥6 currencies at all times (validation)
- [20] Ex-ante caveat: the (f,h) grid was unknowable in 1976 — ex-post best cell ≠ ex-ante choice (warning)
- [30, 59] Full quoted spread: best cell ~10% → ~4% p.a.; most other cells lose significance (table)
- [31, 60] Effective-spread scenarios: 75% of quoted → MOM(1,1) 5.28 [2.98]; 50% → 6.64 [3.76] (table)
- [31, 77] Turnover audit: >70%/month at h=1; winner/loser spread premium +2.5-7 bps/month (table)
- [16] Spot-rate-change columns reported separately to isolate the interest component (parameter)
- [33, 61] Factor battery: macro R2 0.00-0.01; FF3+UMD R2 0.00, alphas 8.73/8.02/5.16, UMD β 0.02-0.04 (table)
- [61] Guardrail: macro-variable alphas are NOT risk-adjusted performance (warning)
- [39, 78] Membership audit: large currencies dominate corners (Japan 0.32/0.21; Canada 0.24/0.26); tradability check follows (table)
- [38, 85-86] Falsification test: developed-only net 0.79 [0.44]; developed post-1992 mostly insignificant (table)
- [41-43, 81-83] Robustness battery: base-country macro, IMF regimes, central-bank intervention (slope −0.03 [−2.02], R2 0.43%) (table)
- [32, 84] Recent-period replication 1992-2010 with full cost adjustment (table)
- [29, 88] Drift check on pure spot changes (Figure A.1) — drift is not an interest artifact (figure)

### Risk (crash/skewness)
- [24, 55] Momentum H−L 9.46 [5.26] with skew +0.06, kurtosis 5.29; carry H−L 10.15 [5.79] with skew −0.69 — momentum is not the crash strategy (table)
- [25] Crisis Jul 2007-Jun 2009: MOM(1,1) +0.80% p.m. vs carry −0.05% p.m.; ρ −31% (empirical)
- [76] Single-pair tails are violent: Malaysia skew −4.83 / kurt 49.52; Saudi skew −6.06 / kurt 52.52 (table)
- [7, 35, 62] IVOL gradient: high-IVOL ~8% p.a. vs low ~4%; double sorts 8.09 [4.72] vs 3.97 [2.81] (f=1) (table)
- [35] No clean hedge for continuation risk in high-IVOL currencies (analysis)
- [36] Country risk = natural FX limit to arbitrage: institutional limits, capital restrictions, non-convertibility (analysis)
- [37, 62] CRISK-high 8.72 [4.19] vs low 4.50 [3.12]; XSTAB-high 6.56 [4.06] vs low 1.98 [1.39] (table)
- [37-38, 87] Both-ends anatomy: momentum CRISK Low 2.71 [3.91] / High 3.58 [5.76], H−L 0.87 [1.44]; carry one-sided −7.15 [−12.99] → 4.72 [8.44], H−L 11.87 [20.47] (table)
- [34, 71] Profitability time-varying: net ~2% p.m. around 2000-2005; long horizon required (figure)
- [7] Time-variation itself deters myopic capital — a limits-to-arbitrage mechanism (empirical)
- [6] Net momentum unrelated to business cycle, liquidity risk, HMLFX, VOLFX, FF3/Carhart (empirical)
- [33, 61] Exception: MOM(12,1) × VOLFX slope significant, R2 0.04 (exception)
- [5] Continuation then reversal up to 36 months — under-/over-reaction signature (empirical)
- [14] Fewer non-pegged currencies early in sample; early-sample profits correspondingly lower (empirical)
- [86] Developed-15 post-1992: most cells insignificant — regime fragility of the liquid subset (table)
- [44] Portfolios concentrate in high-cost, high-IVOL, high-country-risk, high-instability currencies (analysis)

### Sizing & portfolio
- [16] Dollar-neutral construction: USD component cancels between any two portfolios (definition)
- [15] Sextile membership ≈ one-sixth of the available cross-section per side (parameter)
- [19] Universe sizing: returns rise with N up to ~36 then plateau — breadth has diminishing returns (empirical)
- [19, 67] 5,000-draw simulation supports ≤40-currency cross-section as representative (figure)
- [25] Portfolio-level diversification: momentum H−L vs carry ρ 0.04/0.01/0.07 despite 0.63-0.87 sextile-level correlation (empirical)
- [25] Crisis-window pairing: +0.80% vs −0.05% p.m., ρ −31% — carry diversifier works when needed (empirical)
- [26] Signal combination: long high-return/high-rate, short low/low → 10.52% p.a. (empirical)
- [31, 77] Turnover budgeting: 74.3/72.2/77.8% monthly at h=1 → cost drag is structural, size accordingly (table)
- [9] Cost-aware design precedent: even very large momentum portfolios can stay profitable (Korajczyk-Sadka) (empirical)
- [40, 64] Investability/ex-NDF filters barely dent returns → capacity-friendly universe construction (table)
- [44] Book skews toward minor currencies with high costs/IVOL/country risk — underwrite, don't filter away (analysis)
- [23, 76] Prefer cross-sectional aggregation over per-pair books: return 9.46 vs 4.86; SR 0.95 vs 0.76 (table)
- [43, 89] Correlation-aware universe construction (EMS exclusion) can raise profitability (empirical)
- [38] Liquidity-tier choice drives net profitability: developed-only net ≈ 0 (table)

### Microstructure (liquidity)
- [4] FX framing: more liquid than stocks, huge volumes, low transaction costs, no natural short-sale constraints (analysis)
- [13] Bid/ask quotes exist for spot + 1m forwards for the whole 1976-2010 period (parameter)
- [14-15] Spread application rule: forward leg always, spot leg only on actual trades (parameter)
- [15] Indicative-quote caveat: BBI/Reuters spreads exceed effective spreads → nets understate (warning)
- [31, 77] Winners/losers are systematically costlier: +2.5-7 bps/month vs cross-sectional average (table)
- [73-74] Spread extremes: Saudi Arabia 2.53 bps … Portugal 156.33 bps (std 162.70), Indonesia 61.67, Ukraine 61.04 — minor-currency costs an order of magnitude higher (table)
- [32, 70] Average spreads trend DOWN 1976-2010 (clearest for developed-15); EM inclusion causes spikes (figure)
- [32] Rival implications of falling costs: higher net returns vs more arbitrage capital compressing returns (analysis)
- [32, 84] Falling spreads did not compress gross returns — recent-period nets are HIGHER (net spot f=1 h=1 4.55 in 1992-2010) (table)
- [30, 44] Transaction costs account for roughly 50% of momentum returns (analysis)
- [59] Costs hit the forward/interest leg more than the spot leg (net spot cells stay positive) (table)
- [38, 85] Developed-tier net returns ≈ 0 — the liquidity tier is the strategy (table)
- [43] Central-bank intervention does not capture returns (only slope −0.03 [−2.02], R2 0.43%) (table)
- [11] Prior technical-rule profits deteriorated as traders learned them — profit-lifecycle caution for crowding (empirical)

## Gate candidates (R4 rule battery focus)
- **CM-XS-SEXTILE-6-1** [15-18, 52]: formation 6m / hold 1m, six sextiles, long top / short bottom, dollar-neutral, monthly, no skip; gate = 75%-effective-spread net ≥ ~5% p.a. and SR ≥ 0.7 replication (gross anchor 8.54 [4.78]).
- **CM-XS-1-1** [18, 52, 77]: fastest benchmark 1m/1m; gate = gross ≥ 9% p.a., SR ≥ 0.9, turnover budget >70%/month and winner/loser +2.5-7 bps premium priced in.
- **CM-XS-12-1-CONTROL** [17]: 12m formation as interest-free control leg (fully spot-driven) — run alongside carry to prove the edge is not interest accrual.
- **CM-UNIVERSE-N40-EM** [13, 19, 38]: effective cross-section ~36-48 incl. EM minors; reject any variant that drops to developed-only (net 0.79 [0.44], post-1992 dead).
- **CM-COST-SCENARIOS** [15, 30-31]: mandatory gross / full-quoted / 75% / 50% spread nets; deploy only if the 75%-spread net stays significant (MOM(1,1) 5.28 [2.98]).
- **CM-HORIZON-CAP-12M** [5, 20, 29, 68]: hold ≤12 months; drift peaks months 8-12 then reverses (f=12 → ~−5% by month 60); no long-horizon momentum legs.
- **CM-IVOL-TILT** [7, 35, 62]: condition sizing on lagged IVOL; high-IVOL half expected to carry profits (8.09 [4.72] vs 3.97 [2.81]) — flag as the hard-to-hedge concentration.
- **CM-COUNTRYRISK-BOTH-ENDS** [36-37, 87]: require risky currencies on BOTH legs (momentum CRISK H−L 0.87 [1.44]); a one-sided risky-long profile (carry-style, H−L 11.87 [20.47]) identifies the wrong strategy.
- **CM-CARRY-COMBO** [25-26]: pair momentum with carry (H−L ρ ≤ 0.07; crisis +0.80 vs −0.05% p.m.); combined high-return/high-rate signal 10.52% p.a. as a separate candidate.
- **CM-MOMENTUM2-OVERLAY** [20-21, 53]: strategy-of-strategies selection over the 144-cell (f,h) grid, 1-month evaluation lag, long best 16 / short worst 16 → B−W 7.67% [4.31], SR 0.73; expect monotone decay with window length.
- **CM-FILTER-BATTERY** [39-42, 79, 82]: run Chinn-Ito >0/≥1, investability dates, ex-NDF, IMF regime classes, and base-currency invariance (GBP/CHF/CAD/SEK 9.27-9.48) as promotion gates before any CM-* rule advances.

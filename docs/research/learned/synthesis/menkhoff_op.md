# Synthesis: The Obstinate Passion of Foreign Exchange Professionals (Menkhoff & Taylor)

Source: committed distillation docs/research/learned/menkhoff_op.md (chunk 1, pdf p.1-37 = 100% accounting with declared mid-p.33 boundary, 33 actionable, 128 entries, 11 figure notes). JEL 45(4) Dec 2007 pp.936-972; cites are pdf pages (pdf p.N = JEL p.N+935). Native frame: survey + profitability + explanation review of technical analysis in FX — behavioral/microstructure doctrine for WHY and WHEN TA works, not a parametrized strategy manual. Figure 4 values render-verified (p.29 render pixel read: solid 84.2-84.9 / 32.1 / 4.2; chunk's ≈85/≈32/≈4 stand). This is the TA-LEGITIMACY source for the doctrine (feeds gates G6/G11 and the psychology layer).

## Book thesis (own words)
Nearly all FX professionals use technical analysis (~90%+ in every survey), almost always blended with fundamental analysis (exclusive reliance ≤10% of respondents everywhere), and they weight it most heavily at short horizons — a near-universal practice that weak-form efficiency says should be unprofitable, since TA uses only information already in the price (p.1, p.5-7). The record shows TA excess returns were real and mostly survive risk adjustment (7 risk-adjustment studies, majority "+"), yet performance is unstable over time, moving-average profits shrank in the 1990s as hedge-fund money (>$1 trillion AUM) crowded the same signals, and an industry-good IR of 0.5 needs ~11 years of live data to reach 5% significance — the honest bottleneck is validation length, not signal existence (p.11-18). The paper tests four explanations and rejects the first three as complete stories: chartists show no demographic marks of irrationality (age, seniority, education all statistically indistinguishable, χ² tests p = 0.237-0.419), central-bank intervention co-moves with TA profits but trends themselves lead interventions, and gradual information processing explains underreaction windows but not why customer orders pile up at round figures (p.21-27, p.32-33). The surviving explanation is that TA rationally processes nonfundamental price determinants — bandwagon sentiment, overreaction, speculative flows — which dealers themselves rate as ≈85% of rate determination intraday but only ≈4% at long horizons, exactly where chartists concentrate; microstructure grounds this: stop-loss and take-profit orders cluster at big figures and half big figures, so "technical analysis works because orders are clustered" (p.27-33). Prescriptions: academics must integrate TA into macro and microstructural reasoning; practitioners should keep evaluating technical strategies as potentially important excess-return tools, in combination with — never instead of — fundamental analysis (p.33).

## Doctrine mapping (S5)
### Survey evidence
- [5-7] SF1/SF2/SF3: almost all use TA (≥~90%); TA+fundamentals combined (exclusive reliance ≤10%); TA weight rises as horizon falls; TA share of technical+fundamental 29-53% across 8 surveys (1988-2001, London/Frankfurt/HK/Singapore/Tokyo/NY/Zurich, ≈78% of global turnover) (survey_stat)
- [6] Table 1 response rates 5.8%-60.3% with invariant results — robustness across survey quality (table)
- [8] Table 3, 100-point allocation: intraday TA weight 23.2-45.0 by role; 49% of core dealers call intraday their typical horizon (table)
- [9, 10] Figure 1: complementarity dominant (curves peak at 0, mutual exclusivity ≤~3%); Figure 2: TA-vs-fundamentals weight falls monotonically with horizon (Panel A ~52-68% intraday → ~8-37% at >1yr); panel-B humps are order-flow dilution, not TA revival (figure)
- [23] Institutional penetration: most institutions buy external chartist advice; ~25% in-house technical analyst vs 39% in-house economist (survey_stat)
- [22] Trend-following forms dominate oscillators in both surveys asking (Taylor & Allen table 1A; Lui & Mole table 4) (survey_stat)

### Profitability
- [12] Table 4: nine early filter/MA studies (1919-1986 samples), all show excess returns "+"; SF4 costs don't necessarily kill profits; SF5 volatile currencies better; SF6 performance unstable (table)
- [13] Lifecycle: MA rules profitable in the 1970s → much less in the 1990s (LeBaron 2000; Olson 2004) even net of falling costs; suspected hedge-fund crowding >$1 trillion AUM; complex rules may not have declined; euro-dollar profitability may be rising (empirical)
- [14-15] Qi & Wu reality check: 7 dollar rates 1973-98, MA + channel-breakout rules significant at the 1% level for ALL seven currencies after data-snooping and transaction costs (empirical)
- [15-18] Risk adjustment: majority of Table 5 studies conclude TA profits survive (Cornell & Dietrich, Sweeney, Taylor 1992, Chang & Osler, Neely "+"; Kho 1996 "−" via conditional ICAPM/GARCH-m); Menkhoff & Schlumberger's monthly-difference vs buy-and-hold erases 5% significance; Charlebois & Sapp 2007: MA excess returns increase with the options open-interest differential (empirical)
- [17] IR benchmark: IR 0.5 (Grinold & Kahn 2000) needs ~11 years for 5% significance (√11 × 0.5 = 1.658 > 1.645); backtest-selected rules are data-snooped by construction — live revalidation is impractically long (principle)
- [23-24] Intervention-episode profitability: LeBaron 1999 MA rule >5%/yr vanishes when intervention days are deleted; Neely 2002 shows trends lead interventions — regime condition, not unconditional edge (empirical)

### TA components
- [3-4] Component taxonomy: trend-following (MA crossover m<n with reverse crossing; works best in trending markets), reversal/oscillator (RSI 100·U/(U+D), 70/30 overbought/oversold), filter rules (x% above most recent low / below most recent high; formula garbled in source text layer, own-words version committed), chart patterns (flags, head-and-shoulders) (formula/rule)
- [15] Qi & Wu's four rule classes: filter, moving-average, support/resistance (break above period max / below period min), channel breakout (n-day high within x% of n-day low) (rule)
- [13] Expanded universe: round-number barriers, momentum strategies, genetic programming, Markov switching, neural networks; single-rule tests under-represent TA because users run ranges of irregularly updated indicators (warning)
- [26] Parameter band: short MAs 5-10 days vs long MAs up to ~150 days matches where rules are most profitable (Saacke 2002); senseless at the very short end or long horizons (parameter)

### Psychology
- [21-23] Irrationality position rejected on evidence: chartists vs others show no significant differences in age <35 (55.56% vs 49.61%, p = 0.419), senior positions (31.94% vs 24.22%, p = 0.237), university education (24.64% vs 32.28%, p = 0.263); Curcio & Goodhart 1993: equal profits, LOWER return volatility for TA users (empirical)
- [28-30] Nonfundamental beliefs: psychological influences (bandwagon + overreaction + speculative forces) rated ≈85% intraday → ≈32% medium → ≈4% long (Figure 4, render-verified); TA weight correlates with belief in psychology (rank corr −0.220**, P = 0.002, n = 200) but NOT with belief in self-fulfillment (−0.069, P = 0.334, n = 197); opportunists vs believers split (empirical)
- [30] Self-fulfilling TA is no perpetual motion machine — purely opportunistic users may end up followers, i.e., losers (warning)
- [30] Heterogeneous-agent models with trend-following nonfundamentalists reproduce fat tails/volatility clustering; LeBaron 2001 heterogeneous time scales match chartists' short-horizon orientation (analysis)

### Regime & horizons
- [29] Psychological/nonfundamental determination is session-scoped: ≈85% intraday, ≈4% long — TA's explanatory domain collapses with horizon (empirical)
- [12] SF5 regime condition: TA more profitable with volatile currencies; SF6 instability means TA carries a high probability of below-market periods (empirical)
- [23-25] Intervention regimes: TA profits cluster where central banks intervene (LeBaron 1999; Saacke 2002; Silber 1994; Szakmary & Mathur 1997), but coordination channel runs TA → intervention → success, and uncertainty is high BEFORE interventions (Sapp 2004) (empirical)
- [25-26] News windows: immediate jumps explain a marginal share of variability; volatility persists ≥1 hour; trend rules earn in the intermediate underreaction window; bandwagon expectations at week-to-month horizons, regressive at long (empirical)
- [26] Horizon structure of predictability: fundamental models fail at short horizons, term-structure/forwards predictability and regime switching fill the gap (analysis)

### System design
- [27] Order-book grounding: stop-loss/take-profit orders cluster at big figures/half big figures (1.6100/1.6150 not 1.6125/1.6133) → reversals at support, momentum after breakout; MA indicators reveal order-book "skewness of liquidity" (Kavajecz & Odders-White 2004) (finding)
- [27] Institutional price anchors: opening/closing prices reveal position-squaring imbalances, highs/lows reveal order mismatch — candlesticks and stochastics exploit exactly these (finding)
- [31] TA and order flow co-move: 1024 rules (Schulmeister 2006) sit on the same side as order-flow signals most periods — order flow may partly result from technical trading; TA can magnify small moves into short-term overreactions (finding)
- [31-33] Design conclusion: combine technical AND fundamental analysis, each scoped to its horizon; constantly re-evaluate technical strategies (principle)

## Gate candidates (G6/G11 + psychology focus)
- **OP-horizon-weight** [5-6, 8, 10]: G6 session gate — weight TA signal authority by decision horizon (intraday-to-week heaviest, monotone decline to long); gate = horizon label attached to every TA-derived signal before it can override fundamentals.
- **OP-complement-pair** [7, 9, 33]: G6/G11 meta-gate — no exclusive TA mode; exclusive reliance ≤10% in all surveys; TA signals must pair with a fundamental or flow read; blocks any pure-chartist playbook promotion.
- **OP-intraday-sentiment-scope** [29, 31]: G6 psychology gate — sentiment/nonfundamental inputs (bandwagon, overreaction, speculative-flow proxies) permitted only at intraday-to-very-short horizons (≈85% → ≈4% decay); long-horizon sentiment overlays rejected.
- **OP-intervention-session-gate** [23-25]: G11 regime gate — activate TA bias during intervention-prone episodes (TA profitability clusters there, >5%/yr LeBaron anchor) with the confound flag that trends lead interventions; deactivate in their absence.
- **OP-vol-regime-activation** [12, 13]: G11 regime gate — scale TA exposure by currency-volatility regime (SF5) and by crowding state (1990s-style profit decline under >$1tn hedge-fund crowding); unstable performance demands regime re-checks.
- **OP-news-underreaction-window** [25-26]: G6 timing gate — run trend-following rules only in the post-news intermediate window (jump already happened, volatility persistent ≥1 hour, adjustment incomplete); not a standing signal.
- **OP-ma-band-510-150** [26]: G11 parameter gate — MA-crossover systems accepted only with short MA 5-10 days and long MA up to ~150 days; very-short-end and long-horizon MA variants rejected as senseless (Saacke 2002 band).
- **OP-round-figure-exits** [27]: execution/exit gate — stops and take-profits anchored at big figures and half big figures; reversal-at-support / momentum-after-breakout expectations inherited from the limit-order book.
- **OP-rsi-7030-reversal** [3-4, 22]: entry-timing gate — RSI 70/30 reversal context subordinate to trend instruments (practitioners weight trend forms over oscillators); never the primary signal.
- **OP-ir-validation-horizon** [12, 17-18]: promotion gate — any TA system must show risk-adjusted (not raw) excess return with the IR ≈ 0.5 / ~11-year significance horizon priced in; pre-commit live evaluation windows; treat SF6 instability as the null.
- **OP-breakout-momentum** [15, 27]: entry gate — post-breakout continuation bias at support/resistance and channel breaks (momentum after crossing); requires OP-round-figure-exits anchors to be defined first.
- **OP-filter-rule-xpct** [4, 12]: entry-structure gate — x-percent filter template (own-words version; source formula garbled) for breakout entries, gated by SF5 volatility-regime activation.

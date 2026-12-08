# Synthesis: Markets in Profile (Dalton with R.B. Dalton)

Source: committed distillation only (`/home/z/my-project/workspace/digests/dalton_mip_digest.txt`, 625 entries, PDF p.1-225 = 100% page accounting, 200 actionable + 25 skipped with reasons). Page ids are PDF pages. Native operating frame: Market Profile across intraday-to-multi-day horizons, brackets vs trends as the core regime distinction.

## Book thesis (own words)

Markets in Profile reframes Market Profile as a theory of the auction across all timeframes: price explores, value forms, and the market cycles between imbalance (trend) and balance (bracket), with brackets occupying ~70-80% of all time. Trade location replaces prediction: fade balance-area extremes when volume shows no acceptance, join breakouts only when rising volume and acceptance confirm that a wider balance — more participating timeframes — has broken. Excess (single prints, spikes on low volume) marks where auctions end and new ones begin, while heavy volume at extremes belongs to the counterauction, not the winner. Volume semantics (direction × volume), profile shapes (elongated/p/b/squat), and the five-timeframe hierarchy turn each day into a confidence checklist, and the capstone converts the framework into an executable 70/30 diversified book with rebalance bands.

## Doctrine mapping (S5)

### Entry
- [p.151-165] Fade balance-area extremes on low volume; stop just beyond the extreme (setup)
- [p.100-115] Go with breakouts on rising volume + acceptance; wider balance = bigger target (setup)
- [p.160-175] Excess/spike at extreme on LOW volume → reverse with reversion target (setup)
- [p.62-70] Buy below value on downward exploration — asymmetric opportunity (rule)
- [p.135-150] p-shape = short covering, b-shape = long liquidation: trade continuation until depletion (setup)
- [p.140-150] Sell above prior value to short, buy at/below value to long (rule)

### Exit
- [p.120-135] Trend on decreasing volume → exit before reversion (rule)
- [p.140-150] Matched lows (2 periods) = poor low, likely revisited → tighten/exit shorts' risk (rule)
- [p.195-212] Exit on deteriorating structure by own volition, not at stops (rule)
- [p.130-140] References broken on falling volume fail → exit counter positions (rule)

### Sizing
- [p.214-221] 70/30 long/short book, rebalance at 25%/35% bands (policy candidate)
- [p.62-75] Timeframe diversification; long-term money is sticky (principle)

### Risk
- [p.151-165] Stop-raid vs true breakout: settles beyond extreme = breakout; stops just beyond extremes (rule)
- [p.195-212] Be flat in front of major economic numbers (rule)
- [p.150-160] Counter-auctions (against attempted direction) require faster exits (rule)

### Microstructure
- [p.22-28] TPO/VA/POC mechanics; acceptance = two-sided trade at the level (definition)
- [p.130-140] Volume = force; references accepted on rising volume, rejected on falling (rule)

### Psychology
- [p.150-160] Daily confidence checklist: attempted direction, volume, VA placement (5 states), shape (checklist)
- [p.195-212] Biggest edge = acting before proof is incontrovertible; pitfalls: repetition bias, cognitive dissonance, timeframe blurring (principle)

## Playbook candidates (7, candidate status — all require backtest before promotion)

MIP-balance-extreme-fade; MIP-balance-breakout; MIP-excess-reversal; MIP-shape-continuation; MIP-volume-divergence-exit; MIP-anchor-mean-reversion; MIP-7030-diversification (money policy).

## Open questions

Volume threshold parameterization at extremes; bracket-extreme test-count (3-5) heuristic on FX/crypto; 70/30 band policy regime transfer from 2006 equities.

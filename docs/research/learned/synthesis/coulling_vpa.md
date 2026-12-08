# Synthesis: A Complete Guide to Volume Price Analysis (Coulling)

Source: committed distillation only (`/home/z/my-project/workspace/digests/coulling_vpa_digest.txt`, 480 entries, PDF p.1-273 = 100% page accounting, 260 actionable + 13 skipped with reasons). Page ids are PDF pages. Native operating frame: candlestick charts with a volume subgraph, relative-volume reading bar-by-bar, VPA on stocks/indices/spot FX (tick volume).

## Book thesis (own words)

Coulling restores volume to the center of technical analysis through Wyckoff's three laws: supply and demand, cause and effect (volume × time spent in congestion projects the size of the resulting move), and effort versus result (volume must harmonize with spread; mismatches are anomalies). Every bar is classified as validation or anomaly, which collapses candle-reading into a two-question discipline executed from Micro to Macro to Global. Markets are treated as manipulated auctions run by insiders: accumulation warehouses stock, tests prove supply has gone, climaxes and stopping volume mark transfers of control, and breakouts are only trusted with "clear water" and above-average rising volume. Trade construction follows: volume-validated entries, stops that respect the anomaly (inside congestion or beyond the failed level), pivot-sequence trend following on the middle timeframe with the slow chart as bias and the fast chart as detail. The final warning is structural: VPA is a human-reading skill — automation substitutes nothing.

## Doctrine mapping (S5)

### Entry
- [p.100-115] Test-long: narrow-body/deep-lower-wick close-near-open on LOW volume back into old selling (setup)
- [p.145-160] Stopping-volume reversal: deep lower wicks, closes upper half, 2-3 sessions on high volume at support (setup)
- [p.55-70] Buying-climax reversal (Coulling naming: insiders buying at the bear bottom) on massive volume (setup)
- [p.185-200] Breakout: close well beyond range + rising above-average volume + clear water; low-volume pullback retest adds (setup)
- [p.200-225] Pivot-sequence trend following on the middle timeframe (setup)
- [p.185-210] Role reversal: broken ceiling becomes floor — trade the retest (setup)

### Exit
- [p.200-225] Pivot at/below prior pivot = congestion: exit on downside break, hold on upside break (rule)
- [p.200-225] Missing pivots or below-average volume on advance = momentum warning → reduce (rule)
- [p.120-135] Climaxes spanning 2-4 sessions: exit against the transfer of control (rule)

### Sizing
- [p.40-50] 1% money-management rule quoted as the author's default (parameter)
- [p.25-35] Cause-and-effect sizes expectations: bigger cause → bigger effect → allow larger targets (principle)

### Risk
- [p.185-200] WIN/WIN stops: inside the breakout congestion or opposite side of the broken range (rule)
- [p.130-150] Anomaly set is the stop/cancel trigger: wide spread + low volume, narrow spread + high volume, hanging man, topping-out volume (checklist)
- [p.140-150] Low-volume long-legged doji = stop-hunt (NFP trap) — do not stop-hunt back (rule)

### Microstructure
- [p.40-50] Tick volume ≈90% proxy in spot FX; same-feed relative volume (rule)
- [p.225-240] VAP by price level ranks S/R density (rule)
- [p.245-260] Delta/cumulative delta for exchange-traded markets (definition)

### Psychology
- [p.30-45] Patience: supertanker market; mopping-up can last days-months (principle)
- [p.260-271] VPA cannot be automated — the human reads the anomaly (principle)

## Playbook candidates (8, candidate status — all require backtest before promotion)

VPA-test-long; VPA-upthrust-fade; VPA-no-supply-pullback; VPA-stopping-volume-reversal; VPA-buying-climax-reversal; VPA-breakout-clear-water; VPA-congestion-pivot-follow; VPA-momentum-warning (exit filter).

## Open questions

Tick-volume proxy validation per pair/session; Coulling's inverted climax naming must be normalized before backtesting; per-session relative-volume anchoring undefined in book; Fig 4.13 caption erratum recorded.

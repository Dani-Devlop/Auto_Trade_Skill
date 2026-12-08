# chunk_3 pages 301-450

## Coverage
- actionable: 149 pages (301-429, 431-450)
- skipped: 1 page (430: full-page rotated chart illustration for end-of-momentum section, text layer garbled/unreadable)

## Distilled notes

### p.301 (actionable)
- [principle/analysis] Recording the change in a slow double-exponential trendline (its "change" column) compensates for the huge lag and turned a losing smoothed trend system into a profitable one; simple .10 exp smoothing behaves like the earlier MA study, and error-corrected smoothing re-adds sensitivity.
- [figure/analysis] Fig 7.6 (p.301): comparison of exponential smoothing variants (Exp, Dbl Exp, Exp Err) on prices — error-corrected line entered the June 7 downtrend one day before Exp and eight days before Dbl Exp.

### p.302 (actionable)
- [table/analysis] Table 7.5 (printed "7.3", continuation) day-by-day Swiss franc columns: Exp, Dbl Exp, Exp Err plus Exp Error, Smoothed Error, and the three Change columns — shows how momentum-of-trendline columns flip sign faster than the trendline itself.

### p.303 (actionable)
- [table/analysis] Table 7.5 continued (June-July data) — same nine-column layout; useful only as the worked dataset behind the smoothing comparison.

### p.304 (actionable)
- [table/analysis] Summary under Table 7.5: 1-day price-following gave 46 trend changes and gross 4.79 (≈10.4 cents/trade) — after commissions/slippage that fast pace cannot net out; Dbl Exp Change had 15 changes.
- [definition/analysis] Double smoothing a 3-day MA yields triangular weighting DMA=(P1+2P2+3P3+2P4+P5)/9 — middle values dominate, changing an equal-weight process into a centered one.
- [parameter/analysis] For exponential, double smoothing makes the newest price count α×α, so an α=.10 double-smoothed line weights like a much slower single smoothing (text: near "square root of α", ≈.031 effective).

### p.305 (actionable)
- [process/entry] Blau's fix for double-smoothing lag: smooth price CHANGES (momentum) twice instead of price — SM=smooth(P−P[1]), then DSM=smooth(SM); result is smooth with almost no lag and works as a long-term trend proxy (e.g., 300-period first smoothing, 5-period second).
- [figure/entry] Fig 7.7 (p.305): 20-day price changes smoothed .05 then .10 on Microsoft — very smooth trendline, small lag, turns at points unlike other smoothers (later = True Strength Index, Double-Smoothed Stochastics).

### p.306 (actionable)
- [principle/analysis] Exponential never discards old data, so equal "periods" differ: 50% smoothing is slower than a 2-day MA, 10% slower than 10-day MA, 5% slower than 20-day MA.
- [figure/analysis] Fig 7.8 (p.306): ramp 1→15→1 used to compare 5-day MA vs 20% smoothing lag behavior.

### p.307 (actionable)
- [principle/analysis] In a steady rise the 5-day MA settles at lag 1; 20% exp smoothing only approaches .95 lag and reverses 4 bars after the peak vs 3 for the MA — exponential is effectively slightly slower.
- [table/analysis] Tables 7.7/7.8: per-day weight significance of smoothing constants; e.g., .10 smoothing is 90.1% "complete" by day 22, remaining days add under 10%.
- [figure/analysis] Fig 7.9 (p.307): cumulative-weight curves per smoothing constant showing recency concentration.

### p.308 (actionable)
- [table/analysis] Table 7.6: side-by-side lag table for 5-day MA vs 20% exp on the 1→15→1 series — MA ends with flat "end-off" memory, exp drifts long after direction changes.

### p.309 (actionable)
- [table/analysis] Equating MAs to smoothing constants (chart rotated in OCR): .10≈20d, .20≈10d, .30≈6-7d, .40≈4d, .50≈3d ... .90≈1d; testing equally spaced constants samples mostly fast MAs (half ≤3 days).
- [table/analysis] Sideways Tables 7.7/7.8 (needs OCR) quantify total weight inclusion per elapsed day for each constant.

### p.310 (actionable)
- [figure/analysis] Fig 7.10 (p.310): graphic evaluation of exponential smoothing vs MA-day equivalents; the constant↔days relation is nearly straight on a log scale.
- [process/validation] When optimizing smoothing constants, pick them on a logarithmic distribution so small-period behavior is representatively sampled (robustness issue revisited in Ch 21).

### p.311 (actionable)
- [parameter/analysis] Hutson's standard conversion: s = 2/(n+1); general n-th order form s = 1 − 1/(n+1)^p approximates step-weighted second/third-order smoothing.
- [process/risk] Residual-impact approximation lets you choose α for a chosen leftover weight RI of the oldest data — lower RI % means more residual old prices survive.
- [definition/analysis] Second/third-order exponential smoothing = exponential equivalent of step weighting over the last 2-3 days.

### p.312 (actionable)
- [table/analysis] Table 7.9: first/second/third-order smoothing constants vs MA days (n=3→.500/.093/.206 down to n=21→.091/.047/.031).
- [table/risk] Table 7.10: 2/(n+1) always leaves ≈13-14% residual impact (e.g., n=10 → RI 13.44%; using 10% RI target needs α=.206); explicit RI targeting adjusts this.

### p.313 (actionable)
- [principle/analysis] Trend systems work because long trends track fundamentals (government policy, rates, FX, trade balance) and price distributions have a fat tail — more long directional runs than randomness allows; trend ID is also the basis of mean reversion.
- [principle/analysis] Trends are clearest on longer intervals (weekly > daily > hourly); longer calculation periods parallel economic reality and are more stable than fast trends, which backtest well but perform inconsistently.

### p.314 (actionable)
- [principle/analysis] Trend character varies by market: rates/utilities trend for years; FX trends are clear but shorter (policy range-keeping); single stocks are noisy (liquidity swings, index-arbitrage dragging).
- [principle/analysis] New/emerging markets trend cleanly because few like-minded commercial traders dominate; public liquidity adds noise and forces longer trend intervals (links to Ch 20 noise).

### p.315 (actionable)
- [principle/risk] Coin-flip run counts (of 100 tosses: ~50 alternations, 25 doubles, ... 1-2 runs of 6) define the random baseline; price runs are fat-tailed — e.g., one run of 12 or three runs of 6 — which is exactly the edge trend trading monetizes.
- [figure/analysis] Fig 8.1 (p.315): random vs actual run-length distribution — fat tail comes from fewer 1-2 runs and more runs >6; cross-ref Ch 22 theory of runs.

### p.316 (actionable)
- [figure/entry] Fig 8.2 (p.316): IBM with 200-day MA — price crossed the still-rising trendline about three weeks before the trendline itself turned down; lag creates the signal opportunity.
- [rule/entry] Basic signals: buy when rising prices cross the trendline, sell when declining prices cross it; intrabar crossings whipsaw, so close-based crossings are the cleaner default.

### p.317 (actionable)
- [rule/entry] Variants: use closes vs (H+L)/2 or (H+L+C)/3 vs the trendline (all computable only at day-end); or signal on the trendline's own change of direction — fewer, clearer signals with more lag.
- [rule/entry] Choice rule: fast trading in volatile markets favors price crossings; longer-term trends favor trendline-direction signals.
- [principle/entry] Consistency: test the same rule you trade; wait for the close to calculate, then act — anything else deviates from the tested system.

### p.318 (actionable)
- [process/entry] Anticipate signals: for an n-day MA the critical turning point is simply the price n days ago — if today's close exceeds it the MA will turn up; lets you execute on the close instead of next open.
- [figure/entry] Fig 8.3 (p.318): Nasdaq 100 (QQQ) with 63-day MA (calendar quarter), signals from trendline direction, no fees — a canonical trend profile.

### p.319 (actionable)
- [analysis/risk] Aug 1999-Sep 2000 NDX example: 13 trades, 5 winners (~38%) yet large gains from one 5-month run; profile = many small losses, few big profits ("conservation of capital").
- [figure/entry] Fig 8.4 (p.319): TradeStation trade list — mostly smaller losses plus one huge winning buy-and-hold segment.

### p.320 (actionable)
- [analysis/risk] Full-period stats (Fig 8.5): 28.6% winners, avg win 3.37× avg loss, losers held 12 bars vs winners 55 — cut losses fast, hold winners long.
- [definition/entry] A band = commitment zone around a trendline ("channel" around a regression line); percentage band: upper = p×MA, lower = MA/p (p=1.03 for 3%).
- [parameter/entry] Band off price instead of MA: Bu = MA + P×p, Bl = MA − (P − P/(1+p)) — width varies much faster (more irregular) than an MA-based band.

### p.321 (actionable)
- [rule/entry] Absolute point bands (e.g., $1 on a $20-40 stock) suit small buffer needs; volatility bands come from separately smoothed highs/lows or H−L volatility.
- [process/entry] Any band can be scaled by factor S: S>1 widens (fewer signals), S<1 narrows; band forms listed for percentage, price, point-value, smoothed-H/L, and volatility at price or MA level.
- [rule/exit] Bands aren't exclusive: use a variable band for entries/exits under a max-risk band; exit bands can use intraday highs/lows while entries use closes.

### p.322 (actionable)
- [definition/entry] Bollinger bands: 2 standard deviations of price over 20 periods around a 20-day MA; because prices aren't normal, 2σ ≈ 87% confidence (not 95.4%).
- [figure/entry] Cinergy example: after price exits a band it tends to stay on that side of the MA; band width tracks volatility (TradeStation BBTop/BBBot with Length 20, StdDev ±2).

### p.323 (actionable)
- [figure/entry] Fig 8.7 (p.323): daily + weekly Bollinger bands on S&P — higher timeframe bands contain the lower; points A/B flagged potential reversals.
- [rule/entry] Always-in reversal band rules: buy (cover shorts, go long) on close above upper band; sell on close below lower band; initial risk = band width at entry.

### p.324 (actionable)
- [rule/exit] Alternative: outer bands enter, center MA liquidates — exit longs below the MA, cover shorts above it; allows re-entry same direction after false turn, but fast moves can force same-day exit+re-entry where immediate reversal would be better.
- [rule/entry] Intrabar variant: buy when the day's HIGH penetrates upper band, exit longs when the day's LOW penetrates the MA (mirror for shorts) — risk limited to about half the band width.

### p.325 (actionable)
- [figure/entry] Fig 8.8 (p.325): simple reversal band rules with selling risk = band width; Fig 8.9 shows stay-neutral zone between close-out and next band penetration.
- [process/entry] Signal timing options: act on the close, next open, delay 1-3 days, or wait for a 50% retracement; an intraday corollary — execute at most one order per day (either liquidation or entry).

### p.326 (actionable)
- [exception/entry] Kaufman's measured result: moving close-calculated entries to next open improved execution prices ~75% of the time yet cut total profits — the one runaway breakout that never retraced erased all the small gains.
- [principle/entry] Band width trade-off: wider = fewer, more reliable signals but later entries, smaller average profits (can reach zero), and larger per-trade risk needing smaller size.

### p.327 (actionable)
- [rule/entry] Bollinger's own use is counter-trend: confirm downside penetrations with volume/breadth; if downside price move lacks expanding volume/negative breadth, a buy is realistic.
- [principle/entry] Volatility is cyclic without regular period: very low vol forecasts high vol and vice versa; after a rally expands bandwidth to extremes, sell when bandwidth starts narrowing (up-moves only).

### p.328 (actionable)
- [principle/entry] The trend calculation period is the single most important system choice — it sets trade frequency and which trend you capture; entry/timing rules are refinements.
- [parameter/entry] Classic period anchors: 3 days (short move), 5 (week), 20-23 (month), 63 (quarter); implied volatility conventionally 20 days; adaptive trends (vol/noise-based) covered in Ch 17.
- [setup/entry] MPTDI (Taylor 1972): a step-weighted MA with band where volatility class sets MA length, weighting, penetration, and stop — fully incremental design.

### p.329 (actionable)
- [table/entry] Table 8.1 MPTDI ladder (gold, $1=100pts): avg range 50-150→25d TYPE A, entry 100/stop 150; 150-250→20d B, 200/300; 250-350→15d C, 250/350; 350-450→10d D, 350/450; 450+→5d E, 450/550.
- [exception/entry] MPTDI critique: crude discrete steps doubtfully accurate at range boundaries; fixed-at-entry stop is its real advance over plain MA bands (which back away on slow reversals); groundwork for continuous adaptation (Ch 17).
- [parameter/entry] Volatility System (Bookstaber): V(n) = average of R where R = max(|C−C[1]|, H−L, |L−C[1]|) over n days.

### p.330 (actionable)
- [rule/entry] Volatility System rules: buy if close rises more than k×V(n)[1] above previous close, sell if it falls more than k×V(n)[1] below (k≈3.0); always compare against the PREVIOUS volatility value, excluding today.
- [rule/entry] Keltner 10-day MA Rule (1960): 10-day MA of (H+L+C)/3 with bands = 10-day MA of the H−L range; buy upper band, sell lower band, always reverse; targets minor trends with reasonable risk.
- [definition/entry] TRIX (Hutson): triple exponential smoothing of log price; buy when the triple-smoothed line rises 2 consecutive days, sell on 2-day decline; use faster periods than single smoothing.

### p.331 (actionable)
- [analysis/entry] Triple smoothing of a 3-day MA gives binomial-ish weighting with mass in middle values, blunting both ends; each successive exponential smoothing weights the prior line by (1−s) powers — most recent smoothing dominates.

### p.332 (actionable)
- [setup/exit] Wilder Parabolic Time/Price: philosophy "time is the enemy" — accelerate the trend (raise smoothing constant) as new profits accrue; always-in, reverse at SAR; init SIP = extreme of prior move, AF=.02, SI=.02.
- [figure/exit] Fig 8.10 (p.332): Parabolic on 15-min SPY — SAR curves toward price with decreasing lag.

### p.333 (actionable)
- [parameter/exit] SAR_long = SAR[1] + AF×(Highest − SAR[1]) (mirror for shorts with Lowest); AF += .02 each new extreme, capped at .20 — the accelerating constant is the core mechanism.
- [rule/exit] Guard rule: when long, SAR may never exceed the lower of today's/prior day's low (cap it there); reversal only on intraday penetration of SAR — prevents frequent flips.
- [principle/exit] Parabolic ≈ exponential smoothing whose constant grows daily; SI range .02-.20 and increment are tunable; later merged with Directional Movement (Ch 9/23) and adaptive-speed work (Ch 17).

### p.334 (actionable)
- [setup/entry] Mart's Master Trading Formula: correlated volatility factor (avg true range vs net move over same interval) indexes a log-scaled table — smoothing 8% (≈24-day) at lowest vol to 33% (≈2-day) at highest, median 14% (≈13-day); band is INVERSE to volatility (widest when slow); trade as always-in channel breakout.
- [setup/entry] Raschke First Cross: osc = fastMA − slowMA, trend = MA of osc; buy when osc crosses below its MA (osc[1]>trend, osc≤trend) while today's low is rising; sell the mirror (osc crosses up while high is falling) — buys the first pullback of a fresh trend.

### p.335 (actionable)
- [rule/exit] First Cross exit (Kaufman's suggested): exit long when close turns down after prior close turned up (X1-X3 ladder); concept = enter after the first trend surge exhausts, ride the second push; late-trend use is unrewarded.
- [process/entry] Six-system comparison set: MA, EXP, LRS, N-day breakout, Swing breakout, Point-and-figure — all always-in, no stops, $100 round-turn cost applied.

### p.336 (actionable)
- [table/entry] Table 8.2: exact rules of the six systems — MA/EXP/LRS signal on trendline slope sign; NDB buys high>n-high with close>close[1]; swing buys above prior p%-swing high; P&F same with box-size granularity and 3-box reversal.
- [parameter/entry] Speed axis: n days for systems 1-4, swing % for swing, box size (×3 reversal) for P&F; Eurodollar test spanned 4-200 days (~500+ trades/10y down to 6).

### p.337 (actionable)
- [principle/entry] Time-series methods (MA/EXP/LRS) need the trend to evolve and lag; event-driven breakouts (NDB/SWG/P&F) signal the instant a new extreme prints — no lag, one big jump can flip them.
- [principle/risk] MA/EXP are conservation-of-capital: whipsaw often near the average keeps losses small; whipsaws worsen at very slow periods (trades doubled from 150→200 days) — the case for bands/filters.

### p.338 (actionable)
- [table/analysis] Table 8.3 (rotated, needs OCR): full Eurodollar results grid — #trades, %profitable, profits/trade, max drawdown for each system across the speed range; breakout risk = n-day high minus n-day low at entry.

### p.339 (actionable)
- [table/analysis] Table 8.3 continuation (rotated, needs OCR): swing and P&F panels — risk falls as swing size/box grows, but whipsaw patterns differ (fewer whipsaws only if swings expand).

### p.340 (actionable)
- [rule/risk] Initial breakout risk = highest high − lowest low of the lookback; swing/P&F tighten risk as each new (higher) swing low forms; N-day risk only shrinks when the dropped day was the extreme.
- [principle/entry] Linear regression is the slowest to turn (least-squares mass near the line) — a fast, recovering spike may never flip the slope; risk sits between MA and breakout, mixing large and small losses.
- [principle/risk] Trade frequency reflects risk: smoothers cut losses fast → most trades; breakouts can freeze for months in expanding ranges with unpleasant open risk (Fig 8.11 swing-risk reversal ladder).

### p.341 (actionable)
- [principle/validation] Expectations discipline (bridge anecdote): know roughly what each system/period should produce before testing — wrong results are usually data or logic errors, not discoveries.
- [process/validation] Similar systems give similar results: profitability-vs-period pattern is nearly identical across all trend methods — if a trend exists every method profits; differing results mean no reliable trend, not a better method.

### p.342 (actionable)
- [checklist/validation] Robust-test standards: one 5-year window ending 5/30/2003 (bull-end + 3 erratic down years), speeds 4-150 days for systems 1-4, swing %/box ranges for event-driven, simple accumulated returns, no costs (costs handled separately).
- [figure/validation] Fig 8.12 (p.342): NDX test-period price chart; Fig 8.13a-d compare cumulative returns, trade counts, profits/trade, and max drawdown vs calculation period for MA/EXP/LRS/NBO.

### p.343 (actionable)
- [figure/validation] Fig 8.13 (p.343): six-panel NDX result set; (e) swing cumulative returns vs swing %, (f) P&F returns vs box size with trade counts overlaid.

### p.344 (actionable)
- [principle/validation] If one trend method profits while three lose, conclude "no reliable trend" — do not cherry-pick the winner.
- [principle/risk] Risk profiles diverge even when returns match: MA/EXP trade most (sideways trendline jitter), NBO fewest with sharply rising profit/trade as period grows; LRS mid-fast, NBO-like at slow ends.
- [analysis/risk] Max drawdown pattern echoes returns, but LRS/NBO's bigger per-trade losses create larger occasional drawdowns.

### p.345 (actionable)
- [analysis/entry] Swing uses % (uniform trade decay as % grows); P&F uses fixed boxes (declines but never tiny) — incremental boxes scale worse than percentages; P&F's profitable zone is the small box sizes floor traders used.
- [analysis/entry] Cross-market check (mid-1999-May 2003): all four systems' return curves strikingly similar; NatGas peaked 24-50 days; SPX/GE favored long periods (post-Oct-2000 decline); AMZN unprofitable everywhere — don't trade trend there.
- [process/validation] Compare systems at EQUAL trade counts (= equal price sensitivity): Eurodollar tests with >300 trades/10y all lost; profits rose monotonically as frequency slowed, regardless of method.

### p.346 (actionable)
- [figure/analysis] Fig 8.14 (p.346): price + four-system cumulative-return panels for AMZN, GE, SPX, Biotech — trend works only when moves continue with small corrections; big erratic corrections cause whipsaw losses.

### p.347 (actionable)
- [figure/analysis] Fig 8.14 continued: 10-Year T-Notes (long-period profits), NatGas, Gold (large gains at slow periods), Soybeans — common per-market pattern; no method dominates in all markets.

### p.348 (actionable)
- [figure/validation] Fig 8.15 (p.348): all six Eurodollar systems plotted by total trades — clear performance drop as trade frequency rises; risk-adjusted return peaks at slow trading.
- [analysis/money] Use profits-per-trade (not cumulative returns) to see cost headroom: gold's fast breakouts looked profitable cumulatively but per-trade profit couldn't cover commissions/slippage (Fig 8.16).
- [process/operations] Six systems packaged as TradeStation User Functions returning signal 0/1/-1, sharing one System; type flag 0=normal, 1=discounted rate (ED, T-bills), 2=coupon (bonds/notes).

### p.349 (actionable)
- [figure/money] Fig 8.16 (p.349): gold NDB net returns vs profits/trade — fast-period "profits" vanish once per-trade economics are seen.
- [parameter/operations] Interest-rate handling: type=1 prices are inverted (100−price), type=2 coupon rates get special range handling — needed for correct swings/breakouts in rates.

### p.350 (actionable)
- [process/operations] KMA user function: signal from % change of MA vs filter with lag input (enter on close if lag=0, or n days later); same skeleton for KEXP.
- [definition/operations] Program taxonomy: User Function = reusable calculation returning a signal; System = orders/equity/statistics wrapper; Indicator = display (e.g., Kswing plots swing highs/lows).

### p.351 (actionable)
- [process/operations] KEXP mirrors KMA on SmoothedAverage; KLRS computes least-squares slope with closed-form sums (sumx=n(n+1)/2, sumx2=n(n+1)(2n+1)/6) and KLRSignal applies filter to slope change.

### p.352 (actionable)
- [process/entry] KNDB: nhigh=highest(high[1],n−1), nlow=lowest(low[1],n−1); buy if high>nhigh AND close>close[1], sell mirror — the confirmation close prevents some intraday fakes.
- [process/entry] KSWG tracks current high/low until price retraces minswing (= swing%×close; type=1 uses swing×(100−close)/100, type=2 swing×(164−close)/100), then fixes swhigh/swlow; signal = close beyond prior swing.

### p.353 (actionable)
- [process/entry] KSWG signal logic: after a verified high, breaking below prior swlow sells; after a verified low, exceeding swhigh buys; swing direction +1/−1/0 (+2/−2 breakout) returned for reuse.

### p.354 (actionable)
- [process/entry] KPF: same swing engine but with box-size increments (curhigh updates only in whole boxes) and reversal = box×revboxes; signals on exceeding prior P&F swing high/low by ≥1 box.

### p.355 (actionable)
- [process/operations] Shared system wrapper: inputs type/period/swing/box/revboxes/filter/lag; calls the chosen user function; executes buy/sell AT CLOSE — matching the test assumptions.

### p.356 (actionable)
- [process/operations] KMA SWING indicator converts rates first (type=1: aclose=100−close etc.; type=2: 164−price) and can build an index series (scale first bar to 100, accumulate % changes) before swing detection.

### p.357 (actionable)
- [process/operations] Indicator continues: favor-reversal swing search plotting swing highs/lows offset by ±(extreme×pcswing/4) — visual verification of the swing engine.

### p.358 (actionable)
- [process/operations] Spreadsheet versions: MA with Dir/Entry filter columns; EXP with smoothing constant 1/(period+1); NDB with Nhigh/Nlow via MAX/MIN and close-confirmation entries — all copy-down Excel formulas given.

### p.359 (actionable)
- [process/operations] Excel swing breakout (CurH/CurL/H-L state machine with PrevSwH/PrevSwL) and P&F (integer box math, reversal boxes D$3); note: spreadsheet P&F favors reversals more accurately than TradeStation version; LRS slope via SUMPRODUCT-style columns.

### p.360 (actionable)
- [process/entry] Two-trend logic: slow MA = primary (policy-driven) trend, fast MA = timing; valid timing devices include delays or 1-2 day reversal waits, not only a second trendline.
- [figure/operations] Figs 8.17/8.18 (p.360): sample spreadsheet output verifying the six systems' columns against the same data.

### p.361 (actionable)
- [figure/operations] Fig 8.17 (rotated, needs OCR): spreadsheet sample rows for MA/exponential/N-day-breakout — entry columns print "Buy"/"Sell" on filter-crossing days.

### p.362 (actionable)
- [figure/operations] Fig 8.18 (rotated, needs OCR): spreadsheet sample for swing breakout and point-and-figure with same price data — cross-check of event-driven columns.

### p.363 (actionable)
- [rule/entry] Three two-MA rule sets (Fig 8.19): (a) always-in fast/slow crosses — slowest to react; (b) enter above BOTH MAs by price, exit between them (neutral zone); (c) enter when both trendlines point same way, exit on conflict.
- [principle/entry] Price-penetration rules (b) react fastest but give false crossings; direction rules (c) avoid most fakes at the cost of lag.

### p.364 (actionable)
- [rule/entry] Small bands around BOTH trendlines in rule (b) absorb whipsaw; keep the band small or you defeat the two-trendline benefit.
- [setup/entry] Donchian 5/20 system (1961): 20-day MA entry whose 1-day close penetration must exceed prior penetrations by ≥1 volatility unit (avg true range) — a flexible self-adjusting band; 5-day MA (also volatility-modified) is the liquidation rule.

### p.365 (actionable)
- [exception/entry] Donchian delayed certain orders a day for specific weekdays/pre-holidays — refined over years of live use; proof that two untested "calendar" periods plus a small filter can be sound.
- [principle/entry] Three or more trendlines add nothing: the middle MA is unused — signals always come from fastest vs slowest (two- and three-MA test results deferred to Ch 21).

### p.366 (actionable)
- [principle/sizing] Period choice depends on user: funds/hedgers needing one signal a month should use ~10 days, not 3 (which fires 5-10 times/month); speculators optimize the profit/risk profile.
- [principle/validation] Prefer slower selections when tests disagree with logic: fast-period winners shrink after costs; fewer trades = bigger profit/trade, less execution sensitivity.
- [principle/entry] Seasonality bounds period choice: MA can't exceed ~1/4 of the dominant seasonal move (grain); a "best" 6-month MA means the seasonal move was missed, not found.

### p.367 (actionable)
- [process/entry] Manual speed selection: circle desired tops/bottoms, average the swing span (IBM: 8 swings in 22 months ≈ quarter), then use period ≈ 1/4 of swing → 16 days; quarterly suits earnings cadence.
- [figure/entry] Fig 8.20 (p.367): IBM with 16-day MA and trades — 36 trades, 20 profitable without costs, ≈$114/share profit; also: to dodge a specific 2-month correction use a 42-day MA (period = move length neutralizes it).

### p.368 (actionable)
- [table/entry] Table 8.4 (p.368): full 16-day MA trade-by-trade IBM ledger (entry/exit dates, prices, cumulative P/L 114.71) — demonstrates non-optimized success.

### p.369 (actionable)
- [principle/psychology] Accept frequent small losses as the natural cost of trend following rather than trying to engineer them away (42-day version dodged one correction but lost overall).
- [principle/entry] MA sequences: a single MA is a consensus; check neighboring periods (19/20/21-day) — if they disagree with the 20-day signal, the dropped bar drove it and trust is lower; ideal is an orderly short→long progression (E1).

### p.370 (actionable)
- [exception/entry] Real sequences are erratic at short periods (E2) and can show shadow turns (E3); smooth progressions are the reliable precursors; for a target period, demand orderly change in all FASTER trends, not all periods.
- [figure/entry] Fig 8.21 (p.370): 44-day grid of 5-50-day MA directions (X/O) — the best trend line has the majority running one way; automate by averaging trend values over a range or scanning for consistent progression.

### p.371 (actionable)
- [figure/entry] Fig 8.21 full-page (p.371): day-by-day MA-period matrix; ranges 20-32 for a 30-day target add confirmation at the cost of small lag.

### p.372 (actionable)
- [principle/psychology] Trend systems can only harvest the middle of a move — never the lows/highs; speed sets both risk and reward, risk/reward ratio often similar across periods.
- [principle/sizing] Diversification math: 10 markets each 60% trend-aligned → ~6 profitable on a given day; single-market risk is reduced with faster trends, but many small losses can equal one slow-trend loss.
- [principle/entry] Slow trends endure (policy, seasonality, cycles, inflation); fast trends chase psychology/events and their profitable patterns decay quickly (a 3-day MA can work one month, fail the next).

### p.373 (actionable)
- [rule/psychology] Never convert a trend system into "take profits and let losses run" via preemptive profit-taking — arbitrary profit caps with uncapped losses invert the edge; don't cut the good trades.
- [rule/exit] Fundamental exit override: when the policy driving a macrotrend ends (Fed hints at hikes), exit even before the trendline turns — a 200-day trend lags ~1% on rates and can give back six months of profit otherwise.

### p.374 (actionable)
- [process/entry] Two-trend dilemma: first lock the long-term trend that matches economic reality, then add a faster one for risk; reject any combo that shortens the macro holding period.
- [parameter/entry] Anticipation formulas: n-day MA turns at price[n−1] today; exponential turns when price crosses its own last trendline value (term (P−E[1]) flips sign); trade as close to the signal time as possible.

### p.375 (actionable)
- [definition/entry] Momentum = speed (change per unit time); oscillators/momentum are leading indicators showing deceleration before reversal; shorter periods → more sensitivity, effectively countertrend; acceleration (rate of change of momentum) is more sensitive still.

### p.376 (actionable)
- [figure/entry] Fig 9.1 (p.376): geometric momentum = slope of price path; speed needs a stated interval ("S&P +3 in one hour").
- [definition/entry] n-day momentum M = price − price[n]; speed = M/n (100-point 5-day move = momentum 100, speed 20; same 100 over 10 days = speed 10) — always state the span.

### p.377 (actionable)
- [analysis/entry] Momentum on smooth cycles: peak momentum precedes price peak; momentum zero = 5-day change zero; at the price low momentum is already rising — would be a perfect leading indicator if prices were smooth, but irregular prices make momentum irregular.
- [principle/entry] Momentum smooths like a trend with NO moving-average lag; longer momentum spans mute extremes; noise is the cost of its lead.

### p.378 (actionable)
- [figure/entry] Fig 9.2 (p.378): price vs 5-day momentum panel showing peaks/zero-crossings relative to price turns.
- [rule/entry] Momentum as trend: buy on upward zero-cross, sell on downward; add a small band around zero to filter noise (signal only outside the band) — AOL example: 20-day momentum peaks before the 40-day and before the MAs.

### p.379 (actionable)
- [definition/entry] Rate of change: ROC = P/P[n] (×100) — a ratio, not a difference; (P−P[n])/P[n] form breaks continuous compounding; percentage form self-normalizes volatility and standardizes rules.

### p.380 (actionable)
- [definition/entry] Momentum-as-relative-strength: price − MA value behaves like momentum but with smaller range and a slight left shift (extremes arrive sooner than classic momentum) because the trendline lags in fast swings.
- [figure/entry] Fig 9.4 (p.380): Intel panels — 20-day momentum (±6/−11) vs price−MA20 (+3/−7).

### p.381 (actionable)
- [rule/entry] Entry timing: pair a SHORT momentum (≈6 days) with a 30-50 day trend — guarantees an oversold entry opportunity within ~3 days of a trend signal, so you buy dips, not rallies.
- [figure/entry] Fig 9.5 (p.381): momentum quadrant map (rising/falling faster/slower, unchanged) with zero-line signals; pick the momentum span from the chart's own top-to-bottom cycle count.

### p.382 (actionable)
- [figure/entry] Fig 9.6 (p.382): (a) tops/bottoms define the natural momentum interval; (b) corresponding momentum with entry/exit thresholds.
- [definition/entry] Overbought/oversold = momentum near its (irregular) bounds; fast momentum hits bounds often and can stay pinned; slow momentum rarely tests them — bounds matter only for fading systems, not zero-line systems.

### p.383 (actionable)
- [rule/entry] Fade rules ladder: aggressive (enter at bound penetration), minor confirmation (first turn down after upper bound), major confirmation (bound penetration already moving lower), timing (n days beyond bound); exits: reverse-signal, zero −1σ, plain zero, or zero re-cross.
- [principle/exit] Basic exit at momentum zero is first choice — mean reversion to the center; demanding a bigger zero-penetration for exits forfeits most exit opportunities.

### p.384 (actionable)
- [rule/risk] Always use stops when fading momentum; scale stops/targets with volatility (2¢-range coffee thresholds are useless at $2.50 coffee); options: stop beyond extreme momentum, trailing stop, or zone lattices.
- [exception/analysis] Kaufman's accidental test (stop placed on wrong side) proved high-momentum entries keep going: small consistent profits chasing strength; aggressive fading entry (rule 1) was the LOSING side — declining momentum does not mean falling prices.

### p.385 (actionable)
- [rule/exit] Profit targets for fades: exit near zero; target 5-10% short of zero when noise is high (more winners, smaller), or past zero toward the opposite bound when noise is low (fewer, bigger).
- [setup/entry] High-momentum trading: buy breakouts to new highs after quiet bases, ride while volume holds, exit on volume drop or fixed target; screen-wide, fast in/out, full-time commitment.

### p.386 (actionable)
- [setup/entry] MACD (Appel): MACD = 12-day exp − 26-day exp (generic: fast/slow via 2/(N+1), e.g., .0476/−.0243 for 20/40); signal = 9-period (s=.10) smoothing of MACD; histogram = MACD − signal.
- [figure/entry] Fig 9.7 (p.386): MACD(20,40,9) on AOL vs raw 20/40 momentum — same peaks, far smoother; MACD turns precede the price MAs.

### p.387 (actionable)
- [rule/entry] MACD trend rules: buy when MACD crosses above signal line, sell on cross below; whipsaw elsewhere → filter entries by threshold levels (e.g., only sell after MACD was above +2.00, buy below −2.00).
- [rule/entry] Threshold selection: fit to similar future volatility regime (judge next 6 months vs history) or update slowly as volatility shifts; combining extremes with chart support/resistance (take first MACD sell at resistance) also works.

### p.388 (actionable)
- [definition/entry] Oscillator (strict): a momentum/ROC normalized to a bounded range (±1, 0..1, 0..100) by dividing by the maximum attainable value; fixed historical maxima fail as prices/vol shift.
- [parameter/entry] Use ROLLING maxima (e.g., 20-day highest momentum) as the divisor so the oscillator self-adjusts; AOL's ~15% max 5-day swing held across $100 and $10 price regimes.

### p.389 (actionable)
- [definition/entry] RSI (Wilder): RSI = 100 − 100/(1+RS), RS = AU/AD, AU/AD = summed up/down closes over 14 days; more stable than momentum because every day counts, scaled 0-100.

### p.390 (actionable)
- [process/entry] RSI average-off update: AU_today = (AU_prev×13 + today's up)/14 (mirror for AD) — Wilder's smoothing; 14 days chosen as half a natural cycle; thresholds 30 (upturn) / 70 (downturn).
- [rule/entry] RSI chart-reading: trendlines, head-and-shoulders; Wilder's top formation (Fig 9.8) — sell at break of the reaction "neckline" after a failed second high above 70; failure swing = failed retest of extreme.
- [definition/analysis] ADX is Wilder's related trending-byproduct (deferred to Ch 23).

### p.391 (actionable)
- [parameter/entry] RSI tuning: if extremes fire too often, raise thresholds 70/30→80/20 or lengthen the period; a sustained 14-day one-way move pins RSI high — shorting it loses.
- [analysis/entry] Aan's distribution study: 14-day RSI tops/bottoms cluster near 72/32 (50% of values inside; ≈.675σ) → Wilder's 70/30 are too tight; use longer periods + wider bands for fewer, safer signals.
- [process/entry] Smoothing variant: compute AU/AD over 2-day (or n-day) non-overlapping changes — 14 sets of 2 (28 days) is smoother than 28 single days.

### p.392 (actionable)
- [definition/entry] Net momentum oscillator / CMO (Chande & Kroll): 100×(Su−Sd)/(Su+Sd) — unsmoothed-RSI analog restoring the extremes RSI smoothing removes.
- [definition/entry] Stochastics (Lane): %K = (C − L(n))/R(n)×100 — close's position in the n-day range; unlike RSI it uses H/L/C and tests whether closes can hold beyond old highs/lows.
- [parameter/entry] Chain: %D = 3-day average of %K (the "%K-slow" role), %D-slow = 3-day average of %D; raw %K is unstable and rarely traded; notation "%K" in texts means %K-slow.

### p.393 (actionable)
- [process/entry] 10-day stochastic spreadsheet (Nokia): 10-day high/low EXCLUDING today, range, raw %K, then 3-day smoothings; %K hits 100 whenever close ≥ prior 10-day high — reading confirms range excludes today's bar.
- [analysis/entry] Stochastic vs momentum vs RSI: with RSI shortened to 10 (vs 20 for others) the plots align; momentum has the sharpest peaks, RSI flattens at extremes but reliably respects 70/30.

### p.394 (actionable)
- [figure/entry] Fig 9.9 (p.394): Excel table for Nokia 10-day stochastic with %K/%K-slow/%D-slow columns.

### p.395 (actionable)
- [figure/entry] Fig 9.10 (p.395): side-by-side stochastic/momentum/RSI plots — slowest stochastic has the most uniform peaks and needs no hand-drawn trendlines.
- [rule/entry] Trading stochastic: use %D vs %D-slow like MACD/signal; in a 60-day-MA downtrend, short only when 20-day stochastic pops above 80% and crosses down; don't exit on 50% touches during trends — exit via a faster stochastic at the lower threshold.

### p.396 (actionable)
- [figure/entry] Fig 9.11 (p.396): S&P futures with 60-day MA + 20-day stochastic — the 80% pops timed short entries through the 2002 decline.
- [checklist/entry] Lane's patterns (7-day stochastic): LEFT crossing (%K turns before %D = unstable) vs RIGHT (%D turns first = stable, favorable); Hinge (either line flattens → reversal next day); Warning (%K extreme turn 2→12 → ≤2 days left in old trend); Extremes (0/100 needs 7 consecutive closes at highs/lows; post-pullback retest = prime entry); Set-up (higher price lows but lower %D lows = bear set-up, sell the rally); Failure (%K crosses %D after an extreme, pulls back, fails to re-cross = confirmation).

### p.397 (actionable)
- [definition/entry] StochRSI (Chande & Kroll): (RSI − n-day RSI low)/(n-day RSI high − n-day RSI low) — stochastics applied to any indicator with no added lag.
- [setup/entry] A/D Oscillator (Waters & Williams 1972): buying power = high − open, selling power = close − low; accumulation/distribution reading of the day's internal strength.

### p.398 (actionable)
- [definition/entry] DRF = (BP+SP)/(2×(high−low)); =1 when open=low/close=high, =0 on the mirror; divisor self-adjusts to each day's range and limit moves; day-by-day values are wildly erratic and need smoothing (e.g., .30 exp) or zones.
- [rule/entry] A/D rules: sell when DRF (or smoothed) enters the overbought zone, exit the short if DRF makes a new move-high; add one position per re-entry without touching the opposite zone; interval chosen from chart cycle (they used 10-day momentum).

### p.399 (actionable)
- [table/entry] Table 9.1 (p.399): Jan-1977 soybeans DRF ledger — raw: 16 signals, 12 profits, net 99.96¢; .30-smoothed: 7 signals, avg win 22.1¢ vs avg loss 6.5¢, net 97.5¢ (signals next open, no commissions).

### p.400 (actionable)
- [figure/entry] Fig 9.13 (p.400): DRF and smoothed-DRF with after-the-fact overbought/oversold zones on Nov-Dec 1976 soybeans.
- [exception/entry] DRF failure mode: gap days distort it (Wed "reversal" while price collapses) because the prior close is ignored; fix = substitute prior close into H/L true-range style before computing BP/SP — smooths without breaking the trend.

### p.401 (actionable)
- [definition/entry] Linked oscillator: O = (H_t − C[t−1])/(H_t − L_t) with prior close substituted when outside the day's range; ratio of the high-vs-prior-close to total range; extremes 0/1; smoothable like DRF.
- [rule/risk] Caution: countertrend oscillator trading carries far larger risk than trend following — buying into fast falls keeps falling; losses are hard to cap.
- [definition/entry] %R (Williams 1973): (High(n) − Close)/(High(n) − Low(n)) — the complement of an n-day stochastic; on a 0-top/100-bottom chart buy below 95, sell above 10; use as TIMING within a dominant trend, never against it.

### p.402 (actionable)
- [setup/entry] Ultimate Oscillator (Williams): buying pressure = close − trueLow (min(today's low, prior close)); true range standard; sum BP and TR over 7/14/28; divide each SB/SR pair, scale 7-day ×4 and 14-day ×2 → step-weighted momentum 7/3/1 (last 14 days ≈10% weight).
- [figure/entry] Fig 9.14 (p.402): UO peak/failure anatomy with long/short objectives and stops.

### p.403 (actionable)
- [rule/entry] UO rules: sell set-up = oscillator above 50, peaks, rallies again and fails below the peak (right shoulder); cover shorts at 30% or on a rise above 65% after being under 50; buy mirror; exit longs at 70% or below 30% after being over 50.
- [definition/entry] RVI (Ehlers): RVI = (Close−Open)/(High−Low) with 4-bar symmetric weights (1,2,2,1)/6 on numerator and denominator, summed over n≈10; signal line = weighted (1,2,2,1)/6 average of RVI; sell after an overbought RVI peak when RVI crosses its signal line downward.

### p.404 (actionable)
- [setup/entry] Blau's TSI: 100 × double-smoothed(1-day momentum, r then s) / double-smoothed(|1-day momentum|) — momentum as price proxy: speed up (use changes), then slow down (smooth) → smooth line with less lag than expected; denominator ≥ numerator by construction.

### p.405 (actionable)
- [figure/entry] Fig 9.15 (p.405): TSI (e.g., 25/13 or 10-20-20 style smoothing) vs 20-day momentum on INTC — momentum leads slightly with noise; TSI smoother, peaks lag a touch.
- [rule/entry] TSI signals: signal line = 3-period MA of TSI; enter on TSI crossing the signal line after a high/low extreme — slight lag is a fair trade for removing momentum noise.
- [definition/entry] Double-smoothed stochastic DS(q,r,s): 100 × double-smoothed(close − lowest(low,q)) / double-smoothed(highest(high,q) − lowest(low,q)) — Lane's stochastic with Blau smoothing.

### p.406 (actionable)
- [process/entry] TRIX construction: log close → 3 exponential smoothings (n≈9-12) → 1-period difference ×10,000; the differencing step makes it an oscillator and cuts lag; works on daily to 1-minute data.
- [rule/entry] TRIX trading: trend mode = zero-crossings; earlier mode = 2-3 consecutive rising/falling periods (safe because triple smoothing kills noise); further smoothing without lag via m-period differences.

### p.407 (actionable)
- [definition/entry] Forecast oscillator %F (Chande & Kroll): 100 × (close − forecast-line value)/close, 3-period smoothed; %F=0 parallel, >0 prices accelerating away from trendline, <0 converging; unbounded but percentage scaling keeps long tests consistent.
- [definition/entry] Strength oscillator for trend-vs-sideways: average(close change, n) / average(high−low, n) — trends make net closes dominate daily range; both numerator and denominator can use 2-3 day spans to damp gaps.

### p.408 (actionable)
- [definition/entry] Momentum-volume MV = (close − close[n]) × average(volume, n) — cumulative volume stabilizes daily erratic volume; dividing price change by n gives per-unit form.
- [parameter/entry] Scaled variants: %MV = % price change × avg volume; TRMV = price change / average(true range, 20-65 days) × avg volume — TR scaling builds a stable volatility profile so momentum is relative.

### p.409 (actionable)
- [definition/entry] Money flow index (Quong & Soudack): positive day when (H+L+C)/3 rises; money flow = volume × typical price; 14-day positive/negative sums → money ratio → MFI = 100 − 100/(1+MR), RSI-style.
- [setup/entry] Herrick Payoff Index: daily HP = cf × volume × ΔM × (1 + 2×|ΔOI|/min(OI, OI[1])) with sign from ΔM, M=(H+L)/2; smoothed with s=.10 (≈19 days); combines price change, volume, and open interest — unbounded but scaled.

### p.410 (actionable)
- [process/entry] HPI coding (TradeStation): HP uses BigPointValue×volume×mean-shift, HPI = smoothedaverage(HP, 19); most users divide by 100,000; noisy from volume/OI swings but leads price via its unusual factor mix.
- [checklist/entry] Volume pre-processing: (1) build a long smoothed volume series; (2) mark extreme-volume days as volatility precursors; (3) define low volume by clustered low days or smoothed decay, never a single day.
- [definition/entry] Velocity (physics framing): average velocity = distance/time (silver 40 points in 6 days ≈ 6.67/day) — identical to momentum/slope.

### p.411 (actionable)
- [figure/analysis] Fig 9.16 (p.411): (a) average velocity over interval T; (b) instantaneous velocity at a point via differentiation.

### p.412 (actionable)
- [definition/analysis] Instantaneous velocity = derivative dP/dt (Δ→0 limit); acceleration = second derivative — velocity is directional (±), acceleration detects speed change; both improve timing.
- [exception/entry] Only formulas with non-constant velocity trade-able: straight lines, simple/weighted MAs, and single exponential smoothing have constant velocity — second-order smoothing or curvilinear/exponential fits are required.

### p.413 (actionable)
- [table/analysis] Table 9.2: velocity/acceleration of line (b, 0), parabola (b+2cx, 2c), logs, exponentials (ae^x), MAs (0) — a lookup for derivable indicators.
- [checklist/analysis] Velocity×acceleration state table: (+,+) rising faster; (+,0) constant; (+,−) rising slower; (0,0) static; (−,+) falling slower; (−,0) falling steady; (−,−) falling faster; sideways market requires BOTH ≈0 (velocity alone can be zero after offsetting swings).

### p.414 (actionable)
- [process/entry] Quick method: first differences = velocity, second differences = acceleration; acceleration sign flip is a leading indicator (reversed 1+ days before price turns in the worked example).
- [principle/entry] Acceleration reacts to the slightest pace change — extremely sensitive, valuable only when used selectively; positive velocity = up-trend, negative = down-trend.

### p.415 (actionable)
- [definition/entry] Projected crossover prices: CP1 (price that flips an N-day MA) = sum of last N−1 prices/(N−1)×... i.e., today's close equal to price N days ago; CP2 (price forcing fast/slow MA cross) = [N×Σ(N−1 prices) − M×Σ(M−1 prices)]/(N−M).
- [definition/entry] Lambert's MDI: 100 × (crossover price previous − crossover price today)/avg last 2 closes; buy on upward zero-cross, sell on downward — acts on the CHANGE of projected crossovers.

### p.416 (actionable)
- [setup/entry] Directional Parabolic System (Wilder DM + Parabolic): +DM14/−DM14 sums, ADX smoothed ratio (ADX>50 = up-move); rules: ADX up → longs only via Parabolic; conflict → no trade; use DPS (non-reversing parabolic stop) when in; entry reference = DM equilibrium point (bar where +DM crosses −DM).
- [rule/exit] 1980 revision: when ADX exceeds BOTH +DM14/−DM14 and then reverses, close the position — ADX is a leading LIQUIDATION-only indicator; reversal still requires a DPS penetration agreeing with Parabolic direction.

### p.417 (actionable)
- [exception/exit] Re-entry after an ADX-exit is fuzzy: plausible when ADX drops back below both DMs (no longer extreme) and turns with the trend; then DPS resumes — but if price never penetrates DPS, the rules don't clearly re-enter (acknowledged gap).
- [setup/entry] Cambridge Hook (early reversal): outside reversal day (higher high + lower close) + RSI > 60 + rising volume AND open interest → high-odds downward reversal; stop above the hook day's high (mirror for bottoms).

### p.418 (actionable)
- [definition/entry] Momentum divergence: prices and the momentum indicator moving in OPPOSITE directions over the same interval (bearish: prices up, momentum down; bullish mirror); price is expected to follow momentum; market-pair divergences (DJI/DJU, S&P vs 10-yr notes) are the cross-asset analog.
- [figure/entry] Fig 9.17 (p.418): Intel 20-day momentum divergence — falling momentum under rising prices precedes a sharp decline.

### p.419 (actionable)
- [checklist/entry] Divergence rules of thumb: directions must truly oppose (sideways prices ≠ divergence); the larger the divergence the sooner the turn; shrinking peak spacing = rounding-top analog; longer-span divergence (months) forecasts bigger reversals; absolute momentum level is irrelevant — only relative peak/valley slopes matter.
- [process/entry] Measurement method: connect only PEAKS of rising prices (valleys of declines) with the corresponding momentum peaks/valleys — avoids erratic mid-data noise.

### p.420 (actionable)
- [process/entry] Amazon worked example (Fig 9.18): identify two price peaks (Jan/Apr 1999), connect MACD peaks beneath — rising price line vs falling MACD line = bearish divergence; price fell 110→70 in under two weeks; unmarked bullish divergence at June/Aug lows confirmed by rising MACD lows.
- [rule/entry] MACD divergence entry: after the second price/MACD peak pair, sell when MACD crosses below its signal line; exit at MACD zero or a chart objective; mirror for bullish.

### p.421 (actionable)
- [checklist/entry] General divergence rules: (1) enter when divergence identified unless target already hit — neutral (50/zero) momentum is the normal profit expectation; (2) MACD signal-cross entry variant; (3) EXIT if momentum exceeds the last momentum peak (divergence void); (4) exit at neutral (RSI/stoch 50, momentum 0) or price objective; (5) exit MACD version on upward signal-cross; (6) optionally convert to a trend position when the trend turns.
- [setup/entry] Anticipating divergence: short at NEW PRICE HIGHS when current momentum is already below the prior peak's momentum — best capture, highest risk; staged version: thirds — (a) new price high with MACD much lower, (b) MACD within 15-20% of prior MACD high, (c) MACD signal-cross; if only one entry allowed take the second.

### p.422 (actionable)
- [rule/exit] Exiting divergence trades: neutral (MACD zero) ends the trade; optionally overshoot zero slightly for noise, or hand the position to a trend system when trend confirms; if momentum rallies above the last peak, the divergence is dead — exit immediately.

### p.423 (actionable)
- [exception/entry] Double/triple divergences: three declining momentum peaks under rising prices; second peak only slightly lower, last drops hard; multiple divergences are more reliable (prolonged rounding top). Alternating-peak case: ignore the middle lower peak, trade the outer 90→75 divergence; automation compares peaks i, i−1, i−2.
- [process/entry] Programmed divergence: use stochastics as the momentum; find price swing peaks (Ch 5 swing method), read the stochastic AT those bars only; bearish = rising price peaks + falling stochastic peaks; double = three-and-three; visual detection still beats code (misses are common).

### p.424 (actionable)
- [process/entry] TSM Divergence code inputs: diverge(1=single, 2=double), swing%, strength% (required indicator decline from last high), stochastic length, type (0/1/2 rate handling), exit offset from 50, fastx close-out level; stochastic SlowK/SlowD drive logic with rate inversions (100−price; 600/close for type 2).

### p.425 (actionable)
- [process/entry] Code continues: swing engine stores swhigh/swlow with their bars and the stochastic value at each verified swing (SThigh/STlow) — the divergence compares current STtoday against SThigh − strength at a new price high.

### p.426 (actionable)
- [process/entry] Single-divergence sell condition: new high close, high = current swing high, SlowK > fastx, (prior SlowD > 50+exit OR turning down), and STtoday < SThigh − strength → sell on close (mirror buy); double-divergence requires two rising swhighs with two falling SThighs.

### p.427 (actionable)
- [rule/exit] Code exits: cover when stochastic exceeds SThigh (divergence void) or crosses back through thresholds; separately, slope divergence handles rounded tops without swing peaks — use LinearRegSlope of price vs momentum over a matched interval.

### p.428 (actionable)
- [rule/entry] Slope divergence limits (classic): prices rising while momentum slope falls (bearish) or prices falling while momentum rises (bullish); strength judged mainly by the momentum slope; mind scale — price angle ≫ momentum angle.
- [figure/entry] Fig 9.19 (p.428): NDX 1999 slope divergence via 20-20-20 double smoothing (20-day momentum smoothed twice with 20-day exponentials) — steady momentum decline under a grinding rally.

### p.429 (actionable)
- [rule/entry] Slope-divergence trading: no action while slopes are constant/diverging; short when slopes converge past a normal-variance threshold; hold if price slope keeps falling; exit if momentum slope exceeds its value at entry or the slopes re-diverge.
- [principle/psychology] Final word on momentum: short-interval momentum/oscillators are unstable and countertrend losses can be huge — best used as a timing tool inside a conservative strategy; tune the period so extremes occur at a useful frequency (e.g., 3-period daily or 10-period hourly oscillator to time a 20-day-average-holding trend system).

### p.431 (actionable)
- [definition/entry] Seasonality = yearly cycle; price high when supply short/demand strong (winter heating oil, mid-summer electricity); grain seasons revolve around planting/harvest/weather; South American soybeans, OJ, ANZ beef structurally changed old patterns.
- [principle/entry] Consumer cycles create stock/metal seasonality (airlines summer, gasoline summer, Kodak/silver film season); even non-obvious markets carry it.

### p.432 (actionable)
- [principle/money] Structural seasonal facts: harvest-time selling (no storage, 3-month minimum rentals) depresses grain prices; forward months carry storage cost so same-crop-year deferrals should rise.
- [exception/money] Backwardation (crude, copper) doesn't erase carry — near delivery is temporarily bid over it; seasonal patterns still bias position sizing and risk through the year.

### p.433 (actionable)
- [principle/entry] World fungibility dampens/expands prices but doesn't shift the U.S. seasonal shape; industrial metals (silver photography/jewelry; copper housing/electrical) have demand seasonality; diversified companies (Exxon) may not mirror crude seasonality, but airlines do.

### p.434 (actionable)
- [checklist/validation] Data caveat: continuous back-adjusted futures distort old absolute prices (1970s soybeans ≈$2 high; rates can go negative) — seasonal SHAPE survives because relative changes are used, but percentage levels need cash data; split-adjusted stocks share the issue.
- [process/entry] Basic table: months as columns, years as rows, average each column and plot — but raw averages let $15 soybean years swamp $6 years.
- [process/entry] Indexing: chain each month as % of previous (start=100) to normalize price levels — requires unadjusted cash data (stocks OK).

### p.435 (actionable)
- [table/entry] Table 10.1 (rotated, needs OCR): continuous soybean monthly average spreadsheet 1969-2001 with per-month means/medians/percent-positive rows — the raw material for seasonal statistics.

### p.436 (actionable)
- [process/entry] Direct monthly % changes as the series (Table 10.2 UAL 1984-2001): April avg +6.4% with 81% positive years; strength in Mar/Apr/Jul/Dec (advance ticket buying), weakness Aug-Nov.
- [figure/entry] Fig 10.1 (p.436): UAL monthly percentage-change bar chart.

### p.437 (actionable)
- [figure/entry] Fig 10.2 (p.437): cumulative UAL seasonal curve dominated by the underlying trend ($8→$90) — a strong trend overwhelms seasonality; Fig 10.3 confirms via % of positive months.
- [process/entry] Detrending is essential: linear regression, moving averages, yearly averages, first differences, link relatives, or X-11 all remove the upward bias.
- [definition/entry] Median monthly price (sorted middle) beats the average when extreme years distort — heating-oil example: one $1.00 year makes mean 60¢ but median 50¢.

### p.438 (actionable)
- [figure/analysis] Figs 10.2/10.3 (p.438): UAL detrended-by-nothing seasonal curve and percent-positive-months chart — visual pair for trend-contamination diagnosis.
- [principle/analysis] A wide median-vs-mean gap flags a few volatile years inside an otherwise normal pattern.

### p.439 (actionable)
- [exception/risk] One 100% heating-oil spike turns a flat pattern into a fake +20% "seasonal" rise; medians or more data prevent it; note seasonal risk skews — extremes register almost only on the upside.
- [process/operations] TradeStation program TSM Save seasonal writes year×12 monthly averages to C:\test\seasonal.txt (rename between runs); modify to emit detrended values.

### p.440 (actionable)
- [process/entry] Yearly-average method: each month as % of that year's average price; 1975 corn peaked Jan/Aug (109.2) and bottomed post-harvest (86.3) — variation ±13.7% around the 2.92 average.
- [definition/entry] Seasonal adjustment factor = the 20-year average of those monthly percentages (divide by 100 before use); subtract 100 if you prefer signed percentages.

### p.441 (actionable)
- [table/entry] Tables 10.3/10.4 (p.441): 1975 corn monthly % of average, and 1956-1975 corn cash price matrix (midmonth Illinois farm prices to 1965, CRB U.S. farm prices after).

### p.442 (actionable)
- [table/entry] Table 10.5: corn price as % of annual average per year — split 1956-1970 vs 1971-1975 shows pattern and volatility drift; unusual years must be flagged (later: separating seasonal vs non-seasonal years).
- [parameter/entry] General formula (Handmaker): APP_i = (100/N)×Σ_n (P_ni×12/Σ_j P_nj) — average percentage price per month i; swap 12→52/4 for weekly/quarterly data.

### p.443 (actionable)
- [figure/entry] Fig 10.4 (p.443): corn seasonal means for the two eras with 1956-70 variation band — traditional pattern persists but with sharp short-duration swings.
- [exception/entry] Annual-average bias: 6% U.S. inflation adds ≈.5%/month drift (gold ends year high); multi-year trends (grain 1972-75 up, 1980s down) distort seasonality unless trend is removed first.
- [process/entry] Bernstein's first-difference detrending: table by year → month-to-month differences → per-month average difference → frequency of up/down/unchanged per month.

### p.444 (actionable)
- [process/entry] Bernstein results: corn (flat 20 years) detrends cleanly; UAL (4× price gain) still shows bias — first differences fail when the level trend dominates; pair with Fig 10.5 (corn seasonal tendency 1936-83, Bernstein source).
- [process/entry] Link relatives: each month as % of PRIOR month's average; average (or prefer median) the per-month ratios across years.

### p.445 (actionable)
- [process/entry] Chain relatives: January=100 base; multiply each month's average link relative by the previous month's chain (Mar = 1.005×1.025 = 1.030); December chain × January link reveals trend bias (.946×1.047=.990 → 1% down-drift 1960-61 corn).
- [table/entry] Table 10.6 (p.445): 1960-61 corn link relatives, averages, chain relatives, corrected chain, and final indices of seasonal variation.

### p.446 (actionable)
- [process/entry] Bias correction: compound-rate R = (End/Start)^(1/N) − 1 (CPI example: 175/100 over 10y = 5.75%/yr); distribute ±R across months as (1+R)^k to re-center the chain (corn: −.1%/12 → −.00084 correction per month).
- [definition/entry] Index of seasonal variation = corrected chain relatives ÷ their mean (.97875); sanity check: the 12 indices must average 1.00; full method reference: Courtney Smith, Seasonal Charts for Futures Traders.

### p.447 (actionable)
- [process/entry] Moving-average method: 4-quarter MA centered at 2.5 quarters (even span → average adjacent pairs to realign), MA of the exact season length contains no seasonality; seasonal adjustment factor = price − MA; seasonal index = price/MA (Table 10.7 corn 1960-65).

### p.448 (actionable)
- [figure/entry] Fig 10.6 (p.448): quarterly corn prices vs 4-point MA — detrending with a yearly-period average.
- [table/entry] Table 10.8: pooled seasonal factors/index by quarter (Jan-Mar .988, Apr-Jun 1.035, Jul-Sep 1.042, Oct-Dec .932) — the generalized seasonal profile.
- [process/entry] UAL 12-month version: place the MA in the 7th month slot (practical centering), subtract MA from monthly averages to detrend.

### p.449 (actionable)
- [figure/entry] Fig 10.7 (p.449): UAL detrended seasonal pattern — clear April-September upward bias (~$5/yr) and 4-month downside; % form = monthly change ÷ MA value.
- [process/entry] X-11 (Census Method II) intro: the economist-standard seasonal adjustment using iterative MA passes with initial and re-estimation stages.

### p.450 (actionable)
- [process/entry] X-11 steps 1-11: centered 12-month MA detrend → weighted 5-period MA per month for seasonal factors → re-center factors to sum≈0 → subtract for irregular series → outlier weighting via 5-year moving σ (0 below 1.5s, linear 1.5-2.5s, capped) → weighted 7-period MA → re-standardize → preliminary adjusted series → Henderson weighted MA (9/13/23) for trend → second seasonal estimate → final standardization.

## Recall audit
- 1. FROM MEMORY: Wilder RSI = 100 − 100/(1+RS), RS=AU/AD over 14 days, average-off update, thresholds 30/70; Aan found tops/bottoms near 72/32 so 70/30 too tight. Cite p.389-391. DIFF: verified verbatim ("grouped near 72 and 382" = OCR of 32; .675σ). No correction needed.
- 2. FROM MEMORY: Lane stochastic %K=(C−L(n))/R(n); %D=3-avg of %K; %D-slow=3-avg of %D; raw %K unstable; 0/100 extremes need 7 consecutive closes; hinge/warning/set-up/failure patterns; 20-day stoch + 60-day MA downtrend shorting above 80%. Cite p.392-396. DIFF: confirmed; %K in text means %K-slow. No correction.
- 3. FROM MEMORY: MACD = 12/26 exponential difference, signal = 9-day smoothing, buy on MACD-over-signal cross, threshold filtering (±2.00 example), divergence use. Cite p.386-388. DIFF: confirmed, incl. generic 20/40 s-values .0476/.0243. No correction.
- 4. FROM MEMORY: Parabolic SAR: AF starts .02, +.02 per new extreme, cap .20; SAR=SAR[1]+AF×(Extreme−SAR[1]); SAR capped at prior two days' low/high; always-in reverse. Cite p.332-333. DIFF: confirmed. No correction.
- 5. FROM MEMORY: Keltner 10-day MA Rule: MA of (H+L+C)/3, bands from 10-day MA of H−L, reverse at band touch, minor-trend focus. Cite p.330. DIFF: confirmed (also found his earlier Minor Trend Rule lives at digest p.9627, outside chunk). No correction.
- 6. FROM MEMORY: Bookstaber Volatility System: V(n)=avg of max(|C−C[1]|,H−L,|L−C[1]|); buy/sell when close moves > k×V (k≈3.0) vs prior close; use PREVIOUS volatility. Cite p.329-330. DIFF: verified line 17442 "k is generally about 3.0". No correction.
- 7. FROM MEMORY: MPTDI ladder (gold): 250-350 range → 15-day TYPE C weights 3/2/1, entry ±250 pts, stop 350; 50-150→25d/A/100/150; 450+→5d/E/450/550. Cite p.328-329, Table 8.1. DIFF: confirmed. No correction.
- 8. FROM MEMORY: Mart Master Formula: smoothing 8% (24-day equiv) low-vol → 33% (2-day) high-vol, median 14% (13-day); band inverse to volatility; always-in channel breakout. Cite p.334. DIFF: confirmed. No correction.
- 9. FROM MEMORY: Seasonality toolkit: yearly-average % (APP formula, divide by 100); Bernstein first differences (+ up/down frequency); link→chain relatives with compound-bias correction (R=(End/Start)^(1/N)−1, corn −.1% case) to an Index of Seasonal Variation averaging 1.00; MA method (4-quarter/12-month centered, factor=price−MA, index=price/MA); X-11 with Henderson weighted MA and 5-year-σ outlier weights. Cite p.440-450. DIFF: confirmed; added detail that MA goes in 7th slot for monthly centering. One small correction: I initially recalled X-11 outlier threshold as "1.5s/2.5s with cap" — text confirms 0 below 1.5s, linear to 1 at 2.5s; adjusted wording. drift fixed.
- 10. FROM MEMORY: Divergence playbook: bearish = rising prices + falling momentum peaks; exit if momentum exceeds last peak or hits neutral (50/zero); MACD-signal-cross entry; anticipated entry = short new price highs when momentum below prior peak, thirds staging (best single = second signal). Cite p.418-422. DIFF: confirmed; also recalled strength % input (SThigh − strength) from code at p.424-426. No correction.

End: drift=0 after 1 correction over 10 summaries.

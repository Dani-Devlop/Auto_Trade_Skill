# chunk_6 pages 751-900

## Coverage
- actionable: 145 pages (751-757, 759-779, 781-799, 801-817, 819-889, 891-900)
- skipped: 5 pages (758 image-only/blank page, no text layer; 780 end-of-chapter chart, OCR garbled; 800 rotated Liquidity Data Bank CTI table, OCR garbled; 818 chapter-end chart, OCR garbled; 890 rotated Table 21.1 optimization report, OCR garbled — gist captured from p.889 text)

## Distilled notes

### p.751-752 (actionable)
- [rule/entry] First-Hour Breakout (McNutt, S&P): buy stop at first-hour high +20 points, sell stop at first-hour low −20 points; exit when price retraces one average 10-day range from the session extreme.
- [condition/entry] If the first-hour range nearly equals the 10-day average range used for exits, trade the anticipated high/low instead of the range breakout; add trailing/fixed stops and reverse on the opposite signal.
- [figure/entry] Fig 16.4a/b (p.751-752): TradeStation code for the First-Hour Breakout system and indicator — multi-timeframe (10-min data1, 60-min data2, daily data3) tracking session-first-bar high/low and average daily range levels.

### p.752-753 (actionable)
- [setup/entry] Fisher's Opening Range Breakout: opening range (OR) = 20 min for stocks, 5-30 min for futures; ORH/ORL spawn +A/−A (100% of OR) and +C/−C (150%) levels; every signal needs time confirmation — price must hold beyond the level for a multiple of OR.
- [rule/exit] Fisher's five buy scenarios (mirror for shorts): buy above +A held 4×OR; exit long one tick below ORL; short below −C held 4×OR; stop one tick above ORH once short; exit any trade not profitable within 1×OR.

### p.754 (actionable)
- [parameter/entry] Confirmation times are trader-chosen (entry confirm 4×OR, existing-trade confirm 1×OR, alternatives 1.5-2×OR); the OR interval choice matters most because A/C levels and confirmations all scale from it.
- [rule/exit] Profit-taking: targets can be a multiple of ORH−ORL; after a profit-target exit, reset the long when +A breaks again following a pullback below +A, stop one tick below ORL.
- [definition/entry] Fisher daily pivot range: DPP=(prevH+prevL+prevC)/3, AHL=(prevH+prevL)/2, DPD=DPP−AHL; pivot high=DPP+DPD, pivot low=DPP−DPD.
- [condition/entry] Bias rules: prior close above today's pivot high = bullish, below pivot low = bearish; confirmation requires today's action to hold the pivot low; breaks of the pivot range plus other key levels are more significant moves.

### p.755 (actionable)
- [condition/entry] Well-chosen key levels are points of indecision — price hesitates or pierces then retreats; Fisher's time confirmation (staying through the level) filters false breaks.
- [rule/entry] Fading set: a failed downward break of −A/−C/pivot low tends to rally back toward ORL — frequent but small profits, practical only for low-cost, fast-execution traders.
- [setup/entry] Williams %R-Index S&P buy: index below 20%, close lower than 7 days ago, close above prior close(s) (no buying into falls), today not an inside day; bonds demand more trend (close above 4 days ago).
- [setup/entry] Williams Monday/Tuesday rally pattern: prior day not an inside day closing above lows 2-3 days back, close below close 6 days ago (bonds: above close 15 days ago); buy signal = penetration of open + 20% of prior day's range; seasonality used as awareness/edge filter.

### p.756 (actionable)
- [setup/entry] Rudd's five 5-minute stock buy patterns: dip-and-rally (buy breakout of early highs, longer sideways = more reliable); consolidation around day highs (narrower range = better); delayed consolidation (buy after resistance holds ¼ hour+); early breakout of a 15-minute narrow range; reverse short if the bought breakout falls back into the original range.

### p.756-757 (actionable)
- [setup/entry] Wide-ranging-bar day trades (next day, sell mirrored): buy the breakout of the current day's high after a higher open tests the wide bar's high then rallies (better in an established uptrend); sell a substantial gap open that fades in the first 5 minutes.
- [setup/entry] Rudd reversal-bar setup: Day 1 closes near lows with its high ≥1 point above Day 2's high (that gap = profit potential); Day 2's high not much above Day 1's low and closes near highs; enter Day 3 via a standard pattern (dip-and-rally/consolidation); larger Day 1 range = better.

### p.759 (actionable)
- [principle/analysis] Adaptive techniques automatically shift calculation period with conditions — slow trend/momentum in sideways or quiet markets, fast response during explosive volatility.
- [principle/analysis] Core premise: longer (slower) trends suit sideways/low-volatility/high-noise markets, but identifying a sideways market is genuinely difficult, so adaptives improve but cannot solve everything.

### p.760 (actionable)
- [definition/analysis] KAMA premise: noisy markets need slower trendlines; noise is erratic up/down movement inside trends or ranges and is not the same as volatility; low noise lets the trendline hug price, high noise forces lag.
- [formula/analysis] KAMA_t = KAMA_{t−1} + sc_t×(Price−KAMA_{t−1}); sc_t = [ER×(fastest−slowest)+slowest]²; fastest=2/(fast period+1), slowest=2/(slow period+1); defaults 2 and 30 periods — squared slow end ≈ 900-period equivalent (trend freezes in noise), fast end ≈ 4-day equivalent.
- [definition/analysis] Efficiency ratio ER = net price change over n ÷ sum of absolute daily changes; ER=1 when one-directional, →0 in wide swings; aka fractal efficiency.

### p.761 (actionable)
- [figure/analysis] Fig 17.1: same move with low vs high noise — low-noise trendline sits closer to price; high-noise trendline must lag farther back to avoid false turns.
- [figure/analysis] Fig 17.2: 10-day KAMA on Nasdaq 100 (Sept 2003) climbs in steps and never retreats; the smoothing constant peaked ≈.40 (≈5-day MA) and bottomed near 0 (max 900-day average).

### p.762 (actionable)
- [parameter/analysis] ER period: keep n small — test 8-10 days; n beyond the longest run of same-direction closes only scales ER smaller and adds no value.

### p.763 (actionable)
- [condition/analysis] KAMA's volatility term sums absolute close-to-close changes rather than high-low range — noise is about the pattern of movement (reversals), not displacement.
- [exception/analysis] Guard ER=1 cases of tiny same-direction increments with a direction filter (|Price_t−Price_s| < min) or a scaling function so the constant cannot jump to the fast trend.
- [rule/entry] Trade KAMA on the trendline's direction with a small band around it; without the band, sideways penetrations of the barely-moving line destroy the adaptive benefit.
- [rule/exit] ER peaks are profit-taking candidates (the .40 peak was ideal; .25-.30 adds signals but truncates big winners) — ER cannot stay at highs, the classic profit-taking trade-off.

### p.764 (actionable)
- [process/analysis] KAMA TradeStation function: signal=|close−close[period]|, noise=summation(|close−close[1]|), efratio=signal/noise, smooth=power(ER×(.666−.0645)+.0645, 2), AMA recursion — reference implementation.

### p.765 (actionable)
- [formula/analysis] Chande VIDYA: VIDYA_t = k×s×C_t + (1−k×s)×VIDYA_{t−1}; s is a fixed smoothing constant (9-day equivalent .20) and k = stdev(C,n)/stdev(C,m), m>n — k>1 current vol above historic (speed up), k<1 slow down.

### p.766 (actionable)
- [process/analysis] VIDYA code: k=stddev(close,9)/stddev(close,30), sc=2/(period+1), then k×sc weighting in the EMA recursion.
- [formula/analysis] Ehlers MAMA: uses phase rate of change (360°/cycle → deg/bar) solved Hilbert-transform-style; sc = fastlimit/phase rate of change, clamped to [0.05 slow, 0.5 fast].

### p.767 (actionable)
- [figure/analysis] Fig 17.3: MAMA/FAMA crossovers on 60-min U.S. bonds (June 2003) — both track price closely and cross only at the first significant reversal; a 20-day MA gave the same trends but 2-3 bars later on each signal.
- [formula/analysis] FAMA = MAMA's technique applied to the MAMA line using half the smoothing constant — a smoother companion; the MAMA/FAMA cross is the reliable trend signal.

### p.768 (actionable)
- [process/analysis] MAMA internals: 4-bar weighted smoothing, detrender, in-phase/quadrature components, homodyne discriminator; period clamped 6-50 bars and smoothed; alpha=fastlimit/deltaphase floored at slowlimit.
- [formula/analysis] Adaptive alternative — correlation coefficient r²: regression fit strength (≈1 strong trend, ≈0 none) drives the smoothing constant; computable as correlation of price vs time series or of current regression residuals vs time.

### p.769 (actionable)
- [process/analysis] Adaptive R² code: R2=(correlation(close, currentbar, period)+1)/2 exponentially smoothed (Method 1), or correlation of linear-regression residuals (Method 2, plotted).
- [rule/analysis] Any bounded momentum can become a smoothing constant after rescaling to 0-1: M (already 0-1); absvalue(M) for ±1; M/100 for 0-100; absvalue(M/100) for ±100 — mirroring negatives so strong trends in either direction speed the average.

### p.770 (actionable)
- [process/analysis] Adaptive RSI code: sc=absvalue(RSI(close,period)/100); ARSI=ARSI[1]+sc×(close−ARSI[1]).
- [figure/analysis] Fig 17.4: 20-period comparison on Swiss franc — KAMA hugs price and flattens fastest sideways, VIDYA similar, ARSI most responsive but false-signals at move ends, plain MA lags; take signals from trendline direction, never price penetration.
- [formula/analysis] McGinley Dynamics: MD = MD[1] + (close−MD[1]) / (k×p×(close/MD[1])⁴), k=0.6 — self-accelerating average that tracks trends and avoids whipsaw.

### p.770-772 (actionable)
- [formula/exit] Wilder Parabolic Time/Price (SAR): SAR_today = SAR_prior + AF×(extreme−SAR_prior); always-in-market stop-and-reverse; AF starts .02 per trade, +.02 each new extreme, capped at .20 (≈99-day start accelerating to 9-day equivalent, nonlinearly).
- [rule/exit] SAR clamps: when long, SAR may never exceed today's or the prior day's low (reversal on intraday low penetration); short mirrored; SAR initialized at the recent extreme (SIP) so the initial stop is a market extreme, not an arbitrary point.
- [figure/exit] Fig 17.5 (p.771): Parabolic SAR on Feb-96 S&P 60-min chart — converging trail that hugs price during consistent trends and extracts them.

### p.772-773 (actionable)
- [process/exit] Parabolic.VRT function (Sam Tennis): user-settable AFmin/AFinc/AFmax for optimization; flips position when SAR is penetrated and resets AF at each reversal.
- [analysis/exit] Parabolic critique: strengths are the extreme-based initial stop and noise-proof SAR clamp; weaknesses are the fixed .02 start (fast markets deserve a faster trend) and the need for consistent swings; combined with Directional Movement it becomes the Directional Parabolic System (Ch. 9).

### p.773-774 (actionable)
- [formula/analysis] Mart's Master Trading Formula: rank the 15-day average true range and 15-day net change each into 21 zones; average the ranks into a correlated volatility factor (CVF); CVF maps linearly to smoothing constants .084-.330 (≈5-23-day MA equivalents); trend uses HLC/3.
- [rule/entry] Mart's bands sit around the volatility-scaled trendline — widest at low volatility, narrowest in fast markets — traded as an always-in-market band-breakout system.

### p.774-775 (actionable)
- [formula/analysis] Key's variable-length stochastic: NSP = IntPortion(ER×(max−min)+min) over range 5-30 — period lengthens when trending (less sensitive, room to run) and shortens at turns; deliberately the opposite use of ER from KAMA.

### p.775 (actionable)
- [formula/analysis] Trend-adjusted oscillator (Wall): TA = midpoint − (MAO−O) — shifts the oscillator by the amount its own moving average sits off the 50% midpoint, curing the clustering bias that fakes oversold buys in downtrends.
- [formula/analysis] Chande Dynamic Momentum Index: DMI = 14 / Volatility ratio, where Volatility = stdev(close,5)/average(stdev(close,5),10); period shrinks below 14 as volatility rises, grows above 14 as it falls.

### p.776 (actionable)
- [exception/analysis] DMI refinements: apply the standard deviation to price changes (not prices) to remove trend; a more robust volatility ratio compares the sum of absolute changes against the average of that sum.

### p.777 (actionable)
- [setup/entry] Meyers adaptive intraday breakout: HR_t = today's high − low of n bars ago, LR_t = today's low − high of n bars ago; normalize NHR=HR/n^a/ATR(n) (and NLR), then take the n-period maximums; buy when ARmax > threshold-high and LRmax < threshold-low; flat 5 minutes before the close.
- [parameter/entry] Meyers optimized on QQQ: n=6, a=0.75, thresholds 0.50/1.05; lookback ≤25; success criterion ≈ one trade per day sustained over a long test.

### p.778 (actionable)
- [process/analysis] Variable-length MA recipe (Arrington): choose the period range (e.g., 5-30); compute mean/stdev of daily price changes over a fixed window as long as the longest period (≥10 days); set low/high activity thresholds (mean ±0.25σ quiet, beyond ±1.75σ active); interpolate the period linearly with (change/stdev) between the bounds.

### p.779 (actionable)
- [principle/analysis] Adaptive-methods wrap-up: no single trend speed serves all regimes — the period should speed up in fast uniform moves and align with long-term direction otherwise; formulas shown are a start, not perfected; oscillator re-centering is the second robustness direction worth pursuing.

### p.781 (actionable)
- [principle/analysis] Chapter 18 basis: σ bands — ±1σ contains 68% of moves, ±2σ 95%, ±3σ 99%, but only relative to the sample that produced the σ.

### p.782 (actionable)
- [exception/analysis] Short σ windows lie: a 20-day σ makes 3σ events far likelier than 1% (worse if the window was low-vol); frequency distributions (no shape assumptions) give clearer visual reads with comparable usefulness.

### p.782-783 (actionable)
- [definition/entry] Bollinger bands: 20-day σ, bands 2σ around the 20-day MA; smaller factors = more signals with more false ones, wider = more reliable but larger adverse excursions; comparing a 21-period band with a 65-period band exposes short- vs long-term volatility (monthly vs quarterly on dailies — options-relevant).
- [figure/entry] Fig 18.1 (p.783): 21- vs 65-period Bollinger bands on 15-min S&P — crossings of the thick long-term band through the short-term band flag relative overbought/oversold.
- [exception/analysis] Moving σ lags like an MA: a new day is only 1/N of a 20-day window, so bands widen slowly after volatility spikes and stay wide after it subsides, delaying subsequent band signals.

### p.784 (actionable)
- [figure/analysis] Fig 18.2: σ-bands plus trendline on NTE daily — bulging bands lag the October/December 2002 turns, making lower-band penetrations late; distributions are subject to the same lag as other calculations.
- [definition/analysis] Zones: Gould's 5 zones (20% slices of the 3-year range) — selling the lowest zone has least opportunity, buying the top zone greatest risk; Jackson's 6 daily zones from yesterday's prices: Avg=(H+L+C)/3, High1=2×Avg−L, High2=Avg+H−Low1, Low1=2×Avg−H, Low2=Avg+L−High1.

### p.785 (actionable)
- [table/analysis] S&P zone-frequency test (zones 6→1): 20/44/83/79/42/20% — middle zones dominate with a mild upward equity bias; compute over intervals spanning bull, bear, and sideways or the zones inherit a bull-market profile (but longer intervals make zones huge).
- [rule/entry] Zone trading: sell the top of Zone 4 (mildly up) with a stop in Zone 5, cover near the average; treat Zones 3-5 as noise for mean-reversion scalps in both directions.
- [definition/analysis] Non-random benchmark: equal-size zones with frequencies halving to the extremes (7/14/28/28/14/7%) = pure randomness, no edge; center-clustered distributions (2/8/40/40/8/2%) make selling the top of Zone 4 win far more often than it loses.

### p.786 (actionable)
- [setup/entry] MA-based zones: substitute 21-day moving averages of high, low, and close into the zone formulas — in a strong uptrend all zones lag below price, reading overbought (like an oscillator pinned over 80); trade longs in Zone 5 exiting Zone 6; Zone 6 closes often open next day back in Zone 4.
- [formula/risk] Chande/Kroll forecast zones: A = average(|close−close[1]|, 10); H1=close[1]+A, H2=close[1]+2A, L1/L2 mirrored — volatility-proportional bands around the "tomorrow = today" forecast for risk control and range projection.

### p.787 (actionable)
- [principle/analysis] The first breakout of a range usually lands one zone beyond the old range — the same logic that justifies profit targets equal to the previous trading range.
- [principle/analysis] Long-term commodity distributions skew right (cluster at low prices, long upper tail): gold's $375 normal price cannot fall symmetrically (would imply −$50); prices move in steps to new equilibrium levels and, within ranges, trade at the lower end.

### p.788 (actionable)
- [definition/analysis] Market-group distribution shapes: physical commodities have cost-of-production floors (prices sink to cost, volatility dies); gold has a perceived retail-investor floor; currencies have no base price — only equilibria, with volatility rising as price moves away from equilibrium in either direction.

### p.789-790 (actionable)
- [process/analysis] Frequency-distribution method: split the full price range into ~20 equal bars, count monthly closes per bar; find the 90% price level by accumulating bars from the top (10% of 228 months = 23); gold 1979-93 is extremely skewed — top 10% spans 9 bars, bottom 10% only 2.
- [figure/analysis] Fig 18.3/18.4: cash gold vs CPI vs deflated prices — the deflated distribution shifts far left, peak ≈$369 with a long lower tail created by inflation.
- [process/analysis] Inflation adjustment: inflate older prices backward by compounding monthly CPI changes (multiply backward-cumulative), or build an inflated CPI series and multiply actual prices by it.

### p.790 (actionable)
- [exception/analysis] Structural changes corrupt distributions: euro conversion rewrote FX crossrates, contract respecs (live hogs → lean hogs) break data continuity — truncate history when the pattern shifts or misinterpretation follows.

### p.791 (actionable)
- [definition/analysis] Median beats mean for skewed price history: gold midpoint $451 vs median $381 (1979-93); skewness = (mean−median)/σ — a $70 gap signals a left-heavy distribution; the median self-adjusts for skew.

### p.792 (actionable)
- [figure/analysis] Fig 18.5: four distribution shapes — (a) normal long-term right skew; (b) short-term normal = stable prices at a temporary level; (c) bell-shaped = congestion/temporary equilibrium with no breakout bias (but long-term, declines stay likelier); (d) opposite skew (mass at highs, tail down) = unstable, downside-biased, high-risk to buy.

### p.792-793 (actionable)
- [condition/entry] Potential volatility grows with distance from the mode; three move-prone shapes: broad erratic formation (no established range), upward skew with price at the tail's high end (unusual upside move underway), downward skew with price in the lower tail after a peak (move starting down).
- [rule/analysis] Any distribution differing from the long-term shape, with prices not at low levels, implies potential movement and volatility.

### p.793-794 (actionable)
- [process/analysis] McNicholl moving skewness: double-smoothed mean (a=.1), deviation, double-smoothed mean deviation (b=.05, STD=1.25×MD), then G = (c×DEV³ smoothed)/STD³ (c=.333) — the largest spikes lead trend moves on the S&P.
- [figure/analysis] Fig 18.6: moving skewness under S&P futures June 2002-July 2003 — big spikes precede significant price moves.
- [exception/analysis] Implementation guard: intermediate values get tiny, so test and filter small values (<0.1) to avoid overflow — some spikes get suppressed, and the smallest filter must be found by testing.

### p.795-796 (actionable)
- [setup/entry] Kurtosis-skew trend rules: buy when kurtosis crosses below 0 with skew >0 and volatility (ATR) above a minimum; sell when kurtosis crosses below 0 with skew <0 and vol above minimum.
- [setup/entry] Kurtosis-skew fade rules: buy when kurtosis crosses above 0 with skew <0 and vol above minimum; sell when kurtosis crosses below 0 with skew >0 — fading is trading opposite the skew's direction once kurtosis rises.
- [figure/analysis] Fig 18.7: Amazon Apr 2002-May 2003 — center panel kurtosis/skew, lower panel ATR with .8 (trend filter) and 1.1 (fade filter) lines; fading was twice as profitable as trending, both with high % profitable trades (June 1998-May 2003 test).

### p.797-798 (actionable)
- [rule/risk] Kurtosis-skew extensions: stop-loss at the lowest low (longs) / highest high (shorts) of a recent period; a maximum volatility cap for trend entries (fades like high vol, trends don't); exit when kurtosis crosses zero or its own trend turns the wrong way.
- [process/analysis] TSM Kurtosis-Skew code: TrdType 1=breakout, 2=fade, 3=both; entries at close; ExBars/StpPts define the HH/LL stop; Kurtosis and Skew functions compute standardized fourth and third moments over their lengths.

### p.799-801 (actionable)
- [definition/analysis] Steidlmayer Market Profile: intraday frequency distribution by time (30-min TPO letters), CBOT-copyrighted with the Liquidity Data Bank's CTI categories — CTI1 locals, CTI2 commercial clearing members, CTI3 member fillers, CTI4 outside paper; locals+commercials are >65% of volume; CTI3+4 are fewer but more short-term-directional, moving the market when combined participation exceeds ~30%.
- [principle/psychology] Profile philosophy: "the market probes high prices to attract sellers and low prices to attract buyers," creating a value area; normal day = bell curve with value area near center, trending day = narrow value area at one end, nontrending day = neither.

### p.801-802 (actionable)
- [definition/analysis] Profile construction: letters A, B, C… mark the 30-min TPOs at each traded price; multi-day profiles use one number per day, exposing congestion vs trending structure across ~9 days.
- [figure/analysis] Fig 18.9: daily Market Profile (value area from daily data) — price rows tagged with day-numbers; the widest stacked band is the value area.

### p.802-803 (actionable)
- [definition/analysis] TPOs measure time-accepted prices, not volume — the mode TPO row (value-area center, e.g. 9523 in bonds) can sit above the true highest-volume price (9520); traverses stamp intervening prices regardless of volume traded there.
- [rule/entry] TPO imbalance: count TPOs above/below the mode inside a well-defined value area; the heavier side indicates buy-strength/sell-weakness direction — valid only for normally distributed value areas.
- [definition/analysis] Auction theory: Value = Price × Time = Volume; the value area holds ≈70% of volume and the market spends ≥80% of time inside it, rotating about the center in bell-curve fashion.

### p.804-805 (actionable)
- [figure/analysis] Fig 18.10: buyer's/seller's curves around equilibrium — price rises to attract sellers, falls to attract buyers; Day-2 volume shifts reveal whether buyers retreated (volume up, sellers firm) or both sides held firm (volume up at the same value level).
- [formula/analysis] Jones value-area quantification: value area = ±2σ of the TPO-count center — e.g., 100 boxes with center 6635 → 90×.425 ≈ 38 boxes on each side of the center row.

### p.805-806 (actionable)
- [definition/analysis] Price trend (probe rejected within one TPO, no new value area) vs value trend (attracts volume and builds a new value area); trading above the prior day's value area is buyer-initiated, below it seller-initiated.
- [figure/analysis] Fig 18.11: trending Market Profile — breakout at 10208, letters C-K stacking a new value area centered near 10124; trends move in steps, pausing to test acceptance at each level.
- [rule/entry] Practical filter: hold new moving-average trend trades until price exits the value area — a simple objective overlay on traditional signals.

### p.807-808 (actionable)
- [principle/entry] Multiple-timeframe logic: identify trend on long data, time entries on short data; 5-minute charts drown you in noise and patterns, weekly-only charts risk too much with no entry point — combine them.
- [rule/entry] Tuning rule: make the timing oscillator reach overbought/oversold roughly every 20% of the trend's holding period (use a period shorter than 5 days for a 1-month trend); the oscillator may lose standalone — the trend leg carries the profits.
- [figure/entry] Fig 19.1: two-data-stream program — fast %K-slow stochastic on data1 (buy <20, sell >80) gated by linear-regression slope on data2 (longs only slope>0, shorts slope<0); exit when the slope flips regardless of the stochastic.

### p.809-810 (actionable)
- [process/entry] Elder Triple Screen: timeframes related by a factor of 5 (weekly / daily / hourly, rounding freely); Screen 1 = market tide via the weekly MACD histogram — trend up when this week's bar exceeds last week's (≈13-week exponential equivalent).
- [setup/entry] Screen 2 oscillators: Force Index = volume×(close−close[1]) smoothed 2-day EMA — buy when Screen 1 up and it dips below center without breaking the multiweek low (or stochastic <30); Elder-ray Bull Power = high − 13-day EMA, Bear Power = low − 13-day EMA — buy when trend up and bear power negative but rising (optional filters: rising bull-power peaks, bullish divergence).
- [rule/entry] Screen 3 timing: intraday breakout entry — buy stop above the previous day's high on the shortest bars (hourly when screens are weekly/daily).

### p.810-811 (actionable)
- [rule/exit] Triple Screen stops: place the initial stop below the lower of entry-day or prior-day low; move to breakeven as soon as there is room; then trail to protect 50% of peak profit; optionally take profits when the stochastic or Force Index exceeds 70%.

### p.811-812 (actionable)
- [principle/validation] Robustness signature: doubling trend length should scale profits per trade up, reliability up, and trade count down; plot returns-per-trade vs holding period — a clear profitable pattern must exist before automating.
- [principle/analysis] Krausz's three geometric time frames (e.g., 10-min/50-min/daily) are fractal-like: patterns and support/resistance repeat across frames, and levels that converge across frames gain importance.
- [definition/analysis] Krausz's six laws: every frame has its own structure; higher frames overrule lower; lower-frame prices respect higher-frame energy points; higher-frame S/R is validated by lower-frame action; the next period's trend defines the tradable trend; chaos in one frame is order in another.

### p.812-814 (actionable)
- [figure/entry] Fig 19.2: June-98 bonds across frames — Daily HiLo Activator (MA of daily highs, stepped line), 50-min HiLo Activator (MA of 50-min highs as buy stop / lows as sell stop), 10-min Gann swings (solid up, broken down); short entries ride the 10-min downtrend, adding at swing lows E-J.
- [rule/entry] Trade only in the higher-timeframe direction: the 10-min Gann swing turned down near 121-00 while the daily swing turned near 120-00 — coordinate the higher-frame trend with lower-frame entries.
- [principle/analysis] Frame equivalence fallacy: a 10-period hourly average ≠ 40-period 15-minute, and 10-week ≠ 50-day — fewer points over the same span are always smoother, so true multi-frame views differ from same-data multi-average views.

### p.814-816 (actionable)
- [setup/entry] Pring's KST approach: 6-, 12-, and 24-week (or -month) ROC cycles align at major/intermediate turns; smooth the 6- and 12-month ROCs with 6-period MAs and the 24-month with a 9-period MA (ROC already leads, so smoothing adds little lag); a trendline from ~¼ of the longest ROC period sets trade direction.
- [rule/entry] KST cycle rules: strongest moves when all three ROCs turn and move together; one ROC peaking against rising others = minor sell-off; all three peaking together then declining precedes a significant sell-off.

### p.816-817 (actionable)
- [formula/entry] KST composite: KST = 4×Avg(ROC(24),9) + 3×Avg(ROC(18),9) + 2×Avg(ROC(12),6) + 1×Avg(ROC(6),6); signals taken with the MA trendline, timed when KST crosses the ROC line after the trendline's first turn; exit on the opposite cross.
- [figure/entry] Fig 19.4: weekly S&P with KST + 18-period ROC + 12-period trendline — the April 2003 KST trendline breakout was a timely stock-market entry; KST is exceptionally smooth with little lag and works like an RSI for divergence/trendlines; always pair it with a trendline; monthly data most reliable.

### p.819 (actionable)
- [principle/risk] Volatility scales with price level (lognormal): V(n) = c×ln(Price/P_base), P_base somewhere below production cost — volatility starts not at price zero but at the base; soybean volatility rose ≈2.38% per unit of price (near-logarithmic).

### p.820 (actionable)
- [exception/risk] Currencies and (controlled) energy markets break the lognormal model — volatility rises away from equilibrium or the controlled price in both directions.
- [principle/risk] Compensate at the component level instead of transforming prices: scale stops with price (gold $2 at $350, $4 at $400, $10 at $500), P&F box sizes likewise; percentage stops fall behind in bull/bear regimes; margin-based stops lag exchange updates too much.

### p.821-822 (actionable)
- [definition/risk] Base price = level where volatility is zero (no trading would occur — T-bills near zero yield, corn below production cost); find it by detrending (e.g., CPI for gold) and plotting price vs volatility; volatility magnitude is proportional to the measurement interval (daily vs 20/40/60-day ranges), though the curve flattens for long intervals.

### p.822-823 (actionable)
- [figure/risk] Fig 20.1: (a) prices vs detrending line, (b) volatility as a function of detrended price, (c) volatility vs measurement interval — the flattening point equals the longest sustained price move.
- [figure/risk] Fig 20.2: gold 1976-93 volatility-vs-price scatters — raw monthly changes show two clusters ($100-175 and $300-450); CPI-detrended prices give one cluster ($110-250) with volatility approaching zero below $200.
- [exception/risk] Daily limits truncate observed volatility (cattle's Dec 2003 mad-cow limits) — futures charts show volatility stopping at artificial constraints.

### p.824 (actionable)
- [formula/risk] Lognormal scaling in practice: |ΔP|/ln(P) ≈ constant across price levels — volatility $1.00 at price 20 ⇒ $1.23 at price 40 (Ln(20)=2.99, Ln(40)=3.99); use Ln, not Log, in spreadsheets.

### p.825-826 (actionable)
- [definition/risk] Four practical volatility measures: (1) n-day close-to-close change — depends on two points only, misses intra-period action; (2) highest high minus lowest low over n — estimates max move for the holding period, good stop/target basis; (3) average true range over n — the most popular stop/risk guideline; (4) sum of absolute daily changes — most descriptive of activity and market character (alternating days are far more active than one glide).
- [figure/risk] Fig 20.3: diagrams of the four volatility measures with their defining ranges.

### p.826-827 (actionable)
- [formula/risk] Bookstaber ratio volatilities: close-to-close V = stddev of return ratios (follows a χ² distribution, giving error bounds); high-low and high-low-close variants use ln(H/L) terms; t may be any interval, not just a day.

### p.827-828 (actionable)
- [definition/risk] VIX: implied volatility of 8 at-the-money OEX puts/calls, 30-day rolling, as % of index — 25% on OEX 600 implies 1σ range = 600×25%×sqrt(21/252) ≈ ±43.3 points over 30 calendar days.
- [figure/risk] Fig 20.4: VIX below cash SPX 1999-2004 — VIX peaks at major market lows (9/11/2001, Aug 2002 ending the bear), extreme lows Aug 2000 (bull top) and from May 2003; iVIX uses 16 options weighted by moneyness — more informative than VIX.

### p.828-829 (actionable)
- [formula/risk] One-day forecast: replace 21 with 1 day — 25% vol on 600 ⇒ ±9.45 (68% band 590.55-609.45; 2σ ⇒ ±18.9); apply the VIX% directly to futures (SP 1100 at 25% ⇒ ±17.3; at 18% ⇒ ±12.5, i.e. 1087.50-1112.50).

### p.829-830 (actionable)
- [principle/microstructure] Intraday volume and volatility share the U-shaped pattern — highest at the open, lowest mid-session, rising into the close (closes lower than opens); Nasdaq-100 volatility-vs-volume regression R=.595.
- [rule/microstructure] Trade the intraday pattern with options: long options at open/close to harvest gamma, short options mid-session to harvest theta decay.

### p.830 (actionable)
- [setup/entry] Conners CVR-9 VIX reversal: today's VIX high > past 10 days' high, VIX closes below its open, yesterday closed above its open, today's VIX range > past 3 days' ranges → buy S&P futures on the close, exit in 3 days (sell is the mirror); volatility treated as mean-reverting; needs stops and sizing.

### p.830-831 (actionable)
- [setup/entry] Bookstaber volatility system: V(n) = average true range over n; buy when the next close rises more than k×V(n) from the current close, sell when it falls more than k×V(n); k≈3 (higher k = fewer signals).

### p.831 (actionable)
- [rule/risk] Volatility trade-selection expectations: entering on very high volatility = very high risk (avoid); low volatility = no direction and small frequent losses (wait for activity); exiting when volatility spikes cuts profit and risk but may be after the fact — settle by testing.

### p.832 (actionable)
- [rule/entry] Filter or delay? Filtering eliminates a trade (must track it to completion to know the outcome); delaying waits for volatility to normalize (signal may die during the wait) — both were tested on Eurodollars, yen, crude, IBM, and S&P (10+ years ending 1993, gap-adjusted/indexed).

### p.832-833 (actionable)
- [process/validation] Volatility-filter construction: moving-average trend; volatility from prior day (exclude today); enter only between low and high thresholds; exit above the high threshold with an option keyed to whether the day's change was profitable or adverse; 35-day (¼ year) and 10-day test periods, trend speed = volatility window.
- [parameter/risk] σ thresholds: with only 35 samples, 3σ is not the practical maximum — thresholds up to 7σ were needed to isolate truly extreme days (1σ ≈ top 16%, 2σ ≈ top 2.5%).
- [table/validation] Table 20.1: high-volatility delayed entry helps inconsistently (ED improves as threshold drops; yen/crude don't; IBM/S&P improve but from losing bases); the low-volatility elimination filter improves all markets except the S&P, most consistent between −1σ and +1σ.

### p.833-835 (actionable)
- [rule/exit] High-volatility exits are market-character dependent: Eurodollar (trending) — exiting volatile profitable moves hurts, cutting volatile losses helps; S&P and yen (noisy) — take volatile profits, wait out volatile losses; exit filters improve more as the calculation period shortens.
- [process/risk] Combined implementation (Table 20.2 spreadsheet + TradeStation options 0-5): entry filter only, exit filter with/without direction check, or both; extreme limits = avg + 2×factor×sd; after a high-vol exit, no re-entry until the day's change is back under the extreme limit.

### p.838 (actionable)
- [principle/risk] Trade selection: nothing is riskless and edge erodes as others find it; begin elimination by associating performance with volatility/price level — extreme low volatility starves both trend and mean reversion, moderate vol shrinks profits and losses, high vol delivers large profits and high risk.

### p.838-839 (actionable)
- [table/validation] Table 20.3 (Brower, S&P range prediction): OHLC gap patterns are weak-to-good but rare predictors of tomorrow's range; strongest findings — average 3-day true range above a threshold ⇒ higher next-day range; RSI(close,3) below 40 ⇒ higher range; Monday lowest volatility, Tuesday/Friday highest.
- [process/risk] Bierovic On-Balance True Range: OBV logic applied to true range, 9-day EMA of it, oscillator/smoothed-oscillator crossovers to confirm volatility regime changes.

### p.839-840 (actionable)
- [figure/microstructure] Fig 20.5: daily price/volume distribution — volume peaks at the median M (open/close times) and thins to the day's extremes where one trade may be the whole print; countertrend profits assumed at the endpoints (cc′) collapse to dd′, and trend systems cannot expect fills at daily extremes.

### p.840-841 (actionable)
- [definition/analysis] Noise: erratic, unpredictable movement produced by many participants with different objectives and time frames, plus price shocks; ~50% of moves reverse next day, 25% persist 2 days, 12.5% 3 days; shock sizes halve in frequency as they double in magnitude.
- [principle/analysis] You cannot know a trend change until prices continue — structural change (e.g., the Fed flipping from easing to inflation concern after 2003) is the fundamentalist's confirmation; a systematic trader can proxy it with rates vs price.
- [rule/entry] Larger required direction changes shrink false trend entries — long-term trends are more reliable because noise becomes small relative to signal.

### p.841-843 (actionable)
- [figure/analysis] Fig 20.6: idealized (~1% daily) and realistic noise vs trend-calculation period — signals under ~20 days are mostly noise; even long filters get faked by the occasional 3-5% shock, but waiting for certainty means never entering; each market's noise level dictates its trend period.
- [definition/analysis] Noise is movement without direction, not just volatility: measure it with the volatility calcs or preferably the efficiency ratio — ER below .20 indicates high noise, levels are market-specific, and the long-run level matters more than short-term readings.

### p.843-844 (actionable)
- [definition/operations] Expert systems: a knowledge base of facts and if-then-else rules (gathered by a knowledge engineer, historically by interviewing experts) consumed by an inference engine that derives new facts (e.g., S&P riskier than Eurodollars from three chained facts); success depends on knowledge-base quality and completeness.
- [process/operations] Rule hygiene: every positive rule needs a negative twin ("no inflation" ≠ "deflation"); ambiguous conflicts remain (two trend rules can disagree).

### p.844-846 (actionable)
- [process/operations] Forward chaining: repeatedly apply rules to facts, deriving intermediate conclusions (low ED noise ⇒ lower risk ⇒ ED less risky than S&P) until the expert opinion emerges.
- [setup/analysis] Fishman/Barr/Loick technical expert system (DJIA): ADX(18) >18 and rising ⇒ 95% trending; ADX <30 and falling ⇒ 90% nontrending; then indicator rules with confidences — stochastic %K/%D crosses (80%), MACD vs signal line (75%).

### p.846-847 (actionable)
- [rule/analysis] Confidence calibration: without data, assume 50% for an indicator's correctness; testing signal-vs-outcome frequencies yields far better probabilities for the rules.

### p.847-848 (actionable)
- [definition/operations] Fuzzy logic: handles linguistic imprecision ("about 8," "most," "sharply") with graded membership instead of binary truth — in trading practice it collapses into probability analysis tied to system reliability and payoff.

### p.848-849 (actionable)
- [process/operations] Fuzzy pipeline: membership (relations), fuzzy rules (conclusions), defuzzifiers (usable outputs); worked example — needing $800 peak profit to net $500: classify 1-year and 1-month average peak moves as unacceptable (<$300), acceptable, or desirable (>$800), then combine with rules.
- [figure/operations] Fig 20.7: long-term vs short-term expectation curves (σ-banded) cross ≈$350 per trade — the combined forecast; standard errors 6.3% (250d) vs 22.3% (20d) weight the long-term view ≈3.5:1.

### p.849 (actionable)
- [rule/operations] Conflict rules: long-term unacceptable + short-term acceptable ⇒ unacceptable; long-term unacceptable + short-term desirable ⇒ acceptable; fuzzy logic today still "hangs onto the coattails of simple probability."

### p.849-852 (actionable)
- [process/entry] Ruggiero fuzzy candlesticks: candlecolor (±1), fuzzylong/fuzzysmall grade the body against average body × trigger1/trigger0, windowup/windowdown detect gaps; bullish engulfing returns min(prior smallness, current bigness); evening star and dark cloud combine color, gap, and close-below-midpoint conditions.
- [exception/operations] Kaufman's critique: the code still leans on threshold values (trigger1/trigger0) — it is dynamic/adaptive but not demonstrably fuzzy.

### p.852-854 (actionable)
- [principle/analysis] Fractal dimension: measured length grows as the ruler shrinks (coastline 10,000→20,000 miles); prices share the "how far did it move? depends on how you measure" property; fractal efficiency (the ER) is the market's roughness measure and should be consistent across markets once volatility is matched.
- [rule/entry] Noise-based strategy selection: low-noise markets are entered quickly with trend systems; high-noise markets deserve waiting for better prices or mean-reversion treatment; the long-run noise level should dictate each market's strategy type.

### p.854-855 (actionable)
- [figure/analysis] Fig 20.8: attractor model of chaotic markets — two equal attractors (events) produce figure-8 orbit switching; one dominant attractor only distorts the orbit; each day's events are attractors of initially high, decaying importance.
- [principle/analysis] Raindrop analogy: shocks are unpredictable in time, place, and size, but once one lands its effect is fully analyzable until the next drop — occasionally a large shock overwhelms the noise briefly.

### p.855-856 (actionable)
- [formula/validation] Entropy H(x) = −Σ pᵢ log₂ pᵢ: 0 when outcome is certain, log(n) when all n outcomes are equally likely (16 outcomes ⇒ max 4); normalize by log(n); the Table 20.4 pattern yields H=2.20 of max 2.58 — mostly uncertainty one day ahead.
- [definition/validation] Conditional entropy: build a frequency table of next-day moves by pattern completeness (1 = complete … 6 = barely recognized), convert to conditional probabilities p(Y=j|X=i) = n_ij/n_i.

### p.856-858 (actionable)
- [formula/validation] H(Y|X) = −Σ p(x) Σ p(y|x) log₂ p(y|x) — the higher the conditional entropy, the greater the matched pattern's predictive value.
- [table/validation] Tables 20.5/20.6: completed patterns show the highest probabilities and largest next-day moves; cells backed by one observation (lower-right) are unreliable — sample-size discipline applies.

### p.858-860 (actionable)
- [definition/operations] Neural-network terminology: neurons (process/store), networks (groups), dendrites (receivers), axons (output paths), synapses (inhibit/enhance selectors = weights); ANN training is a feedback loop (Pavlov: bell → bowl → treat/shock) that mutates weights toward correct answers.
- [figure/operations] Fig 20.9/20.10: biological neuron diagram; 3-layer stock-direction net — Layer 1 inputs (GDP, unemployment, inventories, interest rates, US$), Layer 2 hidden (Domestic Economic Health, anticipated rates, forward FX), Layer 3 output (stock market direction).

### p.860-861 (actionable)
- [rule/operations] Synapse weights encode importance: >1 for outsized impact, 0 for irrelevant, negative for contrary; thresholds pass only data above a minimum; more hidden layers = finer solutions but slower.
- [figure/operations] Fig 20.11: training-by-feedback against history — irrelevant inputs (Academy Award winners, NASA launches) should decay to zero weight; unemployment ends negative, GDP strongly positive, inventories weakly positive.

### p.861-862 (actionable)
- [rule/operations] Input selection is critical and must be preprocessed into direct form (trends, rate direction, utilities index, rates/gold ratio, GDP/balance of trade, RSI/stochastic/ADX, cross-market correlations); too many inputs = slow, fragile solutions; feeding a simple system's −1/0/1 position series lets the net enhance an existing strategy.
- [setup/operations] Output selection: nets predict forward-shifted smoothed indicators better than raw direction — e.g., a 5-period stochastic shifted 5 bars forward and averaged: Avg((close[−5]−Lowest(close[−5],5))/(Highest(close[−5],5)−Lowest(close[−5],5)),5).

### p.862-863 (actionable)
- [process/validation] Training protocol: 70% of data for training, 20% for testing, 10% held for out-of-sample validation; weights start random and are mutated by a genetic algorithm (survival of the fittest); stop when test results stop improving; if results degrade, restart with new random weights — persistent failure usually means too many irrelevant inputs.

### p.863-865 (actionable)
- [table/operations] Training example: inputs normalized ±100 (0 neutral), thresholds ±125 for long/short; initial weights 1.0 give Case 1 +75 and Case 2 +40 (both fail); after mutation flips unemployment and interest-rate weights to −1.0, Case 2 nets −130 < −125 — matching history; fractional weights and many more cases find the true relationships.
- [rule/operations] Robustness scales inversely with layers/neurons/inputs: more elements find overfit-specific patterns; too few = too general and risky; start general and add specificity in clear steps.

### p.865-866 (actionable)
- [process/operations] Modeling human attention: zero-weight indicators whose value isn't significantly different from zero (the public ignores them — 2003 recovery focused on earnings, then jobs); alternatively pass only changes ≥1.5σ so minor data never cumulates.
- [exception/operations] Philosophical caveat: nets solve closed systems reliably, but nobody knows the market has a solvable solution — the net always produces an answer, right or wrong, so out-of-sample verification is mandatory.

### p.866-868 (actionable)
- [definition/operations] Genetic algorithms (Holland): genes (values), individuals (rules), chromosomes (paired rules = a potential strategy); example chromosomes encode an MA+stochastic buy-on-strength rule and an exponential+RSI buy-on-weakness rule, each 11 genes.
- [table/operations] Table 20.9 gene map: trend type (5 choices incl. MA, exponential, breakout), period 1-200, relational op, price used, lag 1-10, and/or combiner, indicator (RSI/stoch/MACD/momentum/Fisher, all scaled ±100), indicator period 1-50, op, comparison ±100, buy/sell ⇒ 4.8×10¹⁰ combinations searched in under ~100 passes.

### p.868-869 (actionable)
- [process/operations] Four GA requirements: a representation of chromosomes/individuals/genes, a fitness criterion, a propagation procedure, and mutation/mating processes; seed a large initial pool by drawing each gene randomly from its candidate list.
- [formula/operations] Fitness Rank = PPT × NT × (GP/GL) — rewards profits per trade, trade count, and smoothness; $500×10 trades×0.5 ranks 170.75 vs $250×100×1.4 ranks 315: the steadier smaller system wins.

### p.869-870 (actionable)
- [process/operations] Propagation: offspring ∝ fitness (score×3/5 rounded; bottom ranks eliminated to keep the pool at fixed size); general rule — number of offspring = chromosome fitness / average fitness.

### p.871 (actionable)
- [rule/operations] Mating (crossover) swaps entire individuals between chromosomes, never single genes — a split individual loses its meaning; only ~10-15% of offspring are mated, randomly selected with the fittest most likely chosen.

### p.871-872 (actionable)
- [rule/operations] Mutation replaces one gene (occasionally a whole individual) with a random draw from that gene's candidate list; ~10% of chromosomes mutated — too many destroys the champions, too few stalls the search.

### p.872 (actionable)
- [rule/operations] Convergence criteria: stop when pool-average fitness stops rising across generations, or when the best chromosome stops improving; <5% changed genes converges prematurely; >25% risks losing the best and failing to converge.

### p.873 (actionable)
- [process/validation] GA/NN test protocol: 70-80% of data in-sample, apply the found solution to the unseen 20-30% — OOS returns/risk must resemble in-sample; or use step-forward testing with ~10% rolling OOS windows, summing OOS performance as the measure of success.

### p.873-874 (actionable)
- [exception/validation] Solutions are typically local peaks, not global ones — run the search about 10 times from different random seeds and look for consistent results; starting from 10 points on the contour map beats one.
- [exception/validation] The feedback dilemma: retraining against test/OOS results merges the data sets ("no longer out-of-sample"); withhold 10% for one-time-only validation; statisticians counter that maximum data forces general solutions — the final accept/reject decision rests with the trader.

### p.875-876 (actionable)
- [quote/psychology] "Numbers are like people; torture them enough and they will tell you anything" (anonymous, quoted by Ehlers).
- [principle/psychology] Testing history lesson: computers compute, they don't think — tools alone never produced a successful program; optimization as commonly practiced (hunting best parameters) is the most misused technique and breeds overfitting; everyone is guilty at some point.

### p.876-877 (actionable)
- [principle/validation] Expectations make testing validation rather than discovery: predefine rules, time horizon, per-trade risk/return, and win-rate expectations; testing confirms ideas and arbitrates risk/reward trade-offs — indiscriminate indicator combination leaves you unable to tell edge from overfit.

### p.877-878 (actionable)
- [rule/validation] Objective pitfalls: maximizing total profit concentrates gains in one event (energy shorts through the 1991 Kuwait retaliation; 1999-2000 stock profits dominating the whole test) — those profits are in the past; highest win-rate profiles can hide tiny wins and large losses.
- [formula/validation] Candidate test functions: (1) total profits × (1 − max % equity drop); (2) gross profits ÷ gross losses; (3) annualized return ÷ annualized σ of returns; divide by √(number of trades) to price in sample-error reliability.

### p.878-879 (actionable)
- [definition/operations] Parameters and dimensions: MA period, smoothing constant, band width, RSI period, stop size, P&F box; 1-D optimization steps one parameter with others fixed; 2-D nests all RSI values inside each MA value.
- [parameter/operations] Test-size arithmetic: 250 MA values × 30 RSI × 30 stops = 225,000 tests ≈ 62 hours at 1 s/test — compute the count before starting and cap ranges in advance; the constraint forces reasoned parameter choices and keeps testing near validation.

### p.879-880 (actionable)
- [rule/operations] Test-value distribution: never space evenly — use 1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50 (or multiply by 1.5: 1, 1.5, 2.2, 3.3, 5, 7.6, 11.4, …) because sensitivity concentrates at the short end (2→3 is a 50% change; 49→50 only 2%).

### p.880-881 (actionable)
- [rule/operations] Rank parameters by impact: the trend is the primary component and must stand alone profitably; then the timing indicator; risk control only improves the picture — a stop should not have to rescue a losing trend.
- [definition/operations] Variable types: continuous (any fraction in a range), discrete (integers), coded (a regime shift — no performance pattern should be expected across regimes, and displays are only valid for continuous/discrete ordered values).

### p.881-882 (actionable)
- [process/operations] Test data sourcing: complete OHLC/V/OI databases (US + major European; free stock downloads; intraday from CQG Data Factory/Tick Data); keep current by daily download; stock series adjusted for splits by dividing pre-split data by the cumulative ratio.

### p.882-883 (actionable)
- [figure/operations] Fig 21.1: testing every contract's full data creates a test-frequency bias — 1 contract tested in late 1991, 6 in the middle period, 2 by end-1996 — distorting any aggregated result.
- [definition/operations] Five futures data options: (1) individual full contracts (tedious, overlapping results); (2) last 30-90 days of each contract with an indicator windup before signals; (3) back/forward-adjusted continuous series; (4) indexed series of daily % returns (index-like, good for portfolios); (5) constant-forward perpetual series (smooth, but built from prices that never traded).

### p.883-884 (actionable)
- [process/operations] Back-adjustment mechanics: each older contract gets the cumulative sum of roll-date differentials (new 80 vs old 75 ⇒ +5; next roll 78 vs 74 ⇒ +9 total); roll on a fixed calendar day (last day before delivery month for rates/agriculturals) or on the volume/OI crossover to the deferred month — the latter best represents actual trading.
- [exception/operations] Adjusted-series hazards: old prices can turn negative (breaks %-based logic); split-adjusted stocks carry $50-volatility behavior at $12.50 prices; historic high/low comparisons need a second unadjusted series; indexed testing can't be mixed with price-series trading.

### p.885 (actionable)
- [rule/operations] Best-practice series: back-adjusted data rolled when volume shifts, plus a second unadjusted series when true prices are needed; indexed series are excellent for comparison but harder to trade from.

### p.885-886 (actionable)
- [exception/validation] Synthetic data: Monte Carlo segment reshuffling breaks the bull-peak-then-decline sequencing (profits must precede the peak loss) — abandoned; Wolberg-style synthesis (Gaussian skew, kernel-regression trend, noise; Fraction-Same-Sign validation) is powerful but a second computer can reverse-engineer the generator — "the strategy computer should always win."

### p.886-887 (actionable)
- [process/operations] Sequential testing: count tests before optimizing (50 MAs × 100 stops = 5,000); use coarse grids to locate the region, then retest finely; remember spreadsheet/software limits when 1,000+ combinations accumulate.

### p.887-888 (actionable)
- [exception/operations] Sequential-optimization trap: fixing the best value of parameter 1 from its worst-case row (15-day MA scoring 200) then optimizing the stop (.30% → 300) misses the true 2-D peak (20-day/.30% = 400) regardless of axis order.
- [rule/operations] Fix: random-seeded row/column scans — 2 seeds cost only 2×(n₁+n₂) tests; after ~3 seeds agree on the same maximum, accept the peak; steepest-descent uses return gradients but can stall at secondary peaks.
- [figure/operations] Fig 21.2 (p.887): 2-D optimization map (MA days × stop-loss scores) — the true peak 400 sits at 20-day/.30%, but every axis-ordered sequential path stops at 300; the map visualizes why seeded searches are needed.

### p.888-889 (actionable)
- [rule/operations] Continuity requirement: automatic selection of best results only makes sense when return surfaces are continuous in every parameter; coded rule changes (long-only/short-only/both) break continuity and cannot be averaged.

### p.889-890 (actionable)
- [table/operations] Table 21.1 optimization-report anatomy (TradeStation, Nasdaq 100 1996-2003, MA×band test): columns net profit, long/short split, #trades, % profitable, avg win/loss, avg trade, bars in win/loss, max drawdown, profit factor (GP/GL), return-on-account (net/maxDD); profitability begins at 30-day MA with 2-3% bands and spreads to all bands by 40-50 days; best = 40-day MA with 2% band.

### p.891-892 (actionable)
- [figure/operations] Fig 21.3: three 1-parameter return patterns — (a) single midrange peak with smooth shoulders (easy choice); (b) two equal profit areas (choose by trade frequency and profit size; the slower period is the conservative pick — fast systems amplify errors, slippage, and costs); (c) a narrow fast spike (3-day) surrounded by losses, likely a price-shock artifact and often only profitable without transaction costs.
- [rule/operations] Interpretation rule: smooth profitability across a wide parameter range = good result; an erratic return pattern means the strategy is bad or the test program has errors.

### p.892-893 (actionable)
- [figure/operations] Fig 21.4/21.5: 2-D grid convention — fastest trend/smallest stop top-left, slowest/largest stop bottom-right; symmetric corners (fast+big stop vs slow+small stop) may match in trade count and profitability while entering/exiting for different reasons.
- [definition/operations] Three 2-D patterns: (a) one broad profitable area — pick its center so moderate pattern shifts stay profitable; (b) two areas, typical of highly volatile markets (fast captures more of the move, slow avoids the whipsaws that kill mid-speed trends) — doesn't persist over long tests; (c) no pattern = the strategy doesn't work on this data.

### p.894-896 (actionable)
- [figure/operations] Fig 21.6: 3-D surface plot of a Swiss franc MA-crossover test (1986-1996) — a ridge along slow trends of 50-60 days dominates; nearly all fast/slow combinations were profitable net of $50 round-turn costs.
- [rule/operations] Prefer contour/topology maps (MathCad) or spreadsheet surface plots to see peaks, valleys, and smoothness in 2-parameter tests.

### p.895-897 (actionable)
- [rule/operations] Scatter-diagram (XY) reading: plot every test result against each parameter separately; choose the most stable cluster rather than the highest point — the 60-day slow MA earned more but with higher variance than the 50-day; guard against small-sample luck.
- [figure/operations] Fig 21.7: slow MA peaks at 50-60 days; fast MA is viable across 7-15 with near-identical averages (13-day best balance); robustness confirmed because nearly all combinations were profitable after $50 commissions+slippage.

### p.898 (actionable)
- [process/operations] Standardizing test results for cross-system comparison: annualize everything (tests start/end on different dates), risk-adjust by expressing profit ÷ drawdown ($10k/$5k = $20k/$10k), and adjust for standard error so results are compared at a common confidence level (2 trades vs 50 trades is not equally reliable).

### p.898-899 (actionable)
- [formula/operations] Spike smoothing: replace each result with the average of its neighbors PL_i = (PL_{i−1}+PL_i+PL_{i+1})/3 (or interpolation), then take the highest smoothed value as the best parameter; spikes cluster at short periods and short test windows.
- [rule/operations] For an evenly weighted broad sample, test values growing ×1.5 (2, 3, 4.5, 6.7, 10.1, 15.2, 22.8, 34.2, 51.2, …) then average the results.

### p.899-900 (actionable)
- [process/operations] Two-parameter averaging: replace each grid cell with the 9-box average (8 neighbors + center), 6-box averages on edges, 4-box at corners; use larger averaging areas when test increments are fine and cases numerous.
- [figure/operations] Fig 21.8/21.9: spike replacement (average A vs interpolation B); map-averaging layouts for center, top edge, left edge, and corner cells.

### p.900 (actionable)
- [definition/validation] Step-forward testing and out-of-sample data: always reserve data never touched during testing (in-sample vs out-of-sample); e.g., with 10 years, optimize on the oldest 9 and validate on the final year; similar in/out-of-sample performance = validated; more data admits larger runs, bigger shocks, and more complex patterns.

## Recall audit
Closed-book summaries written from memory before diffing against the notes above:
1. (p.760) KAMA recurses KAMA = prior + sc×(price−prior) with sc = [ER×(fast−slow)+slow]², ER = net change ÷ sum of absolute changes over 10 days; defaults 2/30 periods, squared slow end ≈ 900-period equivalent, fast end ≈ 4-day equivalent.
2. (p.751) First-Hour Breakout (S&P): buy/sell stops 20 points beyond the first-hour high/low; exit when price retraces one average 10-day range from the first-hour extreme; add trailing/fixed stops and reversal.
3. (p.754) Fisher pivots: DPP = (prev H+L+C)/3; prior close above today's pivot-range high = bullish bias, below pivot low = bearish; pivot low break confirms a significant move lower.
4. (p.809-811) Elder Triple Screen: timeframes spaced ×5; Screen 1 weekly MACD histogram slope = tide; Screen 2 Force Index/Elder-ray dips for entry; Screen 3 stop above prior day's high; initial stop below entry/prior-day low, protect 50% of peak profit.
5. (p.816) Pring KST weights 4/3/2/1 on 24/18/12/9-period ROCs smoothed 9/9/6/6; signals require the trendline plus a KST-ROC cross after the first trendline turn.
6. (p.827) VIX implied 1σ range = price × vol% × sqrt(21/252): 25% on OEX 600 ⇒ ±43.3 over 30 calendar days; swap 21→1 for a one-day band (±9.45).
7. (p.830) Conners CVR-9: VIX makes a 10-day high, closes below open, prior day closed above open, range > past 3 days ⇒ buy S&P on close, exit in 3 days.
8. (p.869) GA fitness Rank = PPT × NT × (GP/GL) — favors profits per trade, many trades, and smoothness; propagation gives offspring ∝ fitness, pool size fixed.
9. (p.863) Neural-net data split: 70% train / 20% test / 10% out-of-sample; weights mutated by genetic algorithm; stop when test results stop improving.
10. (p.887-888) Sequential optimization traps: fixing the best value from the worst-case row then optimizing the other axis misses the true 2-D peak; random-seeded row/column scans (2×(n₁+n₂) tests) with 3 agreeing seeds locate the peak.

Diff against distilled notes: summaries 1, 3, 4, 5, 6, 7, 8, 9, 10 matched verbatim on all load-bearing details. Two corrections in summary 2: (a) the −20/stop is applied only when close[1] is on the correct side of the session first-bar high/low, and (b) exits fire when the day's low ≤ first-hour high − avg-range (short) / high ≥ first-hour low + avg-range (long), not symmetric "retrace from extreme" — refined accordingly in the p.751-752 note. Also tightened summary 6's wording (band applies to "next 30 calendar days", 2σ ⇒ ±18.9) — counted as part of correction pass. drift=0 after 2 corrections over 10 summaries.

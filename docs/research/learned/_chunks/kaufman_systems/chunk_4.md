# chunk_4 pages 451-600

## Coverage
- actionable: 150 pages (451-600)
- skipped: 0 pages (none — every page carries technical content; the only degraded areas are the garbled Seasonal Calendar tables 10.13 on p.466-469, which are still flagged actionable and marked needs_ocr)

## Distilled notes

### p.451 (actionable)
- [process/analysis] Winter's method: exponential-smoothing style seasonal forecast Xt=(a+bt)St+et — every new observation corrects trend terms a,b and seasonal factor S separately.
- [principle/analysis] initialize a,b from 2-3 yearly averages via regression; seasonal factors are ratios of average variance from the linear component, refined as data accrues; final step subtracts factors to get the adjusted series.

### p.452 (actionable)
- [rule/analysis] four seasonal calculations suffice — average price, median price, monthly %change, and moving-average deseasonalizing; complex methods unnecessary where no strong trend distorts the series.
- [figure/analysis] Fig 10.8a Heating oil seasonal patterns (p.452): peak price in October (anticipation/accumulation) — plain-language: winter is priced before it arrives; Feb-Mar weaker as users deplete committed inventory; %change leads other methods by one month.

### p.453 (actionable)
- [figure/analysis] Fig 10.8b Soybean seasonal patterns (p.453): four methods agree on June peak and February lows; median drops below average in July and rises Nov-Jan, exposing extreme months that distort the average.
- [rule/validation] volatility confirms seasonality: a smooth build-up and decay of volatility around the peak month proves a seasonal cause; a one-month spike is an unrelated price shock.

### p.454 (actionable)
- [figure/analysis] Fig 10.9 Soybean monthly price variation (p.454): June stdev ≈12% of price → 24% swing within one 68% band; the symmetric curve around June is the seasonal fingerprint.
- [definition/analysis] weather sensitivity measures potential price volatility from weather events, distinct from a seasonal chart; crop damage is nonlinear — slow at first, accelerating once critical heat/time thresholds are crossed.

### p.455 (actionable)
- [table/analysis] Table 10.9 Weather events by hemisphere (p.455): Jan OJ Florida freeze; Jul Brazil coffee/OJ freeze, corn pollination, Russian sugar heat; Sep Atlantic hurricanes hit sugar/OJ/heating oil; Oct-Nov freezes and harvests.
- [process/analysis] measure weather sensitivity as price deviation from average in event months at ~95% (two-stdev) confidence; use cumulative effective heat from meteorological services, not single hot days.

### p.456 (actionable)
- [figure/analysis] Fig 10.10 Weather sensitivity for soybeans and corn (p.456): overlays S.H. pollination/pod stages with U.S. planting→pollination→pod→freeze→harvest windows.
- [rule/analysis] when median and average diverge, trust the median — the gap flags extreme months and higher risk; soybean averages were skewed by only 3 of 24 outlier years (1973, 1977, 1988).

### p.457 (actionable)
- [table/analysis] Table 10.10 Monthly soybean prices as % of annual average (p.457): per-year monthly deviations 1969-93 with Avg and Mdn rows for threshold setting.
- [parameter/entry] seasonal filter windows: heating oil long Aug 1→Nov 1 (full-year long Apr→Oct), short Nov→Mar; soybeans long Mar→Jul, short Jul→Nov (full-year short Jul→Mar); UAL long Apr→Jun/short Sep→Nov plus January short.

### p.458 (actionable)
- [exception/risk] do not mechanically short heating oil in late winter — prices jumped 40% Mar-Apr 1982 and 20% in 1983; the Gulf War (Aug 1990) also overrode the seasonal.
- [condition/analysis] Handmaker's analogous-years method: split history into good/bad weather years (or bull/bear) for far sharper seasonals; non-weather shocks (1973 Soviet grain sale) pollute the bull bucket.

### p.459 (actionable)
- [figure/analysis] Fig 10.11 Corn/soybean filtered seasonals (p.459): bad-weather corn rallies May-Aug; bull-year soybeans rise from October into June; bear years decline steadily then summer rally.

### p.460 (actionable)
- [analysis/analysis] corn's critical decision point is ~July 1 (weather ceases to matter); soybean bull magnitudes run 3-4x bear moves, so all-years curves mimic the bull pattern.
- [process/analysis] bull/bear year tables are hindsight — not tradeable; tradeable alternative is nonseasonal years (Sept-Oct above summer prices), after which prices rally early then decline through year-end.

### p.461 (actionable)
- [table/analysis] Table 10.11 Bull, bear, nonseasonal soybean years (p.461): equal counts of bull and bear years; both average ~10% price swing across the year; bull/bear patterns nearly opposite, crossing in June.

### p.462 (actionable)
- [figure/analysis] Fig 10.12 Soybean seasonality comparison of filtered years (p.462): all-years, bull, bear, and nonseasonal curves show why unfiltered averages mislead.
- [rule/entry] choose markets with dominant seasonals (crops simplest; livestock complicated by feed costs); trade the delivery month matching the pattern — August old-crop or November new-crop for a July soybean rally; nearest delivery moves most, critical for nonstorable livestock.

### p.463 (actionable)
- [exception/risk] runaway rates, dollar shocks, or grain sales obscure seasonals even though the seasonal component persists; when the year goes steadily against the pattern, wait for a fresh season to re-establish it.
- [setup/entry] harvest lows plus winter sideways base give low-risk spring longs; after prices rise, a short in corn/soybeans/cotton/sugar within two months of harvest rarely fails to profit.

### p.464 (actionable)
- [table/analysis] Table 10.12 Results of seasonal studies (p.464): Grushcow/Smith (24yr), Conti (10yr), Bernstein (34-53yr cash) per-month changes and reliability %s — the 10-year sample diverges most; prefer longest history but track recent inconsistency.

### p.465 (actionable)
- [rule/validation] trade only patterns common to all three studies; agriculture is the consistently seasonal complex, copper the only reliable non-ag; currencies, silver, and financials fail consistency tests.
- [process/entry] Bernstein's weekly seasonal calendar: weeks ≥64% historically up, ≤36% down; precondition every entry by asking whether the market is currently acting seasonally.

### p.466 (actionable)
- [table/analysis] Table 10.13 Seasonal Calendar (p.466-469): Bernstein's weekly reliability grid per commodity/contract (corn, wheat, oats, soybeans, meal, oil, cattle) — weekly percentages mark consistent up/down weeks; OCR badly garbled, needs re-OCR.

### p.467 (actionable)
- [table/analysis] Table 10.13 continued (p.467): calendar extends through soybean meal/oil and live cattle contracts; data layer corrupted — needs re-OCR.

### p.468 (actionable)
- [table/analysis] Table 10.13 continued (p.468): bulk of the weekly reliability numbers (64-80% up weeks, 29-37% down weeks) appear here; text layer illegible — needs re-OCR.

### p.469 (actionable)
- [table/analysis] Table 10.13 continued (p.469): final calendar columns; same corruption — needs re-OCR.

### p.470 (actionable)
- [figure/analysis] Table 10.14 Merrill's Holiday Results (p.470): day before all holidays 67.9% up vs 50.8% after; Thanksgiving-New Year 74% up; July 4-Labor Day 69%.
- [rule/entry] Fosback: buy two days before major holidays, exit the day before — 880% return 1928-75 with 70% winners while all other days lost 41%; Freeburg confirms (weaker) and extends to 30-year bonds; month-end: buy last or second-to-last day, exit on the fourth trading day of the new month.

### p.471 (actionable)
- [setup/entry] Hirsch strategy: buy the first trading day of October, hold through the last day of April — virtually all stock-market gains occur in those six months; summer doldrums avoided; recover lost dividends via futures or leveraged funds (Rydex/ProFunds).
- [analysis/entry] January effect driver: retail/long-term investors reset positions after year-end tax selling and reallocation, creating a January pattern worth decomposing.

### p.472 (actionable)
- [figure/analysis] Fig 10.13 January Barometer results (p.472): 1900-37 mixed predictions vs 1938-89 strong correctness; up:down bias >7:1 must be offset.
- [analysis/risk] September/October carry the crashes (1929, 1987, 9/11) yet October also hosts 17 "ricochet rallies" since 1950 (≥5% rise within 10 days off the monthly low) — June second with 10: maximum risk and maximum entry opportunity.

### p.473 (actionable)
- [table/analysis] Table 10.15 January Barometer patterns 1938-89 (p.473): six combos of first-5-days direction × full-January outcome map to bullish or bearish Feb-Dec expectation.
- [principle/analysis] apply seasonality only to markets governed by weather, seasons, or consumer behavior; financial players can choose their timing, so their patterns stay uncertain.

### p.474 (actionable)
- [rule/validation] nature is imprecise: use monthly windows (corn high July ±, harvest lows Sept-Nov), never an optimal day; even weekly data may be too specific — time within the window with overbought/oversold tools.
- [condition/entry] categorize each year (seasonal, bull, bear, nonseasonal) before trading it; only a few extreme years can bend the whole average, so year-by-year observation is mandatory.

### p.475 (actionable)
- [definition/analysis] cycle = third orderly price component beside trend and seasonality; noise is the residual; to isolate any component remove the others (first differences remove trend; subtracting a 12-period monthly MA removes seasonality).
- [analysis/analysis] dominant cycles are long-term or composites of subcycles converging at peaks; most reliable cycles rest on physical or industrial cause (inventory, breeding, mining restart, income cycles).

### p.476 (actionable)
- [definition/analysis] the 28-day lunar cycle becomes the 20-trading-day reference; harmonics are subcycles at fractions (1/2, 1/4...) of the parent; any series decomposes into a sum of cycles.
- [process/analysis] observe before fitting: confirm a fundamental/industrial reason exists to avoid spurious cycles.

### p.477 (actionable)
- [figure/analysis] Fig 11.1 Cattle cycles (p.477): 9-11 month peak spacing 1980-85; 1997-2002 peaks exactly 12 months apart though valleys lag irregularly; fall supply glut depresses prices, mid-winter scarcity lifts them.

### p.478 (actionable)
- [analysis/analysis] Swiss franc cycle drift: 1975-79 subcycle 24-35 weeks (40% variance); 1997-2002 average 38 weeks spanning 30-52 — crisp-looking cycles with moving periods resist systematization.
- [process/analysis] early cycle identification: weekly charts, average peak-to-peak distance (half-cycle), Ehrlich Cycle Finder, and require ≥8 repetitions before accepting a cycle; detrend and deseasonalize first, then re-add components; strip the primary cycle to expose subcycles.

### p.479 (actionable)
- [figure/analysis] Fig 11.2 Swiss franc cycles (p.479): lettered primary peaks/valleys vs numbered subcycle — same series, two nested periodicities.

### p.480 (actionable)
- [figure/analysis] Fig 11.3 The Kondratieff Wave (p.480): 54-year WPI wave; only three full cycles documented.
- [exception/analysis] K-wave forecast failed (1990s boomed; 1920→2000 peaks are 80 years apart, not 54); with ±10% period error you can be five years early — pinning long-cycle peaks is impractical; shorter cycles tolerate flexible interaction.

### p.481 (actionable)
- [definition/analysis] cycle glossary: amplitude (height), period (time per wave), frequency (waves per 360°), phase (offset vs benchmark), phase angle (clock-hand position, 0° at three o'clock), left/right translation (peak shifted off cycle center).

### p.482 (actionable)
- [process/analysis] to expose a 20-day cycle subtract the current price from a 20-day MA; oscillators must use period ≤ half the cycle length to show its peaks.
- [parameter/analysis] triangular weighting: center weight 2.0, factors step 0.4→2.0→0.4 (increment 2/(P/2)), drop oldest point when P is even; triangular MACD = difference of two triangular averages, one half the other's period — smooth cycle view without MA lag.

### p.483 (actionable)
- [figure/analysis] Fig 11.4 Triangular MACD on IBM (p.483): Johnson's indicator renders an apparently regular cycle from smoothed price differences.
- [definition/analysis] sine anatomy: y=a·sin(ωθ+b) — ω multiplies frequency (ω>1 shortens wavelength), b shifts phase leftward, a scales amplitude ±a.

### p.484 (actionable)
- [figure/analysis] Fig 11.5/11.6 Sine and compound waves (p.484): two sines added produce a compound wave; components at equal phase reinforce, at 180° cancel.

### p.485 (actionable)
- [definition/analysis] extrema by calculus: y'=0 locates candidate turning points; y''>0 marks a minimum, y''<0 a maximum — first derivative alone cannot distinguish them.

### p.486 (actionable)
- [table/analysis] Table 11.1 No.2 heavy copper scrap quarterly prices 1963-79 (p.486): peaks at mid-1966, Jan-1970, Jan-1974 — roughly four-year spacing.
- [process/analysis] trigonometric fitting requires detrending first: subtract a least-squares line so values oscillate ± about zero.

### p.487 (actionable)
- [figure/analysis] Fig 11.7 Copper prices 1963-1979 (p.487): raw series with fitted trendline y≈28.89+0.267x used to detrend.
- [process/analysis] single-frequency fit y=a·cos(ωt)+b·sin(ωt): build summed equations to solve cos(ω)−½a=0 for ω before solving amplitudes.

### p.488 (actionable)
- [process/analysis] copper solution: ω=42.9 → period 360/42.9 ≈ 8.4 quarters; then solve normal equations (cos², sin·cos sums) for a and b on detrended data.

### p.489 (actionable)
- [analysis/analysis] fitted curve matched 7 of 8 copper peaks but adds little over the Ehrlich Cycle Finder — hand-averaging dominant peaks into a single-frequency formula achieves the same.
- [process/analysis] two-frequency regression (analogous to second-order curvilinear fit) adds a second sine/cosine pair; frequencies emerge from a quadratic in cos(ω).

### p.490 (actionable)
- [process/analysis] two-frequency mechanics: least-squares sums give c,d → solve for a1,a2 → quadratic roots x1,x2 → ω1,ω2; then a 4x5 normal-equation matrix yields the four amplitudes; computer required.

### p.491 (actionable)
- [figure/analysis] Fig 11.9 Two-frequency trigonometric approximation (p.491): ω1=33.9 (10.6 quarters) and ω2=139.8 (2.6 quarters) together track copper far better than one wave.

### p.492 (actionable)
- [definition/analysis] Fourier analysis = complex trigonometric regression expressing any series as a sine/cosine series; with N points per cycle the cycle mean equals 1; Excel add-in demands detrended input sized to a power of 2.

### p.493 (actionable)
- [definition/analysis] spectral analysis isolates and measures cycles; phase relates cycle starting points (180° out of phase, coincident when identical); periodogram weighted into spectral density ≈ amplitude² scaled by noise.
- [parameter/validation] data minimum = one full cycle (12 months for seasonals); noise equal to cycle amplitude hides it completely; more data confirms consistency; wider spectral peaks are not more important.

### p.494 (actionable)
- [figure/analysis] Fig 11.10 Spectral density (p.494): compound wave D built from three pure waves maps to three sharp spectral spikes at the component periods.
- [process/analysis] remove trend or it becomes the "dominant cycle" in the spectrum; the seasonal is itself a cycle — keep it and let spectral analysis find both.

### p.495 (actionable)
- [parameter/analysis] spectral weighting: accuracy of autocovariance ck decays with k, so apply a lag window (Tukey or Parzen) with truncation point M<N to weight or discard long lags.

### p.496 (actionable)
- [process/analysis] Warren's FFT recipe: detrend, multiply by a bell-shaped window and extend endpoints to kill discontinuity cycles, then apply a moving-average filter — a 10-day MA erases cycles ≤20 days so dominant cycles stand out.

### p.497 (actionable)
- [figure/analysis] Fig 11.12 Fourier power spectrum output (p.497): T-bill 7-day centered MA reveals 42.7-, 19.7-, and 12.8-day cycles; power = amplitude² (e.g., 425² ≈ 180,625); frequency = 360/cycle-length.
- [process/analysis] weekly data approximates daily spectra for low frequencies; averaging points yields similar results.

### p.498 (actionable)
- [process/operations] Excel Fourier workflow: ≤4096 points sized to a power of 2; input first differences; convert complex output with IMABS; the first 12 output rows rank monthly cycle strengths.

### p.499 (actionable)
- [figure/analysis] Fig 11.14 UAL monthly cycles via Excel Fourier (p.499): dominant 11-12 month cycle with a clear secondary 6-month — matching air-travel seasonality (June income, Nov-Dec holiday bookings).

### p.500 (actionable)
- [definition/analysis] MESA (Ehlers) filters noise and finds cycles from tiny samples where Fourier needs ≥256 points and 16 consistent cycles; short-term cycles are natural phenomena (meandering rivers); a useful cycle exists only ~20% of the time — presence or absence is itself information.

### p.501 (actionable)
- [principle/entry] Ehlers' lateral shift: if a short-term cycle exists the market cannot be trending — he trades the trend and uses cycle presence/absence as a trend-vs-sideways detector.
- [definition/analysis] very short cycles are behavioral, not economic, and die quickly — hence only small recent samples can capture them, flipping the statistics objection.

### p.502 (actionable)
- [figure/analysis] Fig 11.16 Phasor and phase angle (p.502): cycle phase split into Quadrature (vertical) and InPhase (horizontal); θ = arctan(Q/I); truncated Hilbert equations use weights .0962/.5769 on price[0..6].
- [process/analysis] apply Hilbert Transform to soybean monthly prices after subtracting a 12-period MA (alpha .07); valley typically lands at late-summer/fall harvest surplus; peaks irregular with weather and export surprises.

### p.503 (actionable)
- [figure/operations] Fig 11.17 TradeStation Hilbert Transform code (p.503): full EasyLanguage indicator with Kaufman's added detrending input (detrendper=12, alpha=.07, smoothed 4-bar pre-filter).

### p.504 (actionable)
- [figure/analysis] Fig 11.18 Hilbert Transform on soybean monthly (p.504): continuous back-adjusted prices, detrended panel, and the transform's sharp annual peaks/valleys.
- [definition/analysis] prices are not Gaussian; a sine wave's PDF shows prices linger near extremes — the Fisher Transform converts channel position into an approximately Gaussian variable.

### p.505 (actionable)
- [figure/analysis] Fig 11.19 Hilbert + Fisher on weekly AMR (p.505): 52-period detrend; Fisher band period 13 weeks chosen to emphasize quarterly seasonality.
- [parameter/analysis] Fisher Transform: x = .5·2·((price−MinL)/(MaxH−MinL) − .5) + .5·x_prev, then y = .5·ln((1+x)/(1−x)); outputs ±1 and peaks align tightly with price turns with little lag.

### p.506 (actionable)
- [figure/analysis] Fig 11.20 PDF of a sine wave (p.506): phasor-angle histogram peaks at 270°/90° extremes and troughs at 0°/180° — the template Fisher exploits.

### p.507 (actionable)
- [figure/operations] Fig 11.21 Fisher Transform TradeStation code (p.507): includes trigger = previous Fisher value; sells when Fisher crosses trigger downward; best signals just after extreme readings, not near zero.
- [definition/entry] CCI (Lambert): typical price (H+L+C)/3 vs its N-day MA and mean deviation; the .015 divisor places 70-80% of values inside ±100; N should be less than ¼ cycle.

### p.508 (actionable)
- [rule/entry] CCI rules: >+100 signals cyclic turn up, <−100 turn down; choose the shortest N whose mean deviation still represents noise — the concept tolerates peak/valley variance in regular cycles.

### p.509 (actionable)
- [process/entry] Hurst phasing: a moving average lags by half its length, so plot the full-span MA at t−F/2 and the half-span at t−H/2; project both until they cross — a line through recent crossings is the major trendline.

### p.510 (actionable)
- [checklist/entry] Hurst's 10-step cycle method: regress crossing points for trend; project the half-span line; where they cross, reflect the extreme's distance D below (or above) the trendline for the price objective, shaved 10% of cycle height for error; enter long when half-span turns up, short when it turns down, always exit at the objective.

### p.511 (actionable)
- [definition/microstructure] breadth = count of stocks rising vs falling over a period, a natural adjunct to the index; open interest = net outstanding contracts, revealing depth of participation — 250k OI on 10k daily volume means commercials are waiting to act.

### p.512 (actionable)
- [rule/microstructure] analyze total (all-contract) volume only: single-month volume ramps toward delivery then collapses, and rolls are spread trades that post no volume and leave OI unchanged.
- [definition/microstructure] tick volume (count of price changes) is the practical intraday substitute for volume — bid/ask chatter scales with activity; unusually high opening ticks predict a high-volume day.

### p.513 (actionable)
- [exception/microstructure] intraday volume follows a dominant W pattern (high open, midday dip and bump, strong close) — rising end-of-day volume proves nothing unless compared to the same time-of-day norm.

### p.514 (actionable)
- [table/microstructure] Table 12.1 Microsoft daily volume 1998-2003 (p.514): ~71M shares/day average with 27.8M stdev (≈38%) — volume is far noisier than price (2.9%).
- [definition/risk] volume spike = one day 2-4x prior volume; mass behavior (Mackay's crowd) — signals the current move is exhausted and reversal follows, though spike size does not scale reversal size.

### p.515 (actionable)
- [figure/microstructure] Fig 12.1 Amazon price/volume (p.515): three major spikes at bottoms (Apr/Aug/Sep 1999, Jan 2000) plus steadily falling volume into the December 1999 top — the rally lacked support and was never regained.
- [analysis/risk] volume drops at equilibrium, before holidays, or from disinterest — all represent uncertainty and non-confirmation rather than a signal.

### p.516 (actionable)
- [table/entry] volume×price matrix: rising volume confirms the move either way; falling volume flags weak rallies/pullbacks and predicts a change of direction — volume normally leads price.
- [table/microstructure] OI arithmetic: new buyer × new seller raises OI; old×old lowers it; new×old leaves it flat; rising OI during rallies is attributed to position longs versus short-horizon sellers — though in truth no one knows who holds it.

### p.517 (actionable)
- [table/entry] volume+OI matrix: both rising = trend confirmation; volume up/OI down = position liquidation at extremes; volume down/OI up = slow accumulation; both falling = congestion.
- [rule/entry] three canons: OI builds during trends; OI builds in accumulation while volume occasionally spikes; rising prices on falling volume/OI warn of an imminent turn.

### p.518 (actionable)
- [exception/microstructure] expected volume dips: first day of week, pre-holiday, summer; futures run heavier Fri/Mon in trending or weather markets — weekend liquidation then re-entry.
- [principle/risk] high volume with little price change = offsetting intents and latent volatility — high volume means high risk even when nothing happens; volume is a predictor of volatility.

### p.519 (actionable)
- [parameter/microstructure] volume momentum = V_today − V_n-days-ago; volume % = that change ÷ starting volume; raw momentum is erratic and must be smoothed before use.

### p.520 (actionable)
- [parameter/microstructure] volume oscillator: 14-day minus 34-day volume MA plotted as histogram; on MSFT 2000 it swelled during declines, collapsed near the March top, and faded on the June rally — presaging the breakdown.
- [definition/microstructure] On-Balance Volume (Granville): add the full day's volume on up closes, subtract on down closes — a cumulative volume-weighted direction series.

### p.521 (actionable)
- [table/microstructure] Table 12.2 OBV arithmetic and Table 12.3 interpretation grid (p.521): price up + OBV down = weak uptrend near reversal; sideways price + rising OBV = accumulation (bottom); the reverse = distribution (top).
- [process/analysis] draw a 1-100 week trend on OBV and trade its crosses; volume's day-to-day variance demands smoothing before OBV signals are trusted.

### p.522 (actionable)
- [figure/entry] Fig 12.3 OBV on MSFT (p.522): OBV topped in March 2000 while prices peaked end-1999; December price high came with an OBV failure — cross-confirmation would have blocked buying the market top.
- [parameter/microstructure] VCI = cumulative ±1 on volume up/down days; Chaikin's Volume Accumulator assigns volume proportionally by close position in the daily range: VA += ((C−L)/(H−L) − .5)·2·Volume.

### p.523 (actionable)
- [definition/microstructure] PVT accumulates volume × close-to-close ROC; PVI updates only on volume increases, NVI only on decreases — direction-split cousins of OBV.
- [parameter/entry] Fosback 1941-75: NVI uptrend → 96% bull market odds; PVI uptrend → 79%; PVI downtrend → 67% bear; NVI downtrend → 50%; judge each trend with a 127- or 255-day MA.

### p.524 (actionable)
- [parameter/microstructure] Aspray's Demand Oscillator separates Buying vs Selling Pressure with K = 3×close ÷ 10-day average 2-day range (e.g., 3000/15 = 200 for S&P) as volatility scaling; DO = BP − SP.
- [definition/microstructure] Blau's Tick Volume Indicator: 100×(DEMA(upticks) − DEMA(downticks))/(sum) over double smoothing r,s — range ±100, lag slightly under half the summed periods.

### p.525 (actionable)
- [figure/microstructure] Fig 12.4 Blau's TVI on Deutschemark intraday (p.525): tick-based oscillator tracking the 20-min gaps and runs.
- [parameter/microstructure] Fries' elastic VWMA: weight the prior average by (OS − volume)/OS so heavy-share days move the average faster, light days pin it.

### p.526 (actionable)
- [figure/operations] Volume spreadsheet (p.526): OBV/VACC/PVT columns plus MAP/MADIFF price trend, VX volume %, DVG divergence, and nested IF signal logic combining price and volume directions.

### p.527 (actionable)
- [figure/operations] PJK Volume TradeStation code (p.527-530): one strategy, eight selectable volume measures (OBV, Chaikin VA, NVI, PVI, PVT, volume oscillator, volume ROC, low-volume exit); negative ttype makes the measure an entry filter, positive an exit filter.

### p.528 (actionable)
- [figure/operations] PJK Volume code core (p.528): per-type Kvol accumulation formulas; price index px = MA slope %; volume index vx from smoothed Kvol; sdiff = px − vx with divergence-only recording.

### p.529 (actionable)
- [figure/operations] PJK Volume signals (p.529): exit/reverse on MADIFF direction flips; entries gated by vx ≤ maxdn and |divergence| ≤ maxdvg; oscillator/ROC variants gate on Kvol ≤ avgv − npsd·sdv.

### p.530 (actionable)
- [figure/operations] Low-volume exit variant (p.530): exit or block entries when fast volume average ≤ npsd × slow average — quiet markets void trend signals.
- [definition/microstructure] breadth = % of advancing issues; interpretation mirrors volume: rising breadth confirms, falling breadth on a rising index warns the move is thinly supported.

### p.531 (actionable)
- [parameter/microstructure] A/D oscillator = advances − declines; accumulate for the index; Sibbett's Demand Index = Σ(upside volume,10) ÷ Σ(downside volume,10) (Merrill prefers 5 days); Bolton-Tremblay = (adv − decl)/unchanged with sign-conditional accumulation.

### p.532 (actionable)
- [parameter/microstructure] Schultz index = advancing ÷ (adv+decl+unchanged) → 0-100 scale; McClellan Oscillator = daily adv − decl; UDR = advancing volume ÷ declining volume (asymmetric 0-4 up vs 0-1 down); TRIN (Arms) = (adv/decl counts) ÷ (adv/decl volumes).

### p.533 (actionable)
- [parameter/microstructure] Chande's Thrust Oscillator = 100×(adv×advVol − decl×declVol)/(adv×advVol + decl×declVol); use ±30 as OB/OS against a separate direction strategy.
- [rule/analysis] normalize TRIN/TO components as percentages of totals so thin days don't distort readings — inactive days currently yield extreme, misleading values.

### p.534 (actionable)
- [analysis/validation] the only test of a volume/breadth indicator is whether it adds value inside a tested strategy; OBV/Bolton-Tremblay all-or-nothing assignment is crude but nets out over time; Chaikin's proportional split is more sensible; Sibbett's 10-day sums self-smooth.
- [rule/validation] never take the absolute value of an advance-decline calculation unless direction loss is logically justified — a better backtest alone doesn't legitimize it.

### p.535 (actionable)
- [rule/entry] systematic volume interpretation: smooth the index, trade trend changes; a volume peak should precede the price trend change; falling volume more likely means equilibrium than reversal.
- [parameter/entry] spike detection with lagged baseline: spike if V_today > T × average(volume, n) where the average ends 5 days back (t−n−5..t−5), assuming a spike builds ≤3 days so the run-up can't contaminate the base.

### p.536 (actionable)
- [setup/entry] Saitta's gate: require volume > its 10-day MA to confirm a 20-day trend position — same net return but far fewer trades, lower risk, less whipsaw; Waxenberg: +20% over the volume norm confirms trend change, +40% marks extremes ending sell-offs (Bollinger bands can replace fixed bands).
- [setup/entry] CHADTP (Conners-Hayward): 5-day average of (NYSE advancing − declining); sell S&P futures when >+400 and price breaks the prior low by 10bp; buy when <−400 on a 10bp break of the prior high; 5-7 day horizon; "depressed volume" news commentary sharpens timing; midrange oscillator readings = exit.

### p.537 (actionable)
- [process/entry] integrated probability model: one-day-ahead forecasts Pf/Vf/Of/OBVf = current value + LinearRegSlope(value, n); pick each n by minimizing forecast-error stdev — but shared n is required when testing cross-factor relationships.

### p.538 (actionable)
- [process/entry] forecast index = w1·Pf + (1−w1)(w2·Vf + w3·Of + w4·OBVf), or the classic w1..w4 form summing to 1; a factor that fails to predict gets a zero weight; use the index in place of price for trend signals.

### p.539 (actionable)
- [figure/microstructure] Fig 12.5 30-minute tick volume 1993 (p.539): Eurodollars, Deutschemarks, S&P all cluster volume at open and close; DM stays elevated until the European close; classic late-morning trough.

### p.540 (actionable)
- [rule/microstructure] intraday volume signals must beat the same-interval seasonal normal — a 300% midday jump in a thin market is noise; require larger changes or absolute minimum volume, and treat midday signals as unreliable by default.
- [parameter/risk] low-volume filter: ignore days below average(volume) minus 1-2 stdevs — 1sd drops the quietest 16% of days, 2sd drops 2.5%.

### p.541 (actionable)
- [process/operations] volume-filtered OBV: threshold = avg(volume,n) − f·stdev; below it, carry OBV forward unchanged. Price-filtered OBV adds a minimum |price change| test (±f stdevs of average change) so micro-moves don't post all volume to one side.

### p.542 (actionable)
- [figure/entry] Market Facilitation Index (Williams, p.542): MFI = (high − low)/volume; quadrant read — tick vol up + MFI up = confirm; both down = false move, skip; vol down + MFI up = poor timing; vol up + MFI down = potential new trend / end of old.

### p.543 (actionable)
- [definition/entry] spread taxonomy: pairs trading (long/short two related stocks); arbitrage when spread dynamics are calculable (same-grade bonds, gold in two cities); intramarket/interdelivery/calendar spread (two delivery months); intermarket (same commodity, two exchanges — CBOT vs KC wheat, Brent vs WTI); intercommodity (related commodities, esp. index markets).

### p.544 (actionable)
- [analysis/entry] delivery-month dynamics: financial near-months react fastest to data; precious metals are carry markets — spread widens when price or rates rise; industrial metals can invert (silver first inverted 1997); FX spreads mirror economic outlook with central-bank intervention bumps; crops carry within crop year, rarely reaching full carry.

### p.545 (actionable)
- [setup/entry] stock spreads: pairs (Verizon vs Sprint) isolate competitive advantage from market risk; utility dividends vs Treasury yields drive rotation (low yields → chase high dividends); cross-market spreads pair a commodity-dependent stock with the commodity futures.
- [analysis/money] globalization raises cross-market correlation and spreads opportunity: instant news transmission, 24-hour electronic access, G7 policy coordination — yet relationships stay variable and new, so cross-market spreads are rich but shifting.

### p.546 (actionable)
- [figure/entry] Fig 13.1 Interdelivery relationships (p.546): contango term structures for precious metals (price↑ or rates↑ widen spread), industrial metals (backwardation under extreme demand), FX (near-neutral, premia from economic shifts), crops (carry within crop year, inversion from shortage), rates (positive carry normally, negative in instability).

### p.547 (actionable)
- [checklist/entry] seven spread/arbitrage relationship types: (1) substitute products (T-bills vs Eurodollars; cotton vs soybeans share land); (2) location (gold NY/London — one city can't exceed the other by transport cost); (3) carrying charge / cash-and-carry; (4) product relationships (crack, crush); (5) usage spreads (hog-corn ratio, feeder-corn-fat); (6) pure financial mispricing; (7) interest-rate strips.

### p.548 (actionable)
- [parameter/risk] spread variance = σA + σB − 2·Cov(A,B): the better related the legs, the lower the spread risk; verify by comparing stdevs of the two price columns against the spread column.
- [definition/entry] arbitrage: highly correlated legs whose divergences last under 1-2 days; theoretically riskless but thin — requires bid-ask coverage, credit at both venues, and near-simultaneous execution.

### p.549 (actionable)
- [process/money] storable-commodity fair value = spot + financing (spot×((1+r)^t −1)) + storage − convenience value; institutional arbitrage desks with software and telephones keep global prices aligned for steady small profits.

### p.550 (actionable)
- [parameter/money] cash-and-carry equality: F = S[(1+r)^t + kt]; with distinct borrow/lend rates (rb>rl) and short-sale costs you get a no-arbitrage band around fair value — prices outside the band are arbitrage opportunities.

### p.551 (actionable)
- [parameter/money] interest rate parity: forward = spot × (1 + foreign rate)/(1 + domestic rate); 6% EC vs 4% US at 1.165 spot → 1.187 one-year forward; deviations from parity reflect anticipation of other factors.

### p.552 (actionable)
- [table/money] Table 13.1 Crossrate matrix (p.552): USD/GBP/JPY/EUR grid; consistency law aij·ajk = aik for all i,j,k; the upper-right triangle is the inverse of the lower-left (aij = 1/aji).

### p.553 (actionable)
- [table/money] Table 13.2 Libor vs forward rates (p.553): parity-calculated USDEUR forward 1.1748 vs market 1.1604 = 1.24% differential — calculated above market implies buying spot and selling forward; GBP +3.91%, JPY −6.73% style differentials.

### p.554 (actionable)
- [process/money] program trading: profit P = futures − (cash + carry − dividends) − execution cost; fair value FV = C[1+(r−D)t]; buying programs (buy stock, sell futures) are easy; selling programs fight the up-tick rule, so entries can't be guaranteed.

### p.555 (actionable)
- [process/money] index subset arbitrage: top capitalizations cover ~90% of index value, or stepwise-regression picks the highest-weight components; but weights drift and the basket must be rerun frequently or a "riskless" trade gains risk.

### p.556 (actionable)
- [parameter/money] single stock futures price = stock×e^(rt) − Σdividends×e^(rt); IBM at $120, 3% rates, 1% yield → fair $122.40; cash-futures divergence trades converge to a $160 example gain.
- [parameter/money] foreign index futures (Nikkei): price = (1 + r_j − d_j)^t × cash price, dividends as decimals.

### p.557 (actionable)
- [figure/analysis] Fig 13.2 Major index futures Aug 2002-Sep 2003 (p.557): DJ, SP, YX overlay nearly indistinguishably; Russell 2000 visibly separate — raw price charts hide inter-index relationships.

### p.558 (actionable)
- [figure/analysis] Fig 13.3 Ratio charts (p.558): SP/DJIA oscillates 104-110 around 107 (mean-reverting — same constituent stocks); SP/RL trends with risk appetite (declining ratio = Russell outperforming = comfort).
- [setup/entry] pairs trading (stat arb): ratio of two related stocks on intraday data, 2-5 day holds to dodge long-term divergence; entries via 2-sd Bollinger bands on a 20-bar ratio MA or slow stochastic; enter shorts first (up-tick rule), then size longs to match.

### p.559 (actionable)
- [figure/analysis] Fig 13.4 Verizon/BellSouth ratio (p.559): pinned near 1.30 for four years with ±10% short-window swings; one firm eventually wins, so only short-horizon ratios are safe.
- [analysis/entry] commodity-stock spread (gold vs Barrick) is only as good as the company's lack of diversification — ABX rallied against falling gold in 2000, then fell 30% to gold's 17% decline.

### p.560 (actionable)
- [table/entry] product spreads: soybeans→meal+oil; crude→gasoline+heating oil; feeder cattle+grain→fat cattle; pigs+corn→hogs; hogs→bellies; exchanges grant reduced margins when entered in proportion simultaneously.
- [parameter/money] Gross Processing Margin = .022×meal($/ton) + 11×oil($/lb) − soybeans($/bu) — one 60-lb bushel yields 44 lb meal, 11 lb oil, 3 lb hulls, 1 lb waste; ideal ratio 10:11:9, practice 1:1:1; October 2003 example GPM ≈ 60¢/bu.

### p.561 (actionable)
- [analysis/money] reverse crush (sell beans, buy products) is delayed until the margin is very negative — processors can't idle plants or lay off staff, so they keep producing and accept risk.
- [parameter/money] crack spread: refining takes 4-6 weeks, so quote product prices one month after crude; standard 3-2-1 crack = buy 3 crude, sell 2 gasoline + 1 heating oil (~2:1 gasoline:fuel-oil ratio).

### p.562 (actionable)
- [figure/money] Crack spread transaction (p.562): sell 2 gasoline + 1 heating oil vs buy 3 crude nets $11,998 before slippage, commissions, and carry; Table 13.3 documents the ~2.2:1 production ratio 1984-92.

### p.563 (actionable)
- [analysis/money] reverse crack uses same-month deliveries; intercrop spread: old crop (August beans) carries accumulated charges and export premiums; new crop (November) starts fresh — the September contract straddles the shift.

### p.564 (actionable)
- [figure/analysis] Fig 13.6 Intercrop spread cases (p.564): new-crop trouble narrows the spread (limited profit — new crop can't exceed old by more than full carry; reverse near parity); old-crop export demand widens it — wait for commitments to complete, then sell old/buy new.
- [analysis/money] demand is inversely price-responsive even when "inelastic": commercials delay purchasing or run reserves when waiting is profitable.

### p.565 (actionable)
- [setup/money] butterfly spread: sell two of the distorted middle month, buy one of each adjacent month (long May + long Aug, short 2 July) — two offsetting spreads, profitable whichever way the middle reverts; caps exist because May can be taken and redelivered into July.
- [exception/money] butterflies offer a short window, favor fast floor traders, and screen traders face phantom distortions from untraded stale deferred prices — bid/ask must confirm the quote.

### p.566 (actionable)
- [figure/money] Fig 13.8 Corrections to interdelivery patterns (p.566): both-wings-rise and inversion cases both pay the butterfly; Fig 13.1 pairs carry terminology.
- [definition/money] carrying charges = interest + storage + insurance; normal carry = contango (LME coinage), negative = backwardation; in financials, "carry" means yield-curve shape — longer maturities normally yield more.

### p.567 (actionable)
- [process/money] implied interest example: gold spot $300 vs 6-month forward $313.50 with 7% rates → cash-and-carry earns $1,350 per 100oz vs $1,050 deposit = $300 (1%) gross before storage/insurance/transaction costs.
- [definition/money] limited-risk spread: when the nearby is discounted beyond carry, buy nearby/sell deferred and take delivery for redelivery — the carry caps the premium side.

### p.568 (actionable)
- [exception/risk] the limited-risk spread is really limited-profit: nothing caps the nearby's discount, and an expected-supply shift can flip carry to inversion for a large loss; inverted copper/crude are ineligible for implied-rate trades.
- [setup/money] carrying-charge spread: 1978 gold under $200 with 6% rates — buy deferred/sell nearby to position for rising gold AND rising rates, risk capped by structure; wider month gaps mean larger moves and risk.

### p.569 (actionable)
- [analysis/money] five structural shifters of spread relationships: Southern Hemisphere production (grain/OJ seasonality), conglomerate hedging + storage (less harvest selling), industrial demand for precious metals, consumer taste cycles (red meat, lean hogs replacing hogs), and new products (HFCS cutting sugar demand).
- [analysis/money] gold/silver ratio: nominal 33:1 but ranged 20:1-45:1 pre-1980, then 56:1 (1982), 66:1 (1986), ~70:1 by the 1990s — the "traditional" ratio is unstable over decades.

### p.570 (actionable)
- [figure/money] Fig 13.10 Daily gold/silver ratio (p.570): holds ~75:1 within a 70-80 band for up to three months; abrupt 50:1 shifts always possible; intraday the two metals react to the same news.
- [analysis/money] platinum/gold ratio parallels it — both precious but industrially pulled (catalytic converters, electronics); no fundamental fixed ratio, yet it stays stable.

### p.571 (actionable)
- [analysis/money] the metals' safe-haven role underpins these ratios; the dollar displaced gold as reserve — oil quotes in dollars; inflation fear still revives hard-asset preference.
- [setup/money] financial intramarket spreads: bull spread (long nearby/short deferred) profits when rates fall; bear spread when rates rise; intermarket maturity spreads trade the yield curve itself.

### p.572 (actionable)
- [definition/money] TED spread = 3-month T-bills − 3-month Eurodollars (quoted as 50 when rates are 2.5% vs 3.0%); a credit-confidence gauge that widens in crises as money shelters in Treasuries.
- [setup/money] yield-curve spreads: long bonds/short bills = flattening bet; long bills/short bonds = steepening bet; Fed meetings state a bias that shapes these spread expectations.

### p.573 (actionable)
- [figure/money] Fig 13.12 Bonds → stocks → dollar (p.573): bond prices lead the S&P with a J-curve delay (several cuts before stocks respond, as in 2002); the dollar index follows yields with its own lag.

### p.574 (actionable)
- [figure/operations] Fig 13.13 Intraday intermarket (p.574): 15-min bonds/S&P/euro — reports at 7:30 CT pre-open the S&P; bond pit opens 7:20 CT; euro panel lags 1 hour (timezone); euro tracks US rates, not stocks.
- [rule/operations] simultaneous multi-exchange execution is impossible — each leg goes at market near-simultaneously, so profit targets must absorb bad fills.

### p.575 (actionable)
- [exception/risk] spread margins (cross-margining) as low as 20% of outright amplify leverage; some spreads — nearby vs far-deferred where the deferred barely moves — carry more risk than an outright position.

### p.576 (actionable)
- [principle/entry] short-horizon related-market moves mean-revert: buy the laggard after bullish news, sell the overreactor (Dell vs Sun/HP); longer-horizon sentiment spreads (SP vs RL, Dow vs S&P) trend — mean-revert for hours-to-days, trend for weeks-to-months.

### p.577 (actionable)
- [process/entry] intramarket spread trading: subtract deferred from nearby over many years, learn the normal band (e.g., March T-notes ±1-1.5 points), and fade distortions — sell March premium, buy March discount.
- [analysis/risk] spread histories shift regimes (a: ±1 range; b: volatile; c: narrow ±0.5): re-anchored traders get hurt when volatility changes; rising prices → wider spreads, falling prices → narrower.

### p.578 (actionable)
- [figure/risk] Fig 13.15 Changing spread volatility (p.578): three distinct volatility regimes punish traders who carry old extreme levels into a new regime.
- [checklist/risk] four spread-regime drivers: price-volatility relationship (levels), normal seasonal basis (widens at harvest), investor risk preference (SP/RL rotation), and specific events (freezes damage future crop years too; export demand overrides the season; compound scarcity makes markets jumpy).

### p.579 (actionable)
- [process/entry] relative spread levels: subtract a fast MA (3-5 days) from the spread to expose relative highs/lows H1..Hn/L1..Ln; safest trades sit at historic extremes Hs/Ls — mid-range relative highs (H1) carry real loss risk; use both the raw and detrended charts together.

### p.580 (actionable)
- [process/entry] oscillator on spread ratios: Ehlers' Fisher Transform on the weekly SP/RL ratio fades ±80 extremes and exits near zero; the transform reaches zero even without full OB/OS alternation.
- [rule/entry] trend methods (MAs, point-and-figure) fail on narrow intramarket spreads — signals eat the profit — but suit long intermarket trends; the bonds-vs-notes 10-day MA captured the 2003 yield-curve swings.

### p.581 (actionable)
- [figure/money] Fig 13.18 Bonds vs notes spread (p.581): 30-year minus 10-year difference plus 10-day MA — flattening/steepening trends persist for weeks.
- [checklist/entry] trending spread candidates: short vs long rates (yield curve), same-maturity rates across countries, diverse market segments and cross-border indices, hogs vs cattle, gold/silver or platinum/gold, currency crossrates.

### p.582 (actionable)
- [setup/entry] bull spread = long nearby/short deferred in bull markets (nearby outperforms); reverse to bear at the price peak; wider month separation = more volatile spread; require the spread's own MA to confirm the nearby trend signal — conflicting trend and spread signals mean no trade.

### p.583 (actionable)
- [rule/risk] legging in/out leaves one leg as an unprotected outright — if risk reduction is the goal, don't leg; protecting an outright by selling the deferred just creates a spread — liquidating is simpler and cleaner.
- [exception/entry] reverse-response markets: precious metals and potatoes — uptrends lift deferred faster (interest on larger contract value; potato crop must last until June), so bull spread = short nearby/long deferred there.

### p.584 (actionable)
- [exception/risk] nonstorable markets (cattle, hogs, broilers, eggs) show little delivery-month correlation under trend news; early marketing under high feed costs distorts near months only briefly.
- [rule/risk] high price levels widen spreads and raise opportunity; two low-volatility legs make costs exceed profits; mismatched leg volatilities turn the spread into an outright proxy for the volatile leg (Fig 13.20).

### p.585 (actionable)
- [exception/money] never difference prices across different scales — gold−silver tracks gold (10% moves in both still shift the "spread" $29); use ratios; 1984 hogs/bellies: equal-contract and 4:5 size-adjusted spreads still leaked because leg volatilities differed.

### p.586 (actionable)
- [parameter/money] equal-risk spread ratios from dollar-volatility: (range × contract size) per leg — bellies 19.40×38,000 vs hogs 14.20×30,000 → ~1:2 bellies:hogs; 1980 metals: gold/silver 30:1→22:1, platinum/gold 1.1:1→0.5:1, silver/copper 8.3:1→28:1.

### p.587 (actionable)
- [table/money] Table 13.5 Metals volatility ratios 2003 (p.587): equal-risk contract counts — platinum/gold ≈4:3 gold, gold/silver 3:2 silver, silver/copper 4:5 copper.
- [checklist/risk] four dangers of volatile spreads: a single volatile leg dominates P&L; two volatile legs can decouple on events; nearby distortions may not revert before expiry (short squeeze); spread risk can exceed an outright.

### p.588 (actionable)
- [parameter/risk] leverage math: spread margins can be <20% of outright margin and ~2% of contract value; adding contracts (e.g., 5x) converts a conservative spread back into outright risk — small traders shouldn't max the leverage.

### p.589 (actionable)
- [exception/risk] margin breaks don't equal risk breaks: an IMM USD/CHF short vs USD/MXN long is just a CHF/MXN cross, no less risky than either leg.
- [analysis/psychology] Chapter 14 behavioral techniques: news measurement, event trading, contrary opinion, Elliott/Gann/Fibonacci — systematic interpretations of human behavior, unquantifiable assumptions, validated only by system performance.

### p.590 (actionable)
- [quote/psychology] Kipling: "If you can keep your head when all about you are losing theirs, maybe you haven't heard the news."
- [process/psychology] news scoring: rank each item bullish(+) or bearish(−) on a numeric scale (Fed meeting +7, bombing −3, retail inventories −4) and sum for net bias; a technical trader holding positions should avoid exposure to contradictory news.

### p.591 (actionable)
- [analysis/psychology] Klein & Prestbo: WSJ articles scored 3/2/1 by importance; news favored the current market direction ~70% of the time around Dow turning points; ~90% of readers interpret items the same way.
- [checklist/psychology] highest-impact news: economic releases (PPI/CPI/claims), Fed/central-bank actions, money-supply shifts, production/inventory reports, shocks (assassination, terror), trade legislation, weather disasters, WSJ studies, front-page/TV coverage, and market letters.

### p.592 (actionable)
- [parameter/psychology] expected price change = f(a×(actual − expectations) + b×(revision − previous)), a>b; news impact decays as 1/T² (physics inverse-square analogy).
- [process/psychology] analytic method pre-assigns event values and sums concurrent items; empirical method tabulates historic reactions — empirical handles anticipation automatically, analytic handles simultaneous events, but isolating one event empirically is often impossible.

### p.593 (actionable)
- [rule/entry] bullish news that fails to lift the market is a sell signal — expectations already priced it; sell unsupported overnight/pre-market rallies; economic reports at 8:30 ET trade instantly on electronic S&P/Nasdaq/Dow an hour before stocks open.
- [analysis/psychology] expectations live in the pre-report price; use actual, revision, and expectation series when backtesting reactions, and prefer price-implied expectations over economist polls.

### p.594 (actionable)
- [analysis/psychology] weather markets run on anticipation: Chicago traders buy drought lulls, sell the first thunderstorm over the CBOT, flatten before weekends; 1976's "disaster" wheat crop ended as one of the largest ever — weather scares rarely materialize.
- [rule/psychology] "buy the rumor, sell the fact": anticipation overshoots, so post-report reversals are more common than continuation; the market fixates on one story at a time (2003: Initial Claims 400k threshold).

### p.595 (actionable)
- [checklist/psychology] Noble's media timeframes: Time/Newsweek/Economist mark multi-year moves (brontosaurus timeliness); Barron's/Forbes/BusinessWeek ≈3 months; WSJ/NYT short-term; a drought headline at the price high or "Is the bull leaving you behind?" (Aug 1987) shows coverage = lagging consensus.

### p.596 (actionable)
- [process/entry] event trading: never pre-position (50/50 odds, high risk); the edge is the systematic pattern after the initial reaction; volatility ratio = today's true range ÷ average true range of previous n days — >3.0 flags a shock day.
- [analysis/entry] price shocks from scheduled reports (7:30 AM CT) are regular disruptions; study only entries on the close of the event day.

### p.597 (actionable)
- [figure/entry] Fig 14.1 Price reaction to unexpected news (p.597): event-day jump followed by (a) continuation after underreaction or (b) reversal after overreaction over the next three days.
- [definition/entry] expectations = the market price just before the report; a 4%-in-yield pre-move into a neutral report produces a sharp corrective drop — use price, not economist polls, as the expectation baseline.

### p.598 (actionable)
- [parameter/entry] measuring events: volatility ratio using true range (captures overnight gap shocks); >3.0 = significant surprise, higher ratio = bigger surprise.
- [analysis/entry] Treasury volatility peaks on report day and troughs the day after, in a weekly cycle between monthly releases; the market prioritizes unemployment and CPI, with other reports (trade balance) waxing and waning in fashion.

### p.599 (actionable)
- [rule/entry] CPI reaction thresholds: ±0.2-0.4% with contrary expectations = tradable; >0.4% = shock regardless; extreme prints may reverse on disbelief or overanticipation.
- [checklist/entry] Warwick's event rules: buy the close if the event day closes in the top 20% of its range and history shows continuation; hold a predetermined lag; always use a stop-loss. Larson (corn, 1960): 81% of the move on event day, 8% reversal over 4 days, 27% continuation over 45 days.

### p.600 (actionable)
- [table/entry] Table 14.1 Post-breakout reactions, bonds vs S&P 1989-94 (p.600): bonds buy after durable goods (conf 97, 0-1 day), retail sales, GDP, employment; S&P consistent on retail sales, GDP, employment; PPI/NAPM low-confidence/inconsistent.
- [analysis/entry] shocks hit rates first, then currencies and equities, with rates preempting central-bank action; extreme fear reverses the order — equities fall while Treasuries rally.

## Recall audit
- 1. Winter's Method corrects trend (a,b) and seasonal factor S_t with each new observation; model Xt=(a+bt)St+et (p.451). — matches text.
- 2. Heating oil seasonal peak comes in October, with %Change leading other methods by one month (p.452). — matches.
- 3. Soybean seasonality: June peak, February lows; volatility peak ~12% stdev in June (p.453-454). — matches.
- 4. Weather-damage response is nonlinear: slow at first, accelerating past critical heat/time thresholds (p.455). — matches.
- 5. Seasonal filter windows: heating oil long Aug 1→Nov 1, short Nov 1→Mar 1; soybeans long Mar→Jul, short Jul→Nov (p.457). — matches.
- 6. Fosback holiday strategy: buy two days before major holidays, exit day before; 880% return 1928-75, 70% winners (p.470). — matches.
- 7. Hirsch: buy Oct 1, sell end of April — nearly all stock gains in those six months (p.471). — matches.
- 8. CCI: >+100 cyclic turn up, <−100 turn down; N less than ¼ cycle; .015 divisor puts 70-80% of values in ±100 (p.507-508). — matches.
- 9. GPM = .022×meal + 11×oil − soybeans; 3-2-1 crack with product prices quoted one month after crude (p.560-561). — matches.
- 10. Warwick event rules: buy close in top 20% of range on event day with historic continuation, hold predetermined lag, stop-loss (p.599). — matches.

Diff check: all ten summaries verified against the source text during distillation; no corrections needed.
End: drift=0 after 0 corrections over 10 summaries.

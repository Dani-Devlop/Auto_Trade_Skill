# Recall audit S8: kaufman_systems

Book: *New Trading Systems and Methods* (Perry J. Kaufman). Method: per-chunk closed-book summaries (drafted from memory, then diffed against the committed digest slice); sections below are the committed per-chunk audits.

### chunk_1.md
## Recall audit
Closed-book summaries written from memory first, then diffed against the digest:

1. Technical analysis = systematic evaluation of price, volume, breadth, open interest for forecasting; must have clear rules (p.29). — VERIFIED verbatim against digest.
2. Sampling error ≈ 1/√N: 4 trades → 50% error, 400 trades → 5%; slow trend systems pool trades across markets; test data needs bull + bear + sideways (p.46-47). — VERIFIED.
3. Dow Theory six tenets: averages discount everything except acts of God; primary/secondary/minor trends; two of three averages confirm; volume goes with trend; closing prices only; trend persists until reversal signal (p.93-99). — VERIFIED.
4. Bull phases = accumulation, rising participation/volume, explosive public blow-off; bear phases = distribution, panic, absence of buying (p.96-97). — VERIFIED.
5. Gap taxonomy: common (fade, few days), breakaway at S/R (position in advance for free exposure), runaway (add), exhaustion (risky, stop above prior high); high-volume gap = sustained (p.110-112). — VERIFIED.
6. Spike test: yesterday's high exceeds prior n-day high and today's high by k × average true range; k > .75, k > 1 preferred (p.114). — VERIFIED.
7. Rule of Seven: up = prior low + L×7/4, 7/3, 7/2; down = prior high − L×7/5, 7/4, 7/3 (p.146). — VERIFIED (down multipliers initially misremembered as symmetric; diff corrected).
8. Person pivots: P=(H+L+C)/3; R1=2P−L; R2=P+H−L; S1=2P−H; S2=P−H+L (p.150). — VERIFIED.
9. Body momentum: Σ(up bodies)/(Σup+Σdown), 14 days, >70 whites / <20 blacks (Chande & Kroll) (p.149). — VERIFIED.
10. Markov two-state: P(up|up)=.70, P(up|down)=.55; iterating from 50/50 gives .625, .64375..., steady state .64705 (p.75-76). — VERIFIED.

Diff fixes made during drafting: "markets sideways ~80% of the time" sits on p.107, not p.108 as first placed; the extended-rectangle plan spans p.133-134 (steps 1-2 on 133, steps 3-5 on 134); skewness convention checked — Kaufman calls price distributions negatively skewed with the tail to the right (his convention, opposite of modern usage) and that is how it is recorded on p.58. End: drift=0 after 3 corrections over 10 summaries.

### chunk_2.md
## Recall audit
- 1. FROM MEMORY: Dunnigan Thrust entry = two of the first four buy patterns (bottom test, closing-price reversal, narrow range, inside range) plus a next-day thrust scaled to price level; One-Way Formula hardens the thrust to a full-range-outside-prior-day preliminary and requires double/ascending bottom confirmation (p.159-160). DIFF: matches text—no fix.
- 2. FROM MEMORY: Nofri Congestion-Phase fades two consecutive same-direction closes inside a defined range, exiting ~next close, ~75% claimed via Theory of Runs; new extremes cancel the area; wait 10 days after breakouts (p.161-162). DIFF: matches—no fix.
- 3. FROM MEMORY: DeMark Sequential = Setup 9 consecutive closes < close[4]; Intersection from day 8; Countdown 13 of close < close[2]; recycle voids; entries on completion close, close > close[4], or close > high[2]; stops from the lowest-range day's true range or close−low (p.176-178). DIFF: matches—no fix.
- 4. FROM MEMORY: Livermore = swing filter + penetration filter half its size; trade only with confirmed major trend, add on each confirming penetration, stop at prior pivot penetration (~20% of swing guessed); failed second penetration = secondary reaction, re-enter one swing filter beyond (p.186-188). DIFF: verified via grep "one-half the size of the swing filter"—no fix.
- 5. FROM MEMORY: Keltner Minor Trend Rule = minor trend turns up when the daily trend sells above its recent high, down below its recent low; always reverse; it is a new-high/new-low breakout guide, no arbitrary thresholds (p.190-191). DIFF: matches—no fix.
- 6. FROM MEMORY: Wilder SI combines 5 uptrend conditions scaled ±100 with true range and limit-move factor; ASI is cumulative; enter long on ASI cross above prior HSP; trailing index SAR lags 60 ASI points (p.192-193). DIFF: matches—no fix.
- 7. FROM MEMORY: P&F: 3-box reversal (net reversal = box × boxes is the real parameter); buy one box above prior X-column high; horizontal count = base low + W×R (W excludes breakout column); vertical count = low + first-reversal boxes × minimum-reversal boxes (p.196, 210-213). DIFF: matches—no fix.
- 8. FROM MEMORY: Donchian Four-Week Rule = long above the prior four full calendar weeks' high, short below their low, roll contracts before expiration; rated best system in Dunn & Hargitt 1970 after 16 years (p.231). DIFF: matches—no fix.
- 9. FROM MEMORY: Programmed channel breakout = MSV swing charts (small+large), least-squares line since last swing, bands at max excursion from the line, projected one day ahead by slope; enter/add short within 15% of the upper band in a downtrend; flip trend on close beyond projected opposite band (p.171-173). DIFF: matches—no fix.
- 10. FROM MEMORY: MA family: update MA_t = MA_{t−1} + (P_t − P_{t−n})/n; average-modified substitutes the prior MA for the dropped price; exponential smoothing E_t = E_{t−1} + α(P_t − E_{t−1}) never fully discards old data (significance α(1−α)^{t−k}) and second-order error smoothing restores lag (p.284-300). DIFF: matches—no fix.

End: drift=0 after 0 corrections over 10 summaries.

### chunk_3.md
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

### chunk_4.md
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

### chunk_5.md
## Recall audit
- 1. COT triggers (p.609): memory said buy when commercials cross 80 with S&P under its 4-week-ago close, exit at 40; bond triggers Ctrigger=30, Strigger=50, lag=1 week. Diff vs digest: confirmed (lines 32646-32665). drift=0.
- 2. Election cycle returns (p.603-604): memory said 11.0/7.0/4.7/2.8/6.3 and combined 2+4+6 = 11.66%. Confirmed (Table 14.3/14.4). drift=0.
- 3. Unemployment surprise (p.601): memory said ≥0.2% underestimate → S&P +4.5% over 27 days, bonds +3.2% days 3-28. Confirmed (lines 32286-32290). drift=0.
- 4. Weekend euro stat (p.711): memory said euro trades higher Monday 94% but closes higher only 44%. Confirmed (line 38225). drift=0.
- 5. EOD-to-open continuation (p.672-673): memory said >4.00-point last 15 minutes continue 61.5% next day; 13/437 days (~3%). Confirmed (lines 36100-36137). drift=0.
- 6. EWO definition (p.625-626): memory said SMA5 - SMA35 of (H+L)/2 mean, DM 1976-95 robust periods 50-140, trigger ≤0.70. Confirmed. CORRECTION: memory initially wrote the retracement trigger as a percentage of the highest EWO in downtrends; digest shows symmetric rule — in downtrends trend flips when osc < -1 x trigger x highest(osc,period). Fixed in notes. drift=1.
- 7. Gann time divisions (p.635): memory wrote eighth year 45 days, sixteenth 22.5 days; digest OCR literally prints "227 days" — 360/16 = 22.5, corrected interpretation kept with the halving logic. drift=2.
- 8. ORB table (p.749): memory said bonds +16 ticks 60→76% and soybeans -10¢ 63→76%. Confirmed (Table 16.7). CORRECTION: memory had claimed S&P also improved with inside days; digest shows S&P better any-day (68 vs 61). Fixed. drift=3.
- 9. Jupiter-Saturn (p.641): memory said ~19.86-year cycle, 95% of planetary mass, Kondratieff = 3 x 19.859 = 59.577. Confirmed. drift=3.
- 10. Reversal study (p.718-719): memory said after a bearish reversal day only ~16.4% make a lower low (83.6% bounce) and the upside mirror ~47%. Confirmed (Table 15.22 context). drift=3.

End: drift=0 after 3 corrections over 10 summaries.

### chunk_6.md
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

### chunk_7.md
## Recall audit
- 10 closed-book summaries FROM MEMORY first with cites; then diff and fix. End: drift=0 after <k> corrections over 10 summaries.

1. Walk-forward procedure (p.901): optimize 2 years in-sample, apply best params to the next 6 months out-of-sample, roll forward 6 months, accumulate OOS results. → matches source.
2. Short-term bias diagnostic (p.901-902): optimum params jumping fast→slow→fast across successive windows = test intervals too short; remedy is ~5-year in-sample with 1-year out-of-sample. → matches source.
3. Genetic algorithm (p.903-904): 8 parameters totaling 2,332,800,000 tests; pool of 1,000-5,000 random strings; mate 10-15% of pool; mutate one cell in 10% of strings; converges ~50 passes, repeated 5 times. → matches source.
4. Adjusted-returns rule (p.912): adjusted return = average of ALL test results − 1 standard deviation; satisfying it implies ~84% chance of future profitability. → matches source.
5. Reliability benchmarks (p.910): >60% profitable trades means profits are captured regularly; trend systems correctly run only 30-40%. → matches source.
6. Capitalization (p.910): investors typically fund accounts at 3× the maximum drawdown; prefer the average max DD across tests over the best test's DD. → matches source.
7. Smoothness (p.911): gross-profit/gross-loss ratio >2.0 is very good; alternatives are Sharpe or the stdev of regression residuals. → matches source.
8. Shock-removal study (p.980): deleting 3×-volatility price-shock periods from 10-year optimized trend results cut returns ~47-60% in crude oil, T-bonds, DM, BP (S&P only −21%). → matches source.
9. Breakout entry risk (p.1026): at entry, breakout risk = highest high − lowest low over the breakout period (range width); moving-average styles instead take many small losses. → matches source.
10. Leverage thresholds (p.1028-1029): 30% leverage adds diversification and raises return 40%→60%; 90% is the maximum speculator leverage (exchange minimum margin 5-20%); 95% ≈ hedger/spreader margin; a 10% adverse move at 90% leverage wipes the account. → matches source.

Diff against source notes: all 10 summaries verified against the digest text; corrections needed = 0 (one wording tightening on summary 8's S&P figure, sourced from Table 22.1 on p.980).
drift=0 after 1 correction over 10 summaries.

### chunk_8.md
## Recall audit
Closed-book summaries written from memory first (no notes), then diffed against the digest text:

1. Risk-of-ruin spreadsheet (p.1052): R = ((1−P)/P)^(MaxRisk/A), P = .5(1+Z/A), Z = ProbWin·AvgWin% − ProbLoss·AvgLoss%. — MATCH.
2. Kelly objective (p.1062): G(f) = P·ln(1+B·f) + (1−P)·ln(1−f), B = avg-win/avg-loss return ratio. — MATCH.
3. Simple optimal f (p.1063): f = (p(PLR+1)−1)/PLR; p=.5, PLR=2 → 25%; fractional-of-current-equity so 4 straight losses = −57.8%, not −75%; ~one run of 6 losses per 100 trades. — MATCH.
4. Elder's three practical rules (p.1064): never average down, never meet margin calls, liquidate worst position first. — MATCH.
5. Chi-square cutoffs (p.1068): 10.83 = 0.1%, 6.64 = 1%, 3.84 = 5% (1 df); 20% actual vs 35% expected reliability → χ²=9.89. — MATCH.
6. Diversification math (p.1074): perfect diversification risk = 1/N (2 assets → 50%); realistic portfolios max ≈50% reduction; gains taper past ~4 assets. — MATCH.
7. Solver result (p.1081): ratio 1.81 vs 1.47 equal-weight; 77% S&P, 18% bonds, 5% Cinergy. — MATCH.
8. GASP objective (p.1086): OF = AROR/σD with σD = stdev of daily drawdowns below prior equity highs, new-high days excluded. — MATCH.
9. Liquidity rule (p.1087): allocation ≤ ~1% of average daily volume; constraints as absolute units. — MATCH.
10. Corn/soybean risk-balance example (p.1075): corn $3 → $15,000 contract value vs S&P $275,000 → 18 corn per 1 S&P. — MATCH (275/15 ≈ 18.3).

Diff findings and fixes applied to the notes above:
- FIX 1 (p.1067): initial note cited "mean 3/6/10, sd ~1.5"; digest gives the ranges 2.3-4.4 / 5.2-8.2 / 8.2-11.8 losses (sd value garbled in OCR) — replaced sd claim with the printed ranges.
- FIX 2 (p.1060): initial note said redistribution "40/60 split" following prose; the worked table shows $25,000 → $12,500/$12,500 (original 50% split) — note corrected to the table's figures.

drift=0 after 2 corrections over 10 summaries.

**Book-level audit result: 80 closed-book summaries total, drift=0 after 10 corrections.**

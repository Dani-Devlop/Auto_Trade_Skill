# chunk_3 epub lines 2949-end (§Chapter Six end..§Acknowledgements)

## Coverage
- actionable: 8 section blocks (§Chapter Six 2949-3616; §Chapter Seven 3624-4232; §Chapter Eight 4239-4643; §Chapter Nine 4654-4902; §Chapter Ten 4909-5511; §Chapter Eleven 5518-5766; §Epilogue 5773-5801; §Epilogue/Appendices A-C 5809-6209)
- skipped: 3 blocks (5803-5806 Glossary stub — header present but no definitions in digest; 6213-6235 Acknowledgements narrative; 6237-6273 publishing/legal boilerplate)

## Distilled notes

### §Chapter Six (actionable)
- [principle/psychology] Trade only capital you can afford to lose, never borrowed money; park ALL trading capital in the broker account so margin-call/top-up temptation never arises.
- [process/operations] Before funding the account, write the trade plan (instrument+product choice, parameters, day-one tasks); recalculate your own risk-adjusted costs and minimum capital rather than trusting book tables.
- [parameter/money] Run each instrument from its own notional account funded at twice the minimum capital, rounded up (examples: gold SB £1,200, corn $40,000, Euro Stoxx CFD $13,000, AUDUSD £1,100, SPY $7,100).
- [parameter/operations] SPY minimum is one share but costs are prohibitive below ~10 shares; collect each product's position-sizing parameters (point value, min/incremental size) before day one.
- [checklist/operations] Data needs on day one: ≥20 trading days of closes to estimate instrument risk, ≥64 days for the opening rule; append each new daily close as a row in your price spreadsheet.
- [process/operations] Stitched dated-expiry prices jump artificially at rolls; fix with Panama back-adjustment (add the roll-date price gap to all earlier prices) and use the adjusted series for risk, entries and stops.
- [figure/analysis] Figs 5-9 (§Chapter Six): price series for AUDUSD, Euro Stoxx, corn, gold, S&P 500 — dated products shown back-adjusted, undated not; SPY quotes at one-tenth of the index level.
- [definition/analysis] Instrument risk = annualised standard deviation of percentage returns, estimated from daily closing (or settlement) prices; needed for sizing, stops and ongoing management.
- [rule/entry] Opening rule: long when the 16-day MA is above the 64-day, short when below; after a stop-out never re-open in the same direction — wait for the crossover to reverse.
- [figure/entry] Flowchart + Figs 10-14 (§Chapter Six): trade-decision flow and 2018 charts; in June 2018 rule said long SPY and Euro Stoxx, short AUDUSD, gold, corn.
- [process/sizing] Two-step sizing: notional exposure = (12% target × capital) ÷ instrument risk % (formula 14), then convert to contracts/bet-per-point (formula 20); verify leverage against broker/exchange margin limits and update capital for P&L each trade.
- [rule/operations] Choose the dated expiry you'd pick for a fresh trade: seasonal commodities with forward liquidity stick to one month (corn = December); CFD/SB brokers often allow only the nearest expiry — take the closest liquid date.
- [process/exit] Stop-loss gap = instrument risk % × price × 0.5, fixed for the trade's life; long stop = entry − gap, short stop = entry + gap; round the level and nudge off round numbers (long: slightly higher, short: slightly lower) to avoid crowded stop clusters.
- [process/operations] Keep a trade log (paper or spreadsheet) recording every open, close and roll with commissions and price-point P&L.
- [checklist/exit] Daily routine: snapshot account value, refresh price series and risk, track the high watermark (best close since entry, back-adjusted) and move the stop to HWM ± gap; a closing-price breach means close immediately — even if price has since recovered.
- [process/operations] Rolls: hold positions ~months; close current expiry and open the same position in the date a fresh trade would choose; futures spread orders cut roll cost, many CFD/SB brokers auto-roll on request; roll cost is inside holding-cost estimates.
- [analysis/operations] Diary (10 Oct 2018): corn and Euro Stoxx stops hit; no corn re-entry (rule not long), new Euro Stoxx short because crossover was already short; capital cut by realised loss before re-sizing.
- [analysis/operations] Diary (24/26 Oct 2018): S&P stop → immediate new short at reduced capital; corn re-opened long only after the crossover reversed, profits added to that instrument's capital.
- [analysis/validation] Final 2018 P&L: gold +£54.69, corn +$1,165, Euro Stoxx −$131/−$137, AUDUSD +£39.93, S&P −$468.47 (3 wins/2 losses); magnitudes fit the 12% risk target, far too short a sample to judge the system.
- [checklist/operations] Time-saving split: batch non-urgent work to weekends (account value, price downloads, risk, stop gaps, FX rates, hypothetical position sizes, roll checks); weekdays only check open/close signals, trade, roll, and update stops on new daily highs/lows; broker stop orders or alert services can substitute for daily stop checks.
- [definition/analysis] Prefer the settlement price (averaged over late trades) to the last-trade closing price when both exist — it's more reliable; whichever you pick, stay consistent.
- [exception/analysis] Stitched futures prices carry an embedded roll-yield drift (contango/backwardation), which biases trend systems long versus spot; Panama adjustment deliberately keeps that risk premium in the series.
- [parameter/analysis] Annualise daily volatility by multiplying by 16 — pretend the year has 256 trading days because √256 = 16.
- [exception/exit] Keeping the stop-loss gap fixed while risk changes is a deliberate simplification; theoretically gap and size should both adjust, but the extra work adds little value (full treatment in Chapter Ten).
- [principle/psychology] "Daily trading" means at most one decision cycle per day — it is not day trading; avoid day trading, which trades too fast and empties accounts.
- [definition/entry] Opening rule and closing rule are distinct: the MA crossover decides when to open, the stop decides when to close; part four later lets the opening rule close too.

### §Chapter Seven (actionable)
- [principle/analysis] Diversify because no instrument is predictably best and trends appear unpredictably — trading many instruments catches trends wherever they occur; single-instrument expertise is an outdated floor-trader relic.
- [analysis/sizing] Two instruments cut backtested account risk to 9.2%; the instrument diversification multiplier (IDM = 12%÷9.2% ≈ 1.304, table value 1.2) scales each instrument's risk target so account risk returns to target — converting risk reduction into higher expected return (4.9%→5.7% pre-cost).
- [analysis/money] Diversify versus trade a cheaper single instrument: post-cost r = (SR×s)+b−(c×s); $25,000 in Bunds alone earns 4.42% vs 4.87% split across Euro Stoxx + US 10-year — diversification nearly always beats a cheaper instrument.
- [figure/validation] Fig 19 (§Chapter Seven): box-whisker Sharpe ratio as instruments are added — SR 0.24 for one, ~0.30 for two, significantly better by a dozen, roughly doubled (0.55) with 15+; deliberately chosen diversifiers beat random picks.
- [condition/money] Cost of diversification: capital must cover each instrument's minimum (but the 2× minimum rule can be dropped once you trade several — fall back to fewer instruments after losses); manual effort is a few minutes per extra instrument with good spreadsheets.
- [rule/sizing] Adding an instrument requires: risk-adjusted cost under the 0.08 speed limit, minimum capital met, and maximum diversification — a new asset class diversifies most; pick next asset class by lowest correlation in Table 38, then cheapest instrument you can fund.
- [parameter/money] CFD menu: after Euro Stoxx add a commodity (crude oil if $15,000 available) else US 10-year bond ($6,000); no further asset classes clear the speed limit for CFDs.
- [rule/money] Spread-bet ladder: gold → Euro Stoxx (£1,400) → gilt or US 10-year bond → an FX pair (EURGBP/NZDUSD); avoid volatility (0.5 correlation with equities) and deprioritise FX (0.2 with commodities).
- [rule/money] Futures ladders: capital-poor — volatility, US 5-year bond, MXPUSD FX, Eurodollar STIR, Euro Stoxx; capital-rich — ultra-cheap Nasdaq, EURGBP, UK 10-year bond, Bitcoin (if not principled against), Eurodollar, VIX.
- [rule/operations] Margin traders diversify via cross-asset ETFs; spot-FX traders are stuck in one asset class — emerging-market pairs are too expensive (MXPUSD cost 0.15 vs 0.08 limit), so add developed pairs but avoid economically entangled ones (EURGBP with GBPUSD/EURUSD; AUDUSD with JPYUSD).
- [rule/operations] Mix and match products freely across instruments (e.g., spot FX plus a gold spread bet) where regulation allows.
- [checklist/sizing] Further diversification priority: commodities by group (Agri/Metals/Energy) → subgroup → instrument; other assets by development stage (emerging vs developed) → region → country; equities add industry sectors, bonds add credit rating and maturity.
- [rule/money] Trim and rebuild LIFO: when losses breach minimums remove the last instrument added, then the penultimate; on recovery re-add the last removed ("last out, first back in").
- [rule/money] Aim for equal capital per instrument (near-equal weights like 52/48 suffice; top up to exact equality if possible); with several instruments per asset class, split capital between asset classes first, then within.
- [parameter/sizing] Use the backtest-derived IDM table, not pair-specific maths: 1.2 for two instruments across asset classes, rising with count, hard ceiling 2.5; a lower column applies within a single asset class.
- [parameter/risk] Risk target with diversification: theoretical target = half the expected SR (half-Kelly), but recommended targets rise more slowly because realized SR lags the IDM's promise; never exceed a 25% account-level risk target; instrument target = account target × IDM (e.g., 1.2 × 13% = 15.6%).
- [formula/money] Formula 27 scales minimum capital down as risk target rises: new min = old min × (old target ÷ new target); Euro Stoxx $6,500→$5,000, US 10-year $6,000→$4,165, so both trade on ~$9,165 — less than one instrument at Starter-System capital.
- [rule/operations] Run N instruments as N subsystems (own capital, own instrument risk target = account × IDM); monitor that account value still meets every minimum; remove LIFO but never close trades to delist — wait for natural stop-outs to avoid churn costs.
- [checklist/operations] Delisting transition: no position → just stop opening the removed instrument; position only in kept instrument → stop opening removed; position only in removed instrument → wait for its stop-out before opening the kept one; both open → wait for any stop-out then apply single-position rules.
- [exception/analysis] Table 38 correlations are between trading-strategy returns, far lower than raw instrument-return correlations; never add an instrument whose cost exceeds one-third of expected SR (0.08); skipping asset classes you oppose (e.g., crypto) is fine.
- [parameter/sizing] Prefer the averaged IDM (1.2) over the pair-specific 1.304 computed for one particular combination — averages are more robust.

### §Chapter Eight (actionable)
- [principle/analysis] Insanely complicated rules are almost guaranteed to fail via overfitting; a good rule is objective, simple, explicable and intuitive — use several simple rules rather than one baroque monster.
- [analysis/entry] No strong evidence any trading rule is better than another (overlapping SR distributions); the case for more rules is diversification — the 16,64 crossover won't work in all regimes.
- [analysis/sizing] Rules diversify less than instruments: two rules lift SR 0.24→0.27 vs 0.30 for two instruments; 19 rules give 0.36 vs 0.55 for 19 instruments — so first add instruments you can afford, then rules (rules need no extra capital).
- [rule/entry] Combine several moving-average crossovers, mixing faster and slower pairs, to hold annual trade count (and costs) roughly constant while gaining diversification.
- [rule/entry] Breakout rule: scaled price = (P − rolling mid-range) ÷ rolling range, bounded ±0.5; go long above 0, short below 0 — deliberately entering before the range edge is broken; single parameter N trades off signal frequency against cost.
- [parameter/entry] Pick breakout N purely on costs (no pre-cost edge for any N): N=10 is about the fastest tradeable, beyond N=320 it trades too slowly; discard any rule/instrument combo whose total cost exceeds one-third of pre-cost SR.
- [rule/entry] Carry rule: expected annualised % return if the underlying price stays flat; long positive carry, short negative; for physical products average long and (negated) short carry to cancel the funding spread; derivatives use three methods — vs nearer contract, vs spot, vs next contract assuming equal carry.
- [parameter/entry] Carry's trading costs resemble the slow 16,64 crossover, so it clears the speed limit on all five example instruments.
- [rule/entry] With multiple rules there is exactly one opening decision: take the weighted average of rule votes — don't vote-count or special-case permutations.
- [parameter/risk] More rules justify a higher risk target: multiply the instrument diversification uplift by the rule uplift (e.g., 3 instruments 14% × 1.25 rules → 18% account), cap the account target at 30%, then × IDM for instrument level (1.22 × 18% = 22%).
- [condition/analysis] Choosing rules: ignore pre-cost performance (indistinguishable) and capital (rules share one pool); the real constraint is your time — carry is the most laborious, needing rates, spot or second-contract data.
- [rule/money] Cost-screen rules per instrument; keep a rule only if its risk-adjusted cost is under one-third of expected SR; if you want one rule set for all instruments, use the set viable for your most expensive instrument.
- [rule/sizing] Top-down rule weights: 50% carry, 50% trend, trend split 25% moving-average-crossover / 25% breakout, then equal splits across the variations that passed the cost screen (e.g., gold: 4 MACs × 6.25%, 5 breakouts × 5%); if you drop carry, double the trend weights.
- [parameter/exit] Recalibrate the closing rule to your blended trading speed: compute the weighted-average trades/year of your rule mix (e.g., 7.75 → stop fraction 0.4 via Table 54/55); the stop fraction must match the opening rules' horizon.
- [rule/psychology] Add rules anytime (apply the new set to new positions and update weights), but never remove losing rules — statistically significant underperformance is practically unreachable and per-rule tracking is heavy work.
- [process/entry] Daily operation with multiple rules: evaluate each rule, combine into the single weighted-average decision, then trade as usual.
- [figure/analysis] Figs 20-21 (§Chapter Eight): Fig 20 compares SRs of 13 rules (overlapping boxes = no significant winner); Fig 21 shows SR rising 0.24→0.27→… as rules are incrementally added.
- [figure/entry] Figs 22-23 (§Chapter Eight): crude oil 2010-16 with rolling max/min/average overlays (N=320) illustrating the range-riding short signal in late 2014.

### §Chapter Nine (actionable)
- [principle/exit] The stop loss is redundant: risk control is time-based (risk target × horizon; 12% × 0.5 = 6% capital at risk per trade, formula 25), and losers get closed by the opening rule itself when it reverses direction.
- [exception/risk] Stops can't cap real losses — Royal Mail gapped from a £4.42 stop to a £3.60 exit on a profit warning; time-based control promises only an average loss, not a maximum, and stops make promises they can't keep.
- [process/exit] Continuous trading (a.k.a. stop-and-reverse): hold while the rule agrees, close and immediately reverse when it flips; with multiple rules, the weighted average of forecasts decides direction.
- [analysis/risk] Dropping the stop lifts backtested SR ~13% (0.24→0.27) and simplifies design (no stop recalibration when rules change), but the gain isn't statistically significant — do not raise your risk target for it.
- [rule/risk] Keep a stop if you need the comfort, the extra monitoring work is too much, or more than 50% of rule weight is non-trend (e.g., carry) — non-trend rules won't exit losers; Carver runs no-stop automated futures, stops on manual value-equity trades, none on buy-and-hold ETFs.
- [analysis/validation] No-stop case studies: corn profit $945 vs $1,165; gold £48.39 vs £54.69; Euro Stoxx loss $174 vs $131; S&P 500 profit $264.54 vs loss $468.47; AUDUSD unchanged — anecdotes prove only that no-stop is safe; decide via broad backtests.
- [figure/exit] Fig 24 (§Chapter Nine): box-whisker SR with stop vs without ("NS") across three MA rules — no-stop boxes at least as good in every pair.
- [figure/exit] Figs 25-29 (§Chapter Nine): per-instrument trade paths without stops — corn closed later, gold flipped long mid-October, AUDUSD identical, Euro Stoxx whipsawed, S&P exited earlier and reversed profitably.
- [exception/operations] Widen stops on expensive-to-trade instruments (real UK shares with 0.5% stamp duty) to lengthen holding; broker-held stops can be triggered by price manipulation, and guaranteed stops cost too much.

### §Chapter Ten (actionable)
- [principle/sizing] Non-binary trading: size positions by rule confidence — a barely-separated crossover deserves a small position, a strong established trend a large one — instead of the Starter System's fixed full-size bets.
- [rule/sizing] Non-binary only makes sense with continuous trading (no stop): enter sized to confidence, increase/decrease as the rule's conviction shifts, close when the rule is unsure, reopen small when it re-engages; carry positions shrink to near-nothing when rate differentials are tiny (AUDUSD 0.021%).
- [analysis/sizing] Evidence: dropping the stop adds ~13% SR (0.24→0.27) and non-binary adds a further ~26% (0.27→0.34); neither is statistically significant, so keep leverage and risk targets unchanged.
- [definition/sizing] The forecast: notional exposure = (forecast ÷ 10) × risk target × capital ÷ instrument risk % (formula 29); forecast 10 = average position, 20 = double, sign = direction; cap forecasts at ±20.
- [exception/risk] Why cap at 20: a forecast of 40 implies a 48% effective risk target with a 3.6% chance of a 25% monthly loss; rules also misbehave at extremes — trends reverse after runs ("dead cat bounce") and fat carry spreads precede crises (Thailand 1997 peg collapse).
- [process/sizing] Precise forecast pipeline: raw rule signal → divide by instrument risk in price units → rescale so the average is 10 using the rule's scaling factor → cap at ±20; MAC 16,64 factor 57.12 turns corn −0.443 into −20 (capped) and Euro Stoxx +0.061 into +3.5.
- [parameter/sizing] Scaling factors are rule-specific and legitimate to differ: MAC pairs in Table 65 (16,64 = 57.12), breakouts in Table 66 (N=320 → 33.5; the raw range-scaled signal is already risk-adjusted), carry uses 30 on expected annual % return ÷ instrument risk.
- [rule/sizing] With multiple rules, weight the forecasts themselves (not ±10 votes) using the Chapter Eight weights, without rounding — e.g., 0.4×(+6) + 0.1×(−12) + 0.5×(+10) = +6.2.
- [condition/money] Non-binary theoretically wants 4× minimum capital ($26,000 for Euro Stoxx) to preserve position granularity after losses — don't pay it: surplus capital earns more as an added instrument (+0.06 SR, more significant) and the granularity loss is under 0.02 SR.
- [process/sizing] Adjust for risk too: when instrument risk jumps, the ideal exposure collapses (bond CFD: risk 3%→9% makes the standing position ~3× too large) — recompute exposure with the new risk and capital.
- [process/money] Avoid adjustment-churn: trade only when deviation exceeds 10% of average exposure; deviation % = (ideal − current exposure) ÷ average exposure (formula 32), with per-product current-exposure formulas (30) and average exposure = target risk × capital ÷ risk (31); adjusting trades below broker minimums must be skipped.
- [checklist/operations] Daily non-binary loop: recompute ideal exposure from forecast, risk and capital; compute current exposure from the live position; compare deviation; execute any adjustment ≥10% and above minimum size — worked 4 July 2018 example adjusts all positions except gold.
- [figure/sizing] Figs 30-32 (§Chapter Ten): Figs 30-31 contrast a weak Euro Stoxx crossover against a powerful corn downtrend (same binary size, very different conviction); Fig 32 shows SR improving again with non-binary ("NS NB") after stop removal.
- [exception/sizing] Footnotes: pairing non-binary sizing with a stop is incoherent (you'd hold tiny fresh positions until stopped); rule-driven sizing beats subjective pyramiding; the 10% no-trade buffer is deliberately conservative; the forecast diversification multiplier is omitted on purpose for simplicity and safety.

### §Chapter Eleven (actionable)
- [process/analysis] Three post-Starter-System routes: improve it with the part three/four upgrades, design and backtest your own rules, or go semi-automatic (discretionary entries, systematic risk control).
- [analysis/sizing] Upgrade ladder on the base SR 0.24 / 4.9% pre-cost: multiple instruments ×1.25 (two) to ×2.3 (20+); new rules ×1.13 to ×1.48; dropping the stop ×1.13; non-binary trading a further ×1.25.
- [checklist/validation] New-rule pipeline: design the rule → make it risk-adjusted and estimate its scaling factor → estimate annual trade count and costs → check it's profitable (or at least not significantly losing) → assign averaging weights; backtest steps 2-4 across many instruments and beware software-enabled sins (excess risk, speed, overfitting).
- [principle/psychology] Semi-automatic trading: use judgment only for the open/close direction; keep the Starter System's position sizing and stop loss — everyone should systematise sizing and holding, even discretionary traders.
- [formula/validation] Performance ratio = average after-cost trade return ÷ standard deviation of trade returns; Table 72 converts it (with trade count) into a conservative expected SR — 75% confidence floor at 0.24 when evidence is thin, hard cap 1.0; example: 12 trades, ratio 0.513 → SR 0.39.
- [formula/risk] Recalibrate from conservative SR: risk target = SR ÷ 2 (formula 34, example cap 19.5%); cost budget = SR ÷ 2 risk-adjusted, so max trades/year = [(SR÷2) − holding costs] ÷ cost per trade (formula 35, Euro Stoxx example → 55.5).
- [parameter/exit] Faster trading needs tighter stops: from the affordable trades/year pick the stop fraction (55/yr → fraction 0.1) and matching forecast horizon (8 days); never go below the table fraction, and don't shorten your horizon if your judgment only works on longer horizons.
- [rule/validation] Keep recalibrating: a better performance ratio raises the conservative SR (and allowable risk target/stop speed); a worse one forces cuts — example: 20 trades, ratio 0.38 → SR 0.26 → risk target 13%, max 34 trades/yr, stop fraction 0.20.
- [exception/risk] Semi-automatic start values stay at the Starter System's 12% risk target and 0.5 stop fraction until live evidence justifies change; with multiple instruments the IDM still applies and is unaffected by SR upgrades.

### §Epilogue (actionable)
- [quote/psychology] Pope: "A little learning is a dangerous thing"; Lefevre: the "semi-sucker" who thinks he knows something funds the brokers — experience plus luck is the dangerous stage.
- [rule/psychology] The novice danger arrives after a lucky streak: greed, ignored plans, excess leverage, overtrading. Remember: stick to your system, keep risk targets modest, keep trading frequency (and costs) low, stay sceptical.
- [process/operations] Appendix A reading list: Systematic Trading (Carver), Following the Trend (Clenow), The Complete Turtle Trader (Covel), Building Winning Algorithmic Trading Systems (Davey), Trading Systems and Methods (Kaufman), Fortunes Formula (Poundstone), Technical Analysis (Schwager), Fooled by Randomness (Taleb).
- [formula/money] Appendix B cost model: risk-adjusted transaction cost = cost ratio ÷ instrument risk; holding cost likewise; total C = (TCrisk × trades/yr) + HCrisk; an instrument is tradeable only if C < 0.08 (worked for corn, AUDUSD, gold SB, Euro Stoxx CFD, SPY).
- [analysis/money] Minimum capital and cost are inversely related through instrument risk: low-risk instruments need more capital yet cost more risk-adjusted (cheap, risky Nasdaq futures vs expensive, safe German 2-year bonds).
- [analysis/money] Spread cost matters most where commissions are absent: trading at mid nearly halves CFD/spread-bet costs and capturing the spread approaches futures-level costs; for cheap futures and FX the spread is a minor share (funding costs dominate FX).
- [rule/microstructure] Limit orders let you trade at mid or capture the spread (queue position matters); the risk is missed fills in fast markets — chasing late with a market order costs more than paying the spread immediately.
- [checklist/microstructure] Slow trend-following execution plan: set an execution window (Carver: a full day), submit a spread-capturing limit first, cancel→market order on an adverse price move, cancel→market when <10% of the window remains (~45 min); shorter windows raise costs.
- [analysis/microstructure] Carver's own four-year execution data lands roughly halfway between always-pay-spread and always-mid costs (Table 77).
- [rule/microstructure] Style dictates orders: fast trend following must use market orders and is spread-drowned (not recommended); mean reversion pairs naturally with limits (captures the spread on entry and exit) but requires stops — and stop-loss exits must always be market orders, never limits.
- [process/operations] Appendix C: Panama back-adjustment mechanics — roll on the latest date with both prices, add the gap between new and old contract to the entire prior series; current adjusted price always equals the live contract price.
- [process/analysis] Instrument-risk spreadsheet: 25-day standard deviation of daily returns, dividing price changes by the current contract's price when using back-adjusted series; annualise ×16.
- [process/operations] Appendix C spreadsheet recipes: rolling AVERAGE columns for 16/64 MAs and their difference; MAX/MIN/mid-range for breakouts; AVERAGE, STDEV and COUNT columns for the performance ratio.

## Recall audit
Closed-book summaries written from memory first, then diffed against the distilled notes/source:
1. IDM converts diversification's risk cut into return; table value 1.2 for two instruments, ceiling 2.5, account risk target capped at 25% (§Chapter Seven). ✓ verified.
2. Diversify vs cheaper instrument: $25k → Bunds alone 4.42% vs Euro Stoxx + US 10-year 4.87% post-cost via formula 26 (§Chapter Seven). ✓ verified.
3. Stop gap = instrument risk % × price × 0.5, fixed for trade life; nudge stops off round numbers away from your position (§Chapter Six). ✓ verified (factor named trailing stop loss factor).
4. Breakout: long when scaled price >0, short <0; N=10 fastest viable, >320 too slow; cost-screen at ⅓ pre-cost SR (§Chapter Eight). ✓ verified.
5. Carry: long positive / short negative expected flat-price return; three derivative methods (nearer contract, spot, next contract); costs ≈ MAC 16,64 (§Chapter Eight). ✓ verified.
6. No-stop continuous trading: SR +13% (0.24→0.27), NOT statistically significant — don't raise risk target; keep stops if >50% weight is non-trend; Royal Mail gap story (§Chapter Nine). CORRECTED (first recalled "improvement justifies higher target" — text explicitly forbids it).
7. Forecast scale: 10 = average, ±20 hard cap, formula 29 exposure = (forecast÷10)×target×capital÷risk (§Chapter Ten). ✓ verified.
8. Adjustment trades only when deviation >10% of AVERAGE exposure, average exposure as denominator; skip sub-minimum adjustments (§Chapter Ten). ✓ verified.
9. Performance ratio = mean trade return ÷ its std dev; conservative SR floor 0.24, cap 1.0; risk target = conservative SR ÷ 2; max trades = (SR÷2 − holding) ÷ per-trade cost (§Chapter Eleven). ✓ verified.
10. Instrument removal LIFO on losses ("last in, first out"), re-add "last out, first back in", but never close live trades to delist — wait for natural stop-outs (§Chapter Seven). ✓ verified.

Corrections applied: 1 (summary 6 — significance caveat and no risk-target raise; also confirmed gold £48.39 vs £54.69 and S&P +$264.54 case-study numbers while diffing). Drift=0 after 1 correction over 10 summaries.

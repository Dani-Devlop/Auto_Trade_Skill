# chunk_2 epub lines 1491-2948 (§Chapter Four..§Chapter Six)

## Coverage
- actionable: 32 section blocks (1507-2806 line-range starts across §Chapter Four "Concepts" and §Chapter Five "Introducing the Starter System"; note: the §Chapter Six "Trading the Starter System" heading sits at line 2949, one line past this range, so no Chapter Six body text falls inside 1491-2948 — the chunk spans all of Chapters Four and Five)
- skipped: 3 blocks (1491-1505 chapter heading + memoir on trading jargon; 1945-1966 structural dividers + bank-training memoir intro; 2944-2948 end-of-chapter divider markers)

## Distilled notes

### §Chapter Four (actionable)
- [definition/operations] Instrument = tradable thing; product = way to trade it; dated products expire (futures, quarterly bets) vs undated (margin, spot FX, cash CFDs, daily funded bets). System needs separate opening, closing (stop loss) and sizing rules; capital = cash risked, home currency vs instrument currency linked by FX rate.
- [definition/analysis] Risk = volatility = standard deviation of returns; SD penalises upside surprises too since upside and downside risk travel together; even elite traders lose money ~46% of days (SR 2 assumption).
- [definition/analysis] Gaussian properties: ~68% of returns within ±1 SD, 95% within ±2 SD; health warning — real crashes are worse and more common than the bell curve predicts (fat tails), so don't treat these as gospel.
- [parameter/analysis] Annual SD ≈ 16 × daily SD (square root of ~256 trading days); equity indices run ~16%/year ≈ 1%/day; SD calculation methods live in chapter six and appendix C.
- [parameter/risk] Formula 1: annual position risk = notional exposure in home currency × annual SD%; convert foreign exposure first ($10k S&P at 1.33 → £7,519 → £1,203 annual risk).
- [definition/analysis] Sharpe ratio SR = (r−b)/s is leverage-invariant — numerator and denominator both scale with leverage factor L, so L cancels; it is the correct comparison metric for leveraged traders, and higher SR buys more leverage capacity and cost budget.
- [principle/psychology] Target risk, not profits: returns are near-random at short horizons while volatility is predictable; specify target risk as an annualised standard deviation (anti-forexfactory daily-$-target quote).
- [parameter/sizing] Formula 4: required leverage = target risk ÷ instrument risk — 25%÷0.3% = 83.3× for German 2-yr bonds; 20%÷100% = 0.2 for crypto; leverage factor below 1 when instrument is riskier than target.
- [analysis/risk] Table 2 (§Chapter Four): leverage curve on a 5%/−10%/+20% strategy — 1×→13.4%, 2×→16.3% (peak), 3×→14.3%, 5×→negative, 8.5×→account wiped; even profitable strategies die from oversized leverage.
- [principle/risk] Kelly: optimal leverage f* = (r−b)/s², hence optimal risk target = SR; assumes Gaussian, serially independent returns — negative skew/high kurtosis shrink optimal leverage (~5% for FX carry).
- [rule/operations] Minimum trade sizes: ≥10 shares recommended in margin accounts (1-share increments), 1,000 FX units, £1/$1 per point spread bets, one futures contract is both minimum and increment; some CFD brokers allow penny increments above the minimum.
- [definition/money] Minimum capital = smallest account that can hold a viable minimum position; GBPUSD example: futures >£6k, CFD/spread bet ~£1k, spot FX <£100 — capital gates product choice for small accounts.
- [quote/money] Epigraph (§Chapter Four, elitetrader 'comagnum'): rationalising costs above 40% of profits is planning a Pacific flight on permanent tailwind — headwinds always arrive and you crash.
- [principle/money] Without cost estimates you cannot choose trading frequency, instrument/product, trading rule, or how quickly to cut losses — costs precede every strategic decision.
- [parameter/money] Risk-adjusted costs = annual cost ÷ target risk, leverage-invariant (doubling leverage doubles both cost and risk); each 0.1 of risk-adjusted cost eats 0.10 of pre-cost Sharpe (2% costs at 20% target → SR 0.4→0.3).
- [definition/money] Two cost types: holding costs (funding spread on undated products, roll costs on dated) vs transaction costs (trading spread, commissions, taxes like UK stamp duty).
- [parameter/money] Formulas 7-10: risk-adjusted holding cost = annual holding ÷ instrument risk (US 2-yr bond future 0.033%÷0.54% = 0.061, unchanged at 37× leverage); per-trade cost ÷ instrument risk; annual = per-trade × trades/year; total = holding + transaction (worked example 0.086 SR units → SR 0.4 becomes 0.314).
- [analysis/money] Holding cost ≠ carry: broker funding spreads shave both directions (5%/1% deposit-borrow becomes 4.5%/1.5%), so positive carry falls and negative carry worsens by the spread width.

### §Chapter Five (actionable)
- [principle/operations] Starter System is a complete beginner system specifying entry rule, position size and exit rule; learn it as-is first, then adapt selectively once you know which parts are sacrosanct.
- [figure/analysis] Fig 1 (§Chapter Five): back-tested pre-cost Sharpe by instrument — average ~0.24 with huge dispersion (Italian BTP/French OAT/Korean bonds top; Swiss SMI/Dutch AEX bottom; FX mid-pack); the naive "trade the winner" read ignores estimation error.
- [figure/analysis] Fig 2 (§Chapter Five): box-and-whisker SR confidence intervals (68% box, 95% whiskers) — BTP's 95% interval spans −0.26 to +3.43, gold's −0.46 to 0.72; no instrument's edge is statistically distinguishable, so ignore pre-cost returns when picking instruments.
- [principle/validation] Backtest length drives confidence: Sharpe estimate variance ≈ (1+0.5SR²)/T; one day proves nothing, decades still leave uncertainty, and 100% confidence is unattainable at any length.
- [principle/money] With equal expected pre-cost performance assumed, trade the cheapest affordable instrument+product; the snag is that the cheapest products demand the largest minimum capital.
- [rule/money] One-third speed limit: total risk-adjusted costs ≤ expected Sharpe ÷ 3 = 0.08/year for the Starter System (SR 0.24); absolute ceiling acting as a trading-speed brake — Carver himself spends ~1/6 of it on cheap futures.
- [table/money] Table 3 (§Chapter Five): cost-vs-capital menu by product — ultra-cheap futures need deep pockets, margin trading cheap from a few thousand, spread bets lowest entry, spot FX most accessible yet often uneconomic, CFDs ~$11k with about a third cheap enough to trade.
- [analysis/money] Spot FX cost anatomy: day-trading AUDUSD still costs ~0.35 risk-adjusted/year (> the 0.24 SR); 2% funding spreads mean 0.13-0.33 holding cost; demand a funding spread ≤0.4% (Carver's broker: 0.25-0.5%) — advertised tight spreads and leverage are distractions.
- [table/money] Tables 4-5 (§Chapter Five): cheapest viable instrument/product menus for UK ≤£10k and US ≤$20k accounts; entries above cost cut-offs excluded; US traders without spread bets face thinner options.
- [rule/microstructure] Dated vs undated: undated has tighter spreads but funding-cost holding drag; dated has wider spreads, cheap holds; crossover ≈50 trades/year (gold), far above the Starter System's 5.4 — slow traders should use dated products.
- [table/money] Table 6 (§Chapter Five): gold costs by frequency — dated CFD beats cash CFD under 50 trades/yr; every ≥50-trade option blows the 0.08 limit; gold futures cheapest but need ~$117k (£88k) minimum capital.
- [table/money] Table 7 (§Chapter Five): only the wealthy reach the cheapest tier (all futures); all cost figures are indicative snapshots of current broker terms — recalculate with appendix B formulas yourself.
- [rule/money] UK tax: CGT 10-20% above £11,700 threshold hits shares/futures/FX/CFDs while spread bets are usually tax-free; sub-threshold small traders can ignore tax and should prefer spread bets over CFDs (smaller minimums, similar costs).
- [analysis/money] Tax-vs-cost break-even ≈ £339,327 (gold example): below it futures' cost edge wins after CGT, above it spread betting's tax freedom wins; Carver still prefers futures for exchange-passed orders and predictable costs (returns uncertain, costs aren't).
- [principle/entry] Good opening rules are intuitive, explainable, profitable (momentum evidence spans 200-year backtests and pro track records), simple, and objective — no subjective judgment required.
- [setup/entry] Opening rule = moving average crossover: MAC(f,s) = MA_fast − MA_slow; positive → go long, negative → go short; fast MA crossing slow MA flags trend direction.
- [figure/entry] Fig 3 (§Chapter Five): MA crossovers through the 2008 crisis on S&P 500 — 16-day MA crossing under 64-day generates the June 2008 sell; crossing back above gives the April 2009 buy.
- [figure/entry] Fig 4 (§Chapter Five): pre-cost SR by crossover speed (fast/slow ratio fixed at 4; any ratio 2-6 equivalent, fast lengths in multiples of 2) — all statistically indistinguishable except fastest MAV 2,8 which is significantly worse; speed choice is a cost decision, not a return decision.
- [table/entry] Table 8 (§Chapter Five): cost = holding + (TC × trades/yr) per crossover — the two fastest (2,8 and 4,16) exceed the one-third speed limit on all non-futures products (Euro Stoxx CFD 0.139 vs 0.023 allowed); MAC 16,64 stays affordable everywhere.
- [exception/entry] Two slowest crossovers (32,128; 64,256) rejected despite similar SR and lower cost: they degenerate into static long bias (US 10-yr bonds long ~72% of 40 years) and bore traders into overriding their system.
- [parameter/entry] Locked Starter System stats: MAC 16,64 crossover, pre-cost SR 0.24, ~5.4 trades/year — these three calibrate the cost limit, risk target, and stop-loss fraction.
- [parameter/sizing] Formula 14: notional exposure = (target risk % × capital) ÷ instrument risk % — 12% target, £10k capital, 16% S&P risk → £7,500 exposure (leverage 0.75); capital = current account value; adding profits is optional (Carver withdraws his).
- [parameter/risk] Target risk = the LOWEST of four ceilings: max risk given broker leverage (Formula 15: max leverage × instrument risk — SPY margin 2×16%=32%, spread bet 20×→320%; margins and volatility roughly cancel across instruments), prudent leverage, personal appetite, half-Kelly.
- [parameter/risk] Prudent leverage = maximum bearable loss ÷ worst plausible instrument move (25% 1987-style crash vs 33.3% tolerance → 1.33× → 21.3% risk ceiling); broker limits are far too generous — the 2015 CHF de-peg (0.83→1.00+) wiped out over-leveraged accounts in minutes.
- [parameter/psychology] Personal appetite via loss-probability tables (daily/monthly/annual, Gaussian at SR 0.24): at a 24% target you lose ≥10% in ~26% of years (vs 1.3% at 6% target); Carver's own tolerance is 24% — pick the loss frequency you can stomach.
- [rule/risk] Half Kelly: prudent risk target = expected SR ÷ 2 = 12% for SR 0.24; full-Kelly 24% is unsafe given SR uncertainty (2.5% chance SR < 0.15), costs, and unrealistic distribution assumptions; any target above 2× your SR loses money in expectation.
- [rule/risk] Final Starter System risk target = 12%/year, the minimum of all four ceilings — usually half-Kelly binds; leading hedge funds run 10-20% despite far higher expected SR, so 12% is not timid.
- [parameter/analysis] Formula 19: expected return r = (SR × s) + b → 4.9% pre-cost (0.24×12%+2%); worst permitted costs cut it to ~3.9%; don't raise the target to juice returns — high advertised returns mean overfitting, fabrication, or excess risk.
- [parameter/money] Formula 21: minimum capital = (minimum exposure × instrument risk %) ÷ target risk % — cheap-to-trade instruments carry big minimums, so capital, not preference, picks your product menu.
- [exception/risk] Never lower minimum capital by raising the risk target: a 120% target needs SR 2.4 (beyond nearly any single-instrument trader) and turns a routine 4% move into half your capital — keep leverage ~1.25, not the broker's 20.
- [rule/money] Start with 2× the minimum capital for your chosen instrument: below-minimum accounts must neither keep trading (risk blowup) nor top up losses (slot-machine logic); otherwise switch to a cheaper-minimum instrument.
- [principle/exit] Closing deserves the same discipline as entry: never closing means you're investing, premature closing forfeits trends, and whims are not a closing rule.
- [rule/exit] Ignore account size and position size when setting stops — the sizing rule already embeds them; only three things matter: current instrument risk, interaction with the opening rule, and trading costs; express the stop as a fraction of current annual volatility.
- [parameter/exit] Stop-loss fraction calibrated by matching back-tested holding periods to crossover frequency: MAC 16,64 ↔ fraction 0.5; faster rules need tighter fractions (100 trades/yr ↔ 0.025); tight stops on a slow rule shake you out of trends you waited weeks for.
- [process/exit] Stop mechanics: price-unit vol = %vol × price; gap = price-unit vol × fraction (gold: 11%×$1,300=$143, ×0.5=$71.50); long stop = high watermark − gap, short stop = low watermark + gap; trails daily closes (ratcheted: $1,300→$1,228.50, then $1,278.50 at $1,350).
- [parameter/risk] Capital at risk per trade = risk target × stop fraction = 12% × 0.5 = 6%; fixed "1% rules" are arbitrary — a 0.5%-risk day trader loses ~21% in a two-month losing streak (41.7 losses) vs 6% for one Starter trade.
- [checklist/operations] Stop implementation: trigger on daily closing price (intraday pokes then recoveries ignored), distrust brokers who don't pass orders to market (stop-hunting anecdotes), avoid paid guaranteed stops (gold +0.3 points nearly doubles annual cost 0.028→0.057).
- [analysis/risk] Day trading fails its own logic: Grinold-Kahn says 4× frequency doubles max SR but real fast crossovers did worse; costs explode (gold spread bet 1.07, Euro Stoxx CFD 1.50, corn futures 0.12, Nasdaq future 0.034 but >$200k capital); matching the 0.08 limit needs SR ≥ 3× costs (AUDUSD: 1.05 — elite-only) or a dangerously raised speed limit.
- [analysis/psychology] Day trading's low-risk claims are illusions: intraday moves exceed overnight moves, gaps stop you out intraday anyway, and equivalent-risk day trading needs ~0.14% risk per trade and 40× the capital; selective "best 50 days" trading is sceptical at best.
- [analysis/psychology] Day-trading promotion is broker marketing: kickback-funded internet gurus and gamified apps serve brokers whose profits come from churn — avoid day trading like the plague.
- [analysis/validation] Footnote health checks: loss-probability tables assume Gaussian returns and badly understate tails (a 7% daily S&P drop should occur once per 3.4bn years yet happened six times in 40 years, four in 2008 alone).
- [parameter/validation] SR confidence for MAC 16,64: 95% interval 0.15-0.34; diversifying across instruments can multiply SR ~2.5× — the main legitimate route to higher expected returns (SR 2.4 single-instrument ≈ world-class).

## Recall audit
Closed-book summaries written from memory before diffing against the text:
1. §Chapter Five: opening rule is a 16/64 moving-average crossover; pre-cost SR 0.24, ~5.4 trades/yr → verified (2236, 2282, 2336, 2178). ✓
2. §Chapter Five: risk target 12%/yr = half-Kelly (SR÷2), taken as lowest of four ceilings (broker leverage, prudent leverage, personal appetite, half-Kelly) → verified (2470-2488). ✓
3. §Chapter Five: stop fraction 0.5 for MAC 16,64; gap = annual vol in price units × fraction; long stop trails high-watermark minus gap, ratchets up; capital at risk 12%×0.5=6% → verified (2652, 2666-2698, 2718). ✓ — note: task brief's "2.5× ATR-ish stop" is contradicted by text (0.5 vol fraction); "2.5" in text is BTP's 68%-CI top and the diversification multiplier only.
4. §Chapter Five: speed limit — risk-adjusted costs ≤ expected SR ÷ 3 = 0.08/yr → verified (2076-2080). ✓
5. §Chapter Five: dated beats undated below ~50 trades/yr (gold CFD example); Starter's 5.4 trades/yr means dated wins → verified (2156). ✓
6. §Chapter Four: SR = (r−b)/s is leverage-invariant; Bill 10%/20% → 0.4 vs Carol 8%/10% → 0.6 at 2% borrowing → verified (1619-1637). ✓
7. §Chapter Four: Kelly optimal leverage f* = (r−b)/s² so optimal risk target = SR; negative skew cuts optimal leverage ~5% (FX carry) → verified (1747-1751, 1925). CORRECTION: first recalled f* as (r−b)/s — fixed to squared denominator.
8. §Chapter Four: annual SD ≈ 16 × daily SD (√256); equity index ~16%/yr ≈ 1%/day → verified (1565-1567, 1901). ✓
9. §Chapter Five: ignore pre-cost returns when picking instruments — BTP best but 95% CI −0.26..+3.43 → verified (2048-2058). CORRECTION: first attributed gold's 95% CI (−0.46..0.72) to BTP — fixed.
10. §Chapter Five: day trading fails on costs — gold spread bet 1.07, Euro Stoxx CFD 1.50/yr risk-adjusted; AUDUSD needs SR 1.05; corn 0.12; Nasdaq 0.034 but >$200k capital → verified (2762-2776). ✓

End: drift=0 after 2 corrections over 10 summaries (plus 1 task-brief-vs-text mismatch flagged in #3).

# Learned: The New Trading for a Living (Alexander Elder)

**book_id:** elder_new_trading · **author:** Alexander Elder · **source sha256:** `4737b541cff6…` · **pages:** 312 (pdf; printed book page ≈ pdf − 18) · **distilled entries:** 698 (213+336+149) · **figure notes:** 71 (18+35+18) · **needs_ocr pages:** 6 (pdf pp. 3, 10, 14, 18, 86, 278)

## Honesty notes
- Own-language distillation; no long excerpts (verbatim <=12 words); raw PDF never committed.
- All page cites are PDF pages; the printed book page = pdf − 18 (front-matter offset). Book total = 312 pdf pages.
- Chart-only pages are described from captions + surrounding text; no PNGs visually inspected (sub-agent sandbox).
- Pages with empty/garbled text layers are flagged needs_ocr and described from context only: pp. 3, 10, 14, 18 (blank/decorative front-matter), p. 86 (fragment "f aei]" — 8 chars, likely blank/figure page between Ch. 20 and the Part Four divider), p. 278 (photo/graphic page, garbled text layer). Nothing was reconstructed from these pages.
- Numeric/tabular content (OI pairing p.136; indicator seasons p.141; channel heights p.149; Triple Screen matrix p.178; Impulse color table p.181) was garbled in layout and reconstructed into compact text from surrounding prose; each is tagged [table/*] in the chunks.
- One numeric anomaly flagged, not silently fixed: p.240 prints a stop of $22.19 where context ($25.60 entry, round-number $25.22 discussion) implies $25.19 — see Errata/anomalies.
- Per-page notes live in committed chunk files: docs/research/learned/_chunks/elder_new_trading/ (chunk_1..3).
- 100% page accounting below (actionable + skipped = pages total); skipped pages listed with ranges + reasons.

## Coverage (S2/S3)
| chunk | pages | actionable | entries | figures | needs_ocr |
|---|---|---|---|---|---|
| chunk_1 | 1-104 | 93 | 213 | 18 | 5 |
| chunk_2 | 105-208 | 104 | 336 | 35 | 0 |
| chunk_3 | 209-312 | 60 | 149 | 18 | 1 |
| **total** | 1-312 | **257** | **698** | **71** | **6** |

- actionable pages (257): 257 of 312 total
- skipped (55 range entries):
  - chunk_1 (11): p.1 front cover art; p.4 Internet Archive digitization stamp; p.5, p.17 half-title pages; p.6 Wiley series blurb; p.7 title page; p.8 copyright/legal page; p.9 dedication; p.11-13 table of contents
  - chunk_2 (0): none — 104/104 pages actionable
  - chunk_3 (44, back-matter-heavy range): pp.232, 266, 270, 305-310 blank/divider pages; pp.271-274 Sources bibliography (cited works list, no trading content); pp.275-276 Acknowledgments; pp.277, 311 About the Author; p.278 photo/graphic page (garbled text layer, no trading content — needs_ocr); pp.279-304 Index
- pages missing from accounting: none — actionable + skipped = 312

## Entry kinds (S4)
| kind | count |
|---|---|
| rule | 236 |
| principle | 76 |
| figure | 71 |
| definition | 66 |
| warning | 42 |
| parameter | 42 |
| formula | 40 |
| process | 36 |
| checklist | 32 |
| example | 23 |
| condition | 15 |
| setup | 6 |
| table | 5 |
| analysis | 5 |
| exception | 3 |

(15 kinds; sum = 698. Computed by script over the `- [kind/area]` tags in chunk_1..3.md.)

## Doctrine areas (S5)
| area | count |
|---|---|
| analysis | 275 |
| entry | 87 |
| psychology | 85 |
| system_design | 62 |
| exit | 49 |
| risk | 42 |
| portfolio | 36 |
| sizing | 23 |
| microstructure | 20 |
| validation | 9 |
| backtest | 9 |
| setup | 1 |

(12 areas; sum = 698. Same computed tally.)

## Definitions
### Crowd & price consensus
- Every price is a momentary consensus of value of all participants; each tick is a deal; three groups (buyers, sellers, undecided) pressure both sides (p.50-51).
- The market is a huge crowd each trying to outsmart the others for their money; commission and slippage are barriers on entry and exit (p.52).
- Volume is symmetric: shares bought equal shares sold; moves reflect shifts in the intensity of greed and fear; fear is ≈3× stronger than greed (Kahneman), so short-covering rallies are sharp but short-lived (p.61-62).
- Market zoo: bulls profit from rises, bears from declines; hogs (greedy oversizing/overstaying) get slaughtered; sheep follow trends, tips, and gurus (p.49).
- "Technical analysis is for-profit social psychology" (p.61); price itself is the crowd's leader (Plummer, p.60); crowd behavior is primitive and repetitive, so strategies must be simple (p.59).
- Price shock = a major order without enough counterparty absorption; plants the seeds of reversal (p.63). Bullish divergence = price new low, oscillator shallower bottom; bearish = mirror (p.63; refined p.105).
- Businessman's risk = the predetermined maximum risked on any single trade (function of account size, method, pain tolerance) that cannot kill the account after several straight mistakes (p.43).
- Slippage = fill price vs order price; market orders guarantee fill not price, limit orders guarantee price not fill; bid-ask spread is razor-thin in liquid quiet markets, dozens of ticks after shocks (p.23, 25-26).

### Trend vs range modes
- Uptrend = higher highs and higher lows; downtrend = lower lows and lower highs; trading range = rallies stop near the same high, declines near the same low; markets spend most time in ranges (p.78-79).
- Mode tactics: trends → wider stops, smaller positions, follow strength; ranges → tight stops, bigger positions, buy weakness and sell strength; a trend forgives sloppy entries, a range does not (p.79, 82).
- Professionals give the benefit of the doubt to trading ranges — a crowd must get agitated to trend and does not stay excited long (p.80).
- Trend identification, four methods: highs/lows pattern; 20-30-bar EMA slope; MACD-Histogram new peaks; Directional system (ADX below 20 rallying above and crossing the upper Directional line) (p.81-82).

### Indicator groups
- Trend-following (MAs, MACD Lines, Directional, On-Balance Volume, A/D): best in trends, deteriorate in flats; coincident/lagging (p.91-92).
- Oscillators (MACD-Histogram, Force Index, Stochastic, Rate of Change, Momentum, RSI, Elder-ray, Williams %R): catch turns in flats, dangerous in trends; leading/coincident (p.91-92).
- Miscellaneous: mass-psychology intensity measures (p.92).
- All indicators derive from the same five data inputs (O/H/L/C/volume) — 10-50 of them add no depth; pick a few from different groups and combine (p.92). Triple Screen exists because trend-followers whipsaw in ranges and oscillators fail in trends (p.173).

## RULES — parametrized
### R1. THE 2% RULE — per-trade risk ceiling
- Absolute maximum risk per trade = 2% of account equity, inclusive of commissions and slippage. First statement p.44: $30,000 → max $600; $10,000 → max $200; may risk less, never more. Risk = (entry − stop) × size, not position value (p.221); restated as an equation p.82: entry-to-stop distance × position size must never exceed 2% of equity — pass up any trade that would.
- Pass-on condition: if a logical stop would put more than 2% at risk, skip the trade; small accounts use fewer shares, cheaper futures, or mini-contracts (p.44).
- Monthly recalibration: measure equity on the first day of each month — $100k → $2,000/trade; $105k → $2,100; $95k → $1,900 (p.222).
- 2% is a ceiling, not a target: professionals risk well below it (a hedge-fund manager trained himself from 0.5% toward 1%) (p.222).
- Scope: dedicated trading capital only (not savings/home/retirement); applied per account (stocks, futures, options separately) (p.222).
- Appears at p.44 (first), p.82 (equation), pp.221-225 (restatement, sizing, worked examples).

### R2. THE 6% RULE — monthly loss + open-risk limit
- Once losses taken this month plus risks in open trades reach 6% of equity as it stood at the beginning of the month, no new trades until month-end or until stops can be raised (p.226).
- Open risk = (entry − current stop) × size; a stop moved to breakeven makes open risk zero (p.226).
- Unblock paths: take profits on or close an open trade, or tighten some protective stops (without making them too tight); keep tracking candidates (p.227).
- Worked gating: $50k account, 2% per trade → 3 full positions before the cap; a breakeven stop frees risk for the next entry (stocks A-D walkthrough, p.227-228); 1% per trade → up to 6 positions; on large accounts Elder keeps 6% but tightens per-trade risk well under 1% (p.228).
- Pyramiding: add to a winner only after its stop is above breakeven; each addition is a separate trade with risk ≤2% and total account risk <6% (p.228).

### R3. Iron Triangle A÷B sizing
- A = maximum dollar risk for the planned trade (never more than 2% of equity); B = dollar distance from planned entry to stop; C = A ÷ B = maximum shares/contracts — trading fewer is always allowed, more never (p.223). Figure 50.1 diagrams the three steps (p.223).
- Futures pre-trade routine: write down planned entry, target, stop ("a trade without these three numbers is not a trade"); if C < 1 contract, no trade — you cannot afford the market (p.224).
- Size modulation as accounts grow: ~1/3 of maximum for regular trades, 2/3 for extra-strong trades, full maximum only for exceptional trades; tiny accounts typically trade the max (p.223).

### R4. Drawdown sizing ladder (2 up / 1 down)
- Be profitable during two units of time (weeks or months) to go up one step in risk size; lose money during one unit → drop down a step; designed for returning to trading after a drawdown without an upsurge of fear (p.230).
- Day-trading-firm protocol: 13 straight losing days → cut 500 → 100 shares until a week with more winning than losing days and overall profitability; then +100 shares per two consecutive profitable two-week periods; a single losing week drops one level — increase slowly, drop fast (p.229).

### R5. Triple Screen decision flow
- Timeframe pairs differ by a factor of ≈5 (month ≈ 4.5 weeks; week = 5 days; day ≈ 5-6 hours; 10-min → 2-min) (p.143, 173); intermediate = favorite chart; long-term ≈5× longer (strategy), short-term ≈5× shorter (entry tactics). Never glance at the intermediate chart before the long-term strategic decision (p.174).
- Weekly+daily matrix: weekly up + daily down → go long (buy via average EMA penetration or upside breakout); weekly down + daily up → go short (EMA penetration or downside breakout); weekly up + daily up and weekly down + daily down → stand aside (p.178).
- Average EMA penetration entry: measure pullback depths below the fast EMA over the past 4-6 weeks; projected EMA = today's EMA + (today's EMA − yesterday's EMA); buy order = projected EMA − average penetration; reverse for shorts (downtrends run about twice as fast); if unfilled, trail the order daily (p.178-179). Breakout arm: buy 1 tick above the previous day's high / short 1 tick below the latest bar's low under the matching weekly tide (p.177, 179).
- Day-trading set: 39-minute strategy chart + 8-minute execution chart (the 390-minute US session = 10 bars) (p.180); alternative 25/5-min pairs (p.174, 179).
- Targets belong on the long-term chart, stops on the intermediate; Triple Screen uses fairly tight stops — ride the tide or get out (p.180).

### R6. Impulse system color rules
- Impulse = inertia (fast-EMA slope) + power (MACD-H slope; only the last two bars matter, zero level irrelevant) (p.180-181).
- Green (EMA rising + MACD-H rising): shorting prohibited, buying/aside permitted; red (EMA falling + MACD-H falling): buying prohibited, shorting/aside permitted; blue (mixed slopes): nothing prohibited (p.181).
- It is a censorship system, not a signal generator — backtested as an automatic system it whipsaws in ranges (p.181); "never trade against the Impulse system" is an inviolate discretionary rule (p.168).
- Turn-catching: entry permitted only when the prohibitive color disappears from BOTH timeframes; shorter timeframes flip first (daily un-red → watch weekly; weekly red→blue permits the buy) (p.182).
- Exits: momentum style closes when either timeframe fades; swing style tolerates blue but never holds against the color — long + red = exit, short + green = cover; enter cautiously, exit fast (p.184).

### R7. MACD-H divergence zero-cross rule
- A true divergence requires the oscillator to cross its zero line between the two tops or bottoms — "If there is no crossover, there is no divergence" (p.105); the same requirement applies to 13-day Force Index divergences (p.135).
- Buy trigger: MACD-H ticks up from its second bottom while still below zero (no second centerline cross needed); sell trigger: ticks down from its second top while above zero (p.105).
- Quality gates: most tradable divergences span 20-40 bars between extremes, closer to 20 better (p.106); second top/bottom no more than half the height/depth of the first (p.107); if you need a ruler to see it, assume none (p.105).
- Aborted divergences bias the opposite trade (aborted bearish divergence → look to go long); "missing right shoulder" divergences are rare but very strong (p.106-107).

### R8. Force Index 2-day/13-day rules
- Force Index = Volume × (Close − previous Close); smooth with an EMA (p.130). 2-day EMA = entry tool; 13-day EMA = trend tool (p.131).
- Uptrend + 2-day FI turns negative → buy stop above that day's high; if unfilled, keep lowering to the latest bar's high; after fill, protective stop below latest minor low (p.131-132). Downtrend + positive → sell short below the latest bar's low, raise the order daily if unfilled; move stop to breakeven as early as possible (p.133).
- Pyramiding: add to longs each time the 2-day EMA turns negative in an uptrend, to shorts each positive flip in a downtrend (p.133).
- 2-day FI spike down to ≥5× its usual depth then recoil → rally expected within days; the up-spike mirror does not work (fear short-lived, greed persistent) (p.133).
- 13-day FI above centerline = bulls control; its divergences mark major turning points and require a zero cross between extremes; an envelope around 13-day FI catches reversals on weekly charts only (p.134-135).

### R9. ATR-channel thirds
- Plot channel sets around an EMA at 1, 2, and 3 ATRs — for entries, stops, and profit targets (ATR = 13-day True-Range average typical) (p.111).
- Normal pullbacks in an uptrend bottom out near −1 ATR (the bargain zone); place stops at least 1 ATR from entry — anything closer sits inside normal noise (p.111).
- Stair-step exits: sell one third at +1 ATR, one third at +2 ATR, the rest at +3 ATR above entry (p.112); trading outside 3 ATRs is unusual and followed by pullbacks (p.112, 187).

### R10. SafeZone stop rule (and stop anti-rules)
- Noise in an uptrend = the part of each day's range protruding below the previous day's low (downtrend mirror). Average Downside Penetration over a 10-20-day look-back; stop = that average × a factor of two or greater, away from the market; for shorts, Average Upside Penetration × coefficient (start at 3) added above bar highs (p.238).
- SafeZone is a framework, not a mechanical gadget — you choose the window and multiplier per market (p.238).
- Anti-rules: never place stops at obvious levels (crowd clustering creates stop-run targets) (p.239); avoid round numbers — buy at $80 → stop at $77.94, not $78 (p.240); Nic's stop sits beyond the second-lowest low / second-highest high (p.239, worked examples p.240); ATR stops at least 1 ATR (2 safer) from the bar extreme, usable as trailing stops with close-only activation (p.240-241).

### R11. Record-keeping triple (spreadsheet / tradebills / journal)
- Required trade-record fields: date and price of every entry and exit, slippage, commissions, stops and all stop adjustments, reasons for entering, exit objectives, maximum paper profit, maximum paper loss (p.44).
- Three components of discipline: (1) doing homework — pre-open spreadsheet (Elder's v3.7, 17 lines from Far East markets through currencies, bonds, Baltic Dry, NH-NL, VIX, S&P Impulse initials, expected candle, mode line; ~15 minutes) (p.252-254); (2) writing down trade plans — tradebills with strategy tag, Trade Apgar, entry/target/stop, size (p.256, 260); (3) executing plans and completing Trade Journal records — reason, grades, exit tactic, two-month follow-up chart + comment (p.261-262).
- Monthly ritual: review every trade closed two months prior with arrows on current charts and a written comment (p.264); equity-curve analytics slice by market, strategy, exit tactic, idea source (p.265).

### R12. Trade Apgar ≥7
- Five questions, each scored 0 (red) / 1 (yellow) / 2 (green), summed in under a minute; trade only ideas scoring ≥7 with not a single row rated zero; for any red, write the price at which it would flip favorable (p.257).
- Long-Apgar rows (false-breakout-with-divergence strategy): Weekly Impulse (red 0 / green 1 / blue-after-red 2), Daily Impulse (same), Daily price (above value 0 / in value zone 1 / below value 2), False breakout (none 0 / already happened 1 / on the verge 2), Perfection (neither timeframe 0 / one 1 / both 2) (p.258); short version mirrors it (p.259).
- Every system needs its own Apgar (an option writer rebuilt it with RSI/Stochastic rows); exactly five questions for speed (p.257).
- Companion daily self-test (5 items, 0/1/2): ≤4 = do not trade; 5-6 = very cautious; 7-8 = green; 9-10 = yellow again — everything perfect means any change is for the worse (p.255).

### Other parametrized rules (compact)
- EMA trading rules: rising EMA → buy dips near the MA, stop below latest minor low, raise to breakeven after a higher close; falling EMA → short rallies into it; flat EMA → no trend-following trades (p.95-96). Dual-EMA ratio ≈2:1 (22/11-day, 26/13-week); value zone = space between fast and slow EMA — buy low in the zone, short rallies into it (p.96-98).
- MACD Lines: 12-26-9; fast line crossing above Signal = buy (stop below minor low); below = short (stop above minor high) (p.100); beware over-optimizing personal variants (p.100).
- S/R Trading Rules: 1) tighten protective stops as the ridden trend approaches support/resistance (p.76); 2) S/R matters more on longer-term charts — weight the weekly over the daily (p.77); 3) fade false breakouts — a bar closing back inside congestion after a false downside breakout is a buy (stop near the false-breakout extreme), mirror for shorts (p.77).
- Channel rules: never buy above the upper channel line, never short below the lower channel line (p.186, as inviolate rule p.168); channels calibrated to contain ~95% of the past 100 bars (p.97, 185); Appel — sharp uptrend penetrating the UCL → expect a return to the MA (p.188); Stoller combo — channel-line touch + oscillator divergence = entry (p.188-189).
- Stochastic: raw %K over 5 days, %D = 3-day smoothing, slow variant smooths again; reference lines 20/80 via the 5% rule (readjust quarterly); hierarchy divergences > level vs lines > direction; do not buy overbought, do not short oversold; shape filter (narrow bottom = strong rally, take; deep wide = pass) (p.113-117).
- RSI = 100 − 100/(1+RS); shorter 7-9-day windows more visible; 5% rule lines (30/70; bull 40/80, bear 20/60); take daily signals only in the weekly trend's direction; avoid "shopping for indicators" (p.117-120).
- Volume: high = ≥25% above the past-two-weeks average, low = ≥25% below; today's volume > yesterday's → today's trend likely continues; four pointers (new high + volume high → retest; climax bottom retest on low volume = buy; shrinking volume in a trend = reversal ripe; dry counter-trend dip = reaction ending) (p.124-125).
- NH-NL gates: weekly NH-NL dropping below −4,000 then rallying back above = major buy (misfired once in decades — Oct-Nov 2008); above +2,500 confirms bull markets; 20-day NH-NL below −500 then back above = Spike-bounce short-term buy (p.155-156).
- Option writing: Triple Screen first, never write or hold through earnings; bearish → write calls, bullish → write puts, never in flat low-premium markets; strike beyond the market's likely reach; Delta not much above 0.10; writer's sweet spot 2-3 months to expiration; buy back at −50% (out by −80%); sweep 10% of writing profits into an untouchable insurance account (p.200-202).
- Tradebill gating: check earnings/dividend dates before planning; dollar risk can never exceed 2% of equity; A-target = entry + 30% of the daily channel height; reward/risk normally better than 2:1 (p.171, 234, 260).

## Worked numbers
- Commission drag: $20,000 account, 1 roundtrip/day, 4 days/week at $10 one-way = $4,000/year ≈ 20% of equity (vs Soros ~29% annual) (p.24).
- Minus-sum: $20 brokered Dow bet → winner +$17, loser −$23 (p.23-24).
- 2% sizing: $50,000 account → $1,000 max; $40 stock with $38 stop = $2/share → 500 shares (p.221).
- High-school project account: $40,000 at 1% risk = $400; Nokia $16 entry, $14.50 stop → $1.50/share → 250 shares (p.223).
- Futures Iron Triangle: e-mini short 1810, stop 1816 → 6 pts × $50 = $300 risk; $500 budget → 1 contract, $1,000 → 3 (p.223).
- Silver vs wheat verdicts: silver risk $0.815/oz × 5,000 = $4,075 > $1,000 cap → forbidden (1,000-oz mini at $815 passes); wheat 10¢/bu × 5,000 = $500 ≤ $1,000 → one contract (p.225).
- Gold average EMA penetration: $9.40 + $5.90 + $11.30 + $11.70 → avg $9.60 (p.178).
- DX worked example: +DI13 34 / −DI13 18 → 30.77 ≈ 31; ADX = 13-day EMA of DX (p.109).
- LULU trade: bought $72.02; sold thirds at $73.70 (+1 ATR), $76.63 (+2 ATR), bar mid-range (p.112).
- Channel heights then-current (daily/5-min): AAPL 55/2.5, AMZN 27/2.2, MON 7/0.6; A-grade = ≥30% of channel captured, C-grade ≈10% (p.149).
- Day-trading survival: 2000 Massachusetts records — only 16% of day-traders profitable after six months (p.149-150).
- VRSN swing short: 82¢ × 3,000 shares = $2,460 (p.234). EGO day-trade: bought $9.51, stop $9.37, target lowered $9.75 → $9.70; +19¢ × 2,000 = $380 (p.235).
- SLB template trade: 2,000 shares at $60.80, stop $59.12; scaled 1,000 at $66.55 and 1,000 at $67.00; ≈$6/share, $11,950 in five sessions (p.247).
- ADSK grading: buy grade 97%, sell grade 35%, trade grade 32% → A-trade despite <$400 profit (p.245). Nic's stops: KO $37.04 (1¢ below second-lowest low); ISRG $445.05 (p.240).
- Forex: >$4 trillion/day turnover; CFTC Jan 2010 findings — average retail forex victim loses ~$15,000; proposed leverage cap 10:1 (p.212-213).
- Cuffing: $1,000 target → move stop to breakeven at $300 open profit; protect 1/3 (at $600 lock $200) (p.242).

## Playbook candidates
Candidate status: [gate] = permission/filter rule for the pipeline; [entry] = signal/entry recipe; [exit] = exit/protection recipe. All are candidates pending our backtest — not adopted doctrine.
1. **EL-2pct-6pct-gates** [gate] — hard risk gates: per-trade risk ≤ 2% of equity incl. commissions+slippage; monthly (closed losses + open risk) ≤ 6% of month-start equity; recalibrate monthly; block new trades at 6% (p.44; p.82; p.221-228).
2. **EL-iron-triangle-sizing** [gate] — size = A÷B (risk budget ÷ per-share risk); refuse the trade if C < 1 unit; modulate 1/3–2/3–full by conviction (p.223-225).
3. **EL-triple-screen-WS-fade** [gate] — weekly tide (Impulse/MACD-H slope) gates direction; daily pullback provides the entry via average EMA penetration or breakout; same-direction timeframes = stand aside (p.172-180).
4. **EL-impulse-pullback** [gate] — Impulse colors as censorship: no longs under red on either timeframe, no shorts under green; buy pullbacks into the value zone when both timeframes are un-prohibited, timed by 2-day Force Index dips (p.168; p.181-184; p.131-133; p.176).
5. **EL-false-breakout-divergence** [entry] — Elder's favorite: false downside breakout + bullish divergence; enter intrabar on the first MACD-H uptick with price closing back above the level; stop near the false-breakout extreme (p.77-78; p.247).
6. **EL-kangaroo-tail** [entry] — single very tall bar (2-3× average) protruding from a tight weave = failed raid; trade the pattern completion, stop ≈ halfway through the tail; daily signals fizzle in days — evaluate against the campaign (p.83-85).
7. **EL-divergence-zero-cross** [gate] — no divergence signal unless the oscillator crossed zero between extremes; 20-40 bars apart; second extreme ≤ half the first; aborted divergences → reverse bias (p.105-107; p.135).
8. **EL-value-zone-entry** [entry] — in confirmed trends, buy low in the fast/slow EMA value zone rather than chasing; never buy above the UCL / short below the LCL (p.97-98; p.186; p.189).
9. **EL-safezone-stop** [exit] — stop beyond noise: avg penetration (10-20 bars) × ≥2 (longs), × ~3 (shorts, start); never at obvious/round levels (p.238-240).
10. **EL-nic-second-extreme-stop** [exit] — long stop below the second-lowest low, short stop above the second-highest high — exit before the clustered stop-run at the key extreme (p.239-240).
11. **EL-atr-trailing-stop** [exit] — stop ≥1 ATR (2 safer) from the bar extreme, trailed each bar, close-only activation; frees available risk as it tightens (p.240-241).
12. **EL-stairstep-3atr-exits** [exit] — sell thirds at +1/+2/+3 ATR around the EMA; beyond 3 ATR expect pullback (p.112).
13. **EL-cuffing-breakeven** [exit] — never let a decent open profit become a loss: breakeven stop at ~30% of target attained, then lock ~1/3 of paper profit; stops move only in trade direction (p.242-243).
14. **EL-trade-apgar** [gate] — 5-question 0/1/2 score; trade only ≥7 with no zero rows; per-system variants; companion daily self-test ≤4 = no trading (p.255; p.257-259).
15. **EL-nhnl-spike-bounce** [entry, market-level] — 20-day NH-NL below −500 then recrossing above = short-term buy; weekly below −4,000 then up = major buy; above +2,500 confirms bull regime (p.155-156; applied with 2-ATR trailing stop p.241).

## Open questions
- Step-back magnitude: p.83 says step back one order of magnitude (≈10×) for perspective, while the Triple Screen factor is ≈5× (p.143, 173) — reconcile which multiplier our implementation should use (possibly 10× for context, 5× for the operational pair).
- 2% definition nuance: p.44 counts commissions and slippage inside the 2% cap; p.221-223 computes risk as (entry − stop) × size — slippage must be added to B (per-unit risk) in the Iron Triangle; decide the convention.
- Day-trading timeframe pair: both 25/5-min (p.174, 179) and 39/8-min (p.180) are given — which is primary for our sessions?
- Impulse windows: momentum style "buy when both timeframes turn green" (p.182) vs the Trade Apgar scoring where blue-after-red = 2 and "green alone may be too late" (p.258) — entry-window definition needs pinning.
- NH-NL thresholds (−4,000 weekly / +2,500 weekly / −500 20-day) are calibrated to 2014 breadth counts; number of listed stocks has changed — recalibrate before use.
- Force Index envelope around the 13-day EMA works on weekly charts only (p.135) — asymmetry unexplained; treat as untested on dailies.
- needs_ocr pages (3, 10, 14, 18, 86, 278) — context says blank/decorative/photo; confirm no figure content was lost.

## Errata/anomalies
- p.240 stop slip: the round-number anti-rule example prints "stop at $25.22 (text prints $22.19 — likely OCR slip for $25.19)" for a $25.60 day-trade entry; $22.19 is inconsistent with the surrounding numbers — flagged, not silently corrected (p.240).
- p.86 garbled text layer ("f aei]" — 8 characters) with empty OCR twin, between Ch. 20 end and the Part Four divider — likely blank/decorative or a figure page; needs_ocr; any figure content there is not captured (p.86).
- p.278 photo/graphic page with garbled text layer, skipped as back matter — needs_ocr (p.278).
- pp.3, 10, 14, 18 have empty text layers and empty OCR twins — blank/decorative front-matter pages; needs_ocr (pp.3, 10, 14, 18).
- Tabular layouts (OI pairing p.136, seasons p.141, channel heights p.149, Triple Screen matrix p.178, Impulse colors p.181) arrived garbled in the text layer and were reconstructed from prose; the reconstruction is faithful to the surrounding text but the original table formatting is not preserved.

## Distilled notes location
Full per-page distilled notes (S4) + per-chunk closed-book recall audits (S8) are in docs/research/learned/_chunks/elder_new_trading/chunk_1..3.md. This file is the book-level summary + accounting. Playbook candidates: docs/research/learned/synthesis/elder_new_trading.md. Recall audit: docs/research/learned/audits/elder_new_trading.md.

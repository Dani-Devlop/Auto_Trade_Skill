# Learned: Trade Your Way to Financial Freedom (Van K. Tharp)

**book_id:** tharp_trade_your_way · **author:** Van K. Tharp · **source sha256:** `6ee3290e0548…` · **pages:** 181 pdf (2-up scan → ~343 book pages; cites are BOOK pages via calibrated mapping book p = 2×pdf−20 left / 2×pdf−19 right) · **distilled entries:** 661 · **figure notes:** 38 · **needs_ocr pages:** 10

## Honesty notes
- Own-language distillation; no long excerpts (verbatim <=12 words); raw scan never committed.
- 2-up scan: each pdf leaf carries two book pages; every cite below is a BOOK page from the calibrated mapping (verified against printed running heads in each chunk); allow ±1 book page near chapter openings.
- Chart/table-region OCR is imperfect: 10 needs_ocr pages flagged in the chunks; inline `(ocr?)` marks scan-garbled values — numbers are never asserted from illegible regions.
- Figure notes inferred from captions + surrounding text; no PNGs visually inspected (sub-agent sandbox).
- Per-page notes live in committed chunk files: docs/research/learned/_chunks/tharp_trade_your_way/ (chunk_1..3).
- 100% page accounting below (actionable + skipped = pages total); skipped pages listed with ranges + reasons.

## Coverage (S2/S3)
| chunk | pdf pages | book pages (calibrated) | actionable | entries | figures | needs_ocr |
|---|---|---|---|---|---|---|
| chunk_1 | 1-60 | front matter–101 | 59 | 198 | 10 | 4 |
| chunk_2 | 61-120 | 102-221 | 60 | 243 | 14 | 2 |
| chunk_3 | 121-181 | 222-343 | 57 | 220 | 14 | 4 |
| **total** | 1-181 | front matter–343 | **176** | **661** | **38** | **10** |

- actionable pages (176): 176 of 181 pdf
- skipped (5 range entries): pdf p.6 acknowledgments (authorship credits captured under pdf p.7); pdf pp.178-181 back-of-book index (book p.336-343)
- needs_ocr pages (10): pdf 56-58, 60 (seasonal/spread figures + calendar-spread rule), 79 (Table 6-1), 84 (Table 6-2), 121 (Table 8-2), 130 (Table 9-1 dollar cells), 157-158 (Tables 12-4 tail, 12-5)
- pages missing from accounting: none — actionable + skipped = pages total

## Entry kinds (S4)
| kind | count |
|---|---|
| principle | 128 |
| rule | 98 |
| warning | 71 |
| example | 68 |
| definition | 57 |
| setup | 39 |
| figure | 34 |
| analysis | 31 |
| checklist | 28 |
| table | 21 |
| process | 19 |
| parameter | 19 |
| formula | 18 |
| entry | 16 |
| condition | 8 |
| quote | 3 |
| tool | 1 |
| exit | 1 |
| idea | 1 |

(computed by tag scan over chunk_1..3.md; total = 661)

## Doctrine areas (S5)
| area | count |
|---|---|
| entry | 126 |
| exit | 87 |
| system_design | 80 |
| psychology | 80 |
| sizing | 78 |
| analysis | 66 |
| backtest | 56 |
| risk | 50 |
| portfolio | 25 |
| validation | 6 |
| microstructure | 6 |
| execution | 1 |

(computed by tag scan over chunk_1..3.md; total = 661)

## Definitions
- **Position sizing** (book p.12-13, 280-281): the part of the system answering "how much?" at every point of a trade; Tharp's rename of "money management" to escape that term's many meanings.
- **Low-risk idea** (book p.36-37; glossary p.330-331): a long-term positive expectancy traded at an equity-percentage risk level that survives the worst short-run case so the expectancy can be realized.
- **Expectancy** (book p.136-137): average money made per single-unit trade per dollar risked, over many trades.
- **R-multiple / initial risk** (book p.142-143, 234-235; glossary p.332-333): every trade expressed as a multiple of 1R, the initial loss defined by the initial stop; losses are negative R.
- **Reliability** (book p.130-131): the hit rate — % of trades that make money; the most over-weighted of the six keys.
- **Setup** (book p.160-161, 164-165): a condition that must occur before other action; a setup is ~10% or less of a system.
- **Stalking** (book p.198-199): shifting to a smaller timeframe to find the opportune entry — the cheetah hunts the weak animal, not the herd.
- **Disaster/protective stop** (book p.163, 234-235): the exit that tells you the concept is not working; sets max initial loss (1R) and benchmarks large-R profit plans.
- **MAE** (book p.238-239): maximum adverse excursion — worst intraday move against a position during the trade's life (Sweeney).
- **Opportunity** (book p.130-131, 274-275): how often the system lets you trade; a first-class variable, not a constant.
- **Judgmental heuristics** (book p.18-19): the deletions/distortions used to cope with information overload; their primary use is preserving the status quo.
- **Martingale / anti-martingale** (book p.284-285): sizing up after losses vs sizing up during winning streaks; all working equity-based sizing is anti-martingale.
- **Volatility breakout** (book p.210-211; glossary p.334-335): entry on a set ATR-multiple move off a reference price — prior close in the body text, today's open in the glossary (see Errata).
- **Hurdle rate** (book p.106-107): the minimum return a division head accepts to entertain a proposal — corporate friction that both blocks and creates arbitrage.
- **Trader vs investor** (book p.4-5): the trader is neutral (buys and sells short); the investor buys to hold longer.
- **Filter vs setup** (book p.178-179): a filter re-combines the same data (avoid); a setup built from different reliable data is useful.

## Rules & methods (parametrized)

### Expectancy machinery
- **Formula 6-1:** Expectancy = (PW × AW) − (PL × AL), probabilities × average win/loss (book p.138-139). Game 1 (60/40, 1R each side): (0.6×1)−(0.4×1) = 0.2 → 20¢ per dollar risked; at $2 risk/draw over 1,000 trials ≈ $400.
- **Formula 6-2 (additive):** sum PW×AW over winning classes, sum PL×AL over losing classes, subtract — handles any number of outcome classes (book p.138-139).
- **Bin-matrix method:** bin trades by the typical minimum loss (≈ the disaster-stop level = 1R; $100 or $500 bins), convert bins to probability × payoff, apply Formula 6-2 (book p.150-151, 158-159).
- **Seven-step expectancy checklist** (book p.158-159): (1) total profit ÷ number of trades; (2) strip position sizing — single units or 100-share blocks; (3) bin at $100/$500 sized by the smallest typical loss = 1R; (4) build the probability matrix; (5) expectancy via Formula 6-2; (6) gate: ≥100 trades AND >50¢ per dollar risked = a good long-term system (lower is fine given enough opportunity); (7) determine the opportunity you will actually get.
- Expectancy ≠ win rate: a 90%-accurate predictor can be negative — (0.9×$275) − (0.1×$2,700) = −$22.5 (book p.142-143).

### Entry validation (LeBeau/Lucas reliability test)
- Measure a signal's reliability (profitable %) after 1 hour, end of day, and 1/2/5/10/20 days, with the ONLY exit a timed close — no stops, no costs (book p.70-71).
- Random entry scores ~45-55%; the concept must deliver 55%+, especially in 1-5 day windows, or it is no better than chance (book p.70-71).
- Adding stops and costs drops an initial 60% to ~50-55%; also measure the false-positive rate (setup present, no good move) (book p.70-71).

### Setup conditions
- **NR (narrow-range) setup:** market in a trend (above/below an MA or high ADX) AND range of the last 5 days ≤ ~60% (presettable) of the 50-day range → then take the next chapter's entry signal; claimed +10-15¢ expectancy per dollar risked in long-term trend systems (book p.182-183). Inside-day + narrowest-of-X-days variant: breakout either direction (book p.182-183).
- **Failed-test (Turtle Soup):** fade 20-day breakout extremes; era-dependent — the Turtles themselves moved to 40-day (book p.172-173).
- **Climax/exhaustion reversal:** all three requirements — (1) market already at an extreme, (2) highly volatile environment (optional criterion: 5-day ATR = 2-3× the 50-day ATR), (3) a move in your desired direction as the entry; gap-climax variant: gap to an extreme without follow-through, close opposite, or a later gap-fill day (book p.176-177).
- **Retracement:** Wyckoff — "Don't buy on breakouts. Wait for the retracement test."; four advantages incl. the re-entry path after a stop-out (book p.178-179).
- **Open follow-through:** close at the range extreme → 70-80% probability of a same-direction extreme open; trending-day reversal variant; open probability ≠ close probability (book p.172-173).
- **Data-type rule:** setups from non-price data (time windows, price sequence, volume — TRIN >1.2 / <0.8 for 1-3 day trades, composite TICK, volatility, business fundamentals, management quality) beat filters, which are multiple views of the same data (book p.178-183).
- **Stock setup models:** CANSLIM letters are all setups and no entry/stop/sizing — C current quarterly EPS up ≥70% y/y (as scanned; verify in print), A ~24%+ 5-yr compounded EPS, N something new + new-high price, S <25M shares outstanding, L relative-strength leader rated >80, I some-but-not-too-much institutional ownership, M positive market direction (book p.184-187). Buffett's 9 setups: understandable business, consistent history, pricing power, honest management, rational capital allocation, non-conformist managers, high ROE at cost with little debt, owner earnings (net income + depreciation + depletion + amortization − capex − working capital), high margins (book p.186-189). Foolish Four: Dow's 2nd-5th highest yields, 40% to the 2nd yielder (book p.188-191, 308-309).
- **Futures setup models:** Kaufman efficiency ratio = net movement ÷ sum of daily |changes| over 10 days (1 = pure movement, 0 = noise); threshold use ≈0.6 (book p.190-193, 226-227). Gallacher: fundamentals yield only a bias (bullish/bearish/neutral), never precise setups (book p.192-193). Roberts 1-2-3: 9-month-to-1-year extreme, move away (2), pullback (3, not a new extreme), entry past point 2 — subjective, many false positives (book p.194-195, 228-229).

### Volatility breakout (recommended entry for prediction setups)
- Body-text form: an ATR multiple off the PRIOR CLOSE — worked example: ATR 3 × 0.8 = 2.4; yesterday closed 35 → buy-stop 37.4 / sell-stop 32.6 (book p.210-211).
- Ch1 pitch form: bracket today's price by 40% of yesterday's true range (range + any gap); upper = buy, lower = sell-short; the "80 percent chance of making money tomorrow" claim is hype over a real kernel (book p.2-3).
- Order-window form: 10-day ATR 4 × 1.5 = a 6-point signal from yesterday's close, taken inside the predicted date window (book p.124-125).
- Glossary states "a set multiple of ATR from today's open, e.g., 1.5×ATR" (book p.334-335) — reference-point inconsistency logged in Errata.
- Use: at minimum, never trade against a strong volatility breakout; partially uncorrelated with channel breakouts (book p.212-213).

### Stop types (ch9 taxonomy)
- Four selection criteria: assume entry ≈ chance and put the stop beyond noise; use a % of the MAE of all winners; tight stops only for high-R hunting; the stop must make sense for the entry concept (book p.236-237).
- **Noise-estimate stop:** 2.7-3.4 × the 10-day ATR — beyond daily noise, the good long-term default; same constants for trailing; weekly volatility: 0.7-2 × weekly range (book p.236-237, 257-258).
- **Dollar stops:** pre-committed loss, hard to reverse-engineer; sane only when ≈ the likely dollar MAE; a dollar stop is NOT position sizing (book p.243-245).
- **Percent retracement:** O'Neil — never let a stock go against you 7-8% OF THE STOCK PRICE, average loss 5-6%; Tharp's upgrade: MAE band per price tier (<$25 stocks rarely >$1 against good purchases; $100 stocks rarely >$2) plus abort on return to the breakout base or 3× daily volatility (book p.248-249).
- **Volatility stops:** ATR multiples — "volatility stops are among the best stops you could select" (book p.244-245); Kase dev-stop: ATR(30d) + 1-2 stdev(ATR) + 10-20% right-skew correction (book p.244-245).
- **Time stops:** exit after a fixed period without sufficient profit; backtest first (book p.246-247).
- **Channel/MA stops:** e.g., in on a 40-day high, out on a 10-day low — beyond noise but gives back profit; MA-crossover stops keep you always-in (book p.246-247).
- **Support/resistance:** predictable — markets stampede through obvious stop clusters; place at the extremes and ADD A CONSTANT BEYOND THE LEVEL (the nearest framing to a one-tick-beyond rule in the digest; no explicit one-tick rule appears) (book p.237, 246-247). Same idea: park a trailing stop a few ticks beyond the predicted low/high (book p.120-121).
- **Discretionary/psychological:** fine for skilled professionals; six life periods (divorce, death/hospitalization of a significant person, birth of a child, moving, burnout, euphoria) plus vacations/business trips → close ALL positions (book p.247-248).
- **MAE evidence (Table 9-1,** GBP 1985-92, channel breakout + 3×ATR stop): no winning trade's MAE exceeded 1.5×ATR; only 12.5% of winners exceeded 1×ATR; 66.7% of losers exceeded 1×ATR (almost half > 1.5×); mean losing-trade MAE = 1.44×ATR → good trades seldom go far against you; tight stops buy bigger R-multiple wins at the cost of reliability and transaction costs (book p.240-242).
- A stop does two things: sets max initial loss = 1R (typical realized loss ≈ 0.5R as stops trail; runaway markets can cost 2-3R) and benchmarks the plan for profits that are large multiples of R (book p.234-235).

### Exit rules (ch10)
- Four exit categories: (1) reduce initial risk, (2) maximize profits, (3) limit give-back, (4) psychological; categories overlap (book p.254-255).
- Best systems carry 3-4 exits, each simple, tested one at a time against your concept (book p.74-75, 264-265, 266-267).
- Trailing stops move only in your favor; raising stops often converts winners into smaller losses — test it and pair tight stops with a re-entry strategy (book p.256-257).
- **Profit-retracement stop:** after a 2-R milestone surrender only a fixed % of open profit — 30% at 2-R stepping to ~25% (3-R), 20% (4-R), possibly 5% (7-R); gold worked example: buy $400, 1-R stop $390, at $420 exit $414, at $440 (4-R) tighten to ≈$436 (book p.258-261).
- **Profit objectives:** predictive targets (e.g., Elliott) or historically-derived R targets — tighten ALL exits once the objective is reached (book p.259-260).
- **Large adverse volatility move:** exit when the market moves ~2× average daily volatility against you in one day (IBM: 200 sh @ $145, $1.50 daily vol → exit $142); it doubles as the volatility-breakout entry and cannot stand alone (book p.259-260).
- **Parabolic (Wilder):** accelerates toward price; add a separate early dollar stop and a re-entry technique (book p.262-263).
- **20-R design:** initial 1-R stop + a 20-R objective, no trailing; tolerate five straight stop-outs and $1,000+ open-profit retracements (book p.262-263).
- **Three-exit trend-following template** (untested, deliberately unoptimized): (1) 3×ATR initial stop trailed daily from the close; (2) exit on a 2× one-day adverse volatility move from yesterday's close; (3) once a 4-R profit exists tighten the trail from 3× to 1.6×ATR; only the exit nearest the price is active (book p.264-265).
- **Scaling out = "reverse position sizing":** entering 300 shares and selling 100 at breakeven, 100 at $500, keeping 100 for the big move guarantees the largest size on the largest losses; recompute past trades at full loss/full profit to price the damage (book p.264-265).
- System-specific exits: O'Neil takes 20% profits (= 2.5-R vs his stop); Buffett sells only on business deterioration (his 1998 silver ≈20% of world supply demands a planned exit); Foolish-Four re-ranks annually (halve if the #2 yielder falls to top-5, exit if out of the four); Kaufman takes profits at unsustainable ER (≈0.8); Gallacher closes (never reverses) on a 10-day channel against fundamentals; Roberts trails below consolidations (book p.266-269).

### Opportunity & cost factors (ch11)
- Profits = expectancy × opportunity = daily dollar volume; the highest-expectancy trader is not the richest (book p.274-275).
- Four cost types to manage: commissions, execution (bid-ask + a volatility premium when fill certainty drops; Trout logged slippage per broker and eventually bought his own brokerage), taxes (futures are marked to market — taxed on unrealized open profits), psychological (book p.275-279).
- Cost scaling: a $100/trade cost is a 10% hurdle on a $1,000 account but negligible on $1M (book p.132-133); $100 is trivial against $5,000/trade targets, fatal against $50 targets (book p.274-275).
- Opportunity-adjusted comparisons are valid only if you are fully invested when opportunities exist, exit on trigger, and redeploy cash (book p.156-157).

### POSITION SIZING MODELS 1-4 (ch12)
- Test bed behind all ch12 tables: 55-day channel breakout entry + 21-day trailing stop used for BOTH initial risk and profit exit (recalculated daily, moved only in your favor), $1M starting equity, 10 commodities, 1981-1991; only the sizing model varies (book p.286-287).
- **MODEL 1 — one unit per fixed $X:** trade one unit (100 shares / 1 contract) per $X of total equity, e.g., 1 contract per $50,000. When to use: never rejects a trade; works with limited funds. Critique: treats unequal investments alike (bond ≈ $112,000 vs corn ≈ $15,000 controlled → ~80/20 exposure); unit count grows only when equity doubles; always takes the trade (1 S&P contract risks $7,500 on a $15k account) — "basically no position sizing" for small accounts (book p.286-289, 299-300).
- **MODEL 2 — equal value units:** divide capital into 5-10 equal dollar units; buy that dollar amount of each investment (Table 12-3: $10,000 units → 100 sh @$100, 200 @$50, 500 @$20, 1,000 @$10, 1,428→1,400 @$7); futures variant caps total product value (e.g., $250,000 = 5 × $50,000 units). When to use: investors; makes leverage visible (5 × $50k on $50k = 5:1). Critique: slow unit growth, poor divisibility, unequal per-unit exposure (book p.290-292).
- **MODEL 3 — percent risk:** units = (equity × risk%) ÷ per-unit initial risk (entry minus worst-case stop); the first model that makes 1R mean the same thing in every market ($1M × 1% = $10,000 initial risk per position). When to use: long-term trend followers; grows large AND small accounts steadily. Critique: must reject too-risky trades; risk amount ≠ exposure (Gallacher: 3% risk can be 1 unit or 30 depending on stop distance; a stop is an instruction, not a guaranteed price) (book p.292-295, 310-311).
- **MODEL 4 — percent volatility:** units = (equity × vol%) ÷ per-unit volatility, where volatility = 10-day SMA of ATR (true range captures gaps: IBM prior close 139, today 141-143¼ → true range 4¼). When to use: tight-stop systems; excellent exposure control; rarely used, among the most sophisticated models. Critique: must reject too-risky trades; daily volatility is not actual risk (book p.296-299).
- **Guidelines:** other people's money → risk <1% per position; own money → <3% is fine, >3% = "gunslinger" and know the risk; halve the guidelines for stops narrower than the daily price range; reliability >50% AND reward:risk ≥3 → may risk more; $1M at 1% behaves like $100k at 10% → do not trade this system under ~$100k (book p.294-295).
- **Cross-model equivalence:** 5% RISK ≈ 1% VOLATILITY on the test system — the base quantity behind the percentage must be examined before picking percentages (book p.298).
- **Model-impact numbers:** Model 1 breaks at $20k/contract (Table 12-2); 0.1% risk yields 0.00% gain (Table 12-4); 2.5% volatility → 85.5% drawdown and 7.5% volatility → ruin (Table 12-6); identical Dow-30 signals produced 0.58% → 22.93% CAGR purely from sizing (book p.288, 293-294, 297-298, 300-303). Details under Worked numbers.

### Conclusion elements (ch13)
- The Holy Grail is internal: assume total responsibility; define objectives first; exits drive expectancy (book p.314).
- Six key elements of making money: reliability, reward-to-risk, trading cost, opportunity, equity size, position-sizing algorithm (book p.314-315).
- Data degrades through vendor chains; most software manufactures optimism by curve-fitting; testing itself is not exact (same platform differs live vs re-run) (book p.316-317).
- Portfolios of noncorrelated systems multiply opportunity, shrink drawdowns, and amplify the next giant winner (book p.318-319).
- Seven discipline steps: plan and test it; total responsibility; weakness diary; global disaster planning with rehearsed responses; daily self-analysis; morning rehearsal; evening debrief — "Did I follow my rules?" (book p.320-321).
- You trade your beliefs, not the markets; 50 interviewed traders had 50 methodologies — the common factor is low-risk ideas (book p.318-323).

## Worked numbers
- Formula 6-1, game 1: (0.6×1)−(0.4×1) = 0.2 → 20¢/$ risked (book p.138-139). Game 2: 36% winners, 1.6 − 0.82 = 0.78 → 78¢/$ (book p.140-141); opportunity-adjusted at $1/draw: 0.2×60 = $12.00/hr vs 0.78×12 = $9.36/hr (book p.142-143).
- Prediction trap: (0.9×$275) − (0.1×$2,700) = −$22.5 per trade (book p.142-143).
- Vince 40-PhD game (60% win, 100 trials): only 2/40 finished above $1,000; constant $10 bets ≈ $1,200; 20%-of-new-equity bets ≈ $7,490 average (book p.38-39); re-analysis: $100 bets → three losses → $700 → next $300 bet leaves $400 (need +150%); $250 from the start → need +300%; P(4 straight losses) = 0.0256 (book p.282-283).
- Snow-fight expectancy: 99 losses × $1 + one $500 win = +$401; minus $100 costs = $301 (book p.134-135).
- Figure 6-1 R-multiple: entry 2,511 (8/4/97), initial stop 3×ATR = 104 pts, exit 3,069 (9/29/97) → 558 ÷ 104 = 5.37R (book p.144-145).
- Marble game at constant 1.0% risk: 40.1% return over 60 trials, 12.3% peak-to-trough DD, losing streaks of 5/6/10; betting AGAINST the expectation wins 64% of trades yet loses 37% of equity (book p.146-147).
- Table 6-2 system: 103 trades, profit $54,147, loss $43,304, net $10,843, expectancy $143.71/trade via (0.417×$1,353.68) − (0.583×$721.73) (book p.148-149; counts garbled — see Errata).
- $500-bin matrix: positive 1.127 − negative 0.91 = 0.217 → 21.7¢/$ risked; the system's whole $10,843 profit is one $14,256 trade; eliminating one $3,221 loss ≈ +40% profit (book p.150-151).
- Fred (options, $150 = 1R): matrix expectancy 3.627 − 2.848 = 0.779; one 25-to-1 loss cancels the 25-to-1 win (book p.154-155). Ethel (stocks, $500 = 1R): 2.229 − 1.393 = 0.836; one $7,358 winner exceeds her $7,175 year (book p.156-157). Opportunity-adjusted: 78¢ × 54 = $42.12 vs 84¢ × 18 = $15.12 per year (book p.156-157).
- Random-entry study (Basso 1991, replicated): coin-flip entries always in 4 markets, 3×10-day-EMA-of-ATR trailing stop, 1% risk model, $100 slippage+commission → profitable in 80% of runs at 1 contract, 100% of runs with the 1% risk model, reliability 38% (book p.200-201).
- Channel breakout corn example: 20-day high 170.25 (Jan 12), retest 170 (Feb 6), entry 171.5 (Mar 6); 55-day-entry/13-day-exit testing suggests ~$1M optimal account (book p.206-207).
- Kaufman adaptive MA: SC = 2/(N+1) → 0.66667 (2-day) vs 0.06452 (30-day), difference 0.60215; scaled SC = (ER × 0.60215) + 0.06452, squared before applying; AMA(today) = AMA(yesterday) + SC² × (price − AMA(yesterday)) (book p.226-227).
- Four trader profiles (book p.271-274): #1 trend/R-hunter — 18% winners, avg win 23× avg loss, $3.32 → $2.90 per $1 after costs, ×0.05 trades/day = $0.145/day; #2 adaptive MA + 3×vol trail — avg loss 0.5-R, avg gain 2.4-R, 44% winners, $0.776 → $0.63, ×0.5 = $0.315/day; #3 high-probability — 0.7×ATR(5-day) breakout, 0.4×ATR stop, 0.6×ATR target hit ≥60%, $0.50 → $0.30, ×5 = $1.50/day; #4 market maker — $0.08 bid-ask on 90% of trades, $0.018 → $0.012, ×500 = $6.00/day.
- Stop arithmetic: corn $0.03 daily vol × 5,000 bu = $150 → 3× stop $450, expected loss ≈0.5R = $225 (book p.234-235); $48 stock, $1.50 stop → $150 risk per 100 sh; ride to $57.625 = ≈6-R before costs, ≈2.6-R after (book p.234-236).
- $2,000 (20-R) target fork: five $100 stop-outs + a win = $1,500 net (right 17% of the time); $600 stop → often never stopped, 3.33-R ≈ $1,900 net once, but three stop-outs = −$200 (book p.242-243).
- Recovery table (Table 12-1): 5%→5.3%, 10%→11.1%, 20%→25%, 25%→33%, 30%→42.9%, 50%→100%, 75%→300%, 90%→900% (book p.283).
- Table 12-2 (Model 1, 1 contract/$X): $100k → $5,034,538 / 18.20% / 36.66% DD; $50k → $19,309,155 / 32.30% / 61.04%; $30k → 38.00% / 80.52% DD; $20k → −$1,685,271 LOSS, 402 rejected trades, 112% DD (book p.288).
- Table 12-4 (Model 3, % risk): 0.10% → $5,327 / 0.00% gain / 1.36% DD; 1.00% → $1,107,906 / 7.20% / 13.20%; 2.50% → $5,621,132 / 19.20% / 29.10%; 5% → $31.6M / 38.30% / 46.70%; 7.5% → $116.5M / 55.70% / 62.20%; 10% → margin calls begin; 25% → best reward/risk (~1.0) with an 84% DD per the prose (tail rows garbled — Errata) (book p.293-294).
- Table 12-6 (Model 4, % volatility): 0.1% → $411,785 / 3.30% / 6.10% DD; 0.5% → $6,333,704 / 20.30% / 30.60%; 1.0% → $36,266,106 / 40.00% / 49.50%; 2.5% → $796.9M / 86.10% gain / 85.50% DD + 1 margin call; 5% → 75 margin calls / 92.50% DD; 7.5% → −$2,622,159 LOSS / 119.80% DD (book p.297-298).
- Sizing worked examples: Model 3 gold — $50k × 2.5% = $1,250 ÷ $1,000 (gold $380, exit $370) = 1 contract; corn same day — $250 risk → 5 contracts (book p.292-293). Model 4 gold — $50k × 2% = $1,000 ÷ $300 (gold $400, $3 range × 100 oz) = 3 contracts (book p.297). Model 3 stocks — IBM $141 exit $137 → 312 shares ≈ $44k (>80% of the account); $1 stop → 1,250 sh = $176,250, impossible even fully margined (book p.295).
- Athena Dow-30 study (45-day channel breakout + 3×volatility trail, 595 trades, 45.9% reliability, Jan 1992-Jun 1997): baseline 100 sh/signal $32,567 (0.58% CAGR, 0.75% DD); Model 1 $237,457 (5.75%, 7.13%); 3% equal leverage $231,121 (3.86%, 3.72%); 1% risk $1,840,493 (20.92%, 14.14%); 0.5% volatility $2,109,266 (22.93%, 16.61%) — identical signals, only sizing differs (book p.300-303).
- Footnotes: the random-entry futures study produced $382,853 → ~$640M on identical signals across sizing algorithms; Brinson/Singer/Beebower "asset allocation" (really position sizing) explained 91.5% of return variability across 82 pension plans over 10 years (book p.312-313).

## Playbook candidates
(candidate status — untested; cites are book pages)
1. **TY-EXPECTANCY-AUDIT** [book p.158-159]: seven-step bin-matrix audit before adopting any system; adopt only at ≥100 trades AND >50¢ per dollar risked, or lower expectancy justified by measured opportunity.
2. **TY-ENTRY-RELIABILITY-GATE** [book p.70-71]: new entry concepts must beat the 45-55% random baseline with 55%+ profitability at 1-5 day horizons, exits-only, plus a measured false-positive rate.
3. **TY-DOF-CAP** [book p.34-35]: hard cap of 4-5 degrees of freedom per system; no optimization without conceptual understanding; run war/currency/shock mental scenarios before trusting a concept.
4. **TY-VB-PREDICTION-ENTRY** [book p.210-211, 124-125]: prediction/time-window setups trigger only on a 0.8-1.5×ATR breakout off the prior close; never trade against a strong volatility breakout.
5. **TY-NR-COIL-SETUP** [book p.182-183]: require trend context + 5-day range ≤ ~60% of the 50-day range before breakout entries; inside-day narrowest-range variant for short-term trades.
6. **TY-NOISE-STOP** [book p.236-237, 240]: initial stop = 2.7-3.4 × 10-day ATR, validated against per-market MAE history before tightening.
7. **TY-EXIT-STACK** [book p.264-265]: default exit stack — 3×ATR stop trailed daily from the close + 2× one-day adverse-volatility exit + tighten to 1.6×ATR after 4-R; each exit simple, tested individually.
8. **TY-NO-SCALING-OUT** [book p.264-265]: scaling out is reverse position sizing — banned unless re-derived; price it by recomputing history at full loss/full profit.
9. **TY-SIZE-PCT-RISK** [book p.292-295]: Model 3 default — units = equity×risk% ÷ per-unit initial risk; <1% OPM / <3% own money; reject any position whose single-unit risk breaches the cap.
10. **TY-SIZE-PCT-VOL** [book p.296-298]: Model 4 for tight-stop systems — units = equity×vol% ÷ 10-day-ATR dollar exposure; default band 0.5-1.0% per position.
11. **TY-DD-CEILING** [book p.283-284]: pre-commit a ≤20-25% drawdown ceiling using the recovery table (25% DD needs +33% to heal); size so the worst realistic losing string stays inside it.
12. **TY-OPPORTUNITY-LEDGER** [book p.274-275, 142-143]: evaluate every system as expectancy × opportunity = daily dollar volume, net of all four costs (commissions, execution, taxes, psychological).
13. **TY-R-DISTRIBUTION-LOG** [book p.142-143, 234-235]: log every trade as an R-multiple of initial risk; drive exit design and sizing off the empirical R distribution.
14. **TY-LIFE-EVENT-FLAT** [book p.247-248]: force-flat protocol — close all positions during the six flagged life periods and any vacation/business trip.

## Open questions
- Volatility-breakout anchor: body text uses the prior close (book p.2-3, 124-125, 210-211) but the glossary says "from today's open" (book p.334-335) — resolve before implementing TY-VB.
- The 10 needs_ocr pages (pdf 56-58, 60, 79, 84, 121, 130, 157-158) hold figure/table cells (seasonal figures, Table 6-1 payoffs, Table 6-2 counts, Table 8-2 velocity cells, Table 9-1 dollar cells, Tables 12-4 tail/12-5) — re-verify against print before hard-coding.
- Table 12-4 25% row: prose claims an 84% drawdown; the S5 errata check records a 63.36% table cell — unresolved (see Errata).
- Chunk boundary: ch9 stop types start at pdf p.121 (chunk 3), though the task brief expected them in chunk 2; chunk-2 stop-adjacent items (3×ATR trails, predicted-low stop, disaster-stop promise) are cross-referenced.
- CANSLIM "C" threshold reads ≥70% y/y in the scan — worth print verification.
- Model choice for our own sizing doctrine: evidence favors Models 3/4; decide default risk% and whether to adopt Tharp's rejection rule for too-risky single positions.

## Errata (scan + text)
- **Table 6-2 (book p.148-149):** OCR'd split "60 winners (58.3%) / 43 losers (41.7%)" contradicts the averages ($54,147 ÷ $1,353.68 ≈ 40 winners; $43,304 ÷ $721.73 ≈ 60 losers) and the book's own 0.417/0.583 expectancy arithmetic — counts garbled in the scan; flagged needs_ocr.
- **Table 12-4 (book p.293-294):** prose states the 25%-risk row "requires tolerating an 84% drawdown" while the 25-35% table rows are garbled (needs_ocr); the audit-level check records the table's 25% DD cell as 63.36% — text/table mismatch unresolved pending print verification; carry 84% as a prose claim only.
- **Table 6-1 (book p.139):** payoff column OCR-corrupt; values reconstructed from the worked prose (black 1:1 loss, blue 2:1, red 3:1; green 1:1, white 5:1, yellow 10:1, clear 20:1 wins).
- **Calendar-spread rule (book p.98-99):** printed direction ("rate-rise → buy the nearby, sell the forward") is contradicted by the worked example's implied side; flagged (ocr?).
- **Oct-19-1987 S&P drop size (book p.32-33):** garbled in the scan; the near-infinite-variance conclusion survives the gap.
- **Basso capacity (book p.54-55):** printed "$2 to $2 billion" (ocr?).
- **Table 4-2 cell (book p.68-69):** one short-term-advantages cell partly garbled ((ocr?)).
- **Step 9 cattle example (book p.74-75):** the $10 winner "labeled a 12.5R multiple" fits an ~$0.80 stop — label (ocr?).
- **Table 12-5 (book p.296):** Rex Computer row partially garbled; printed total $1,911,950 does not reconcile with the legible rows — flagged needs_ocr.
- **Table 8-2 (book p.223) and Table 9-1 dollar cells (book p.240):** exact cell values garbled in both scan layers — needs_ocr.
- **Volatility-breakout anchor (book p.334-335 vs p.2-3/210-211):** glossary says today's open, body text says prior close — internal inconsistency, not OCR.
- **pdf p.74 footnote:** URL garbled (non-actionable).

## Distilled notes location
Full per-page distilled notes (S4) + per-chunk closed-book recall audits (S8) are in docs/research/learned/_chunks/tharp_trade_your_way/chunk_1..3.md (+ .json page maps). This file is the book-level summary + accounting. Playbook candidates with parametrized gates: docs/research/learned/synthesis/tharp_trade_your_way.md.

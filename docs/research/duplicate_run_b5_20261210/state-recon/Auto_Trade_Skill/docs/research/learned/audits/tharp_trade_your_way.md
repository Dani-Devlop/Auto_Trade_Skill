# Recall audit S8: tharp_trade_your_way

Book: *Trade Your Way to Financial Freedom* (Van K. Tharp, 2-up scan; book p = 2×pdf−20 left / 2×pdf−19 right). Method: per-chunk closed-book summaries (drafted from memory first, then diffed against the committed digest slices chunk_1..3.md and their .json page maps); sections below are the committed per-chunk audits.

### chunk_1.md
## Recall audit
- 14 closed-book summaries written FROM MEMORY first, one line each with recalled page cites:
1. (p.2-3) The ch1 hook is a volatility-breakout pitch: bracket today's price by 40% of yesterday's true range (range + any gap), buy at the upper value, short at the lower; the "80 percent chance of making money tomorrow" claim is hype over a real kernel — many would go broke on it.
2. (p.4-5) What the entry-only pitch omits: protecting capital, taking profits, how much to buy, which market it fits, and whether the assembled method fits you.
3. (p.10-11) Figure 1-1: experts rate trading success ≈60% psychology, 30% position sizing, 10% system development; Tharp calls it 100% psychology.
4. (p.12-13) Money management is renamed position sizing — the "how much?" decision throughout the trade; across ~50 trader interviews nothing was shared except the ability to find low-risk ideas.
5. (p.18-19) The conscious mind handles 7±2 chunks; indicators are distortions of the data, so people trade their beliefs about a distortion; Popper: progress comes from trying to fault theories.
6. (p.24-25) Signals should be judged by probability rate — Tharp knows one trader in 1,000 who does; Branscomb's rehearsed error routine caught a bad Canadian-dollar data feed in minutes, and he re-took the entry late rather than miss it.
7. (p.34-35) Degrees-of-freedom bias: an MA length is 1 DOF; hard cap 4-5 DOF (e.g., 2 indicators + 2 filters); the low-risk-idea definition (positive expectancy + survivable risk level) appears here.
8. (p.38-39) Gambler's fallacy includes Williams's claim that after 3-4 losers a big winner is "way in your favor"; Vince's 40-PhD game: only 2/40 ended above $1,000, constant $10 bets ≈ $1,200, 20%-of-equity betting averaged ≈ $7,490.
9. (p.40-41) Choice tests: ~80% take a sure $9,000 gain over a 95% shot at $10,000, and ~80% gamble on the loss side — the population structurally violates cut-losses-short and lets-profits-run.
10. (p.44-45) Sam's dialogue: $10,000 account, $15,000 car wanted in 3 months while risking only 10% — no method gives 15:1; "Three-to-one is usually a very good reward-to-risk ratio."
11. (p.52-53) Basso's risk parameters: 0.8-1.0% per trade for the fund, 1-1.5% on his own money, 2-3% "would push the envelope," partly because he can be in up to 20 markets at once.
12. (p.70-71) LeBeau/Lucas entry test: reliability measured 1 hour/EOD/1/2/5/10/20 days after signal; random ≈45-55%, concept must deliver 55%+ especially in 1-5 day windows; adding stops/costs drops a 60% signal to ~50-55%.
13. (p.74-75) Exits determine expectancy; best systems carry 3-4 exits; the live-cattle example takes three ~$0.75 stop-outs before a $10 winner (labeled 12.5R) for a $7.75 net at ~25% "right" — hence hunt 10R+ trades.
14. (p.84-85) Trend following can never miss a major move, but markets trend only ~15-25% of the time; S&P futures produced a once-in-a-hundred-years move within 5 years of their 1982 open — those tails are the harvest.
- Diff pass: re-opened chunk_1.md page sections and the JSON page map, checked every summary line and cite against the digest, and re-verified the calibration on the cited pdf leaves. 13 of 14 matched exactly (pitch numbers 40%/80% on p.2-3; Basso 0.8-1.0/1-1.5/2-3% on p.52-53; Vince 2/40, $7,490 on p.38-39; random baseline 45-55% on p.70-71 all reproduced). 1 correction: summary 12 was initially cited as "p.70" only; the LeBeau/Lucas test block spans both book pages of the leaf (pdf p.45) — cite widened to p.70-71.
- drift=0 after 1 correction over 14 summaries.

### chunk_2.md
## Recall audit
- 15 closed-book summaries written FROM MEMORY first, one line each with recalled page cites:
1. (p.103) Butterfly spread = two spreads sharing a month (long 1 Sep 96 / short 2 Dec 96 / long 1 Mar 97); backwardation = nearby above forward in shortages; Kelly's arbitrage returned 40-60%/yr 1987-early 1994 with one 2% losing month.
2. (p.112-113) Neural nets need at least one hidden layer for nonlinear problems, a nonlinear differentiable transfer function, and real market knowledge in input selection — garbage-in, garbage-out; fact sets split into mutually exclusive train/test subsets.
3. (p.118-119) VantagePoint runs 5 separate nets on a T-bond program consuming 9 related markets, predicting tomorrow's high/low, a neural index, the 5-day MA 2 days ahead, and the 10-day MA 4 days ahead.
4. (p.124-125) Prediction methods are tradable if reliability beats chance (55%); trade a predicted turn through a date window + confirmation, e.g., a volatility breakout: 10-day ATR 4 × 1.5 = a 6-point signal off yesterday's close.
5. (p.130-131) The six keys: reliability, relative size of profits/losses, cost per trade, opportunity, capital size, position sizing; variables 1-4 constitute expectancy, 5-6 money management.
6. (p.138-139) Formula 6-1: Expectancy = (PW × AW) − (PL × AL); game 1 (60/40 at 1R each) = 0.2 → 20¢ per dollar risked; Table 6-1's payoff column is OCR-corrupt and was reconstructed from the prose.
7. (p.140-141) Game 2: only 36% winners but 1.6 − 0.82 = 0.78 expectancy, nearly 4× game 1; risking 50% per draw means three straight losses leave you needing +700% to break even.
8. (p.142-143) Opportunity-adjusted comparison at $1/draw: 0.2 × 60 draws/hr = $12.00/hr vs 0.78 × 12 = $9.36/hr; the prediction trap: (0.9 × $275) − (0.1 × $2,700) = −$22.5.
9. (p.144-145) Figure 6-1: entry 2,511 on 8/4/97, initial stop 3×ATR = 104 points, exit 3,069 on 9/29/97 → 558 ÷ 104 = 5.37R; compute this multiple for every trade, winners and losers.
10. (p.146-147) Marble-game equity curves at constant 1.0% risk: 40.1% return over 60 trials, 12.3% drawdown, a 10-loss streak at trades 46-55; betting against the expectation wins 64% of trades yet loses 37% of equity.
11. (p.148-149) Table 6-2: 103 trades, net $10,843, expectancy $143.71/trade from (0.417 × $1,353.68) − (0.583 × $721.73); the OCR'd winner/loser counts contradict those averages — flagged anomaly.
12. (p.150-151) $500-bin matrix: positive 1.127 − negative 0.91 = 0.217 (21.7¢/$); the entire $10,843 profit is one $14,256 trade, and deleting one $3,221 loss would raise profit ~40%.
13. (p.172-173) Failed-test setups: Turtle Soup fades 20-day breakouts (the Turtles themselves moved to 40-day — era-dependent); open-follow-through: 70-80% probability of a same-direction extreme open, but open probability ≠ close probability.
14. (p.182-183) Filters re-combine the same data and are to be avoided; setups built from different data are useful; NR setup = trend + 5-day range ≤ ~60% of the 50-day range, claimed +10-15¢ per dollar risked; inside-day variant breaks either way.
15. (p.200-201) Basso's random-entry study (replicated by Tharp): coin-flip entries always in 4 markets, 3×10-day-EMA-of-ATR trailing stop, 1% risk model, $100 slippage+commission → profitable in 80% of runs at 1 contract, 100% with the 1% risk model, 38% reliability.
- Diff pass: re-opened all 60 page sections of chunk_2.md, checked each summary and cite, re-verified arithmetic (0.417×1353.68 − 0.583×721.73 = 143.71; 247.5 − 270 = −22.5; 558/104 = 5.37) and the header calibration. 13 of 15 matched exactly. 2 corrections: (a) summary 3 initially said "9 neural nets" — the digest states 5 separate nets with 9 related-market inputs (pdf p.69-70); wording corrected; (b) summary 8's prediction trap was initially drafted as "−$27" from misread percentages — recomputed from the digest's own factors as −$22.5, matching the committed value.
- Interpretation flags (not drift): the digest's "≈1-in-5" odds phrasing for three straight 50%-risk losses (p.140-141) is kept verbatim as scanned; Table 6-1 payoffs and Table 6-2 counts remain flagged needs_ocr.
- drift=0 after 2 corrections over 15 summaries.

### chunk_3.md
## Recall audit
- 16 closed-book summaries written FROM MEMORY first, one line each with recalled page cites:
1. (p.222-223) Table 8-2: 20-day velocity on 1995-96 corn turned positive 7 trading days before the 3/6/95 channel breakouts; an entry with only ~25% probability of a large-R trade can still print money.
2. (p.226-227) Kaufman adaptive MA: SC = 2/(N+1) gives 0.66667 fast vs 0.06452 slow (difference 0.60215); scaled SC = (ER × 0.60215) + 0.06452, squared before applying; AMA recursion = AMA(yesterday) + SC² × (price − AMA(yesterday)).
3. (p.234-235) A stop does two things: sets the maximum initial loss = 1R (corn: $0.03 daily vol × 5,000 bu × 3 = $450 stop; typical loss ≈0.5R = $225) and benchmarks plans for large-R profits.
4. (p.236-237) Beyond-noise stop: multiply the 10-day ATR by 2.7-3.4; support/resistance stops are predictable — markets stampede through obvious stop clusters, fill them, then resume.
5. (p.240) Table 9-1 (British pounds 1985-92, channel breakout + 3×ATR stop): no winner's MAE exceeded 1.5×ATR; 12.5% of winners exceeded 1×ATR; 66.7% of losers exceeded 1×ATR, mean losing MAE 1.44×ATR.
6. (p.242-243) On a $2,000 (20-R) target: five $100 stop-outs plus the win = $1,500 net (right 17% of the time); a $600 stop often never fires (3.33-R ≈ $1,900 net once) but three stop-outs = −$200 — stop width must fit objectives and temperament.
7. (p.244-245) Kase dev-stop: ATR(30d) + 1-2 stdev(ATR) + 10-20% right-skew correction; Tharp calls volatility stops "among the best stops you could select."
8. (p.247-248) Six periods predict disaster and demand closing all positions: divorce/separation, death or hospitalization of a significant person, birth of a child, moving, burnout, euphoria; add vacations and business trips.
9. (p.249) O'Neil's stop: never let a stock go against you more than 7-8% of the stock price (average loss 5-6%); Tharp's upgrades: MAE band per price tier, abort on return to the breakout base, or 3× daily volatility against you.
10. (p.258-260) Profit-retracement stop: from a 2-R milestone surrender only 30% of open profit, stepping to 25%/20%/5% at 3/4/7-R (Micron: buy $52, at $64 = 2-R allow $3.60); plus the 2× one-day adverse-volatility exit (IBM: 200 sh @ $145, exit $142).
11. (p.264-265) Three-exit trend template: 3×ATR initial stop trailed daily from the close; exit on a 2× one-day adverse move; tighten to 1.6×ATR once 4-R exists; scaling out is "reverse position sizing" — 300 shares sold 100/100/100 puts the largest size on the largest losses.
12. (p.271-274) Trader profiles: #1 18% winners, avg win 23× loss, $3.32 → $2.90 per $1 after costs, ×0.05 trades/day = $0.145/day; #4 market maker $0.018 → $0.012, ×500 = $6.00/day — opportunity, not expectancy rank, sets daily dollar volume.
13. (p.293-294) Table 12-4 percent risk: 0.1% → 0.00% gain/1.36% DD; 1% → 7.20%/13.20%; 5% → 46.70% DD; 7.5% → 62.20% DD; 10% → margin calls begin; the prose says the 25% row is best reward/risk (~1.0) with an 84% drawdown (tail rows garbled — needs_ocr).
14. (p.297-298) Table 12-6 percent volatility: 0.1% → 3.30% gain/6.10% DD; 1% → 40.00%/49.50%; 2.5% → 86.10% gain/85.50% DD + 1 margin call; 5% → 75 margin calls/92.50% DD; 7.5% → −$2.6M loss/119.80% DD; guidance 0.5-1% per position.
15. (p.300-303) Athena Dow-30 study: 45-day channel breakout + 3×volatility trail, 595 trades, 45.9% reliability; identical signals produced $32,567 (0.58% CAGR, fixed 100 shares) → $2,109,266 (22.93% CAGR, 0.5% volatility).
16. (p.310-313) Gallacher: risk tracks exposure — "risking $500 [on one contract] is a much less risky proposition" than two at $250 each; LEED sizing 1 unit per $40,000 of equity per $1,000 of daily range alone; footnote: identical random-entry signals yielded $382,853 → ~$640M across sizing algorithms, and Brinson/Singer/Beebower's "asset allocation" (really sizing) explained 91.5% of return variability.
- Diff pass: re-opened all 61 page/skip sections of chunk_3.md (incl. the four skipped index pages) plus the JSON page map; checked every number and cite, re-verified arithmetic (0.03 × 5,000 × 3 = 450; 2,000 − 5×100 = 1,500; 2,000/600 = 3.33R; 273/595 = 45.9%) and the calibration on cited leaves. 13 of 16 matched exactly. 3 corrections: (a) summary 5 initially said "3/24 winners exceeded 1.5×ATR" — the digest says no winner exceeded 1.5×ATR and 3/24 (12.5%) exceeded 1×ATR; percentages corrected; (b) summary 8 was initially cited as "p.247" only — the six-period block spans the leaf's two book pages (pdf 133-134), cite widened to p.247-248; (c) summary 4 was initially cited as "p.237-238" — the beyond-noise parameter sits on the pdf 128 leaf = book p.236-237 (the trailing-stop restatement is on p.257-258); cite corrected to p.236-237.
- Interpretation flags (not drift): Table 8-2 cell values and Table 9-1 per-trade dollar cells are needs_ocr; the Table 12-4 25% row carries the prose's 84% DD while the rows are garbled; the "one unit per $40,000 per $1,000 daily range" phrasing in summary 16 follows the digest's compressed table sentence (book p.312).
- drift=0 after 3 corrections over 16 summaries.

**Book-level audit result: 45 closed-book summaries total, drift=0 after 6 corrections (1 + 2 + 3 across chunks).**

# Learned: One Good Trade (Mike Bellafiore)

**book_id:** bellafiore_ogt · **author:** Mike Bellafiore · **source sha256:** `709fde666fdd…` · **pages:** 370 (pdf; cite pdf pages) · **distilled entries:** 423 (162+256+5) · **figure notes:** 8 · **needs_ocr pages:** 0

## Honesty notes
- Own-language distillation; no long excerpts (verbatim ≤12 words); raw PDF never committed.
- All page cites are PDF pages `[pdf p.N]`; printed folios are absent from the text layer (digital Wiley 2010; printed book page = pdf − 14 per chunk_2 header).
- Zero needs_ocr: complete digital English text layer; no garbled/empty pages.
- Chart-figure pages were rendered @150dpi and described from captions/context (no image inspection in this pass): pdf 65 (Fig 2.1), 101–102 (Figs 4.1–4.2), 120–122 (Figs 4.3–4.5), 124–125 (Figs 4.6–4.8). Decorative part-divider charts at pdf 177 and 263 were also rendered but those pages were skipped (divider/blank, no extractable text) and are NOT counted as figure notes.
- Figure notes (8, all chunk_1) cover 9 numbered figures: 2.1 and 4.1–4.8. Chunk_2 explicitly annotated no `[figure]` notes — every figure-bearing page in its range (e.g., 183, 189, 192–195, 216, 219, 224, 227, 230, 232, 246–247, 251, 253–254, 258, 295, 324–326, 332, 341, 343, 345) also carried extractable text.
- **Setups in this book are anecdotal** (war stories + if-then illustrations on 2007–2010 tape), not parametrized signals: no entry/exit parameter tables, thresholds are illustrative, and the book states if-then statements are personal per trader and re-adjusted weekly. All setup material is mapped `[process]`/`[gate]`/`[journal]`, never `[entry]`.
- Per-page notes live in committed chunk files: docs/research/learned/_chunks/bellafiore_ogt/ (chunk_1..3). 100% page accounting below.

## Coverage (S2/S3)
| chunk | pages | actionable | entries | figures | needs_ocr |
|---|---|---|---|---|---|
| chunk_1 | 1-175 | 161 | 162 | 8 | 0 |
| chunk_2 | 176-356 | 168 | 256 | 0 | 0 |
| chunk_3 | 357-370 | 1 | 5 | 0 | 0 |
| **total** | 1-370 | **330** | **423** | **8** | **0** |

- actionable pages (330): pp.9-11, 13-14, 17-43, 45-96, 99-175 (c1); 176, 179-205, 207-235, 237-262, 265-297, 299-317, 319-351 (c2); 370 (c3, jacket copy only)
- skipped (40 page count across 16 range entries):
  - chunk_1 (14): pp.1-8 front matter (title/copyright/TOC); p.12 blank; pp.15-16 Part I divider + blank; p.44 blank; pp.97-98 Part II divider + blank
  - chunk_2 (13): pp.177-178 Part III divider "Getting Technical" + blank; p.206 blank chapter divider; p.236 blank chapter divider; pp.263-264 Part IV divider "The Trader's Brain" + blank; p.298 blank chapter divider; p.348 blank chapter divider; p.352 blank chapter divider; pp.353-356 Bibliography (source citations only)
  - chunk_3 (13): pp.357-360 Bibliography (book pp.343-346); p.361 About the Author; p.362 blank; pp.363-369 Index (book-page references only)
- pages missing from accounting: none — actionable (330) + skipped (40) = 370
- chapter map (pdf pages): Preface 9-11 · Ch.1 These Guys Are Good 17-43 · Ch.2 One Good Trade 45-66 · Ch.3 A Good Fit 67-96 · Ch.4 Pyramid of Success 99-130 · Ch.5 Why Traders Fail 131-154 · Ch.6 Live to Play Another Day 155-176 · Ch.7 Stocks In Play 179-205 · Ch.8 Reading the Tape 207-235 · Ch.9 Maximizing Your Profits with Scoring 237-262 · Ch.10 Trader Education 265-297 · Ch.11 The Best Teacher 299-317 · Ch.12 Adapt to the Markets 319-351 · Ch.13/wrap 350-351 · Bibliography 353-360

## Entry kinds (S4)
| kind | c1 | c2 | c3 | total |
|---|---|---|---|---|
| principle (incl. c2 numbered rules 1-124, c3 jacket rules) | 36 | 124 | 5 | 165 |
| definition | 5 | 26 | 0 | 31 |
| parameter | 14 | 37 | 0 | 51 |
| example | 34 | 0 | 0 | 34 |
| setup (c2 playbook-candidates section) | 0 | 30 | 0 | 30 |
| gate | 23 | 0 | 0 | 23 |
| process | 22 | 0 | 0 | 22 |
| checklist | 0 | 13 | 0 | 13 |
| journal | 10 | 0 | 0 | 10 |
| figure | 8 | 0 | 0 | 8 |
| context | 6 | 0 | 0 | 6 |
| exercise | 3 | 0 | 0 | 3 |
| quote | 1 | 0 | 0 | 1 |
| mapping note (c2 doctrine-mapping bullets) | 0 | 4 | 0 | 4 |
| open question | 0 | 10 | 0 | 10 |
| recall anchor | 0 | 10 | 0 | 10 |
| coverage/accounting note | 0 | 2 | 0 | 2 |
| **total** | **162** | **256** | **5** | **423** |

Derivation: c1 counts script-tallied `- [kind/area]` bullet tags (kinds: context 6, definition 5, principle 36, process 22, parameter 14, example 34, exercise 3, gate 23, journal 10, figure 8, quote 1 — the one `[quote]` tag is used once but undeclared in the chunk legend, see Errata); c2 counts its sectioned items (definitions 26, rules 124, setups 30, checklists 13, parameters 37, mapping 4, open-questions 10, recall-anchors 10, coverage 2); c3 counts only its 5 jacket-copy rule restatements. Chunk-level conventions differ (c2 counts meta sections as entries, c3 does not) — kept as logged at S3.

## Doctrine areas (S5)
| area | c1 tags | c2 sections | c3 | total |
|---|---|---|---|---|
| setup (Stocks In Play / play selection) | 28 | 50 (20 stock-selection rules + 30 setup candidates) | 0 | 78 |
| psych (emotion/belief/failure modes) | 48 | 0 | 0 | 48 |
| training (hiring/coaching/education) | 29 | 41 (education/desk-process rules 55-95) | 0 | 70 |
| risk (loss/sizing/P&L scoring) | 26 | 24 (scoring rules 31-54) | 0 | 50 |
| reference (definitions + parameters) | 0 | 63 (26 definitions + 37 parameter notes) | 0 | 63 |
| process (desk process/discipline/adaptation) | 7 | 29 (adaptation rules 96-124) | 5 | 41 |
| gate (pre-trade/execution rules) | 4 | 13 (checklists) | 0 | 17 |
| review (journal/video/stats) | 16 | 0 | 0 | 16 |
| tape (reading the tape) | 3 | 10 (tape rules 21-30) | 0 | 13 |
| meta (mapping/open-questions/anchors/coverage) | 0 | 26 (4+10+10+2) | 0 | 26 |
| **total** | **162** | **256** | **5** | **423** |

Derivation: c1 = secondary tag tallies over `[kind/area]` bullets (script: psych 48, training 29, setup 28, risk 26, review 16, process 7, tape 3, gate 4, journal 1); c2 = rule-subsection/section assignment as listed; c3 jacket rules → process.

## Definitions (consolidated, page cites)
- **One Good Trade** — a trade judged on process, not results: sound fundamentals start-to-finish = One Good Trade regardless of P&L; a stop-out with sound reasoning still qualifies; money is the by-product [pdf p.45].
- **The seven fundamentals** — asked before every trade: 1 proper preparation, 2 hard work, 3 patience, 4 a detailed plan before every trade, 5 discipline, 6 communication, 7 replaying important trades [pdf pp.48-49].
- **Prop trading** — the firm is the client; no clients/product; "we eat what we kill"; firm speculates its own capital [pdf p.18].
- **Stocks In Play (SIP)** — any of: fresh news; up/down >3% before the Open; >1M shares volume; will move >3 points intraday; real order flow developing important intraday levels [pdf p.180].
- **Good intraday stock** — excellent risk/reward; moves predictably/frequently/catchably; "good prints" near tops/bottoms; exitable near intended price without slippage (JPM test: planned 29.85 exit vs real 29.50 = bad) [pdf pp.182, 184].
- **Reading the Tape** — predicting from bids, offers, prints whether a stock trades higher/lower from a price; patterns where you are right >70% of the time [pdf p.208].
- **Held bid** — 5–10× expected size taken on the bid that does not drop (5k normal → 50k print at same price) [pdf p.225; restated p.253]. **Held offer** — repeating prints at one offer price that will not lift [pdf p.214].
- **Important intraday level** — unusual volume done at/around one price (~250k shares for a SIP, not one print); long above if bids hold, short below if offer holds; expect a significant move away [pdf p.225].
- **Sweep key** — pays offer plus preset extra (e.g., .04 tries 30→30.04); sell version walks down the bid [pdf p.268].
- **Position sizing tiers** — "load the boat" (huge) / "large" / standard one lot / "just a taste"; developing traders range 100–3,000 shares [pdf p.269].
- **Scoring** — the skill of maximizing P&L (a "scorer" vs a "shooter") [pdf p.237].
- **Confirmation bias** — processing market information to fit preconceived opinion; being right instead of making money [pdf p.216].
- **Weak-hand short-term trader** — holds only while ticks in their favor; prey of anti-daytrader algos [pdf p.201].
- **Trades2Hold** — longer intraday holds for bigger moves (bear/bull flags, consolidations, longer-term S/R); exited only on a predefined Reason to Sell; intraday trend broken = exit [pdf pp.259, 347, 349].
- **3daytrades** — SMB's name for overnight positions in the Trades2Hold era [pdf p.347].
- **Buying power** — partner capital + prime-broker leverage [pdf p.186]. **Bankroll mechanics** — daily net P&L adjusts bankroll; monthly surplus = paycheck; losses must be recouped before next payout [pdf p.187].
- **Maximum intraday trading loss** — hard daily loss limit: half of median gross P&L when beginning; later half of last best day [pdf pp.238-239].
- **Fake breakout / fake breakdown** — algo push through a level that reverses; must be pre-planned (AIG 24.90/25.10; RIMM 82) [pdf pp.229, 306].
- **One-Trick Pony play** — stepping in front of big bids/offers; one play ≠ a playbook [pdf p.337].
- **Relative Strength Plays** — Asian-crisis-era style: buy stocks stronger than the market, high-beta NASDAQ only [pdf p.321].
- **AM Ideas Sheet** — internal doc: every trader submits his best idea before every Open; best picked for the 8:30 AM meeting [pdf pp.204-205].
- **Tradecasts / VRS** — screen-recorded video review sessions, three kinds by experience level [pdf pp.266, 281].
- **SMB Chop Tracker** — GMan-built stats tool: stocks you trade best, most profitable time of day, profit per trade, daily snapshot [pdf p.294, 33].
- **Mentally agile** — flip and trade opposite your bias when the tape says so [pdf pp.245, 248].
- **Tilt** — temporary emotional state producing decisions that manifest trading data below your ability [pdf pp.128-129].
- **DEMO** — desk sanction for unacceptable newbie errors; no greater prop-desk insult [pdf p.136].
- **Fade Trade** — fading panic-driven mispricings back to fair price; advanced-only with 80% win-rate requirement [pdf pp.157, 332-333].
- **Mush Trade** — Z$'s named setup: watch a big offer decrement, pay the offer, sell when it slows into the upmove; high-win-rate, little risk [pdf p.35].
- **Second Day Plays** — next-day continuation of a failed level (ADM: sold off from 45, could not break 43.90; dipped below next morning → immediate short) [pdf p.56].
- **VWAP context** — prop traders are NOT TRYING to beat VWAP (defined as the average intraday price); beating VWAP is trivially easy for them ("about as difficult as it is for LeBron to put up 30") — the contrast is with institutions filling client orders [pdf p.19] (S8 audit fix: previously mis-rendered as "do not beat VWAP").
- **CPT** — consistently profitable trader; roughly 10 hours of work daily for months, maybe years [pdf p.71].
- **Chiseling** — undercutting a desk-mate by a sixty-fourth (1.5625c); taboo [pdf p.334].
- **A long hold** — "five hours, not five years" [pdf p.226].

## Core doctrine (SMB process: One Good Trade framework, growth pipeline, risk principles, review cadence)
1. **Process over outcome.** Judge every trade on the seven fundamentals, never on P&L; banned results-talk ("cut too early", "I loaded up") is "your enemy" [pdf p.45]. A sale that followed the detailed exit plan was One Good Trade even if the stock ran further — re-enter immediately; "we do not make One Good Trade and then take a nap" [pdf p.46]. Desk chant: make One Good Trade, then another, then another; "The day does not end until the bell rings" [pdf pp.50, 115, 128, 277] (S8 audit fix: 274-275 carried mentorship/Steve-prep, not this mantra). New traders evaluate execution, not P&L — a series of One Good Trades can be a negative day, but a month-long series is unlikely to be down [pdf p.52].
2. **Play selection: "you are only as good as the stocks that you trade"** [pdf pp.179-184]. Trade SIPs for capital efficiency, better risk/reward, cleaner moves vs "dopey" algos; one SIP is enough; SIP ⇒ ~95% chance of making money that day (Steve); 19/22 traders positive the day RIMM was highlighted [pdf pp.181, 188-189, 193]. Hard data gate: no trade without average volume, daily range, technical levels, short interest, fresh news [pdf p.54].
3. **Tape first.** Reading the Tape is the first skill; charts lag, tape leads; chart-only traders did not become successful intraday traders; enter chart setups where the tape confirms (BBT 26.50) [pdf pp.205, 208, 210, 232-235].
4. **Growth pipeline.** Recruit for fit (resumes → essay test → 3 interview rounds → recruiting matrix) → 5-week training, 10 hrs/day (prints first, simulator, lectures, videos) → Day 26 live with 100-share lots → tier ladder ($500→$750→$1k→$1,500→$2k days, downside half each) → if-then statements per play, mentor- and Floor-Manager-approved before live size → deliberate size increases only in best setups [pdf pp.19-20, 36-37, 69-89, 94, 136, 147, 167-168, 255] (S8 audit fix: added p.94 = simulator/setup-videos/written-lectures/audio training components; pp.167-168 = Day One "prints first" curriculum).
5. **Risk principles.** Max intraday loss set before anything else = half of median gross P&L (later half of last best day) [pdf p.238]; tier ladder with downside half of target gains; never lose more than half of median intraday gains [pdf pp.36-37]; time-of-day sizing (Open max, Midday 11 AM–3 PM minimum, Close medium) [pdf pp.239-240]; firm give-back cap — lose >30% of Open profits ⇒ tier cut next Open; individual Midday cap 25% [pdf pp.286-287, 294]; no doubling down (85% win / 15% "smoked" math) [pdf pp.122-123, 118-119]; sizing must survive exit-liquidity check ("what's my downside?" first; 1×5 R/R must hold at 5,000 shares) [pdf p.243]; averaging down ends careers [pdf p.340].
6. **Review cadence.** Pre-Bell prep routine + AM meeting (ideas sheet, levels, alerts, 12:30 PM Midday meeting) [pdf pp.53-54, 204-205]; mentor reviews every trainee's trades after every Close [pdf p.135]; twice-weekly trader video presentations with a Word doc mapping the seven fundamentals [pdf pp.47-48]; record screens and review like film (Tradecasts daily desk tape; two weekend review Saturdays/month) [pdf pp.77, 266, 270]; split-page journal (left = what does NOT work, right = what works) [pdf pp.116-117]; JToma Review — post-Close tick-by-tick mental replay [pdf pp.41, 64]; Chop Tracker stats; measure each setup's win rate ("if you made this trade one thousand times, how many would profit?") [pdf pp.293-294]; 10-experience ledger to compress one trading day into 10 (journal → desk discussion → mental replay → own video → group video → visualization → simulator) [pdf pp.111-114].
7. **Adaptation canon.** Market regime selects plays (uptrend → support/pullbacks; fall-2008 → momentum shorts; range → fades); the basic-play canon: Support Plays, Breakout Trades, Consolidation Trades, Range Plays, Momentum Trades, Trades2Hold [pdf pp.103-104, 126]; plays die (new-low short 2008 → spike-entry variant 2009) — hold patterns loosely, find new ones; career sequence RS swing → dot-com momentum → 2001 bounces → fading+SIP (17/20 positive days) → pullbacks → short-side momentum → oil/gas → GS $115 pivot → ETF scalps → Trades2Hold + 3daytrades [pdf pp.321-347, 349]; "It's called trading!" [pdf p.349].
8. **Belief + psychology.** CPTs are profitable 80–90% of trading days, so rips are baseline events, not identity events [pdf p.114]; belief cannot be taught but is required to survive a net-negative first three months [pdf pp.161-162]; discipline is a person-level trait, not a switch (Mad Max) [pdf pp.61-63]; focus standard — Steve misses not one tick across 10 stocks [pdf p.128].

## Setups mentioned (anecdotal — name + context + why NOT parametrized signals)
All entries below are narrative/anecdotal: each is a war story with illustrative levels from specific 2007–2010 sessions, no parameter tables (no entry trigger definitions, stop formulas, or target functions that could be coded directly), and the book explicitly makes if-then statements personal per trader and re-adjusts them weekly for the current market [pdf pp.254-255]. Therefore: treat as `[process]`/`[gate]`/`[journal]` material for G2 setup-quality scoring vocabulary and pre-trade gates — never `[entry]` signals.

| # | setup | context | cite |
|---|---|---|---|
| 1 | SIP daily selection | screen fresh news / ±3% premarket / >1M volume / ≥3pt range / real order flow; hedge-fund-pitch interest test | [pdf pp.180, 204] |
| 2 | Previous-day SIP continuation | yesterday's In Play stock stays In Play; trade it up to 3 days | [pdf p.204] |
| 3 | Important-level breakout/breakdown (tape) | ~250k shares at a price; long above if bids hold / short below if offer holds; multi-hour hold | [pdf p.225] |
| 4 | Held-bid long / held-offer short with trend | bread-and-butter tape pattern | [pdf pp.225, 253] |
| 5 | Load-the-boat-at-inflection | AIG >41.50 held (prev-day +5pts, gap up); AIG >25.75 with bids stepping up; stop just below inflection, target 29 | [pdf pp.191, 229-230] |
| 6 | Held-offer gap-down short → seller-lift flip | AAPL Jobs halt: shorts 78/77/76.50, flip long at seller lift → 80.25 | [pdf pp.213-215] |
| 7 | Buy-the-New-Low trap (avoidance) | never buy below significant support; institutions whack programs below broken levels (FNM/LEH/FRE; GS/MER/BAC/AIG) | [pdf pp.200-201, 221-222] |
| 8 | Momentum-on-the-Open (V-pattern) | strong close, first ticks up, first tested bid holds, no nearby resistance, SPY confirms, bids step up and hold → ~3 pts in <15 min | [pdf pp.295-296] |
| 9 | Fake-breakout subset trading (RIMM 82) | short in pieces near 82; add ~82.17 if it runs; whack bids if 82.25 fails; cover if 82.25 holds | [pdf p.306] |
| 10 | Failed-breakdown flip (RIMM 58.31/58.20) | short below prior-day level; significant buying + held bid below → flip to core long; scale 60, 62.75, exit 64 | [pdf pp.226-228] |
| 11 | Catalyst loading | held bid in uptrend or huge print (V 4mm at 58.93) → follow immediate tick direction, add | [pdf p.253] |
| 12 | S/R if-then tree ("the 30 bid") | full decision tree: test-and-hold / drop-and-rebid / decrement contingencies at 29.90–30.10 | [pdf pp.256-257] |
| 13 | Gap-up over round resistance, 3 lots (AMGN 60.50) | load at break; sell lots that fail confirmation; hold last lot until Reason to Sell | [pdf pp.258-259] |
| 14 | Chart setup + tape entry (BBT) | take the chart signal, enter where tape confirms (26.50 held bid, not 26.80) | [pdf p.232] |
| 15 | Support defense (USO 32) | don't hit the first bid-drop of major support; exit only if offer holds below level or trigger bid (31.95) drops | [pdf p.231] |
| 16 | Double-side level trade (RMBS 17.80) | evidence list decides hold-vs-fade; bid holds 17.80 → long; holds higher → longer | [pdf pp.246-247] |
| 17 | Amen Corner inflection (WFC 18.25) | easy short below / long above; flip on tape character change | [pdf p.250] |
| 18 | Twitter-idea scalp-to-swing flip (AAPL 138) | short <138 / cover 138.15; bid holds 138.10 → long; hold 2,000 into Close toward 139.13 | [pdf pp.249-250] |
| 19 | MOS 48 support → 47.95 held-bid re-entry | exit on bid drop; re-enter on held bid just below level | [pdf pp.253-254] |
| 20 | Market bounce off SPY 88.50 | 5-question plan; taste-buy candidates; add strongest after SPY holds higher; exit below level | [pdf p.325] |
| 21 | Single-stock bounce (ROH) | stabilized 50→54 leg = 60–70% win rate, ≥5/1 R/R; never buy the knife | [pdf pp.325-326] |
| 22 | Fade trade (advanced only) | ≥2 moves/2σ from "correct temporary price", 80% concluded win rate, 5/1 R/R, thousands of reps; TGT 33.75 rejected | [pdf pp.332-333] |
| 23 | Buying into Pullbacks (JToma guidelines) | leaders only; low-volume pullback to support/MA (14/20/50/200-day); high-volume advance; exit immediately when wrong | [pdf pp.339-340] |
| 24 | Short-side momentum on broken financials | CFC/MBI/ABK: watch for bounce; sellers hold offers stepping lower → short while intraday momentum down | [pdf pp.341-342] |
| 25 | Buffett-level pivot (GS $115) | long above / short below Buffett's warrant level with intraday trend confirmation; exit when momentum slows | [pdf pp.344-345] |
| 26 | ETF scalps (FAS/FAZ/SKF/SRS/SDS) | leveraged ETFs are "their own animals"; scalp when they carry the best patterns | [pdf pp.346-347] |
| 27 | Trades2Hold family | bear/bull flags, consolidations, longer-term S/R; build position, trade around it; optional overnight 3daytrades | [pdf p.347] |
| 28 | One play, three subsets (STI/MCD/V, 6/4/2009) | same support/resistance play in three difficulty grades: STI 16 hold (anyone), MCD 60 drop-and-rebid (some), V 70 dropout buy (few) — each with own if-thens | [pdf pp.123-125] |
| 29 | Mush Trade (Z$) | big offer decrements → pay the offer → sell when it slows into the upmove; high win rate, little risk | [pdf p.35] |
| 30 | Obsolete-play graveyard | High Bid Join, high-bid ARCA, MSCO high-bid YHOO, pre-Hybrid front-running — do not build a career on dead plays | [pdf p.337] |

Why not parametrized (summary): (a) levels and thresholds are session-specific illustrations, not recurring quantitative edges; (b) the book's own gate is process compliance (seven fundamentals + approved if-then statements), not signal parameters; (c) statements are personal per trader and re-adjusted weekly, so no fixed parameter set exists in the source [pdf pp.254-255].

## Checklists (itemized)
1. **The seven fundamentals (per-trade, ask before every trade)** [pdf pp.48-49]: proper preparation · hard work · patience · detailed plan before every trade · discipline · communication · replaying important trades.
2. **Pre-Bell checklist** [pdf pp.53-54]: read briefing.com before bed; note after-hours vs premarket prices; arrive early (most prop traders by 7:30 AM, 8:00 AM latest); reread briefing.com; pick the best two stocks of the day for your style; compile stats (daily volume, technical levels, intraday range, short interest — Stock Data Sheet); set alerts on near-miss stocks; build an if-then road map per stock; ask whether easier stocks exist; listen to the morning meeting; review index cards; visualize a great day; hydrate/breathe; review after-Close charts of top gainers/losers + alert basket.
3. **Desk no-trade data gate** [pdf p.54]: no trade without knowing average volume, daily range, important technical levels, short interest, fresh news.
4. **Rapid-fire tape questions (before trading any stock)** [pdf p.55]: who is buying/selling? what levels matter? stronger/weaker than market and sector? where is volume done? how much volume moves price? what is the spread? how fast does it move? how is the Specialist treating orders? any big prints? is it trading a pattern?
5. **SIP screen (daily pre-Open)** [pdf pp.180, 204-205]: fresh news (margins/sales/market share)? ±3% premarket? projected >1M shares? expected ≥3pt intraday range? near important S/R? hedge-fund-pitch interest test? data pulled (volume, short interest, S/R, range); news checked on ALL ±3% premarket stocks; ~a dozen candidates narrowed to 1–2.
6. **AM meeting protocol** [pdf pp.204-205]: every trader submits best idea (AM Ideas Sheet); Steve picks best; 8:30 AM meeting — owner presents volume/levels/news/premarket; midday news shared immediately; alerts on key S/R; 12:30 PM Midday meeting for into-the-Close SIPs.
7. **Midday rule set (11 AM–3 PM)** [pdf p.240]: raise intensity; lowest tier size of day; wait for great entries; take profits quickly; do not double down; tightest loss limits of day; remember small orders move stocks; tempting-looking stocks are traps; gather Close information (calendar, peer ideas, mark S/R, set alerts).
8. **If-then statements per S/R setup ("the 30 bid" exemplar, ≥10 variants per setup)** [pdf pp.253-257]: bid tested on heavy volume and holds → long; holds → Trade2Hold, identify the buyer; slows + thick offer near → sell; bids step up and hold higher → add; ton of volume on bid → no sale until Reason to Sell; 30 drops → sell (heavy volume → consider flip); above 30 long / below 30 short; decrement/rebid contingencies (29.90/29.93/29.97–29.99/30.01–30.10); R/R must be 5×1 before paying up. No live trading of a play until statements are submitted and approved by a mentor and the Floor Manager; re-adjusted weekly [pdf p.255].
9. **V-on-the-Open momentum conditions** [pdf pp.295-296]: strong into yesterday's Close; first ticks up; first tested bid holds; next resistance "miles" away; Tier-1 name; SPY confirms; strong post-earnings tape; bids step up AND hold all the way.
10. **JToma pullback guidelines** [pdf pp.339-340]: trending market; know leading sectors; buy market/sector leaders (GS, AAPL, FCX, TGT); pullback to support on LOWER volume; support = past resistance / price-action levels / 14-20-50-200-day simple MAs; advance on volume — low-volume pullback, high-volume advance; when wrong, exit immediately — no averaging down.
11. **Market-bounce 5-question plan (SPY 88.50)** [pdf p.325]: will the bounce start above the level and what is the trigger? any selling that should pause the play? which stocks (IBM, GS, RIMM, AAPL, FCX, WFC — pick best-for-you)? how to short down to the level? what if the level breaks? Then: taste-buy near the level, add strongest after SPY holds higher, exit below 88.50.
12. **RMBS level-hold evidence list** [pdf p.247]: more selling on the offer approaching; double intraday top; longer-term chart resistance; buyers hesitant just below; news not strong enough to violate on first test.
13. **Fade-rejection checklist (TGT exemplar)** [pdf p.333]: win rate too low (~40%)? R/R poor (1.23 risk vs 40c reward)? top unidentifiable? stock <2 standard deviations/2 moves from correct temporary price? no history of watching or intraday feel? still trending? peer just rallied? no distribution on tape? → if any: do not fade.
14. **Video review focus (Tradecasts)** [pdf p.266]: trend compliance; over-aggression spots; risk/reward quality per trade; challenge reasoning (why long/short, tier size, add points); note peers trading the same setups.
15. **New-trader judging frame** [pdf p.276]: no P&L-based judgments; evaluate if-then work, trigger speed, small-gain capture vs small-loss bleed, setup selection, daily improvement.
16. **Coach quality list** [pdf pp.301-302, 304-305] (S8 audit fix: the Made-to-Stick parenthetical words are pp.304-305): obsessed with teaching better; motivated; communicates clearly (simple/unexpected/concrete/credible/emotional/storied); respects the trader's style; patient; knows when to get tough; unselfish; sets firm values; believes in the student.
17. **Slump protocol** [pdf pp.259-261]: make only best trades for a week; goal = just be positive; lower tier size; cut any oversized position in half; list best plays; visualize a positive day; confidence returns after the second positive day.
18. **Underperformance protocol** [pdf p.261]: more experience, see more markets, adjust, back to basics — best-trades list only, small size, stay in SIPs.
19. **Emotion-control protocols** [pdf pp.128-129, 145]: three days logging every trigger in the journal, then review; quiet-area visualization reliving the trigger trade and exposing its logic, repeated daily ~15 minutes; exit-rehearsal visualization — see the stock trade against you and see yourself hitting the bids.
20. **Prop-firm value recap (Dapper Don)** [pdf p.297]: right stocks, landmine avoidance, market-change adjustments, deeper pockets, shared ideas, desk learning, video review, statistics, rule enforcement, motivation, professionalism.

## Parameters / Numbers
- **SIP thresholds**: ±3% premarket; >1M shares volume; ≥3pt expected intraday range [pdf p.180]. Hard vetoes: no enormous-short-interest stocks; no <600k daily volume [pdf p.185]. Novice-banned tickers: BIDU, GOOG, POT, CME [pdf p.183].
- **Edge template**: win rate ≥60%, downside 1 / upside 5 (5c risk/25c reward; 20c/$1) [pdf pp.182, 137, 293]; tape-read pattern accuracy >70% [pdf p.208]; fade requirement 80% win rate + ≥2 moves/2σ extension [pdf p.333].
- **Max loss**: 50% of median gross P&L to start; 50% of last best day later; platform-enforced (example $1,000 median → $500 limit) [pdf p.238].
- **Tier ladder**: $500/day (downside $250) → $750 ($375) → $1k ($500) → $1,500 ($750) → $2,000 ($1k); prove each tier before advancing; never lose more than half of median intraday gains [pdf pp.36-37].
- **Day-quality benchmarks**: gross-positive 17/20 days/month (GMan/Bella); $700/day × 17 = $11,900; 3 red days × $500 = $10,400 net; 3–4 excellent months per year [pdf pp.241-242, 260]; professionals positive 80–90% of days, GMan >95% (17/20 minimum; ~500+ consecutive positive days for Z$) [pdf pp.192, 161, 34-35].
- **Give-back caps**: firm rule 30% of Open profits (violation ⇒ tier cut next Open; carries over missed days); individual Midday cap 25% [pdf pp.286-287, 294].
- **Time windows**: Open ≈ 1 hour (most size); Midday 11 AM–3 PM (worst — lowest size, tightest stops); Close tier above Midday below Open [pdf pp.239-240].
- **Sizing**: developing range 100–3,000 shares; novice cap ≤10k shares/day written, 100-share starts [pdf pp.269, 106, 136]; size increase incremental (Franchise +100% attempt; never 1k → 5k without steps; AAPL 2,000→7,500 = 3.5×) [pdf pp.243-244]; 800 shares on a 70%-win-rate 1×5 beats 2,400 on a 50%-win-rate 1×1 [pdf pp.269-270].
- **Execution math**: 1c saved × 2M shares/month = $20k/month; G's 3 trades cost $170 from sweeping; sweep key preset .04 [pdf pp.268-269, 59].
- **Tape thresholds**: held bid = 5–10× expected size (5k normal → 50k print); important level ≈ quarter-million shares at one price [pdf p.225].
- **Buying power/economics**: new trader ~$100k; good intraday trader $800k; superstar >$1M [pdf p.186]; $3k day on $10k bank/$100k BP = 30%/3% [pdf p.187]; payout change cut transaction costs ~10%; retail margin cap 4-to-1 [pdf pp.284-285]; starter losses $25k+ normal (two traders −$50k; Leech −$70k incl. insurance); loss limits saved one trader $40k in two months [pdf pp.285-288]; Elder warning: fees >$8 per thousand shares + split = struggling style [pdf p.95]; early era: traders kept 10–30% of P&L, needed ~$250k, borrowed at 12%, commissions up to 600% higher than 2010 [pdf p.40].
- **Desk stats**: 19/22 traders positive the highlighted RIMM day [pdf p.193]; 7 straight April-2009 days with a new In Play stock, worst day +$3k [pdf p.194]; FAZ same-day P&L spread across 13 traders +2500.21 → −117 [pdf pp.80-81]; Steve once #8 producer at $235k/month [pdf p.208]; prop firms = 50–70% of daily US equity volume; ~100–300 firms [pdf p.17, 370].
- **Training**: 5-week program, 10 hours/day [pdf p.314]; live on Day 26 [pdf pp.19-20]; three trainee classes/year (Jan/Jun/Sep); ~10% of resumes get the essay test [pdf p.74]; 13 essay questions [pdf p.75]; learning curve: most consistent before end of month three at better desks, average 6–8 months, some a year+ [pdf p.146]; 10x Equals X effort ladder (10x→x→2x→3x early; later 9x→5x, 8x→6x, 7x→7x) [pdf pp.314-315]; teaching stats: only ~20% handle put-downs without damage; 4 positive comments offset 1 negative [pdf p.310]; GMan tape curriculum 15+ lectures, 30+ videos [pdf p.212]; Steve prepares 2 hours nightly before AM prep [pdf p.274]; desk-size ambition 150 traders; 1-in-50 chance a successful trader is also a good teacher [pdf p.304] (S8 audit fix: was p.303 — the sentence sits on p.304).
- **Named levels (illustrative, session-specific)**: AIG 41.50/42.25 res, 40 sup, 38m avg volume, 20% short of float, 139,753,792 session volume [pdf p.65]; AIG 24.90–25.10 fake range, 25.30 breakout, 25.75 load, stop below 75c, target 29 [pdf pp.229-230]; RIMM 58.50/58.31/58.20, 60, 62.75, exit 64 [pdf pp.226-228]; QCOM earnings resistance 42.60/43 [pdf p.194]; AAPL Jobs: halt at 85.33 (−2.38), re-open ~78 (−7pts), shorts 78/77/76.50, long to 80.25 [pdf pp.213-215]; SYNA gap −19%, 28.50 level → 26 [pdf pp.215, 218]; AMZN 88.80 AH fail, covers at 87.40/86 held bids, HFT dead zone 86.60 [pdf pp.216-218, 223]; FSLR 187 seller → 185.25 → 180 in ~60s → 166, re-entry +5 pts [pdf pp.219-220]; USO 32 support, 31.95 trigger, 32.50 resistance, R/R >5×1 to 94c [pdf p.231]; BBT entry 26.50 [pdf p.232]; V 4mm print 58.93 [pdf p.253]; MOS 48/47.95 [pdf pp.253-254]; AMGN 60.50 3-lot [pdf pp.258-259]; OSK 18.80 shakeout 18.67, re-buy >19, +$2k − $250 [pdf pp.251-252]; SPY 88.50/88.93 bounce [pdf p.325]; GS $115 pivot, low 47.41 [pdf pp.344-345]; QDEL 10 level, 800 shares, stop 9.98, reached 10.40 [pdf p.289]; EKA ramp $700 → $1k → $1,200 → $1,400 → $1,600 → $1,900 → $4k → "one day $5k" [pdf pp.276-277].
- **Era/market numbers**: crisis recap — Fed to 1% then 0–0.25%; $700B bailout; WaMu largest bank failure [pdf p.102-103]; spread history quarters → eighths → teenies 6.25c → thirty-seconds 3.125c → sixty-fourths 1.5625c → pennies 2001 (~3c spreads); INTC 50c spread × 2k = ~$1,000 → ~$60; penny-era costs +7%/trade (GAO) [pdf pp.334-335]; Hybrid: specialist order-holding (~1 min) ended; 2004 specialist SEC settlement $250M; Q1 2007 = 82% of NYSE volume automatic vs 19% pre-Hybrid [pdf pp.335-336]; 2001 Fed days: Jan 3 −50bp, 8,000 BRCM, >$100k <1 hour, NASDAQ +14% intraday; Apr 18 −50bp, NASDAQ +8.1%; 11 Fed cuts in 2001 [pdf pp.324-325]; dot-com era: ≥3k-share starts, $9k spread-loss risk, good day $10–25k, −$18k KTEL, +$75k EBAY/YHOO day, ~18 months of five-figure days [pdf pp.322-323]; oil $50 (Jan 2007) → $147.11 intraday high (July 2008) [pdf pp.342-343]; ETF multipliers FAS 3×/FAZ 3×/SKF 2×/SRS 2×/SDS 2× [pdf p.346]; Amaranth: $2B gain → $6.6B loss in weeks; fund $10B → ~$4.5B AUM; gas $15 → below $4 [pdf pp.119-120]; SNDK gapped near 54, closed near LOD ~46.50, session volume 10,036,477,952 (Nov 2005–Jan 2006 daily) [pdf pp.121-122]; GS 9/18/08 volume 105,309,056; 1/14/09 volume 17,783,700; STI 18,233,300; MCD 9,418,800; V 12,946,700 (all 6/4/2009 unless noted) [pdf pp.101-102, 123-125].
- **Career/personal**: author negative $36k eight months in (first 6 months −$36k); CMRC −$36k; gave back ~$75k in 2001 pre-summer; JToma lost >$200k of $250k+ then down to last $50k [pdf pp.105, 152, 173, 327, 262, 40, 156]; save discipline ≤$3k/month personal budget [pdf p.334]; Steve's bounce days +$100k ×2, others +$400k, without bottom-ticking [pdf p.322].

## Gate/Journal/Risk mappings (rule → component; G2 setup-quality scoring + pre-trade discipline gate emphasis)
House mapping (our interpretation — the book describes desk process, not software components):

- **gate-engine / pre-trade discipline gate** (primary emphasis): the seven-fundamentals check before every trade [pdf pp.48-49]; desk no-trade data gate (volume/range/levels/short interest/news) [pdf p.54]; two-second plan test (if you cannot state the plan in two seconds, do not take the trade) [pdf p.59]; SIP qualification gate (news/±3%/1M shares/3pt range/order flow) [pdf p.180]; hard vetoes (enormous short interest, <600k volume) [pdf p.185]; novice banned tickers [pdf p.183]; entry allowed only in ≥60%-win-rate 1×5 setups [pdf pp.182, 293]; fade gate = 80% win rate + 2σ/2-move extension + watching history [pdf p.333]; load-up gate = tape confirmation at the inflection (bids step up and hold) with stop just below [pdf pp.191, 229-230]; no buying below significant support [pdf pp.200, 221-222]; HFT-dead-zone stand-aside (AMZN 86.60 — wait for trend) [pdf p.223]; no size outside best setups ("Double Aces Only") [pdf pp.257-258]; no live trading of a play until written if-then statements are mentor- and Floor-Manager-approved [pdf p.255]; no trade without knowing your exit first (exit strategy comes first, covers both directions) [pdf p.59]; late arrival ⇒ no Open (demo until 11 AM) [pdf p.287]; fighting-the-trend risk-monitor call-outs and forced exits [pdf p.267].
- **G2 setup-quality scoring inputs** (house grading of setups A/B/C — the book uses difficulty language, not letter grades): SIP screen pass/fail criteria [pdf pp.180, 204-205]; per-setup win-rate measurement ("one thousand trades" question) [pdf p.293]; 1×5 R/R standard [pdf pp.182, 137]; size-capacity check (does the setup support the extra size? 1×5 must survive 5,000 shares) [pdf p.243]; subset difficulty grades — "any trader can make the STI trade; some the MCD trade; few the V trade" — i.e., natural A/B/C tiering of the same play [pdf pp.123-125]; Chop Tracker per-stock/per-time-of-day stats [pdf p.294]; obsolete-play graveyard as a D-grade/excluded list [pdf p.337].
- **journal**: split-page journal (works / does-not-work) [pdf pp.116-117]; JToma Review questions (added size? sold too early? catalyst? risk assumed?) [pdf pp.41, 64]; mentoring document per trainee [pdf p.135]; twice-weekly One Good Trade video presentation with fundamentals doc [pdf pp.47-48]; Tradecasts/VRS cadence (daily desk tape; two weekend sessions/month; never skip) [pdf pp.266, 270-271, 281-282]; AM Ideas Sheet [pdf pp.204-205]; if-then statements written per setup + weekly revision + mentor review [pdf p.255]; levels journaled during halts (AAPL) [pdf p.213]; Chop Tracker daily snapshot [pdf p.294]; post-Close public call-out of missed Trades2Hold until disgust sets in [pdf p.312]; end-of-month style-drift review [pdf pp.195, 198]; Sunday written progress reviews [pdf p.310]; three-day trigger log for emotion coaching [pdf pp.128-129].
- **risk-manager**: max intraday loss = ½ median gross P&L → ½ last best day, platform-enforced before anything else [pdf p.238]; tier ladder with downside = half of tier target [pdf pp.36-37]; Midday give-back caps (30% firm / 25% individual) with next-Open tier penalty, carrying over skipped days [pdf pp.286-287, 294]; time-of-day tier sizing [pdf pp.239-240]; sizing subordinated to exit liquidity and the untouched 1×5 [pdf p.243]; stopped-out traders sit and watch all day (no revenge trading; levels gathered for tomorrow) [pdf pp.287-288]; doubling-down prohibition (85/15 math; fine-attached desk offenses: adding after a stop breach, failing to hit predetermined exits, trading unprepared, ignoring contradicting price action) [pdf pp.122-123, 118-119]; averaging-down prohibition [pdf p.340]; novice share caps (≤10k/day written; 100-share starts; one stock only) [pdf pp.106, 136, 171-172]; heavy-shorted-name avoidance (TZOO 62% short interest squeeze killed Trent) [pdf pp.134-135]; save/budget discipline ≤$3k/month [pdf p.334]; "one mistake can ruin a month; one missed 5k-share print can ruin a week" — 48 trading weeks/year [pdf p.272].
- **onboarding**: Reading the Tape = first skill taught [pdf p.205]; 5-week mapped training (10 hrs/day) → Day 26 live [pdf pp.210, 314, 19-20]; staged live introduction (week 1 S/R levels only, week 2 breakouts, week 3 momentum, week 4 consolidation — one trade type at a time) [pdf p.147]; limit orders, no trailing stops ("both hands on the wheel") [pdf p.210]; no fading until established [pdf p.332]; demo as sanction for missed exits/unacceptable errors [pdf pp.136, 145]; judge trainees on process not P&L [pdf p.276]; belief-building with concrete day targets (EKA $1,500 → $5k) [pdf pp.276-277]; simulator pattern practice (Secret Project X) before live trading [pdf pp.296-297]; style discovery via desk archetypes exposure [pdf pp.282-284]; mentor = best teacher, not best trader [pdf pp.299-301]; firing protocol: explain deficiency → chance to correct → defined expectations → leave [pdf pp.165-166].

## Open questions
1. "Reason to Sell"/exit-system full rule set referenced as predefined but never enumerated in the book [pdf pp.217, 259].
2. Trades2Hold entry criteria (bear/bull flag specifics, consolidation definitions) named but not mechanized [pdf p.347].
3. SMB Chop Tracker full field list beyond stocks/time-of-day/profit-per-trade unknown [pdf p.294].
4. Exact share-count sizing ladder by trader tenure only implied (100 → 3,000; tier ladder in dollar terms), not tabulated [pdf pp.269, 36-37].
5. "3daytrades" overnight risk limits unspecified [pdf p.347].
6. Whether the 30% Midday give-back cap measures gross Open profit or net Open P&L is not stated [pdf p.286].
7. Recruiting-matrix characteristics and weights never enumerated (only "numerical values to style-fit characteristics") [pdf p.85].
8. Seven-fundamentals origin story says Coach K's "Next Play" inspired the desk mantra — no independent verification needed; fundamentals themselves fully restated [pdf pp.48-49] (resolves chunk_2 open question #2).
9. "ADR nuance" in the TM trade example is not defined in the source [pdf pp.112-113].
10. Whether desk-level win-rate stats (e.g., per-setup ≥60%) were tracked per trader or per desk is not specified [pdf p.293].

## Errata/anomalies
- Garbled source sentence flagged `[garbled]`: "The first time USO traded up toward 30c, it slowed and I sold half" [pdf p.231] — context implies 32.30; not silently fixed.
- Figure 8.3 (pdf p.224) duplicates Figure 8.1 (pdf p.216) — same AMZN chart reprinted, no new data.
- Printed book folios absent from the PDF text layer; all cites are pdf pages; printed = pdf − 14 (e.g., pdf 180 = printed 166).
- Chunk_1 used one tag kind (`[quote]`, GMan size quote, pdf p.31) not declared in its own legend — counted in the 162.
- Part-divider pages 177 and 263 carry decorative chart images (rendered @150dpi at S2) but no extractable text → skipped; not counted as figure notes (figure notes = 8, covering Figs 2.1, 4.1–4.8).
- Task-fact figure mapping "(Figs 4.1-4.5) @ 124-125" conflicts with chunk annotations, which place Figs 4.1–4.2 at 101–102, 4.3 at 120, 4.4–4.5 at 121–122, and Figs 4.6–4.8 at 124–125; chunk annotations treated as authoritative per mandate ("count what chunks annotate").
- Entry-accounting asymmetry between chunks (c2 includes mapping/open-question/anchor/coverage notes in its 256; c3 counts only its 5 jacket rules) — preserved as logged; see Entry kinds footnote.
- Chunk_2 header states "all 181 pdf pages read note-by-note" while listing 13 skipped pages — meaning all pages were examined for accounting; only 168 carried note-worthy content.
- Back-cover/jacket copy (pdf p.370) restates core principles as marketing text — treated as confirmation, not new rules (c3's 5 entries).

## Distilled notes location
- Per-page notes (committed): docs/research/learned/_chunks/bellafiore_ogt/ (chunk_1.md pp.1-175, chunk_2.md pp.176-356, chunk_3.md pp.357-370)
- Audit: docs/research/learned/audits/bellafiore_ogt.md
- Synthesis: docs/research/learned/synthesis/bellafiore_ogt.md

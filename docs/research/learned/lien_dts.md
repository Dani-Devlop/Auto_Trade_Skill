# Learned: Day Trading and Swing Trading the Currency Market (Kathy Lien)

**book_id:** lien_dts · **author:** Kathy Lien · **source sha256:** `ef81cef64b7e…` · **pages:** 292 (pdf) · **distilled entries:** 800 · **figure notes:** 97 (96 figure-tagged entries; chunk-stat figure counts are 28/48/14/4/3 — chunk_2's 48 includes 2 table-tagged boards, chunk_3b1 logs Figure 31.2 on both p.267 and p.268) · **needs_ocr:** 9 pages (2, 3, 7, 8, 12, 74, 114, 200, 291 — image-only chart pages or covers; OCR empty by nature)

Page convention: all cites below are pdf pages (1-292), matching the committed chunk files.

## Honesty notes
- Own-language distillation; no long excerpts (verbatim <=12 words); raw PDF never committed.
- Cites are pdf pages; per-page notes with full detail live in the committed chunk files.
- The book is a 2015 third edition of practitioner research: most "backtests" are annotated chart case studies (single examples, not statistical tables). The only claimed performance stat is a qualitative "very high success rate" for the 20-day breakout (p.149); every numeric reaction figure (NFP pips, session ranges, correlations, QE moves) is the author's own study at a stated date and is preserved as reported, not validated.
- Numerous printed arithmetic inconsistencies exist in-source (stop/target math that disagrees with the stated entry prices, direction wording, garbled digits). Recorded numbers are never silently replaced; each flag is listed under Errata/anomalies and in the entry.
- Garbled OCR cells in tables (session pip ranges, correlation table, yield-spread table) are marked in-source; they were not reconstructed.
- Per-page notes live in committed chunk files: docs/research/learned/_chunks/lien_dts/ (chunk_1, chunk_2, chunk_3a, chunk_3b1, chunk_3b2).

## Coverage (S2/S3)
| chunk | pages | actionable | entries | figures | needs_ocr (chunk-flagged garbled/rotated) |
|---|---|---|---|---|---|
| chunk_1 | 1-98 | 86 | 188 | 28 | 8 (24, 43, 54, 66, 80, 86, 89, 91) |
| chunk_2 | 99-196 | 70 | 235 | 48 | 26 (+3 partial: 121, 127, 196) |
| chunk_3a | 197-244 | 45 | 224 | 14 | 4 (200, 212, 216, 226) |
| chunk_3b1 | 245-268 | 21 | 86 | 4 | 3 (251, 259, 267) |
| chunk_3b2 | 269-292 | 14 | 67 | 3 | 1 (275) |
| **total** | 1-292 | **236** | **800** | **97** | 42 (+3 partial) |

- actionable pages (236): chunk_1 86 (11, 13-73, 75-98); chunk_2 70 (99-103, 105-108, 113, 115, 117, 120-121, 124-127, 129-133, 135, 137-141, 143-144, 147, 149-158, 162-163, 165-176, 178-184, 189, 191-196); chunk_3a 45 (197-199, 201-215, 217-225, 227-244); chunk_3b1 21 (245-250, 252-258, 260-266, 268); chunk_3b2 14 (269-282: NZD profile 269-276, CAD profile 277-282).
- skipped (56): chunk_1 12 — pp.1-10 title/half-title/series-blurb/copyright/dedication/blank/TOC-only, p.12 blank, p.74 blank; chunk_2 28 — 104, 109-112, 114, 116, 118-119, 122-123, 128, 134, 136, 142, 145-146, 148, 159-161, 164, 177, 185-188, 190 (chart/figure-only pages whose captions are preserved as figure entries; p.114 blank); chunk_3a 3 — 200 (figure-only, empty text layer), 216, 226 (garbled figure-only); chunk_3b1 3 — 251, 259, 267 (figure-only chart pages); chunk_3b2 10 — 283-290 book index/back matter, 291 blank, 292 back-cover blurb/ads.
- Front matter (pp.1-15 area): chunk_1's own list governs — pp.1-10 and 12 are front/blank matter; actionable prose starts p.11 (scope statement) and p.13 (author credentials).
- Chart-only pages 2, 8, 12, 74, 114, 200, 291: none was cited as actionable by any chunk (all appear in the respective skip lists) — consistent with the index's empty-OCR classification.
- Verification: actionable + skipped = 292 exactly (86+12=98; 70+28=98; 45+3=48; 21+3=24; 14+10=24). No accounting mismatch.

## Entry kinds (S4)
| kind | count |
|---|---|
| rule | 136 |
| definition | 117 |
| figure | 96 |
| empirical | 81 |
| analysis | 81 |
| example | 66 |
| parameter | 60 |
| checklist | 48 |
| condition | 41 |
| principle | 34 |
| table | 19 |
| warning | 14 |
| formula | 7 |

## Doctrine areas (S5)
| area | count |
|---|---|
| analysis | 198 |
| intermarket | 155 |
| entry | 131 |
| portfolio | 76 |
| regime | 58 |
| session | 53 |
| microstructure | 34 |
| system_design | 25 |
| risk | 24 |
| backtest | 18 |
| exit | 13 |
| psychology | 11 |
| sizing | 4 |

## Definitions
- **FX microstructure** (p.15): OTC market with no central exchange or clearing house; dealers linked around the clock; exchange-traded FX derivatives price off the underlying spot market. Volume >$5.3T/day (BIS-era figures, 2010-2013 growth 32%; 57% 2001-2004).
- **Dealing hierarchy** (pp.29-30): interbank credit-approved network at the top; smaller participants deal through one bank at worse rates; retail platforms now give near-interbank execution; most volume transacts on EBS and Reuters Dealing 3000; unlisted crosses are synthetic (long NZDCAD built from NZDUSD + USDCAD legs).
- **Balance of payments** (pp.47, 55-57): capital flows + trade flows; current account vs capital account; zero BOP theoretically sustains the exchange rate; negative balance should mean depreciation — but the model failed 1999-2001 (US deficits, rising USD) because capital flows dwarfed trade flows.
- **Purchasing power parity** (pp.58-59): exchange rates should equal relative basket prices; inflation differential rebalances via the exchange rate; long-horizon (5-10 year) tool only. Big Mac index Jan 2015: CNY undervalued 42%; OECD Apr 17 2015: AUD 14% overvalued vs USD (PPP 0.6712 vs spot 0.7812).
- **Interest rate parity** (pp.59-60): rate gap should equal forward premium/discount; the author reports it has shown little recent effectiveness — high-rate currencies often rise instead.
- **Monetary model** (pp.60-61): stable money policy → appreciating currency; three inputs (money supply, expected future supply, growth rate); flaw — ignores the capital inflows that high yields attract.
- **Real interest rate differential model** (pp.61-62): high-rate currencies should appreciate; 2003 test mixed (AUD vindicated; NZD +27%; euro +20% on only 100bp; JPY +12% on −100bp; GBP +11% despite 275bp); impact scales with the EXPECTED PERSISTENCE of the rate shift.
- **Asset market model** (pp.63-64): flows into a country's equities/bonds lift its currency (capital-account mirror of BOP); long-run equity-currency link can break (DAX-EURUSD weak, Apr 2014-Apr 2015).
- **Currency substitution model** (pp.64-65): enhanced monetary model adding investor front-running of money-supply changes; five-step yen shorting cascade; most reliable in "hot money" emerging markets.
- **Risk reversal** (pp.96, 201-202): paired same-expiry call + put on one currency, quoted as implied-vol difference; a real-time positioning/sentiment poll (FX lacks volume data); extreme = 1 standard deviation around the average; near zero = indecision (range profile).
- **Implied volatility regime rules** (pp.205-206): short-term = 1-month vol, long-term = 3-month vol; vol contraction signals breakout, elevated short-term vol signals range reversion.
- **Leveraged carry trade** (p.167): buy the high-yielder funded by selling the low-yielder; differentials typically 1-3%, levered 5-10x; P/L = spread + spot change; unhedged speculators earn both legs.
- **Interest rate differential** (p.195): base-currency rate minus quote-currency rate; rollover settles daily at 5pm EST; the single most important currency driver per the author (p.196).
- **Sterilized vs unsterilized intervention** (p.209): bond-market offset of the FX operation vs no offset; unsterilized argued more lasting.
- **Inside day** (p.137): a daily range fully contained within the prior day's; two or more inside days raise breakout odds.
- **Perfect order** (p.157): moving averages stacked sequentially (uptrend 10>20>50, 100 below 50, 200 below 100; downtrend reversed).
- **Double zeros / triple zeros** (pp.125, 129): round-number prices (…00); stop clusters sit beyond them, profit-takers at them; triple zeros rarer and stronger.
- **Dollar peg mechanics** (p.221): central bank buys/sells USD to hold a band and recycles the dollars into USTs — how China became the largest Treasury holder.
- **Leading / coincident / lagging indicators** (p.198): predict / vary with / follow economic events; rate differentials' class depends on whether traders price future rates.
- **MCI equivalence (Canada)** (p.279): 1% short-rate move equals 3% trade-weighted exchange-rate move (3:1 weights).

## Rules & setups (EVERY strategy captured, with exact parameters)

**Regime classification — the gate layer.**
- Always start analysis on the DAILY chart even when trading 5-minute charts; classify environment by set rules, not visually (p.95).
- Range environment (2 of 3 required, pp.95-96): (1) ADX < 20, falling ADX further confirms; (2) decreasing implied volatility (short-term below long-term, especially after a spike above); (3) risk reversals near choice or flipping between call/put favoring.
- Trend environment (3 rules, pp.96-98): (1) ADX > 25 AND rising (header on p.97 prints "greater than 20"; body and Figure 7.3 use >25 — flagged); beware ADX > 25 sloping DOWN off the extreme 40 level; (2) momentum aligned — moving averages, RSI, stochastics, MACD all with trend; strongest form is perfect order of the MAs; (3) risk reversals strongly one-sided (extremes warn of a contra-trend move brewing).
- Market overview sheet (p.90): pairs in rows with current/high/low; first two columns the 10-day high/low; five trend indicators (ADX(14) > 25 — book misnames it "Accumulation Distribution Index"; Bollinger Band tags; breaks of longer-term MAs with crossovers ×3); more X marks = stronger trend; ≥2 Xs → buy dips in uptrends / sell rallies in downtrends. Range side: ADX < 25 + RSI/stochastic extremes + overhead resistance (MAs, Fib) → range-trading conducive; sheet prevents blind trading, is not foolproof (p.90).
- Daily checklist habit: four majors only first (EURUSD, USDJPY, USDCHF, GBPUSD), then AUDUSD, USDCAD, NZDUSD, then non-dollar pairs; ≤20 min/day once indicators are saved (p.90).
- Trending vs ranging posture: in trends, buy retracements/sell rallies (higher success rate); top/bottom picking ONLY in clear ranges, and beware contracting ranges that precede breakouts (p.90).

**1. Intraday range trade (Ch.7 time-frame step, p.98):** hourly charts set entries, daily chart confirms the range exists; oscillators time the entry inside the range; require short-dated risk reversals near choice and RSI/stochastic reversal at extremes; more confidence when price fails at key resistance or holds key support (Fib retracements, MAs). Indicators: stochastics, MACD, RSI, Bollinger Bands, options, Fib.

**2. Pre-planned trade format (p.92, worked sample):** buy AUDUSD on a break of 0.7850 (previous day high); stop 0.7800 (50-day SMA); Target 1 = 0.7925 (38.2% Fib of the Nov-Mar bull wave); Target 2 = 0.8075 (upper Bollinger); Target 3 = 10-day trailing low; at trigger, re-verify the awaited condition (momentum intact for no-retracement breakouts).

**3. Medium-Term Range Trade (p.99):** daily charts; two modes. Upcoming-range gate — high-volatility environment with short-term implied vols significantly ABOVE longer-term (mean-reversion seek). Existing-range gate — Bollinger Bands frame the range; RSI/stochastic reversals; ADX below 25, ideally falling; medium-term risk reversals near choice. Confirmation = failure at range resistance / bounce at range support. Indicators: options, Bollinger Bands, stochastics, MACD, RSI, Fib.

**4. Medium-Term Trend Trade (p.99):** daily charts with weekly confirmation; verify trending characteristics; buy breakout/retracement at key Fib or MAs; no major resistance in front; candlestick confirmation; MA confluence same side; enter on a break of a significant high/low; wait for volatility contraction; growth and rates supportive; want a string of economic surprises matching the bias. Indicators: ADX, Parabolic SAR, RSI, Ichimoku Clouds, Elliott waves, Fib.

**5. Medium-Term Breakout Trade (p.100):** daily charts; require contraction of short-term volatility sharply below long-term; pivot points separate true from false breaks; MA confluence supportive; indicators Bollinger Bands, MAs, Fib.

**6. Multiple-time-frame filter (pp.105-108):** daily trend, hourly entry (Boucher: 70% of moves occur in 20% of the time). Worked rules: in a 15-min USDJPY uptrend do NOT sell RSI > 70 (short went 40 pips against); buy RSI 30 dips instead (p.106). USDCAD dip-buying reference = 38.2% Fib of the 2002-2008 bear wave (held Jan 2008, Jan 2009, Jan 2015) (p.107). CHFJPY shorts need daily confirmation — price below 200-day SMA plus 20-day SMA crossing below 100-day SMA — then 15-min entries; a 38.2% Fib break against that backdrop is a fade, not a buy (pp.107-108).

**7. Double Bollinger Band top/bottom (Ch.9, pp.115-117):** standard 20-period 2-SD bands plus a second 20-period 1-SD set (basis removable). Never buy a bottom until price trades back above the first SD band; never sell a top until below it. LONG (daily): (1) pair between the lower 1st and 2nd SD bands; (2) close above the 1st SD band; (3) buy at candle close or 5pm NY; (4) stop 50 pips below the 1st SD band; (5) close half when profit = amount risked, move rest to breakeven; (6) close remainder at 2x risk or trail. SHORT (daily): mirror; stop 30 pips ABOVE the 1st SD band. Worked short: 2 lots 1.1313, stop 1.1371 (30 above band 1.1341), risk 58, first exit 1.1255, second 1.1197 = 2R, both hit next day (p.120). Worked long: 2 lots 1.1151, stop 1.0940 (30 below band 1.0970), risk 211, first exit 1.1361, stop to breakeven 1.1151, breakeven hit → +211 / 0 (p.120).

**8. Double BB join-new-trend (Ch.9, pp.121-124):** LONG: (1) close above 1st SD band; (2) prior two candles below it; (3) buy at close/5pm NY; (4) initial stop "+65 pips" (worked example: 65 pips below entry); (5) close half at +50, stop rest to breakeven; (6) close remainder at +195. SHORT: mirror (close below band after two candles above; stop 65 above). Both are DAILY-chart strategies (different rules needed intraday). Examples: USDJPY long 119.97, stop 119.32, +50 at 120.47 in 24h, stop raised to 119.97, +195 at 121.92 six days later; GBPUSD short 1.5263 at 5pm, stop 1.5328, targets 1.5213 and 1.5068 hit same day (p.124). Chart annotations: Bollinger Band(20,2,C)+(20,1,C) settings on both (p.123).

**9. Double zeros (Ch.10, pp.125-130):** fade round numbers to side with the market maker (stops beyond the figure, profit orders at it; banks gun the stops). Target 30-50 pips for 15-20 pips risk. LONG: (1) pair below its intraday 20-period SMA on 15-min; (2) long 10-15 pips ABOVE the figure; (3) protective stop 20 pips BELOW the figure; (4) at profit = risk close half, move rest to breakeven; (5) trail (two-bar low used in examples). SHORT: mirror (above 20-period SMA; 10-15 below figure; stop 20 above). Regime filter: quiet conditions, no major reports; best on tighter-range pairs, crosses, commodity currencies; majors only when quiet (tight stop) (p.127). Confluence boost: round number coinciding with MA, key Fib, Bollinger, or other S/R (p.127). Triple zeros (e.g., 1.2000) carry extra weight (p.129). Worked: GBPUSD sell 1.5485 at figure 1.5500 (stop 1.5520, 35 risk; T1 1.5450; breakeven 1.5485; trail printed as 20-day SMA + 10 pips, uncertain; exit 1.5350 → +35/+135) (p.129); USDCAD triple-zero long 1.2015, stop 1.1980, +35 half at 1.2050, breakeven, second half 1.2055 (+40) (p.130); USDJPY April 24 short with garbled prints flagged (p.127).

**10. Waiting for the real deal (Ch.11, GBPUSD, pp.131-135):** trade the day's real trend after London's stop-hunt noise settles; best after the US open or a major release. Power hour = Frankfurt-London 6-7 GMT; GBPUSD must trade >25 pips beyond the power-hour extreme, then reverse. SHORT: sell order 10 pips below the power-hour low; stop ≤25 pips from that low (35 total); when the position moves 50 pips lower, close half, stop rest to breakeven, target 3x risk or 105 pips. LONG printed rules mirror (buy 10 above the range high; stop ≤25 from high) but rule 5's direction wording is printed inconsistently — flagged (p.132). Worked: range 1.5359/1.5234 → entry ladder internally consistent with 1.5324 entry, half at 1.5274, breakeven, second half 1.5219 (3x) shortly after NY open (p.133); second example range 1.5433/1.5399 → sell 1.5389, stop 1.5424, half 1.5339, breakeven 1.5389, 3x 1.5284 next London open (p.135); third example contains flagged inconsistencies (p.135).

**11. Inside days breakout (Ch.12, pp.137-141):** ≥2 inside days; daily charts preferred (longer frame = more significant); hourly versions work if the contraction precedes the London or US open; daily traders may position ahead of pair-specific major releases. Best on tighter-range pairs: EURGBP, USDCAD, EURCHF, EURCAD, AUDCAD. LONG: (1) 2+ inside days; (2) buy 10 pips above the previous inside-day high; (3) stop-and-reverse TWO lots at least 10 pips below the nearest inside-day low; (4) profit at 2x risk or begin trailing there; false-breakout protection — if the SAR triggers, new stop ≥10 pips above the nearest inside-day high and trail larger than risk. SHORT: mirror. Directional optimization: contraction toward the range top (ascending triangle) favors upside; toward the bottom favors downside; Fib/MA support below inside-day levels raises upside-breakout odds (p.138). Worked: EURGBP long 0.6634 / SAR 0.6579, risk 45, exit 0.6724 (+90), later +100 more (p.139); NZDUSD false-break sequence: long 0.6638 stopped −78 at 0.6560, reversed short 0.6560 (stop 0.6619), exit 0.6404 (+156) → net +78 (p.140); EURCAD long on higher lows + positive MACD histogram, exit at 2R 1.6208 (+200) (p.141). Aggressive variant: two positions, lock half at 2R, trail the rest.

**12. Fader (Ch.13, pp.143-147):** fade false breakouts (dealers push price through big levels to run stops; false breaks outnumber real). Daily charts set the environment, hourly set entries. LONG: (1) 14-day ADX < 20, ideally falling; (2) price breaks below the previous day's low by ≥15 pips; (3) buy order a few ticks above the previous day's high; (4) initial stop ≤20 pips; (5) close half when profit = risk, stop rest to breakeven; (6) trail. SHORT: mirror (break above previous day's high ≥15 pips; sell a few ticks below the previous day's low; stop ≤20 below; rule 5 printed as "sell half when it runs 20 pips in your favor" — direction wording flagged). Worked: USDJPY short — trigger 120.42 at the European-session start, sell 5 pips below the 120.00 previous low, filled 119.95, stop 120.15, half 119.75, rest to breakeven (p.144); EURUSD long — buy 1.0806 after the low broke first, filled ~7h later, stop 1.0786, half 1.0826, breakeven, two-bar-low trail exits 1.0818 (p.147). Do not fade around significant reports (NFP breakouts are likely real); works best on less volatile, narrow-range pairs (p.147).

**13. 20-day breakout (Ch.14, pp.149-152):** exploit flush-out sequences in strong trends — new 20-day extreme, "failure" to a two-day extreme, then re-break within 3 days; author claims very high success rate. LONG: (1) pair makes a 20-day high; (2) same/next day makes a two-day low; (3) buy if it takes out the 20-day high within 3 days of the two-day low; (4) initial stop a few pips below the two-day low; (5) half at amount risked, stop rest to breakeven; (6) trail. SHORT: mirror. Worked: GBPUSD entry 1.5360 above 20-day high 1.5352, stop 1.5190 below two-day low 1.5197 (printed exit figures inconsistent — flagged, p.150); EURUSD short 1.2155, stop 1.2260 above two-day high 1.2254, risk 105, half 1.2050, 2-bar-high trail exit 1.1846 (p.151); AUDUSD short 0.7850, stop 0.8032 (two-day high 0.8025), risk 182, half 0.7668, breakeven hit same day (p.152).

**14. Channel breakout (Ch.15, pp.153-156):** trendline + parallel line containing price. Asian-session channels commonly break in London/US sessions; economic releases are prime triggers — if a big US number looms and price sits at the channel top, BUY the break, don't fade; strategy strongest before major news or a major market open. LONG: enter 10 pips above the upper channel line; stop at the LOWER channel line; exit at 2x the amount risked. SHORT: mirror. Worked: USDCAD 30-pip channel 1.2028/1.2056, orders 1.2018/1.2066, stop 1.2028 (38-pip risk), target 1.2142 (2x); conservative alternative = half at 38 pips + trail (p.154); EURGBP 12-pip channel with printed stop-label inconsistency (p.154); EURUSD 18-pip range 1.1206/1.1188, sell first, stop 1.1206 (28 risk), price reached 1.1132 but the stop was hit days later (p.155) — management lesson: when risk >20 pips, prefer half at amount risked + trail despite worse RR (p.156).

**15. Perfect order (Ch.16, pp.157-162):** MAs stacked 10>20>50>100>200 (downtrend reversed); filter ADX > 20 and rising. Rules: (1) find a pair in perfect order; (2) ADX pointing upward, ideally >20; (3) buy five candles after the initial formation if the order still holds; (4) initial stop = the low of the crossover day for longs (high for shorts); (5) exit when the perfect order breaks — entry/exit levels otherwise cannot be pre-set. Worked: EURUSD Aug 2014 short 1.3390 (stop 1.3432, 42 pips), exit Oct 17 when the 10-day crossed above the 20-day at 1.2758 → 632 pips (p.158); USDSGD long 1.2916 (stop moved to 20-day SMA 1.2822 after the planned crossover-day low sat below entry — rationale flagged), exit Mar 27 at 1.3685 → 770 pips (printed risk 89 vs computed 94) (p.158); USDJPY entry 116.20, stop 108.75, exit 119.45 — printed "425 pips profit for 645 risk" inconsistent with its own prices (computed 325/745) (p.158). Profile: high profit, LOW probability, LOW frequency — expect repeated stop-outs; consider partial profit at +250-300 pips (p.162).

**16. Risk-reversal contrarian sentiment (Ch.23, pp.201-204):** 25-delta RR as positioning gauge (COT is 3-day delayed; FXCM plugin/Bloomberg/Reuters carry RR real-time). Convention: positive = call premium (upward expectation), negative = put premium. Extreme = 1 SD from the average RR. Contrarian use at extremes: RR −1.39 → 300-pip EURUSD rebound over nine days; RR spike 0.67 → deeper selloff followed; RR 1.43 → 260-pip drop over three weeks; RR 1.90 → another top then deeper descent (p.203). GBPUSD chart with buy/sell levels shows RRs can also time turns (pp.203-204).

**17. Implied-volatility breakout/range rules (Ch.24, pp.205-208):** RULE 1 — short-term (1M) vols significantly BELOW long-term (3M) → expect a breakout (direction undefined). RULE 2 — short-term significantly ABOVE long-term → expect reversion to range. Range traders monitor while in the trade: short-term vols collapsing well below long-term + break against the position → close. Spot near the limit and far from the stop → break likely favorable, move limits away; spot near the stop → close immediately. Breakout traders should REQUIRE short-term vols significantly below long-term before taking a breakout. Build an Excel dataset: date, pair price, 1M vol, 3M vol, plus the 1m−3m difference or the ratio (pp.206-208).

**18. Surprise-charting "variant perception" (Ch.3, pp.50-52):** pick ~15 key indicators per region, graph each release's deviation from consensus, stack them, overlay price with a 20-day regression; November 2004 = 14/15 positive US surprises but the dollar sold off in December and EURUSD corrected in January (~600 pips to dollar longs). Method attributed to Steinhardt. Release list in Figure 3.2 (p.51).

**19. Correlation-based exposure (Ch.6, pp.81-85):** compute =CORREL on daily/weekly closes across 1Y/6M/3M/1M windows plus a 6-month trailing series; update at least monthly. Uses: diversification, detecting doubled-up exposure (EURUSD/NZDUSD +0.94), avoiding offset books (EURUSD/USDCHF −0.98/−0.99), and spotting regime breaks (USDCAD/USDJPY 0.06 one-month vs 0.80 one-year; GBPUSD/AUDUSD −0.79 year flipping +0.76 in Feb 2005).

**20. Carry trade checklist (Ch.18, pp.167-175):** buy high-yield vs low-yield; typical spreads 1-3% at 5-10x leverage; profitable if spot unchanged or rises, loses if depreciation exceeds the spread. Four pre-trade checks: (1) risk-aversion environment (carry prospers when aversion LOW; unwinds are violent — JPY +20% in two months 1998, CHF +7% in 10 days post-9/11, 2008 GFC); (2) funding-currency appreciation risk (ideal funding currency has a weak economy; rising funding-country rates kill the carry — yen-carry hurt by Japan optimism, p.174); (3) trade balances (surplus supports a low-rate currency); (4) horizon ≥ six months to ride out noise. Regime history: worked 2000-2007, failed 2008-2009, recovered 2012-2015 (p.168).

**21. Big-event trading (Ch.19, pp.176-182):** watch list — G7 finance-ministers meetings, presidential elections, major summits, major CB meetings, currency-regime changes, large-country default risk, wars, Fed chair's semiannual testimony. Track events months ahead so background factors aren't faded. Case studies: 2004 election (EUR +600 pips pre-election, +200 day after, +700 more — buy dips, don't sell rallies, p.179); G7 Dubai Sept 22 2003 statement shift → dollar −8% trade-weighted over five months (p.180-181); Iraq war USDCHF −9% then +3% unwound on quick-victory belief (p.181); Ukraine-Russia 2014 and Eurozone debt crisis 2009-2013 footprints (p.176, 178).

**22. Yield-spread tracking (Ch.22, pp.195-199, 233, 241-243, 263-264):** differential = base rate minus quote rate; track 1M LIBOR and/or 10-year yields in Excel (use German Bund for EUR, gilts for GBP); chart with pair price + spread on two y-axes and monitor the spread's trend. Rule of thumb: a big spread move coincides with a big pair move — if not, a pair move is imminent (p.199). Rate differentials matter most when central banks are at the cusp of major policy changes (p.199). Verified relationships: EURUSD vs Bund-Treasury spread (strong, sometimes delayed ~a year, p.197, p.233); GBPUSD vs gilt-Treasury (no delay, p.197; also EURGBP barometer via gilt-Bund, p.241); AUDNZD vs AU-NZ spread (mutual leading, p.197); AUDUSD vs AU-US spread (spread 1.5%→0.5% Jun 2014-Jun 2015 with AUDUSD 95→76 cents, pp.263-264). Three-month eurosterling futures predict BoE moves (p.242).

**23. Central-bank intervention playbook (Ch.25, pp.209-215, 256):** intervention moves 150-250 pips intraday and can flip long-term trends; direction is almost always telegraphed by official complaints on the newswires. Implications: (1) BET ON intervention after repeated warnings (BoJ's "invisible floor" let USDJPY bulls pick bottoms; RBNZ interventions mostly failed → buy the currency after, p.211); (2) NEVER bet against intervention (one bout takes out 100-150+ pips of stops, p.214); (3) ALWAYS use stops — intervention hits any hour of the 24h market (p.215). Fade risk depends on frequency, success rate, magnitude, timing, and fundamental support (p.210). Management on intervention day: commit ~100 pips of a 150-200 pip move, or trail 15-20 pips intraday (p.211). Case metrics: Oct 31 2011 USDJPY 75.575→79.50 (~400 pips, 90% in 35 min); Mar 2011 coordinated 79.18→82 with 85.50 weeks later; Sept 2015 ~300 pips vs a 75-150 pip normal day (pp.210-211); ECB Sept 2000 coordinated day range >400 pips (Fed bought EUR 1.5B, p.214); SNB 1.20 peg abandonment Jan 2015 = −30% EURCHF in one day (p.211, p.248). BoJ trigger parameters: intervention historically when the yen moves ≥7 big figures in <6 weeks; only 11% of strong-yen interventions above 115; timing prefers max spec positioning opposite (CFTC report) (p.256).

**24. Data-release position sizing (Ch.5, pp.75-79):** biggest dollar moves happen in the FIRST 20 MINUTES post-release. NFP = the top mover: 124 pips average 20-min move (133 excluding near-consensus prints), 193 pips daily range (208 ex-met) vs a 111-pip normal EURUSD day; FOMC 74/140; GDP only 43/110 (pp.76-77). Sizing rule: breakout traders may OVERWEIGHT NFP-breakout positions; on GDP-day breakouts take only HALF size (GDP's instantaneous move ≈ one-third of NFP's) (p.78). Range/system traders stand aside on NFP; GDP days still tradeable (p.79). News adjustment completes within a 15-30 minute window — later moves are flows/overreaction (p.79). Many system traders switch OFF before big releases; ~90% of trades involve USD (p.75).

## Fundamental frameworks (rate differentials, carry, central-bank reaction functions, indicator sensitivities)
- Rate differential primacy: the single most important driver; both the future direction AND its expected timing matter because international investors are yield seekers (p.196). Fixed-income yield differentials (Libor, 10-year) act as leading indicators; one CB decision reprices many pairs (p.195).
- Central-bank reaction functions: Fed — dual mandate "price stability and sustainable economic growth," FOMC 8 meetings/year, press conferences after 4, biannual Monetary Policy Report + Humphrey-Hawkins testimony; open-market purchases LOWER rates, sales RAISE them; Treasury (not the Fed) sets dollar policy with a standing strong-dollar bias (pp.219-220). ECB — price stability primary; HICP below 2%, M3 reference 4.5% (3-month MA monitoring, no automatic bands); minimum bid rate is the key target; MROs weekly/2-week maturity, LTROs monthly/3-month; no FX target but intervention not excluded (pp.229-231, 236). BoE — MPC of 9, monthly meetings, minutes two weeks later (no-change decisions are non-events → trade the minutes); Chancellor-set inflation target printed as RPIX 2.5% (p.240, p.244); bank repo rate is the instrument (p.240). SNB — 3-person Board, quarterly reviews with possible inter-review moves; targets a RANGE for 3-month Libor (~1pp wide, aim midpoint); repos are the main tool; favors a weak franc (pp.246-247). BoJ — Policy Board of 9 meets twice monthly; MoF owns FX policy and BoJ executes; ZIRP forces liquidity operations (bills, repos, JGBs); vocal on strong yen (pp.255-256). RBA — 2-3% informal inflation target; cash rate; meets first Tuesday monthly except January, no statement when unchanged (pp.263-264). RBNZ — governor decides; CPI target printed as 1.5%; OCR ±25bp corridor; 8 rate meetings/year (pp.270-271). BoC — 1-3% inflation target (held since 1998); MCI 3:1 rate/FX weights; Bank Rate via LVTS; rate changes not used to target FX but can offset unwanted appreciation (pp.278-279).
- Carry economics: three reasons a country pays high rates (strong economy; CB tightening into growth/inflation; high debt/low credit forcing compensation) — the third is the risky one (p.169). Funding-currency appreciation risk and surplus-driven demand can both kill carries (pp.173-174). GBP carry-lending popularity and unwind-volatility warning (p.241); AUD carry history (57% rise vs USD 2001-2005 partly carry-driven; 2008 bust; 2009-2011 recovery) (p.265); NZD as the classic high-yield target (highest rates of the industrialized set) (p.273); CAD carry turns on when Canada's rate exceeds the US (p.280).
- Economic-indicator sensitivities: US 20-min mover ranks — unemployment/NFP, FOMC, trade balance, CPI, retail sales, GDP, current account, durable goods, TIC; daily ranks reshuffle (TIC #3) (p.76); rankings drift over decades (NBER: 1992 trade balance #1 → 1997 unemployment #1 → 2014 employment/monetary/inflation) (p.77). GDP demoted (quarterly, ambiguous, pre-known components) (p.78). ISM non-manufacturing leads NFP clues via its employment subcomponent; U. Michigan (500 polled) moves markets more than its timing suggests because it precedes Conference Board (p.224). Advance GDP is the significant print (p.225). Euro data: only German and Eurozone-wide reports matter; PMIs lead because they cover the current month; IFO 80-120 range; HICP is the ECB's reference index; German unemployment leaks via union sources the day before (pp.233-235). UK: service data primary; PMI services + composite most important; RPI-X the target variable (pp.243-244). Japan: Tankan (9,000+ firms, quarterly) is THE data; manufacturing most significant; monetary policy + trade balance the event risks (p.258). Currency-profile event risk: ECB monthly meeting/bulletin/staff forecasts/press conference (p.231); SNB Quarterly/Monthly Bulletins (p.248); RBA Bulletin cycles and semiannual Statement on Conduct of Monetary Policy (p.264).
- QE transmission (Ch.20, pp.183-189): Fed QE1 Nov 2008 $600B, QE2 Nov 2010 $600B, QE3 Sept 2012 $40B/mo → $85B/mo Dec 2012, halted Oct 2014; each round drove EURUSD up (QE1 month surge printed as 17%, QE2 +20%+). BoE £375B total (Mar 2009 £75B pledge → £200B by Jan 2010; +£75B Oct 2011; +£50B Feb 2012; +£50B Jul 2012); GBPUSD fell into the first announcement but rallied in 2011-2013 announcement months — market read BoE QE as currency-positive. BoJ: term coined 2001; Oct 2011 +¥5T (small reaction); Apr 2013 60-70T/yr under Abenomics (aggressive reaction); later expansion printed as "80 billion yen a year" — inconsistent, flagged. ECB: Jan 2015 €60B/mo, Mar 2015 €1T; EURUSD stabilized only after the second announcement and only after −500 pips. Unwinding should matter as much as the announcements (p.189).
- Commodity & equity links (Ch.21, pp.191-194, 221-222, 242, 257, 265): gold is the anti-dollar (inverse, imperfect — geopolitical demand for hard assets, p.221); AUDUSD-gold correlation 0.83 (Jun 2010-Jun 2015), CADUSD-gold 0.67, CHF-gold collapsed to 0.36 after the SNB left gold (plus the 1.20 peg) (p.193); oil-CADUSD 0.67 with oil a medium-term leading indicator (p.193); oil's inflation channel (2014 $107→$50 forced global easing incl. ECB QE) (p.193); iron ore → AUD; dairy (Global Dairy Trade auctions, twice monthly) → NZD (pp.194, 272-273); GBP positively correlated with energy (10% of GDP) (p.242); Nikkei-USDJPY positive with the currency usually leading, UST-JGB spread the rate channel (p.257); AUD ~80% commodity-price correlation (gold, iron ore) (p.265).
- Currency profiles (Chs.26-33, pp.217-282): USD — 80%+ of deals involve it, 76% of reserves; absorber of 71% of global foreign savings; service economy yet manufacturing-sensitive; export markets Canada/Mexico/China/EU/Japan; DXY is a 6-currency ICE futures whose weights misstate trade (pp.217-223). EUR — 19-nation currency without a country; extremely exchange-rate-sensitive economy; anti-dollar; export markets US/China/Switzerland/Russia/Turkey (pp.227-231). GBP — fifth-largest economy; three names (pound/sterling/cable); 6% of trading involves GBP; EURGBP is the purer fundamental gauge (cross identity EURGBP = EURUSD/GBPUSD, p.243); euro-entry politics move the pound (adoption talk = GBP down) (pp.237-243). CHF — safe haven via neutrality + banking secrecy ($2T+ offshore, 35% of global private wealth management); capital flows rule in risk aversion, trade flows in risk seeking; EURCHF the main pair; USDCHF synthetic (USDCHF = EURCHF/EURUSD) (pp.245-250). JPY — proxy for Asia; fiscal-year-end (Mar 31) repatriation supports yen then post-end depreciation bias; hour-long Japanese lunches add volatility; US hours = highest JPY volatility; intervention history (pp.253-257). AUD — China buys a third of trade; droughts cost ~1pp of GDP with recoveries after; second-largest gold producer, largest iron-ore producer (pp.261-266). NZD — smallest profiled economy ($183B); 42% of trade with Australia/China/Japan; dairy >40% of exports via Fonterra; record migration 78,800 (2013-2014) feeds consumption; drought cost $1.3B in 2013 (pp.269-276). CAD — 85% of goods exports to the US (77% figure also printed); oil rule is two-sided (initial CAD boost, medium-term global-demand drag); M&A swings ($25B energy acquisition inflow 2001, direction printed inconsistently) (pp.277-282).

## Session/time-of-day rules (PLAYBOOK MATERIAL — G6/G11 gate candidates)
- Session clock, NY time (p.20): Sydney opens 5pm Sunday; Tokyo 7pm; Singapore/Hong Kong 9pm; Frankfurt 2am; London 3am; Europe in full swing by 4am as Asia concludes; New York opens ~8am as Europe winds down; Sydney reopens 5pm. Overlaps: Asia-Europe ~12am-2am; Europe-US ~8am-12pm; US-Asia 5pm-9pm.
- Session pip ranges (Figure 4.1, 2013-2014 data, p.68): sessions defined Asian 7pm-4am, European 2am-12pm, US 8am-5pm, Europe 3am-12pm, US-Europe overlap 8am-12pm, Europe-Asia overlap 2am-4am. Sample values (some cells garbled in source): EURUSD 51/87/78/84/65/32; USDJPY 78/79/69/?/58/29; GBPUSD 65/—/94/—/78/43; USDCHF 68/—/—/—/88/43; GBPJPY overlap 99/60; GBPCHF Asian 96. All cells preserved as recorded.
- Asian session (Tokyo 7pm-4am NY, p.68): largest volume in Tokyo then HK/Singapore; banks run stops and option barriers here, especially Sundays; risk-tolerant pairs USDJPY, GBPCHF, GBPJPY (~90 pip daily ranges; GBPJPY extra volatile as big players scale ahead of Europe); risk-averse EURGBP, AUDUSD, NZDUSD (p.68-69). Asian hours are the quietest — EURUSD/GBPUSD trade tight ranges (p.131).
- US session (8am-5pm NY, p.69): 19% of global volume (BIS 2013); most activity 8am-12pm in the Europe-US overlap; ranges narrow after 12pm toward the Tokyo open; occasional expansion before the US equity close. Risk-tolerant: GBPUSD, USDCHF, GBPJPY, GBPCHF (~120 pips). Risk-averse: USDJPY, EURUSD, USDCAD.
- European session (London 3am-12pm NY, pp.70-71): largest dealing center, >40% share (BIS); the most volatile session; half of the 12 majors exceed the 80-pip benchmark; GBPJPY ~140 pips, GBPCHF ~146 in London hours; London overlaps both NY and Tokyo — the institutional repositioning window. Moderate-risk pairs EURUSD, USDCAD, GBPUSD, USDCHF (~100 pips); risk-averse NZDUSD, AUDUSD, EURCHF, AUDJPY (~50 pips, plus yield and fundamental direction).
- Overlap edges (p.73): US-Europe overlap (8am-12pm) = ~70% of the total average range of European hours and ~80% of US hours for ALL pairs — the best high-volatility window without all-day screens. Europe-Asia overlap (2am-4am) is quiet and usually PRECEDES a breakout at the European open between 4am and 5am.
- GBPUSD microstructure (pp.131-132): trades actively only in European hours and the US/Europe overlap (UK/EU market makers); London open frequently runs stops on both sides first — the real move starts after stops clear; "wait for the real deal" after the US open or major releases. FOMC announcements (2:15pm NY) hit after the London close — extra critical for London books (p.131).
- JPY intraday profile (p.257): orderly during Japanese and London hours unless official comments/data surprises; higher volatility during US hours; Japanese lunch hour adds sporadic volatility/illiquidity.
- Center shares (p.131): UK 41% of volume; Europe broadly 50%; US ~19% (BIS Triennial, Sept 2014).
- Cross-pair construction note: correlated legs amplify volatility (AUDCAD = AUDUSD × USDCAD, negatively correlated legs) — re-evaluate strategies as conditions change (p.70).

## Risk & sizing notes
- Risk-reward: establish for EVERY trade, at least 1:2 or better (p.100); standing recommendations 2:1 reward-to-risk and ≤2% of equity risked per trade (p.103).
- Stop mechanics: place the stop where you would no longer want the trade (below support) (p.102); two parts — initial reasonable level, then trail (p.101); move stop to breakeven once profit equals initial risk, optionally closing part then (p.101); adding to winners = each add is an independent trade with its OWN stop (second lot 50 pips above the first gets its own stop) (p.101).
- Stop placement templates: two-day low stop 10-20 pips beyond the two-day extreme (p.101); parabolic SAR as a dynamic, farther stop (p.102); worked routine — stop 20 pips below support, at +1R close half and move to breakeven, trail 60 pips behind price, switch to SAR when it crosses entry, new broken resistance becomes support → stop 20 below it even if 30-40 pips away (p.102).
- Position sizing by event: overweight NFP breakouts, HALF size on GDP-day breakouts (20-min GDP move ≈ one-third of NFP) (p.78).
- Leverage facts: retail offers 50x standard / up to 200x mini (400x abroad) vs 2x equities; margin is a performance bond, not a down payment; leverage magnifies both sides (p.21).
- Correlation risk control: |ρ| ≈ 1 pairs are doubled-up exposure; long-one/short-other on +0.94 pairs erodes P/L (pip values differ); negative-correlated pairs bought together guarantee one loss (pp.82-83).
- Intervention/peg risk: stops must be live at all times (24h market) — the SNB's Jan 2015 peg abandonment moved EURCHF −30% in a day and bankrupted brokers (pp.211, 215, 248); never bet against intervention (p.214).
- Carry risk: leverage magnifies the spread both ways; unwind shocks are violent (JPY +20%/2 months 1998; CHF +7%/10 days 2001) (pp.167, 172).
- Psychology: losses stem from risk management, not market knowledge — more winners than losers can still net negative (p.100); ten rules (limit losses, let profits run, reasonable size, know RR, adequate capital, don't fight trend, never add to losers, know expectations, keep a log, know your max drawdown) (p.103); take breaks in losing streaks (pp.102-103); trade only risk capital (p.88).

## Tables & checklists
- Session pip-range table (Figure 4.1, p.68) — partially garbled, cells as recorded above.
- Top USD movers, 20-min and daily ranked lists (p.76) + Figure 5.1 numeric table (p.77).
- Ten rules successful traders live by (p.103).
- Trading journal = 3 parts: pair checklist / trades I am waiting for / existing or completed trades (p.88); nightly review for recurring mistakes (p.92).
- Market overview sheet (Figure 7.2 design, p.90; image p.91).
- Trend/range rule table (Figure 7.3, p.96).
- Risk-reversal board (Figure 7.5, p.97; repeated p.121) with JC/EC/SC/SP/CC legend.
- March correlation table (Figure 6.1, p.84, some cells garbled).
- Carry pre-trade checklist (p.175).
- Big-event watch list (p.176).
- Maastricht convergence criteria (pp.42, 230) and UK Treasury's five euro tests (p.238).
- Excel recipes: =CORREL correlation update (p.83); volatility dataset with 1M/3M vols and the difference/ratio (p.208); yield-spread table (Figure 22.1 columns, p.196).
- KoF leading-indicator components, 6 items (p.250); NZ Fiscal Responsibility Act principles, 5 items (pp.269-271).
- Trade-partner rankings per currency (US, EU, UK, CHF, JPY, AUD, NZD, CAD export/import lists — pp.218-219, 228, 238, 246, 253-254, 261-262, 270, 278).

## Figures (one line each)
- p.24 Fig 1.1 USDJPY daily with Fib retracement, MAs, stochastics (garbled).
- p.28 Fig 1.2 Centralized market structure (specialist controls the spread).
- p.29 Fig 1.3 Decentralized market structure (retail → online → interbank; EBS/Reuters core).
- p.35 Fig 2.1 Plaza Accord dollar price action (coordinated intervention ~50% move lesson).
- p.38 Fig 2.2 GBPDEM after Soros (ERM-exit depreciation).
- p.38 Fig 2.3 GBPUSD after Soros (25% five-week fall).
- p.41 Fig 2.4 Asian crisis currency chart (rupiah/baht collapses).
- p.41 Fig 2.5 USDJPY Asian crisis (~105-150 range).
- p.43 Fig 2.6 euro daily since 1999 launch (garbled).
- p.48 Fig 3.1 Dow vs USDEUR 1994-1999 (81% correlation era).
- p.51 Fig 3.2 Economic-surprises panel (the 15 tracked US releases).
- p.51 Fig 3.3 EURUSD January correction rewarding the surprise signal.
- p.54 Fig 3.4 USDJPY around September 11, 2001 (garbled).
- p.61 Fig 3.5 Monetary-model chain (money supply → prices → exchange rate).
- p.61 Fig 3.6 Real interest-rate model scatter (2003 spreads vs % change).
- p.65 Fig 3.8 Currency-substitution model flow diagram.
- p.66 Full-page chart (garbled).
- p.69 Fig 4.2 Asian-session volatility ranking.
- p.70 Fig 4.3 US-session volatility ranking.
- p.71 Fig 4.4 European-session volatility ranking.
- p.72 Fig 4.5 US-Europe overlap ranking (8am-12pm).
- p.72 Fig 4.6 Europe-Asia overlap ranking (2am-4am).
- p.78 Fig 5.2 EURUSD triangle into the August 6 NFP.
- p.80 Full-page chart (garbled).
- p.86 Chart page (garbled).
- p.89 Fig 7.1 EURUSD one-way trending year (bottom-picking futility lesson).
- p.91 Fig 7.2 Market overview sheet image (garbled).
- p.96 Fig 7.3 Trend/range trading rules table.
- p.104 Unnumbered chart closing Ch.7 (no recoverable parameters).
- p.106 Fig 8.1 USDJPY monthly uptrend (top-picking futility).
- p.107 Fig 8.2 USDJPY 15-min RSI-14 entry marks.
- p.108 Fig 8.3 USDCAD weekly 2013-2015.
- p.109 Fig 8.4 USDCAD hourly with Fib retracements (garbled).
- p.110 Fig 8.5 CHFJPY hourly (garbled).
- p.111 Fig 8.6 CHFJPY daily (garbled).
- p.112 Fig 8.7 CHFJPY 15-min (garbled).
- p.116 Fig 9.1 EURUSD daily double Bollinger Bands (garbled).
- p.118 Fig 9.2 Double BB outer 2-SD + inner 1-SD (garbled).
- p.119 Fig 9.3 Double BB top/bottom entry marks (garbled).
- p.122 Fig 9.6 Double BB trend zone vs range zone (garbled).
- p.123 Fig 9.7 USDJPY long trade (BB(20,2,C)+(20,1,C); exits 120.47 +50 / stop 119.97 / 121.92 +195).
- p.123 Fig 9.8 GBPUSD short trade (enter 1.5263 after two candles above band; +50/+195).
- p.128 Fig 10.1 USDJPY 15-min double-zero short.
- p.128 Fig 10.2 GBPUSD 15-min multi-example chart.
- p.134 Fig 11.2 GBPUSD 10-min power hour with exit annotations.
- p.134 Fig 11.3 GBPUSD 15-min power-hour reversal.
- p.136 Unnumbered chart closing Ch.11 (garbled).
- p.142 Unnumbered chart closing Ch.12 (garbled).
- p.145 Fig 13.1 USDJPY daily, Directional Movement(14,14), ADX < 20 falling.
- p.145 Fig 13.2 USDJPY 60-min fader annotations (stops run, breakeven).
- p.146 Fig 13.3 EURUSD daily with ADX < 20 label.
- p.146 Fig 13.4 EURUSD 60-min fader long.
- p.148 Unnumbered chart closing Ch.13 (garbled).
- p.159 Fig 16.1 EURUSD perfect order daily chart.
- p.160 Fig 16.2 USDSGD perfect order daily chart.
- p.161 Fig 16.3 USDJPY perfect order daily chart.
- p.164 Fig 17.1 EURGBP daily — Quantitative Easing context.
- p.164 Fig 17.2 NZDCAD daily — oil bottom/top annotation.
- p.168 Fig 18.1 Leveraged carry example (long AUD 4.75% vs short USD 0.25%).
- p.170 Fig 18.2 AUDCHF carry example 1 (flows chase 4.75% vs 0.25%).
- p.172 Fig 18.3 AUDCHF carry example 2 (risk aversion reverses flows).
- p.173 Fig 18.4 Carry profitability vs risk aversion.
- p.177 Fig 19.1 EURUSD Ukraine-Russia crisis chart (garbled).
- p.178 Fig 19.2 EURUSD sovereign-debt crisis weakness windows.
- p.179 Fig 19.3 USDJPY global financial crisis decline.
- p.180 Fig 19.4 EURUSD election trade (+700 pips annotation).
- p.181 Fig 19.5 EURUSD weekly after the Sept 2003 G7.
- p.182 Fig 19.6 USDCHF Iraq war (−9% then +3%).
- p.185 Fig 20.1 EURUSD US QE rounds (garbled).
- p.186 Fig 20.2 GBPUSD BoE QE (garbled).
- p.187 Fig 20.3 USDJPY Japan QE (garbled).
- p.188 Fig 20.4 EURUSD Eurozone QE (garbled).
- p.190 Unnumbered chart closing Ch.20 (garbled).
- p.194 Fig 21.2 CADUSD and oil (Jun 2010-Jun 2015).
- p.197 Fig 22.2 EURUSD vs Bund-Treasury spread.
- p.198 Fig 22.3 GBPUSD vs gilt-Treasury spread.
- p.198 Fig 22.4 AUDNZD vs AU-NZ spread.
- p.202 Fig 23.1 EURUSD with 25-delta risk reversals (+2.00 to −1.50 axis).
- p.203 Fig 23.2 GBPUSD vs RR% with ±5 buy/sell levels.
- p.207 Fig 24.1 GBPUSD vs 1-month and 3-month vols.
- p.207 Fig 24.2 USDJPY vs 1-month and 3-month vols.
- p.210 Fig 25.1 USDJPY intraday, Oct 31 2011 intervention day.
- p.212 USDJPY intervention daily chart (Fig 25.2/25.3 reference; garbled).
- p.213 Fig 25.4 EURCHF 1.20 peg (institute/abandon annotations).
- p.215 Fig 25.5 EURUSD September 2000 intervention.
- p.221 Fig 26.1 Dollar index vs gold (2010-2015).
- p.232 Fig 27.1 EURUSD 10-year chart (garbled).
- p.242 Fig 28.1 GBPUSD 10-year chart.
- p.251 Fig 29.1 10-year EURCHF (garbled).
- p.259 Fig 30.1 10-year USDJPY (garbled).
- p.263 Fig 31.1 AUDUSD vs AU-US 10-year yield spread.
- p.267 Fig 31.2 10-year AUDUSD (garbled).
- p.268 Fig 31.2 reference line (chart on p.267).
- p.272 Fig 32.1 AUDUSD vs NZDUSD 2005-2015 overlay.
- p.275 Fig 32.2 NZDUSD 10-year performance (garbled/rotated).
- p.282 Fig 33.1 USDCAD 10-year chart.

Table-tagged boards (19 total, logged in kind table; the substantive ones): Fig 4.1 session ranges (p.68); Fig 5.1 release reactions (p.77); Fig 6.1 correlations (p.84); Fig 7.5 risk reversals (p.97); RR board repeat (p.121); Fig 22.1 yield-spread table (p.196); equities vs futures characteristic tables (p.19, 25); trade-partner lists (pp.218-219, 228, 238, 246, 253-254, 261-262, 270, 278).

## Doctrine emphasis — session/regime gates (G6/G11)
Session and regime rules above are explicitly PLAYBOOK MATERIAL for gates G6 (session/timing gates) and G11 (regime gates): the session clock and pair buckets (p.20, pp.68-71), the overlap edge statistics (70%/80%, p.73), the Europe-Asia-overlap → London-open breakout tell (p.73), the 2-of-3 range gate and 3-rule trend gate (pp.95-98), the implied-vol breakout/range rules (pp.206-208), and the regime filters embedded in the strategies (ADX < 20 fader/double-zero quiet-market conditions; ADX > 25 rising for trends; NFP-vs-GDP event-size gates). None is validated beyond the book's own case studies — treat as candidate gates.

## Playbook candidates (numbered, candidate status; none promoted)
1. **LIE-range-2of3** (candidate): classify range regime when 2 of 3 hold — ADX < 20 (falling), short-term implied vol below long-term, risk reversals near choice/flipping (p.95-96).
2. **LIE-trend-3rules** (candidate): trend regime requires ADX > 25 rising + aligned momentum (perfect order strongest) + one-sided risk reversals; flag ADX rolling over off ~40 (p.96-98).
3. **LIE-overview-sheet** (candidate): daily ≤20-min survey sheet; ≥2 of 5 trend Xs → buy dips/sell rallies; ADX(14) < 25 + oscillator extremes + overhead S/R → range posture (p.90).
4. **LIE-mt-range** (candidate): medium-term range trade — 1M vol > 3M vol (upcoming) or BB/RSI/stoch + ADX < 25 falling + RR near choice (existing); confirm at range S/R (p.99).
5. **LIE-mt-trend** (candidate): medium-term trend trade — daily/weekly confluence, Fib/MA retracement entries, volatility contraction, surprise string aligned; indicators ADX/PSAR/RSI/Ichimoku/Elliott/Fib (p.99).
6. **LIE-mt-breakout** (candidate): medium-term breakout — short-term vol sharply below long-term; pivots validate true vs false break (p.100).
7. **LIE-double-bb-fade** (candidate): double-BB top/bottom — daily close back inside the 1-SD band from between bands; stop 50 pips (long) / 30 pips (short) beyond the band; half at 1R, rest at 2R (p.115-117).
8. **LIE-double-bb-trend** (candidate): join-new-trend — close beyond the 1-SD band after two inside candles; stop +65 pips; +50 half / +195 rest (p.121-124).
9. **LIE-double-zero** (candidate): 15-min fade of round numbers on the correct side of the 20-period SMA; entry 10-15 pips beyond the figure, stop 20; quiet regimes/crosses only (p.125-130).
10. **LIE-real-deal** (candidate): GBPUSD 6-7 GMT power hour; require >25-pip extension beyond the range extreme then reversal; enter 10 pips beyond the range boundary, stop ≤25 more (35 total), half at 50 pips, rest at 3x/105 (p.131-135).
11. **LIE-inside-days** (candidate): ≥2 inside days; 10-pip stop-and-reverse bracket of the nearest inside day on two lots; exit at 2R or trail; tighten-range pairs favored (p.137-141).
12. **LIE-fader** (candidate): fade 15-pip breaks of the previous day's extreme when 14-day ADX < 20 falling; stop ≤20 pips; half at 1R then breakeven + trail (p.143-147).
13. **LIE-20d-breakout** (candidate): 20-day extreme → two-day counter-extreme → re-break within 3 days; stop a few pips beyond the two-day extreme; half at 1R, trail (p.149-152).
14. **LIE-channel-break** (candidate): trade 10-pip breaks of channel lines, stop at the opposite line, exit 2R; pre-news breakouts taken not faded; half-out + trail when risk >20 pips (p.153-156).
15. **LIE-perfect-order** (candidate): MA stack 10>20>50>100>200 (or inverse) + ADX > 20 rising; enter 5 candles after formation; stop at crossover-day extreme; exit when the stack breaks (p.157-162).

## Open questions
- **Garbled parameter recovery**: real-deal long-side wording (p.132), double-zero USDJPY prices (p.127), Fig 4.1 session-range cells (p.68), and the Fig 11.3 entry/stop prints (p.135) need re-derivation from the 150-dpi chart renders (index lists pages 68-73, 117, 129-135, 141 among rendered pages) before any gate promotion.
- **Data vintage**: session ranges are 2013-2014 and release-reaction pips are 2004 (pp.68, 76-77) — recompute on current data; NFP 20-minute moves may have compressed with HFT dominance.
- **ADX threshold conflict**: regime gate uses ADX < 20 (p.95), existing-range gate ADX < 25 (p.99, p.113), and the p.97 header prints ">20" while body/Figure 7.3 use >25 — backtest to fix canonical thresholds.
- **Risk-reversal data access**: author flags Bloomberg-only availability (~$1500/month, p.97); find a retail-grade RR source or a COT/SSI substitute before promoting RR-dependent gates.
- **No expectancy statistics**: the book offers case studies, not win-rate samples (only a qualitative success claim for the 20-day breakout, p.149); our backtests must supply all probability estimates.
- **RBNZ target reading**: p.271 prints a 1.5% CPI target while other central banks get bands — verify against RBNZ Policy Targets Agreement history.
- **Printed-arithmetic inconsistencies** (see Errata): which numbers are scan errors vs book errors — resolve per instance against chart pages.

## Errata / anomalies (recorded, not corrected)
1. p.68: USDJPY "Europe 3am-12pm" cell printed "1(?garbled)"; many session-range cells blank/garbled.
2. p.92/p.93 journal examples are stop-out case studies (−150 and −135 pips) with lessons, not wins.
3. p.97: trend rule header prints "greater than 20" vs body/Figure 7.3 ">25".
4. p.120/p.124: double-BB "+65 pips" stop wording vs worked example's 65-pips-below-entry.
5. p.127: USDJPY double-zero example — entry 119.85 with stop 20 pips below the figure implies 5-pip risk yet exits sized at 35 pips; printed prices garbled ("1110.85", "1110.50").
6. p.132: real-deal long rules — "range low of at least 25 pips above the opening price" and the rule-5 direction wording print inconsistently; examples support 25 pips BELOW.
7. p.133/p.135: real-deal worked examples carry entry/stop arithmetic inconsistencies (1.5324 vs 1.5224; 1.5197 vs 1.5177; stop labeled 35 but measured 25).
8. p.144: fader short rule 5 printed as "sell half when it runs 20 pips in your favor" vs the long-side 1R convention.
9. p.150: 20-day breakout GBPUSD — "155 pips or 1.5507" vs computed 170/1.5515; breakeven printed 1.5352 vs entry 1.5360.
10. p.154: EURGBP channel stop printed "0.7160 for 10-pip risk" while 0.7160 is the channel high (low 0.7148 → 22 pips).
11. p.158: perfect-order examples — USDSGD risk printed 89 vs computed 94; USDJPY printed 425 profit/645 risk vs computed 325/745.
12. p.168: carry example parenthetical prints "2.75%" vs stated 4.75% − 0.25% = 4.50%.
13. p.189: BoJ expansion printed "80 billion yen a year" vs trillions-scale program.
14. p.192: US and Australia both called world's second-largest gold producer (internal inconsistency as printed).
15. p.203: RR interpretation sentence prints "strongly negative… overbought" for the second clause (apparent typo; intent positive = overbought).
16. p.247: SNB section says excessive franc strength "can cause inflationary conditions" (context implies deflationary).
17. p.280: CAD M&A example prints "strong rally in USDCAD" while the stated mechanism implies CAD strength/USDCAD decline.
18. p.47: yen "natural tendency to trade lower" on a trade surplus printed with the chunk's doubt note (surplus implies yen-buying).
19. p.277: Canada called "world's eleventh largest country" (presumably economy, as printed).

## Distilled notes location
Full per-page distilled notes (S4) are in docs/research/learned/_chunks/lien_dts/chunk_1.md, chunk_2.md, chunk_3a.md, chunk_3b1.md, chunk_3b2.md. This file is the book-level summary + accounting. Playbook candidates: docs/research/learned/synthesis/lien_dts.md.

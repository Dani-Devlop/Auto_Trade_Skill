# Recall audit S8: carver_leveraged

Book: *Leveraged Trading: A professional approach to trading FX, stocks on margin, CFDs, spread bets and futures for all traders* (Robert Carver). Method: per-chunk closed-book summaries (drafted from memory, then diffed against the committed digest slice); sections below are the committed per-chunk audits.

### chunk_1.md
## Recall audit
1. Leverage = borrowed money betting on price; house example: $500k house, $100k deposit, $400k loan at 4% = $16k interest vs $20k rent → +$4k carry; 10% price rise = $50k = 50% on deposit = factor 5. (§Introduction to leveraged trading) — matches.
2. Ratio = borrowed/cash; factor = total/cash = ratio+1; margin% = 1/factor; 2:1 ratio → factor 3 → 33.3% margin. (§Introduction to leveraged trading) — matches.
3. Mark to market: daily revaluation; shortfall → margin call; refusal → auto-liquidation at poor prices; housing analogy: 1% drop lifts factor 5→5.21, $5k top-up restores 5.0. (§Introduction to leveraged trading) — matches.
4. Three product axes (physical/derivative, dated/undated, exchange/OTC); dated carry embedded in price so long and short pay the same carry, no financing spread. (§Introduction to leveraged trading) — matches.
5. Product map: margin stocks/shorting/ETFs physical-exchange-undated (Reg T ratio 1:1 = factor 2); FX physical-OTC-undated (pips, 30:1 offers); CFDs & spread bets derivative-OTC-undated (CFD £10k GBPUSD contracts; SB £1/point on 13,333 points); futures derivative-exchange-dated (GBPUSD £62,500, $1,800 margin). (§Introduction to leveraged trading) — CORRECTED: wrote Reg T "2:1" first; text says ratio limited to 1:1 (factor 2).
6. Dividends on derivatives: long share CFDs get 80-90% of dividends, shorts pay 100%, adjusted on ex-dividend date; dated products embed dividends in price. (§Introduction to leveraged trading) — CORRECTED: initially recalled that spread bets pay no dividends; text says long share spread bets receive dividend credits like CFDs.
7. Chapter Two three choices: cheap setup ($300 laptop, free data, spreadsheet); minimum sizes FX < CFD (£1,000) < spread bet (£1,333) < futures (£6,250); futures cheapest, CFD/SB marked up; clearing houses (30+ years without failure) safer than OTC brokers (Lehman/Bear/MF Global). (§Chapter Two) — CORRECTED: initially recalled CFDs as cheapest product; futures are cheapest.
8. Broker checklist: execution policy in writing; no after-hours OTC trading; SEC/FCA regulation; financial stability; product+wrapper coverage; multiple brokers and split capital; true cost beats "zero commission" headlines; ignore apps/max-leverage/advice marketing. (§Chapter Two) — matches.
9. Chapter Three: systems have two jobs (direction; size/holding); always systematize sizing; humans sell winners/hold losers and systems reverse this via momentum; good system = no excessive risk, low frequency, no over-fitting. (§Introduction to Trading Systems) — CORRECTED: initially attributed the three good-system traits to Chapter Two; they sit in §Introduction to Trading Systems.
10. Avoid third-party systems/robots/copy trading: fabricated or over-fitted back-tests win the marketing war; leaderboards reward risk and hide multiple accounts; vendor kickbacks per trade. (§Introduction to Trading Systems) — matches.

Diff outcome: 10 closed-book summaries, 5 corrections (Reg T ratio, spread-bet dividends, cheapest product, good-system-traits section, none else material). End: drift=0 after 5 corrections over 10 summaries.

### chunk_2.md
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

### chunk_3.md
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

**Book-level audit result: 30 closed-book summaries total, drift=0 after 7 corrections.**

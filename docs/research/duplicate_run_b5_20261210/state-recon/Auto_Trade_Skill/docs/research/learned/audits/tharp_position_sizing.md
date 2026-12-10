# Recall audit S8: tharp_position_sizing

Book: *Van Tharp's Definitive Guide to Position Sizing* (Van K. Tharp; cites are PDF pages, book ≈ pdf−19). Method: per-chunk closed-book summaries (drafted from memory first, then diffed against the committed digest slices in docs/research/learned/_chunks/tharp_position_sizing/). No separate per-page OCR files exist for this book; the diff pass used the chunk .md digests (which embed per-page notes and OCR flags) plus the chunk .json stat files. 4 chunks × 10 summaries = 40 total.

### chunk_1.md
## Recall audit
- 10 closed-book summaries written FROM MEMORY first, one line each with recalled page cites:
1. (p.27) Golden Rules 1-5: know initial risk R before entry; all results as R-multiples; losses ≤1R (moving stops makes 4R+ losses); average win must exceed 1R (one 10R win vs nine 1R losses nets +1R at a 10% win rate); know the system as mean + SD of its R-distribution. — matches.
2. (p.28) Golden Rules 6-8: define profit goal + ruin level; size as a percent of equity (more when winning); compute SQN and simulate ≥100 times. Footnote: the 65%-profitable-after-20-trades figure came from simulated sets of 20 trades. CORRECTED: first recalled "1,000 sets"; digest (footnote p.29) says 5,000 sets.
3. (p.29) Golden Rules 9-10: know the big picture, run a business plan, keep 3-4 systems passing rules 1-8; follow the ten tasks and master yourself. — matches.
4. (p.37) Corrected expectancy: E = {(AvgProfit×Pwin) − (AvgLoss×Plose)} ÷ AvgRiskAmount; the denominator-free traditional form traces to the author's own 1st edition, widely copied. CORRECTED (cite): first put the three-variant comparison on p.37; the 1.096 / 0.811 / 0.966 variant rundown is p.38 — cite widened to p.37-38.
5. (p.38) 1%-of-equity risk per trade makes expectancy-in-R ≈ percent gain per trade (0.966R → ~0.97%/trade; ~100 trades → ≈+100% pre-compounding). — matches.
6. (p.47) SQN = (Expectancy ÷ SD of R) × √N — a t-score testing expectancy > 0. — matches.
7. (p.50) SQN rating scale (N=100): <1.0 hard to trade; 1.01-2.00 average (≈1.7 significant); 2.01-3.00 good; 3.01-5.00 excellent; 5.01-7.00 superb; ≥7.01 Holy Grail; most traders' systems ≤1.75. — matches.
8. (p.51-52) N-cap fix: <100 trades → N = trades per year; >100 → SQN' = (E/SD)×10, deliberately conservative. Ken Long case: SQN 13 claimed on 38 trades using √100 instead of √38 = 6.16; fair statement at 38 trades is SQN ≈ 8, "looks like" Holy Grail. 20-year backtest case: SQN 5.19 → capped 3.68 (p.52). — matches.
9. (p.47) Table 3-7 drawdown ranking (avg | worst, R): lowest-expectancy 3-2 best (−8.7 | −34.8); 2nd-best-expectancy 3-6 worst. CORRECTED: first attached the −99R worst to 3-6; digest: 3-1 is avg −27.6 | worst −99, 3-6 is avg −53.4 | worst −199.
10. (p.69) S&P 500 weekly (high−low)/close, Jan 1995-Dec 2005, 580 weeks: mean 3.3%, SD 1.85%; 13-week regime rule — quiet = ≥7 weeks below mean, volatile = ≥8 above. — matches (nine-type thresholds >5.15%/<1.45% are the separate p.71 classifier).
- Diff pass: all 10 summaries re-checked against chunk_1.md digests; formulas verified on the digest lines for p.37-38, p.47, p.52; table numbers verified against the p.47 and p.35 digests; OCR gaps (pdf 54-55 = Figures 3-1/3-2/3-3, partially recoverable from Table 3-13 p.58) noted, not counted as drift.
- drift=0 after 2 corrections over 10 summaries.

### chunk_2.md
## Recall audit
- 10 closed-book summaries written FROM MEMORY first, one line each with recalled page cites:
1. (p.102) Table 6-1 recovery math: 25% DD → +33%, 50% → +100%, 75% → +300%, 90% → +900%; implied gain = DD ÷ (1−DD). — matches.
2. (p.114-115) CPR: C = equity × risk%; R = (entry − stop) × multiplier; P = C ÷ R. Rejection case: soybeans 20¢ × 5,000 bu = $1,000 R vs $500 C → 0.5 contract → cannot take. — matches.
3. (p.116-117) Three equity models: core (subtract allocations), total (cash + open positions), reduced total (core + stop-locked profit); conservatism order core > RTE > total; book defaults to total. — matches.
4. (p.119) Table 8-1 (Model 1, 55/21 breakout, $1M, 1981-1991): $50k/contract → 32.3%/yr, 61.04% DD; $20k → −$1.69M, 112% DD, 402 rejected; ≥$70k/contract to stay under 50% DD. — matches.
5. (p.125-126) Table 8-2 (percent volatility): 0.5% → $6.33M, 20.3%/30.6%; 1.0% → $36.3M, 40.0%/49.5%; 2.5% → 86.1%/85.5% intolerable; 7.5% → −$2.6M/119.8%. CORRECTED: first pasted the 0.5%-row numbers onto the 0.75% row; digest: 0.75% → $16.2M, 30.3%/40.9%.
6. (p.128) Table 8-3 (percent risk): 2.5% → $5.62M, 19.2%/29.1%; 5% → $31.6M, 38.3%/46.7%; 35% → −$2.8M with 70 margin calls; structural insight: 5% risk with 21-day-extreme stops ≈ 1% with 20-day-ATR stops — the denominator drives everything. — matches.
7. (p.134-135) Heat rules: heat < 100% ÷ largest negative R; Table 9-3 by SQN: ≥5.0 → 25% … 1.7-2.49 → 8%, 1.3-1.69 → 4%, <1.3 → 1%; per-position = heat ÷ max concurrent (SQN 1.7-2.49, 10 positions → ≤0.8%). — matches.
8. (p.142-149) Ch10 random-entry comparison: coin-flip direction, 3× vol trailing stop, 12 commodities, 1985-1995, $1M, 50% heat cap; identical signals produced $0.38M (one unit) → $640M (2.5% risk + scale-ins), ~1,700×; 2.5% volatility variant $154M at 77.8% DD; caveat: signal set itself pre-selected for profitability. CORRECTED: first conflated the Table 8-x window (1981-1991) with the Ch10 study window (1985-1995); digest confirms both separately.
9. (p.159-160) Table 11-4 (goal +300%, ruin −25%): Max Return 30% (99.8% ruin), Max Median 4.2%, Opt Retire 2.4%, <1% Ruin 1.0%; with ruin −50% (Table 11-5) every optimal risk rises (Median 7.0%, Retire 3.4%, <1% Ruin 2.6%); largest mean always sits at the largest simulated risk — never optimize the mean. — matches.
10. (p.162-167) Six distributions, all expectancy 0.35 (Table 11-6): SQN 0.67 → 2.12; System 11-7 (60% win, ALL losses 1R, SQN 2.94) takes median-optimal risk 19.4% (Table 11-15) — zero loss-variability more than doubles safe risk; worst realistic loss with 1R stops is ~5R. — matches.
- Diff pass: all 10 summaries re-checked against chunk_2.md; Table 8-1/8-2/8-3 rows verified cell-by-cell against digest lines 97, 128, 142; heat ladder verified line 176; Ch10 environment verified line 212 (12 commodities, 1985-1995) vs line 91 (1981-1991).
- drift=0 after 2 corrections over 10 summaries.

### chunk_3.md
## Recall audit
- 10 closed-book summaries written FROM MEMORY first, one line each with recalled page cites:
1. (p.202) Model 16 FRPS gate: do not use FRPS unless SQN ≥ 2.5; once the initial bet is MaxDD-based, FRPS never beat percent risk even on a great system — the real lesson is simulating maximum drawdown; market's money likely matches it and is simpler. — matches.
2. (p.203) FRPS checklist: simulate 100 trades several hundred times; INC = capital-willing-to-lose ÷ max drawdown; circuit breaker at half the max simulated DD → paper trade until recovery; 100% dampening until familiar; beginners cap units at 0.5% risk. CORRECTED: first set delta from the AVERAGE simulated drawdown; digest: use the PEAK maximum drawdown across all simulations (not the average), and delta = half of that peak.
3. (p.208) Table 14-1 (heat with <1% ruin chance, SQN 1-7 × DD 5%-50%): SQN4 @ 25% DD → 2.4% while the narrative says 3% (text/table mismatch, ocr?); SQN1 @ 25% → 0.2%; SQN7 @ 50% → 9.8%. — matches.
4. (p.209) Table 14-2 (<10% ruin): SQN4 @ 25% → 4.8% (narrative 6.2%, mismatch); 10 correlated positions → ≤0.62% each and ~10% ruin odds remain; heat ceilings: 5R worst case → ~20%, 2R → conceivably 50%. CORRECTED: first recalled SQN1 @ 25% as 0.2% (the Table 14-1 value); Table 14-2 row gives 0.4%.
5. (p.213) Model 20: Table 14-5 — median max DD 38R, 10% chance ≥60R, 1% ≥93R; risk% = DD% ÷ max R-DD (25%/60R = 0.4%; 25%/93R ≈ 0.27%); five-step procedure; "-7TIR" OCR garble = −71R. — matches.
6. (p.214-215) Model 21 scaling out: gold case — $200k, 4 contracts, open risk $4,000 → $12,000 after the move; 3% cap = $6,480 → sell 2, keep 2; sell contracts rather than raise stops; volatility example trims corn 5 → 4 at the 2% vol cap; no buy-backs on temporary decreases (Basso). — matches.
7. (p.216-217) Model 22 Basso-Schwager: 720 CTAs, 79 alive in 1983, all 79,079 three-manager combos; static 13.27%/yr vs rebalanced 12.62%, DD 34.26% → 28.29%; lever rebalanced 1.211× → 15.28% at equal DD; Schwager's two flaws; 5-CTA groups cut risk 38.6%, 10-CTA 45.3%; SQN-weighted allocations (2.7/4.1/5.7 → 10/30/60). — matches.
8. (p.233-234) Models 29-30: win%-based F = p − (1−p) assumes 1:1 payoffs (60% → 20% risk → quick ruin); Kelly% = W − [(1−W)/R], example W=0.5/R=2 → 25%; the old "80% of Kelly ÷ positions" practice is withdrawn (skewed R-distributions make it ruinous); avoid Kelly — built for two-outcome bets. — matches.
9. (p.234-237) Model 31 optimal f: HPR_i = 1 + f × (return_i ÷ worst losing trade); TWR = product of HPRs; scan f 0.01-1.00; worked sample (0.22, 0.12, −0.30, 0.15, −0.10) peaks at f = 0.15 (TWR 1.0214); simulation at ~15% risk → 42.5% ruin on a system Tharp says avoid entirely. — matches.
10. (p.252-253) Anderson two-tier: marble bag 10×−1R / 10×+1.5R (E 0.25R, 10 trades/mo); 0.6% bet → <0.2% ruin; 4% → best median but 40% ruin; start 0.6%, switch to 4% once up ≥15% → 2-year sim: 0.2% stop chance, +155% median. — matches.
- Diff pass: all 10 summaries re-checked against chunk_3.md; Table 14-1/14-2 rows verified against digest lines 53-60 (mismatch flags preserved as (ocr?), not resolved); Table 14-5 probabilities verified line 86; FRPS step order verified lines 21-32; Basso study numbers verified lines 105-112.
- drift=0 after 2 corrections over 10 summaries.

### chunk_4.md
## Recall audit
- 10 closed-book summaries written FROM MEMORY first, one line each with recalled page cites:
1. (p.301) Multi-account sizing: treat each account separately (a $20k IRA at 1% = $200 risk); lumping $900k against the IRA implies 45% of it per position; Q26: three correlated systems at 2% each → risk one-third of the single-system level (~0.67%) or trade only the highest-SQN system. — matches.
2. (p.304) Q30 (5-Day Momentum, fixed $2 stops sized by 1% ÷ ATR): ATR 2.00 → 500 shares → $1,000 loss at stop; ATR 5.00 → 200 shares → $400 — fixed-stop + volatility-sizing mismatch makes slow stocks risk more; fix = percent-risk sizing (0.2%-0.7% with tight stops) or ATR-sized stops. — matches.
3. (p.306) Q33 (sell half when reward = initial risk, stop to breakeven, trail rest) is on the avoid list: biggest losses at full size, best trades at half size; exception for market-based targets (half at 3R + trail); if the true objective is ruin-minimization use Ch14 techniques instead. — matches.
4. (p.307) Q34 formula: risk 2.5% of starting equity + 5% of profits (equity $125k with $100k start → $2,500 + $1,250); below start, 2.5% of equity only; a claimed 0.028% chance of 16 straight losses (ocr?) actually occurs in ~1% of 100-trade runs; full R-distribution required; expect ~half of backtest efficiency live. — matches.
5. (p.308) Q36 Larry Williams formula: contracts = Account × multiplier ÷ largest loss; multiplier 0.15 default, 0.06 conservative, 0.08-0.12 aggressive; ≈ 8-15% of account ÷ largest loss; "basically a simple version of optimal f"; ignores correlated positions; only fits max-gain objectives. — matches.
6. (p.318) Appendix I protocol: 26 systems (3-1..3-6, SQN1..7, 11-1..11-7, 13-1..13-6); each run 10,000 × 100-trade sims, size stepped from 0.2% up to breakdown; SQN1-7 convention: ruin −50%, goal +200%. — matches.
7. (p.321) Standard System-Summary template: fields banded avg−5σ / avg / avg+5σ (ocr?). CORRECTED: first wrote "10-field" template; digest lists 13 fields (trades/month, win/loss ratio, expectancy, win%, losing streaks, DD(R), peak gain, ending gain, prob BE-or-better, trades to BE 95%, 95% DD duration, yearly gain R, avg yearly gain ÷ avg DD).
8. (p.343-347) Appendix SQN-ladder summaries: SQN5 (E 1.41, SD 2.83, 84% win) — prob BE 100%, 95% DD duration 0.9 months, gain/DD 19.7; SQN6 — yearly gain 710.2R, gain/DD 40.5, 0.56-month DD duration; SQN7 — gain/DD 73.8, 0.2-month duration; appendix cells heavily (ocr?)-garbled throughout. — matches.
9. (p.380-381) Appendix II t-table (one-tailed): SQN read against t thresholds; worked example — SQN 1.85 from 100 trades read on the 61-trade (df=60) row: >1.671 → significant at 0.05, <1.980 → not at 0.025; footnote says df = N−1 (100 trades → 99 df) while the example uses df=60 — internal oddity flagged, not counted as summary drift; normality assumption makes the t-score a rough estimate. — matches.
10. (p.387-393) Glossary anchors: open risk = another word for portfolio heat; portfolio heat generally should not exceed 20%; objectives = goal and/or worst-case DD ("the purpose of position sizing is to help you meet your objectives"); complete system = 5 parts including sizing (p.391); closing note: worst-case planning through sizing "will usually guarantee that you will survive as a trader" (p.393). — matches.
- Diff pass: all 10 summaries re-checked against chunk_4.md; template fields verified digest line 101; SQN-ladder rows verified lines 174, 181, 188; t-table row verified line 293 and worked example line 297; appendix OCR status (pages 321-332, 335-348, 351-364, 367-378 = the 52 needs_ocr pages) confirmed against chunk_4.json.
- drift=0 after 1 correction over 10 summaries.

**Book-level audit result: 40 closed-book summaries total, drift=0 after 7 corrections.**

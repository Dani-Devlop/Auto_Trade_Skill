# chunk_1 pages 1-100

## Coverage
- actionable: 75 pages (13-15, 22, 24-53, 56-58, 60-95, 98, 100)
- skipped: 25 pages (p.1 title page; p.2 copyright page; p.3 dedication; p.4 blank; p.5 TOC; p.6 TOC; p.7 TOC; p.8 TOC; p.9 TOC; p.10 TOC; p.11 TOC; p.12 blank; p.16 blank; p.17 acknowledgements — historical attributions only (Seykota "60% psychology, 30% position sizing, 10% systems"); p.18 acknowledgements — nuggets preserved here: Tharp learned to "favor simulation over backtesting" (Spear workshops); optimal bet size = "one that would come closest to producing bankruptcy" (Johari); p.19 acknowledgements; p.20 Part I divider; p.21 decorative/blank part-opener (OCR noise only); p.23 Chapter 1 divider; p.54 OCR-blank — likely Figures 3-1/3-2/3-3 (Systems SQN1-3) not captured, needs_ocr; p.55 OCR-blank — figure continuation, needs_ocr; p.59 Chapter 4 divider; p.96 Part II divider; p.97 blank; p.99 Chapter 6 divider)

## Distilled notes

### p.13 (actionable)
- [principle/sizing] Core thesis: "The purpose of position sizing is to meet your objectives." Infinite objectives → infinite valid sizing approaches; objectives must be defined BEFORE building the system and the sizing routine (p.13).
- [definition/system_design] SQN (System Quality Number™) introduced as Tharp's method to quantify system quality; the higher the SQN, the easier it is to meet objectives via position sizing (p.13).
- [principle/sizing] Treat position sizing as a separate system overlaid on the primary trading system, whose job is objective-meeting (p.13).

### p.14 (actionable)
- [principle/psychology] Personal psychological work outranks this material (you are the source of success); psychological biases and insufficient funds are the two practical blockers to sound position sizing (p.14).
- [analysis/psychology] Barrier asymmetry: brokers require only money + a signed risk disclaimer; no test of expectancy, objectives, or sizing knowledge; most account openers lose money (p.14).

### p.15 (actionable)
- [checklist/psychology] Getting-started protocol: (1) open mind; (2) understand everything read (use book/web glossary); (3) master every exercise; (4) develop a plan integrating the material; (5) master yourself (p.15).
- [analysis/system_design] Book map: Part I golden rules + system evaluation; Part II sizing basics/models; Part III using sizing to meet objectives; Part IV misc (what to avoid, software, integration) (p.15).

### p.22 (actionable)
- [analysis/system_design] Part I roadmap: Ch1 golden rules; Ch2 risk/R-multiples; Ch3 system-quality evaluation; Ch4 think like a statistician — system = distribution of R-multiples with mean (expectancy) and SD → lets you predict future performance and detect a broken system; Ch5 biases that block applying any of it (p.22).

### p.24 (actionable)
- [example/risk] Tharp's first trade (1962, age 16): Poloron at $8 × 100 shares ($800); rose to $20 (+150%), had no exit rules, fell below entry; averaged down at $4 and $2 (total $1,400, 300 shares); company went bankrupt, stake → 0 (p.24).
- [analysis/risk] Workshop poll: typically at least half of attendees have owned stock that became worthless — bankruptcies are common, so pure stock selection is a weak edge (p.24).

### p.25 (actionable)
- [warning/risk] Five mistakes in the story: (1) no initial risk parameters; (2) no profit-taking mechanism; (3) no position sizing — risked 100% of capital in one stock; (4) added to a losing position; (5) no plan, no rules, no discipline (p.25).
- [rule/exit] If you cannot define initial risk, a 25% drop is usually sufficient evidence you are wrong; here initial stop = $2/share → exit at $6 (p.25).
- [rule/exit] 25% trailing stop as the profit-taking mechanism: exit = 25% below the highest price; stop ratchets up with new highs, never down (p.25).
- [parameter/sizing] Correct sizing for the story: with $2 risk/share, buy 4 shares → $8 total risk = 1% of $800; risking 25% ($200) is still far too high. 1962 context: $65 commissions each way + odd-lot surcharges made tiny positions impractical (p.25).

### p.26 (actionable)
- [table/exit] Table 1-1 — 25% trailing stop on $8→$20 stock: price→stop pairs $8→$6.00, $10→$7.50, $12→$9.00, $14→$10.50, $16→$12.00, $18→$13.50, $20→$15.00; on decline $18→stop stays $15.00, $16→$15.00, $14→out at $15.00 (p.26).
- [example/risk] Stopped outcome: +$7/share = 87.5% on cost, but 3.5R vs initial risk $2 ("a 3.5R profit"); without the stop, initial risk was $8/share so the $20 high was only a 1.5R paper gain (p.26).

### p.27 (actionable)
- [rule/risk] Golden Rule 1: never open a position without knowing your initial risk R — the exit point that preserves capital (initial stop loss). Example: $2/share risk on the $8 stock (p.27).
- [rule/risk] Golden Rule 2: define all profit/loss as multiples of initial risk (R-multiples): risk $100 → +$200 = 2R gain; risk $100 → −$150 = 1.5R loss (p.27).
- [rule/risk] Golden Rule 3: limit losses to 1R or less; moving your stop when price falls produces 4R+ losses that "can turn a great system into a losing system very easily" (p.27).
- [rule/risk] Golden Rule 4: average profits must exceed 1R. Worked case: one 10R win + nine 1R losses = net +1R despite a 10% win rate; at 1% equity risk/trade that is +1% overall (p.27).
- [rule/exit] Classic golden rule = rules 1-4: cut losses short, let profits run; Kahneman/Tversky Prospect Theory (2002 Nobel) shows humans have the natural opposite bias (p.27).
- [rule/system_design] Golden Rule 5: know your system as the mean (average R = expectancy) and standard deviation (variability) of its R-multiple distribution — most traders never do (p.27).

### p.28 (actionable)
- [formula/sizing] Expectancy = mean R-multiple of the distribution; E = 0.33R → after 20 trades expect ≈ +6.6R (p.28).
- [definition/risk] SD of R = variability across ~20-trade samples: small SD → sample results similar; large SD → samples differ widely (p.28).
- [parameter/risk] Worked case: E = 0.33R with SD = 3R → only ~65% probability of being profitable after 20 trades (footnote p.29: derived from simulating 5,000 sets of 20 trades) (p.28).
- [rule/system_design] Golden Rule 6: define core objectives — (a) profit goal, (b) ruin definition (equity level at which you stop trading); both are prerequisites for computing optimal position size (p.28).
- [rule/sizing] Golden Rule 7: practice proper position sizing — invest a percentage of equity so you invest more as you win and less as you lose; optionally start at a ruin-safe fraction and switch to a larger percentage once equity is high enough (p.28).
- [rule/validation] Golden Rule 8: compute SQN to guide sizing (higher SQN = easier to meet objectives); also simulate trading the system ≥100 times (Secrets of the Masters™ game v4.0 accepts your R-multiples; do 50-100 runs) (p.28).

### p.29 (actionable)
- [rule/system_design] Golden Rule 9: know the big picture (factors driving the market), have a way to measure them, run a business plan exploiting them, and maintain 3-4 systems that satisfy rules 1-8 (p.29).
- [rule/psychology] Golden Rule 10: follow the ten tasks of trading and master yourself — the enabler of all other rules (Peak Performance Course core) (p.29).

### p.30 (actionable)
- [definition/risk] Risk definition (this book): how much you lose per unit (share/contract/minimum unit) if wrong about the position = initial Risk (R or 1R); this risk is controllable — unlike Wall Street's volatility-based risk concept (p.30).
- [example/risk] Ex1: buy $50, exit $40 → 1R = $10/share; 100 shares → total risk $1,000. Ex2: same entry, exit $48 → 1R = $2/share (p.30).
- [example/risk] Ex3: $24 stock with 25% trailing stop → initial exit $18 → 1R = $6/share (p.30).

### p.31 (actionable)
- [example/risk] Ex4: soybeans at $5.20/bu, 10¢ stop, 5,000 bu contract → 1R = $500/contract. Ex5: FX minimum unit $10,000, exit at −$1,000 → 1R = $1,000 (p.31).
- [definition/risk] R = initial risk PER UNIT (per share, per contract, or per minimum investment unit) — not total position risk (p.31).
- [rule/exit] All losses should be 1R or less: exit AT your stop; letting $50→$40 stop slip to a $30 exit = 2R loss — "avoid that possibility at all costs" (p.31).
- [example/risk] 10R template: $8 entry, $6 stop (1R = $2), sell at $28 → +$20/share = 10R (p.31).
- [checklist/risk] Exercises 1-4 (answers p.33): (1) $40 entry/$38 exit, gap-down, out at $31; (2) $40 entry/10% stop $36, sell $80; (3) $40 entry/$36 exit, sell $45; (4) $60 entry/$55 exit, hold to zero (p.31).

### p.32 (actionable)
- [checklist/risk] Exercises 5-10 scenarios: (5) $50 entry/$49 exit, sell $70; (6) $50 entry + 25% trailing stop, high $64, out $48; (7) option bought $3, 50%-drop stop, sold $12; (8) option bought $4.50, $3 stop, gaps down and expires worthless; (9) wheat $3/bu, exit $2.90, sold $4.50 (contract size irrelevant — R is a ratio); (10) breakout buy $40.35, exit $40 or 10% trailing stop, stopped at $51.48 (p.32).

### p.33 (actionable)
- [table/risk] Answers: (1) 1R=$2, −$9 → −4.5R; (2) 1R=$4, +$40 → +10R; (3) 1R=$4, +$5 → +1.25R; (4) 1R=$5, −$60 → −12R (never allow); (5) 1R=$1, +$20 → +20R; (6) 1R=$12.50, −$2 → −0.16R (following rules matters even when profit turns to loss); (7) 1R=$1.50, +$9 → +6R; (8) 1R=$1.50, −$4.50 → −3R; (9) 1R=10¢/bu, +$1.50 → +15R; (10) 1R=35¢, +$11.13 → +31.8R. Method: R-multiple = P&L ÷ 1R (p.33).
- [rule/risk] Total-risk method: when per-unit tracking is complex, compute R-multiples from TOTAL initial risk and total P&L after transaction costs — more accurate because costs are included (p.33).
- [example/risk] $100k account, 1% = $1,000 risk/trade: 500 shares @$40, stop $38; gap to $31 → −$4,500 − $24 costs = −$4,524 = −4.524R (vs −4.5R excluding costs) (p.33).

### p.34 (actionable)
- [rule/risk] Cost handling rule: subtract costs from profits / add to losses rather than building costs into 1R — simpler, essentially same result (p.34).
- [rule/sizing] Rounding rule: share count floors intended risk (90 sh × $11 = $990 vs $1,000 intended); divide R-multiple by INTENDED risk and round to one decimal — two-decimal precision is noise (p.34).
- [example/risk] Total-risk example 2: 250 shares @$40, 10% stop $36 → $1,000 risk; sell at $80 → $9,965 after $35 costs → 9.965R, round to 10R (p.34).
- [table/risk] Table 2-1 exercise design: 10 real trades, per-trade initial risk mostly $1,000 but $800/$600/$500 on three trades — R = trade's own P&L (incl. costs) ÷ that trade's own initial risk (p.34).

### p.35 (actionable)
- [table/sizing] Tables 2-1/2-2 answer key (transaction, risk, P&L incl costs → R): 400 CSCO@23, $1,000, $2,317 → 2.32R; 80 IBM@80, $1,000, −$813 → −0.81R; 300 VLO@50, $1,000, $3,413 → 3.41R; 400 HRB@51, $1,000, −$1,531 → −1.53R; 500 IRF@13, $1,000, $3,890 → 3.89R; 400 ISIL@16, $1,000, −$776 → −0.78R; 600 LSI@5.35, $1,000, $4,561 → 4.56R; 500 MYL@17.50, $500, −$567 → −1.13R; 400 ORL@31, $800, −$2,314 → −2.89R; 300 SRA@40.77, $600, $1,571 → 2.62R. Totals: risk $8,900 (avg $890); P&L $9,751 (avg $975.10); total 9.66R; expectancy 0.966R (p.35).

### p.36 (actionable)
- [rule/risk] No known initial risk → use AVERAGE LOSS as 1R: Table 2-3 five losses (−813, −1,531, −776, −567, −2,314) total −$6,001 → average loss $1,200.20 (20% above the true $1,000) (p.36).
- [table/risk] Table 2-4: same 10 trades rescaled with 1R = $1,200 → R-sequence 1.93, −0.68, 2.84, −1.28, 3.24, −0.65, 3.80, −0.47, −1.93, 1.31; total 8.11R; expectancy 0.811R (vs true 0.966R) — acceptable estimate (p.36).
- [condition/risk] Average-loss proxy is about as accurate as true risk ONLY when per-trade risk varies (not held at a fixed % of equity) (p.36).

### p.37 (actionable)
- [formula/sizing] Traditional (incorrect) expectancy: E = (AvgProfit × Pwin) − (AvgLoss × Plose) — gives $ per trade, not per $ risked; author flags his own 1st-edition formula as the (widely copied) source of the error (p.37).
- [formula/sizing] CORRECTED expectancy: E = {(AvgProfit × Pwin) − (AvgLoss × Plose)} ÷ AvgRiskAmount. Variables: AvgProfit/AvgLoss/AvgRisk in $ per trade; Pwin/Plose as fractions; result = $ gained per $ risked (p.37).
- [example/sizing] Worked example (10-trade sample): avg win $3,150.40 × 0.5 = $1,575.20; avg loss $1,200.20 × 0.5 = $600.10; difference $975.10; ÷ avg risk $890 → $1.096 per $1 risked (p.37).

### p.38 (actionable)
- [formula/sizing] Three expectancy variants, one sample: (a) avg profit ÷ avg risk = 1.096 (corrected formula); (b) avg loss used as avg risk = 0.811 (fallback when initial risk unknown); (c) average R-multiple = 0.966 (preferred/most accurate). Expectancy = mean R-multiple — always prefer (c) (p.38).
- [principle/sizing] R-to-percent bridge: risk a fixed 1% of equity per trade and expectancy-in-R ≈ % gain per trade — 0.966R → ~0.966%/trade; ~100 trades → ≈ +100% (more with compounding, since the 1% risk grows with equity) (p.38).

### p.39 (actionable)
- [formula/analysis] Variability procedure: compute SD of R alongside expectancy; Excel: put R-multiples in a column → fx → STATISTICAL → AVERAGE (expectancy), STDEV (SD). Table 2-2 sample result: mean 0.966, SD 2.66. Keep it updated weekly (p.39).
- [checklist/backtest] Trade-log spreadsheet columns (recommended setup): 1 # shares/contracts, 2 stock, 3 entry price, 4 stop price, 5 total risk, 6 % risk, 7 selling price, 8 P/L, 9 R-multiples, 10 R-multiples sorted (unlinked column) (p.39).

### p.40 (actionable)
- [table/backtest] Table 2-6 spreadsheet demo ($50k account, ~0.5%/1% risk ≈ $250/$500 per trade): 22 trades; totals: P&L $449.56, R total 10.68, expectancy 0.49, SD 3.14 (row detail OCR-noisy; aggregates verified) (p.40).
- [analysis/risk] Downside intuition: the 10-trade sample contained −1.13R then −2.89R back-to-back = −4.02R peak drawdown; five losses in a row is quite possible in a 50% system → −7R to −10R drawdown (p.40).

### p.41 (actionable)
- [table/risk] Five losses in a row at 10% risk (start $100,000; risk = 10% of remaining equity): R-sequence −0.82, −1.53, −0.78, −1.13, −2.89 → dollar losses −8,200, −14,045, −6,065, −8,101, −18,378 → equity $45,211 (total −7.15R, −$54,789). Warning: 10% is far too much risk for this system; most traders would wrongly conclude the system is broken (p.41).

### p.42 (actionable)
- [table/system_design] Sample systems (full populations known): System 3-1 = 7×−1R, 1×−5R, 2×+10R (20% win, 25 trades/mo); 3-2 = 10×−1R, 10×+1.3R (50% win, 75/mo); 3-3 = 1×−10R, 9×+1R (90% win, 60/mo) (p.42).
- [process/analysis] Exercise protocol: pick your preferred system by gut, rank all six, write down selection criteria — exposes method-dependence of "best system" judgments (p.42).

### p.43 (actionable)
- [table/system_design] Systems 3-4 = 55×−1R, 12×−2R, 3×−5R, 5×+1R, 4×+5R, 3×+10R, 3×+25R (17.6% win, 12 trades/mo); 3-5 = 18×−1R, 2×+50R (10% win, 15/mo); 3-6 = 2×−10R, 4×−5R, 10×−1R, 5×+3R, 2×+15R, 1×+30R (33.3% win, 35/mo) (p.43).

### p.44 (actionable)
- [table/analysis] Method 1 — rank by win rate: 3-3 (90%) > 3-2 (50%) > 3-6 (33.3%) > 3-1 (20%) > 3-4 (17.6%) > 3-5 (10%) — the naive retail method; picking 3-3 means picking a long-run loser (p.44).
- [table/analysis] Method 2 — rank by expectancy: 3-5 4.10 > 3-6 1.04 > 3-1 0.80 > 3-4 0.42 > 3-2 0.15 > 3-3 −0.10 (R units). Expectancy is often inversely related to win rate — a key reason retail loses (p.44).
- [warning/analysis] Expectancy (even with win rate) is "one of the most naive ways to evaluate systems" (p.44).

### p.45 (actionable)
- [formula/analysis] Method 3 — Expectunity = expectancy × number of trades (per month) = expected monthly gain in R: 3-5 4.10R×15 = 61.5R; 3-6 1.04R×35 = 36.4R; 3-1 0.8R×25 = 20R; 3-2 0.15R×75 = 11.25R; 3-4 0.42R×12 = 5.04R; 3-3 −0.1R×60 = −6.0R. At 1% risk: ≈ +60%/mo (3-5), ≈ +35%/mo (3-6) IF samples are representative (p.45).

### p.46 (actionable)
- [process/backtest] Method 4 — drawdown ranking: simulate 100 trades × 10,000 runs per system; rank by average (median) largest drawdown and by worst drawdown, both in R. Table 3-6 single-month demo of System 3-1: worst cumulative −11R; sample expectancy 0.72R vs 0.80R population (p.46).

### p.47 (actionable)
- [table/backtest] Table 3-7 drawdown ranking (10,000 × 100-trade sims, R units; avg | worst | expectancy): 3-2 −8.7 | −34.8 | 0.15; 3-5 −26.5 | −96 | 4.10; 3-1 −27.6 | −99 | 0.80; 3-4 −41.8 | −129 | 0.42; 3-3 −42.2 | −184 | −0.10; 3-6 −53.4 | −199 | 1.04. Lowest-expectancy system (3-2) is by far best on drawdowns; 2nd-best expectancy system (3-6) is worst (p.47).
- [formula/sizing] Method 5 — SQN FORMULA: SQN = (Expectancy ÷ Standard Deviation of R) × √(Number of Trades). Equivalent to a t-score testing expectancy > 0 (p.47).

### p.48 (actionable)
- [table/sizing] Table 3-8 SQN with N = trades/month (E/SD × √N): 3-2 = 0.13×8.66 = 1.13; 3-5 = 0.26×3.87 = 1.01; 3-1 = 0.16×5 = 0.80; 3-6 = 0.12×5.92 = 0.71; 3-4 = 0.08×3.46 = 0.28; 3-3 = −0.03×7.75 = −0.23. SQN top-2 matches the drawdown method's top-2 (p.48).
- [table/sizing] Table 3-9 SQN with fixed N=100: 3-5 2.60 > 3-1 1.60 > 3-2 1.30 > 3-6 1.20 > 3-4 0.80 > 3-3 −0.30. At equal N, SQN reduces to the E/SD ratio alone (p.48).
- [rule/sizing] SQN basis rule: compare systems on trades generated per YEAR (requires ≥1 year of trade data); the book's later sizing guidelines use the N=100 convention (p.48).

### p.49 (actionable)
- [table/analysis] Table 3-10 rankings by all six methods: win-rate crowns the negative-expectancy system; expectancy & expectunity favor 3-5; R-drawdown and SQN(trades/mo) favor 3-2; SQN(100 trades) favors 3-5 — evaluation method choice flips the "best system" (p.49).
- [condition/backtest] Caveat: the six toy systems use complete populations (true mean/SD) — real traders never have this luxury; sample statistics will drift (p.49).

### p.50 (actionable)
- [table/sizing] Table 3-11 SQN RATING SCALE (N=100): <1.0 probably very hard to trade; 1.01-2.00 average (needs ≈1.7 to be statistically significant); 2.01-3.00 good (significantly different from 0); 3.01-5.00 excellent; 5.01-7.00 superb (few exist); ≥7.01 Holy Grail (p.50).
- [example/sizing] Benchmarks: Sjuggerud True Wealth newsletter SQN ≈3 (monthly cadence, extreme liquidity constraints); Tharp efficiency system (long-only, 25% trailing stop) SQN 4.08 over 23 trades Jul 2006-Jul 2007 (quiet up-market; failed in sideways-volatile); Ken Long ETF systems >5. Most traders' systems score ≤1.75 — do not be discouraged (p.50).
- [warning/sizing] High-SQN trap: you probably have not yet seen the system's worst-case loss; a single 5R psychological loss can badly damage equity because position sizing was overestimated from the high SQN — understand the statistical assumptions first (p.50).

### p.51 (actionable)
- [parameter/sizing] N definition: trades per fixed period (a year) — speed matters: 100 trades/week ≫ same 100 trades over 3 years. Example: E 0.35 with 100 trades/mo → 35R/mo (SQN 2) vs E 1.25 with 2.78 trades/mo → 3.47R/mo (SQN 3); most people still prefer the fast system (p.51).
- [parameter/sizing] Small-sample SQN floors to call a system "good": 10 trades → ≥3.50; 20 trades → ≥3.00; 30 trades → ≈2.50; even 30 trades is small — only an inkling (p.51).
- [rule/sizing] N-cap honesty: Ken Long system reported SQN 13 after 38 trades used multiplier 10 (√100) instead of √38 = 6.16; the fair statement at 38 trades is "looks like" Holy Grail, SQN ≈ 8; do not assume quality persists over the next 62 trades (p.51).

### p.52 (actionable)
- [warning/backtest] SQN overestimation with many trades: 20-year backtest → 198 trades, mean 0.39R, SD 1.06 → SQN 5.19 ("superb"); but E/SD = 0.368 and 0.368×√100 = 3.68 — good, not superb (p.52).
- [rule/sizing] SQN N-CAP FIX (parametrized): if <100 trades, use SQN with N = number of trades per year; if >100 trades, compute SQN' = (E/SD) × 10 (i.e., pretend N=100). Slightly conservative — deliberately prevents overestimation (p.52).
- [formula/validation] SQN = t-score of the sample mean vs an assumed mean of 0; with positive expectancy, a 95%-significant t-score rejects the "zero/negative return" hypothesis; larger SQN → more likely significant (t-tables in Appendix II) (p.52).

### p.53 (actionable)
- [warning/backtest] t-score assumes normality; R-multiple distributions have fat tails (1-2 huge trades often dominate profits) — t-score is still a rough quality estimate; 10-20 trade samples cannot establish statistical validity, only "good start" (p.53).
- [parameter/backtest] 30 trades = conventional minimum to begin reflecting the population (p.53).
- [condition/backtest] Representativeness example: 200 high-tech trend-following trades from 1998-99 looked like a "monster" system; it would have been ruined in 2000-02. Always ask what kind of markets produced the sample (p.53).
- [definition/analysis] SIX MARKET TYPES (per product, per your timeframe): up-volatile (1999 stock market), up-quiet (smooth, near straight-line advance), sideways-volatile (2004), sideways-quiet (early 2005), down-volatile (NASDAQ 2000), down-quiet (slow-grind bear that "eats you to death" if long) (p.53).

### p.56 (actionable)
- [figure/analysis] Figure 3-4 System SQN4 (N=100): count/R-multiple buckets 4×−5R, 8×−2R, 10×−1R, 40×1R, 31×2R, 4×5R, 3×10R; expectancy 1.06, SD 2.66, win% 78.0, win/loss ratio 0.93, SQN 3.98 (p.56).
- [figure/analysis] Figure 3-5 System SQN5: 3×−5R, 4×−2R, 9×−1R, 42×1R, 33×2R, 5×5R, 4×10R; expectancy 1.41, SD 2.83, win% 84, W/L 1.03, SQN 4.98 (p.56).
- [figure/analysis] Figure 3-6 System SQN6: 1×−5R, 6×−2R, 11×−1R, 31×1R, 23×2R, 22×5R, 6×10R; expectancy 2.19, SD 3.65, win% 82, W/L 1.94, SQN 6 (p.56).
- [warning/backtest] OCR gap: PDF pages 54-55 are blank in OCR and almost certainly hold Figures 3-1/3-2/3-3 (Systems SQN1-3). Partial recovery from Table 3-13 (p.58): SQN1 E 0.76R win 22%; SQN2 E 0.32R win 72%; SQN3 E 0.45R win 64% (p.56).

### p.57 (actionable)
- [figure/analysis] Figure 3-7 System SQN7: 1×−5R, 3×−2R, 6×−1R, 24×1R, 25×2R, 25×5R, 16×10R; expectancy 3.42, SD 4.89, win% 90, W/L 2.35, SQN 6.99 (p.57).
- [analysis/sizing] How to raise SQN: SQN correlates strongly with win rate; adding ONE huge R-multiple raises expectancy but raises SD more — adding two 30R winners to a system (E 1.1, SQN 4.51) → E 2.13, SD 5.99, ratio 0.355, SQN(100) 3.55: SQN fell >20%. To lift SQN toward 5, add SMALLER winners instead (p.57).

### p.58 (actionable)
- [table/analysis] Table 3-13 SQN1-7 ladder (E, win%, +R−−R, ratio +R:−R): SQN1 0.76R/22.0%/76R/1.41; SQN2 0.32R/72.0%/32R/1.58; SQN3 0.45R/64.0%/44.5R/1.99; SQN4 1.06R/78.4%/106R/3.30; SQN5 1.41R/84.0%/141R/5.41; SQN6 2.19R/82.0%/219R/8.82; SQN7 3.42R/90.0%/342R/21.11. The gross-positive-R : gross-negative-R ratio is the most predictive of SQN; marginal SQN improvement gets exponentially harder as SQN rises (p.58).
- [rule/sizing] Rule of thumb (note 3): don't trade a system until SQN ≥ 2.5 (N=100 basis); equivalent shortcut: E/SD ratio ≥ 0.25 = makings of a good system (p.58).
- [example/validation] Note 2 counter-example: a system with E 0.07 (looked terrible) scored SQN 2.21 because it generated 603 trades at 78% reliability — trade frequency + reliability can rescue low expectancy (p.58).

### p.60 (actionable)
- [warning/backtest] Backtesting yields ONE historical sample; iterating parameters until results look profitable is unthought-out curve fitting — "usually a prescription for disaster" (p.60).
- [checklist/backtest] Six post-backtest questions: (1) is the sample representative? (2) is the system valid? (3) what to expect in the future (drawdowns, earnings, variability)? (4) which market types does it work in? (5) what if trades are multiple and correlated? (6) how to position size to meet objectives? (p.60)

### p.61 (actionable)
- [parameter/backtest] Sample-size floors: ≥30 trades to begin estimating the population; 100 better; 500 better still (p.61).
- [checklist/backtest] Representativeness checklist: (1) know the system's purpose (trend-following → should work in trends; check up vs down trends, volatile vs quiet); (2) sample ≥30 trades from EACH of the six market types → ≥180 trades minimum; 500 trades from only up-quiet/up-volatile markets proves nothing about other regimes (p.61).
- [condition/entry] Filters may restrict trading to acceptable market types (pollster analogy: sample only the sub-population you will actually trade) (p.61).

### p.62 (actionable)
- [rule/entry] Market-filter example (bear-market fund strategy): require (a) 1-2-3 model in red-light mode, (b) all three major indices down over last 5 weeks, (c) weekly S&P 500 drop ≥2.5% (volatile). No signals 2003-2006 because S&P seldom moved >1.5%/week (p.62).
- [process/validation] Validity via Monte Carlo: draw 100 samples of your 30 trades; measure % of samples making money. 95% profitable → statistically significant (≈1 losing month per 2 years); System 3-1 is profitable in ~85% of 30-trade samples (10,000 sims) despite a sub-par SQN; 85% → ~2 losing months/yr; 75% → 3; most traders want ≥75% (p.62).

### p.63 (actionable)
- [formula/validation] Significance alternative: plug actual trades-per-year as N into SQN → t-score; reject the "system won't make money" hypothesis when p < 0.05 (Appendix II thresholds) (p.63).
- [process/backtest] Question-3 method: feed the R-multiple distribution into a Monte Carlo simulator (Chris Anderson's Know Your System) to answer: max R drawdown + probability of a 20R drawdown in 100 trades + its duration; probability of ≥10-loss streaks in 100 trades; when the system is broken; and (Part III) sizing (p.63).
- [checklist/backtest] DIY simulation options: (1) marble bag holding the system's R-multiples, (2) Secrets of the Masters™ game, (3) Chapter 17 simulators. Example run size: 10,000 simulations of 130 trades (p.63).

### p.64 (actionable)
- [process/backtest] Monte Carlo mechanics: draws are WITH replacement — the plugged-in R distribution is treated as the population (valid only after questions 1-2 pass); even a 1%-probability 20R trade can be drawn repeatedly (p.64).
- [figure/backtest] Figure 4-1: 10,000 simulated equity curves in R units — middle curve = average expectation; the envelope of extremes teaches what to expect (image from Know Your System software) (p.64).
- [example/risk] R-drawdown anatomy: sequence +1R, +2R, +10R (equity peak), −2R, +1R, −3R, +1R, −2R, −1R, −1R, −5R (trough: cumulative −12R), then +2R, +2R, +1R, +10R, +5R → new peak; a new losing streak before the recovery peak makes peak-to-trough worse than −12R (p.64).

### p.65 (actionable)
- [process/backtest] Drawdown procedure: per simulated run (e.g., 200 trades) record max peak-to-trough R drawdown; repeat ≥100 times (author runs 10,000); report average drawdown and probability of ≥XR drawdowns (Figure 4-2) (p.65).
- [figure/backtest] Figure 4-2: simulator drawdown panel — drawdown(R) vs probability of exceeding, median drawdown, cumulative probability (panel numbers OCR-garbled; procedure text reliable) (p.65).
- [figure/backtest] Figure 4-3: losing-streak panel — probability + cumulative probability per streak length, plus average/median/max consecutive losses (p.65).

### p.66 (actionable)
- [parameter/risk] Example-system simulation results: average ≈6 consecutive losses, max ≈15; average drawdown ≈30R, worst ≈162R (example figures; sobering but average/worst-case only) (p.66).
- [example/validation] Break-detection case: 8-year test (2,000 trades) showed 70% winners, worst streak 11; live trading then hit 52% winners with an 8-loss streak in 84 trades — judged NOT broken: the streak itself depresses hit rate and 8 < 11 outer boundary (p.66).

### p.67 (actionable)
- [formula/analysis] Upside without simulation: expected gain = expectancy × number of trades; E 0.78 × 130 trades ≈ +101.4R; simulations show ~95% chance of being up ≥+20R after 130 trades (p.67).
- [checklist/analysis] System Summary (Figure 4-4) fields: win/loss ratio; expectancy ±1 SD; average losing streaks; peak gain ±1 SD; ending gain ±1 SD; probability of break-even or better (example 76%); 95% drawdown duration (example 9.6 months); yearly gain in R (example 96.0R at 10 trades/month); avg yearly gain ÷ avg drawdown (example values OCR-partial) (p.67).

### p.68 (actionable)
- [analysis/system_design] Use the System Summary against objectives: can you tolerate the simulated drawdowns, and does the expected gain justify them? (p.68)
- [figure/analysis] Figure 4-5: six market types grid — {up, sideways, down} × {volatile, quiet}; a 3×3 variant with "normal" gives nine types (p.68).
- [process/backtest] Question 4: test the system across market classifications and instruments; a 1996-99 NASDAQ-only test says nothing about 2000-02 unless the system also trades short (p.68).

### p.69 (actionable)
- [parameter/analysis] S&P 500 volatility stats (weekly (high−low)/close, Jan 1995-Dec 2005, 580 weeks): mean 3.3%/week, SD 1.85%; weekly close-to-close change mean +0.15%, SD 2.29% (p.69).
- [definition/analysis] 13-week regime rule: quiet period = ≥7 weeks below the mean weekly volatility; volatile period = ≥8 weeks above the mean (7-week borderline counted as quiet to keep two classes) (p.69).

### p.70 (actionable)
- [table/analysis] Table 4-1 quarterly quiet/volatile classification 1995-2005: 2005 had only 2 of 52 weeks above the mean, 2004 had 5, 1995 had 1 (extended quiet); Apr 2002-Mar 2003 had 43 of 52 weeks above the mean (extended volatile); Jul 1998-Mar 2000 nearly all quarters volatile (p.70).

### p.71 (actionable)
- [parameter/analysis] Nine-type thresholds (S&P 500): volatile week >5.15%; quiet week <1.45%; normal 1.46-5.14% (mean ±1 SD ≈ 68% normal — author dislikes this classifier as it makes almost everything "normal"). 2005: 10 quiet weeks, 0 volatile; 2002: 19 volatile, 1 quiet (p.71).
- [table/analysis] Table 4-2 regime counts 1995-2005 (44 quarters): volatile = up 4, sideways 7, down 5 (16 total); quiet = up 18, sideways 8, down 2 (28 total). Down regimes are volatile 5/7 vs up regimes 4/22 (p.71).
- [analysis/analysis] Secular context: since the 2000 secular bear start (excl. 2006): 5 down, 11 sideways, 8 up quarters → 67% down/sideways; prior 5 bull years: 14 up, 4 sideways, 2 down → 70% up. Secular bears last 15-20 years with falling P/Es (note 5). Author finds visual chart inspection superior to algorithms for direction (p.71).

### p.72 (actionable)
- [table/analysis] Table 4-3 quarter-by-quarter direction × volatility for 1995-2005 (e.g., Oct-Dec 2005 Up-Quiet; Apr-Jun 2005 Sideways-Quiet; Jan-Mar 2003 Sideways-Volatile; Jul-Sep 2002 Sideways-Volatile; Jul-Sep 1997 Sideways-Volatile) (p.72).
- [process/analysis] Per-regime SQN workflow: accumulate ≥30 trades per market type → compute SQN per type → compare (feeds Table 4-4) (p.72).

### p.73 (actionable)
- [table/analysis] Table 4-4 System X SQN by regime: up-volatile 1.73, up-quiet 4.32 (up avg 3.03); sideways-volatile −1.13, sideways-quiet 0.78 (sideways avg −0.18); down-volatile 1.65, down-quiet 4.45 (down avg 3.05); overall printed 1.94 (ocr? arithmetic gives 1.97). Filtering to quiet trending regimes → SQN >4 in both: a mediocre all-weather system becomes excellent via regime selection (p.73).
- [process/backtest] Minimum DIY validation: even without simulation software, run ≥100 single simulations of a year's worth of trades and log key statistics per run (p.73).

### p.74 (actionable)
- [warning/portfolio] Correlated-position risk: simulators assume one trade at a time, but 20+-position portfolios move together ("all ships fall with a falling tide" — Sjuggerud); July 2007 case: portfolio +5% mid-month, −1% by Jul 31 after the Jul 26-27 plunge (author held ~60% cash). Size as if ALL trades could move against you at once (p.74).
- [checklist/system_design] 9-point system-knowledge summary: (1) predetermined worst-case exit defines R; (2) results expressed as R-multiples; (3) system characterized by mean/SD of its R distribution; (4) SQN = (E/SD)×√N; (5) high SQN + reliable, representative data → system makes money; (6) know performance in all six market types; (7) one good sample from enough markets approximates the population; (8) simulate: % profitable samples, average worst drawdown (R), streak sizes, expected gains, gain/drawdown ratio; (9) position-size so you can live through worst case incl. simultaneous adverse moves (p.74).

### p.75 (actionable)
- [example/system_design] Probability-thinking profile: 39% win rate, E 2.34R, SQN 4.82 in trending markets; trend filter = price above 50-day MA which is above 200-day MA (reverse for downtrend shorts); expect up to 20 consecutive losses in 100 trades; average yearly max drawdown ≈−32R, worst ≈−61R. Consequence: ignore single-trade outcomes; survive worst case through position sizing (Ch 14) (p.75).

### p.76 (actionable)
- [analysis/psychology] Information-overload math (Anderla): information doubled in 1,500 years (Jesus→DaVinci), again by 1750, again by ~1900, ~5-year doubling in the 1960s, <1 year with the Internet; humans absorb ~12% of available visual information; a trader may face ~1,000,000 bits/second; conscious capacity ≈ 7 (±2) chunks (p.76).
- [definition/psychology] Judgmental heuristics = mental shortcuts that generalize, delete, and distort; necessary for decisions, dangerous when unrecognized; their primary use is preserving the status quo of existing beliefs (p.76).
- [principle/psychology] Eckhardt (New Market Wizards): progress comes from seeking faults in your theories, not proving them — actively disprove your market beliefs (p.76).

### p.77 (actionable)
- [analysis/psychology] Bias 1 — Locus of Control / Lotto Bias: investors fixate on the one element they feel controls outcomes — picking the right stock/entry — exactly like Lotto players picking "their" numbers (p.77).

### p.78 (actionable)
- [analysis/psychology] Lotto bias market-wide: ~30% of stock-market books have "picking" in the title; TV interviews ask "what stocks are you picking"; mutual funds stay ≥95% invested; analysts are paid to pick. Result: losers blame selection and never learn exits/position sizing (p.78).

### p.79 (actionable)
- [rule/psychology] Lotto-bias antidote: your real control is at EXITS — predetermined stops keep losses ≤1R; trailing stops let many profits exceed 1R (p.79).
- [analysis/psychology] Bias 2 — Need to Be Right: schooling (70% = failure, A = 94%+) installs a compulsion to be right; in markets "being right" becomes refusing to admit a losing trade (p.79).

### p.80 (actionable)
- [analysis/psychology] Loss-avoidance spiral: $50 stock, stop $45 → rationalize ("temporary setback") → $40 (−2R) → $35 (−3R) → tax-loss rationalization → stop looking at it (brokerage-statement nightmare joke) (p.80).
- [analysis/psychology] Prospect Theory (Kahneman/Tversky, 2002 Nobel): people become MORE risk-tolerant when behind (won't cut losses) and LESS risk-tolerant when ahead (won't let profits run). Trailing-stop failure example: sells a $55 winner at $50.50 for +$0.30 under a 10% trailing stop; stock dips to $49.90 then runs to $75 (p.80).

### p.81 (actionable)
- [table/psychology] Table 5-1 "need to be right" R-distribution (10 trades): +0.1, −3.0, +0.2, +0.2, +0.4, −4.0, +0.2, +0.1, +0.3, −3.0 → total −8.5R; 70% winners but 7 wins = +1.5R vs 3 losses = −10R → −8.5% at 1% risk per trade (p.81).
- [table/psychology] Table 5-2 golden-rule distribution (10 trades): −1, +3, −1, −1, −1, +4, −1, −1, −1, +3 → total +3R at a 30% win rate → +3% at 1% risk (p.81).

### p.82 (actionable)
- [rule/psychology] Antidote: redefine "right" as following rules; a MISTAKE = not following your rules. Two majors: (a) not taking the planned ≤1R loss when hit; (b) taking profits early instead of honoring the trailing stop. Think in probabilities; just follow the system (p.82).

### p.83 (actionable)
- [analysis/psychology] Bias 3 — Percent Gain: "up 150%" headlines invite imagining whole-portfolio gains. Real math (25% trailing stop): $10 entry, stop $7.50 (1R = $2.50); at $25 paper profit = 6R, but realized exit at the $18.75 stop = $8.75 = 3.5R = +3.5% at 1% risk (p.83).
- [example/psychology] Advisory-claim decoding: "$10,000 into $40,000" meant risking $10k per recommendation → +4R total; over 20 recommendations → expectancy 0.2R → ≈ +4%/yr at 1% risk. Option "up 300%" = 3R (premium at risk) ≈ +3% at 1% risk. Advisors quote winners only (p.83).

### p.84 (actionable)
- [table/psychology] Table 5-3 newsletter cherry-picking: 10 recommendations net −1R (GE −2R, IBM −2R, GM −1R, CREE +6R, VLO −2R, TSRA −3R, BHP +2R, AAPL +8R, WRF −5R, HD −2R) while advertising highlights only CREE (tripled) and AAPL (~300%) (p.84).

### p.85 (actionable)
- [rule/psychology] Percent-gain antidote: accept NO performance claim unless shown as R-multiples or data convertible to R-multiples; compute the SQN and compare it against other SQNs you know (p.85).
- [analysis/psychology] Bias 4 — Lots of Input Says the Same Thing: repeated exposure breeds belief even when it is the SAME source reprinted; Amazon returns 158 items for "picking stocks" (p.85).

### p.86 (actionable)
- [analysis/psychology] Bias 4 continued: TV (Wall Street Week panels, CNBC "Stock Picking Friday", Bloomberg, CNNfn) normalizes stock-picking; remedy: confidence in your own tested system — consensus is typically wrong at tops/bottoms (p.86).
- [analysis/psychology] Bias 5 — Authority: authority figures (analysts, Buffett-name books — nearly a dozen) amplify the picking belief; note Buffett's real edge includes an implicit exit (sell when overvalued or thesis broken) (p.86).

### p.87 (actionable)
- [checklist/psychology] Authority antidote — your own data answers: how to trade (follow the system), when to exit (predetermined), how to pick investments (you don't — system signals; entry is a small part of success), prediction (impossible; only the long-run edge is known), criticism from others (irrelevant given system confidence) (p.87).
- [analysis/psychology] Bias 6 — Prediction & Understanding: the need to understand/predict; client Joe: ~60% winners overall but almost never wins when confused → rule: exit when confused; Joe lacked defined exit signals (both loss exit and profit exit) (p.87).

### p.88 (actionable)
- [analysis/psychology] Bias 6 continued: media invents narratives for routine moves (91.52-Dow-point drop example); Elliott Wave-type theories lack rational basis; fundamental AND technical analysis are both prediction enterprises; behavioral finance studies decision inefficiencies for prediction (p.88).

### p.89 (actionable)
- [principle/psychology] "People don't make money by predicting the markets." They make money by cutting losses short, letting profits run, and proper position sizing to accentuate both (rebuttal to a 1997 Frankfurt conference claim that >50% returns are impossible) (p.89).
- [rule/psychology] Understanding antidote: only understand your traded CONCEPT — trend follower: markets occasionally make huge trends; value investor: why undervalued, when no longer undervalued (sell), when wrong (abort). Statistics (E, SD, SQN of R) replace prediction; position size to survive worst case (p.89).

### p.90 (actionable)
- [analysis/psychology] Bias 7 — Wanting Lots of Facts: ~75% of people are sensory/detail-oriented and demand facts; guru pitch shows 50 winning examples of indicator + 40-day-high with zero failures shown — survivorship framing; buyers miss that exits + position sizing make the money (p.90).
- [rule/psychology] Antidote: if you need more facts, trade very small size following your system until personally convinced; otherwise trading may not be for you (p.90).

### p.91 (actionable)
- [figure/psychology] Figure 5-1: guru's evidence chart — "price above indicator line + new 40-day high" template used as persuasive (but failure-free) evidence (p.91).

### p.92 (actionable)
- [analysis/psychology] Bias 8 — Law of Small Numbers: six instances of a four-bar consolidation pattern convinced a trader it "worked". Missing base rates: 213 of 300 consolidations preceded up-moves (71%); without the consolidation screen, 7,124 additional occurrences did nothing → ~3% success; even with the screen: 732 pattern instances, 213 led to up-moves, 519 led to nothing (p.92).
- [rule/system_design] Even a validated pattern is only filter + entry; a full trading system also needs a worst-case stop, an exit plan, and position sizing (p.92).

### p.93 (actionable)
- [analysis/psychology] Bias 9 — Belief persistence: once convinced, traders avoid disconfirming evidence; examples: stock-picking faith; options traded despite serial losses; a dead arbitrage edge still traded after admitting it stopped working (p.93).
- [analysis/psychology] Bias 10 — Representation: what you see (charts) is a representation, NOT the market; a bar chart collapses months of activity and deletes most information (p.93).

### p.94 (actionable)
- [figure/psychology] Figure 5-2: S&P 500 daily bar chart used to demonstrate representation bias (p.94).
- [principle/psychology] The more transformations applied to data (trendlines, Fibonacci, moving averages), the less likely it is to represent the market (p.94).
- [rule/psychology] Antidotes: stay in the "now" and observe what is actually happening; business plan must include worst-case contingency item: "what if something I think is real really isn't?" (p.94)

### p.95 (actionable)
- [principle/psychology] Ownership principle: you are responsible for everything you experience; the success sequence = valid, reliable R-multiple sample → SQN per market type → objectives → position sizing (Part III) → concentrate only on executing the process without mistakes (p.95).

### p.98 (actionable)
- [analysis/sizing] Part II scope: 3 equity models × 32 (ocr? TOC lists Models 1-31, and 3×31 = 93 matches the stated "93 possible models") position sizing models = 93 combinations; many models have thousands of variations (p.98).
- [analysis/sizing] Chapter map: Ch6 low-risk ideas + biases against sizing; Ch7 CPR model (substitute your sizing basis — volatility, leverage, margin, etc. — for the R component) + three equity models; Ch8 five core models (units per fixed $, equal units/equal leverage, % margin, % volatility, % risk aka fixed fractional); Ch9 six additional models (group control, portfolio heat, long vs short, equity crossover, asset allocation, PM sizing, unknown-equity sizing); Ch10 model-impact comparison on equity curves (p.98).

### p.100 (actionable)
- [example/risk] John case: lost 70% of account in 3 days, $4,500 left after being up ~200%; correct advice = quit speculative trading (insufficient capital); attempting to compound $5-10k into $1M in <1 year carries near-certain ruin probability (p.100).
- [example/psychology] Ralph Vince experiment: 40 PhDs (statistics/trading backgrounds excluded), $10,000, 100 trials, 60% win rate paying 1R:1R (better than any Vegas game); only 2 of 40 made money — cause: gambler's fallacy + oversized bets (p.100).
- [example/risk] Gambler's-fallacy math: three $1,000 losses ($10k→$7k) → "due to win" $3,000 bet lost → $4,000 left, needs +150% to break even; P(4 straight losses) = 0.0256 (0.4⁴) yet still likely across 100 trials; $2,500 bettors after 3 losses need +300% to recover (p.100).

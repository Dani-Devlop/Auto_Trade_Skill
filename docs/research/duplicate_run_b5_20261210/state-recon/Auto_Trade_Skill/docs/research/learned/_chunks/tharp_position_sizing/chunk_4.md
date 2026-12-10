# chunk_4 pages 301-399

## Coverage
- actionable: 88 pages (301-318, 320-332, 334-348, 350-364, 366-378, 380-393)
- skipped: 11 pages (319 spacer, OCR produced only garbage; 333, 349, 365, 379 blank section-divider pages; 394-399 book index — cross-references only, no trading content)

## Distilled notes

### p.301 (actionable)
- [rule/sizing] Multi-account equity (Q25): Tharp's bias is to always treat each account separately; a $20,000 IRA at 1% risk means only $200 total risk per position (p.301).
- [warning/sizing] Lumping accounts creates absurd sizing: $350k retirement + $100k cash + $450k house = $900k, so 1% = $9,000 risk, i.e., 45% of a $20k IRA per position — "that's essentially what you are saying you might like to do" (p.301).
- [rule/sizing] Q26 (three systems, 2% each): size each account on its own equally-allocated equity; if systems are highly correlated, risk one-third of the single-system level (2% → ~0.67% per account), or drop correlated duplicates and trade only the system with the highest SQN (p.301).

### p.302 (actionable)
- [rule/portfolio] Uncorrelated systems: periodically rebalance accounts to equal equity — e.g., $250k/$100k/$50k → split $400k equally (unless the worst system is broken); do it monthly or at least quarterly; see Method 21, Ch14 (p.302).
- [process/sizing] Category 7 thesis: every "how should I position size?" question is the same question and is unanswerable without (a) a system description — expectancy and SQN — and (b) explicit objectives (p.302).
- [analysis/sizing] Q27: expectancy and SQN measure system quality and have "nothing to do with position sizing"; the better the SQN, the easier it is to meet objectives through sizing (p.302).
- [figure/analysis] Figure 18-1 system: at 7.4% risk there is a 69.8% chance of reaching +200% in 50 trades, with a 16.1% chance of ruin; a better system could hit the objective with near-zero ruin at lower risk (p.302).

### p.303 (actionable)
- [warning/sizing] Objective-setting precedes sizing: highest mean ending equity occurs at 30% risk, but that carries a 73.7% chance of ruin — most people cannot accept that, which is why objectives are critical (p.303).
- [rule/sizing] Q28 (forex, $100k, 0.5% = $500 = 50 pips at $10/pip; variants a) $10/pt & 50 pips, b) $20/pt & 25 pips, c) $5/pt & 100 pips): you don't have a system — build one first; starting at 0.5% risk is smart, but don't use position sizing to determine risk; let the system define "wrong," then size off the system's SQN (p.303).
- [rule/sizing] Q29 (e-mini day trader, $50k, idea of $1,000 daily risk with 20% per trade): unanswerable without knowing SQN and objectives — same as every other Category-7 question (p.303).

### p.304 (actionable)
- [example/sizing] Q30 (5-Day Momentum, Jeff Cooper; $2.00 fixed stop sized by 1% of $100k ÷ ATR(5)): ATR 2.00 → 500 shares → $1,000 loss at stop; ATR 5.00 → 200 shares → $400 loss at stop — volatility-based sizing with a fixed stop makes slow stocks risk far more than fast ones (p.304).
- [rule/sizing] Fix for Q30: use percent-risk (stop-based) sizing, which "would equal things out a lot more"; with tight $2 stops use a smaller percent risk, 0.2% to 0.7%; alternatively make stops equal to the 5-day ATR and retest (p.304).
- [condition/system_design] With a proper R-multiple distribution from the stops used, SQN above 3 means the system "probably makes sense" (p.304).

### p.305 (actionable)
- [rule/portfolio] Q31a (fully invested, uneven results): sell off losing/worst-performing investments, especially when something better is available, to free capital (p.305).
- [rule/sizing] Q31b (unequal risk per position): use scaling-out models — e.g., initial risk 3%, cap open risk at 5%, scale out of positions so every position has equal maximum risk and cash is freed; and study portfolio heat because all positions can fall together (p.305).
- [rule/sizing] Q32 margin scale-in plan (enter at 1% risk; add on margin only after the trade moves ~1 ATR in your favor; keep total trade risk ≤ original 1%; trailing stop): Tharp approves — "this is basically a form of the scale in money management"; still must derive SQN and objectives first (p.305).

### p.306 (actionable)
- [warning/exit] Q33 (sell half at reward=initial-risk, move stop to breakeven, trail the rest) is on the Chapter 15 avoid list: your best trades run on half a position while your largest losses occur on full positions — the opposite of cutting losses short and letting profits run; initial stops get hit more often (p.306).
- [exception/exit] Swing-trader exception to sell-half: traders with a market-based target (e.g., take half at 3R and trail the rest) can accumulate huge R-multiple profits — "I have no objections to it" (p.306).
- [rule/risk] If minimizing risk of ruin is the true objective (as Q33's asker implies), use the ruin-minimization techniques of Chapter 14 instead of sell-half rules (p.306).

### p.307 (actionable)
- [analysis/sizing] Q34 stats: 43% wins, avg win $3,957, avg loss $1,584 → expectancy 0.5041; assuming 1R = $1,584, expectancy ≈0.51 and SQN ≈2.8 over 100 trades (rough estimate — R-multiple distribution unknown); at 2.5% risk, 20-year backtest gives max drawdown 29.49% and avg yearly return 100.02% (p.306-307).
- [formula/sizing] Q34's proposed model: risk 2.5% of starting equity plus 5% of profits — e.g., account $125,000 with $100,000 start → $2,500 + 5%×$25,000 ($1,250); whenever equity is below the start point, risk 2.5% of equity only (p.307).
- [parameter/risk] Q34 stress math: planning for 16 consecutive losses (0.028% (ocr?) claimed chance) → 33.31% drawdown to $66,692.01; Tharp: a 16-loss streak occurs about 1% of the time in 100 trades, and the full R-multiple distribution is required to evaluate the formula (p.307).
- [warning/backtest] Real trading is "replete with mistakes" — expect roughly half the efficiency of backtest; verify you can psychologically stomach the drawdowns the formula sets up (p.307).

### p.308 (actionable)
- [warning/risk] Q35 (trade only 20% of $1M at 10–15%/trade, bank 75% of profits yearly) would be a disaster: (1) a price shock every ~12 years would wipe out the bank account, (2) a 50% drawdown is easy in backtest but a nightmare with real money, (3) the backtest likely ignored margin calls and rejected trades (p.307-308).
- [formula/sizing] Larry Williams formula (Q36): contracts/shares = Account Balance × multiplier ÷ largest loss (or stop loss); multiplier 0.15 default, 0.06 conservative, 0.08–0.12 more aggressive; divisor alternatives: limit move, greatest intraday range, or greatest overnight-to-opening range (p.308).
- [warning/sizing] Tharp on Williams: it amounts to risking 8–15% of the account divided by your largest loss (largest loss 5R → ~3% risk); it is "basically a simple version of optimal f," ignores multiple correlated positions, and overlaps the Chapter 15 avoid list (Ralph Vince originally worked with Williams); it only works if the objective is maximum gain with no concern for drawdowns (p.308).

### p.309 (actionable)
- [principle/sizing] There is an infinite number of possible position sizing models, but most are subsets of the models in this book; if you find something genuinely new, study it extensively before adopting it (p.309).
- [process/analysis] Category 9 math-dispute procedure: have a friend with an engineering degree independently check the example; if both of you agree the book is wrong, report it — Tharp will not explain individual calculations (p.309).

### p.310 (actionable)
- [process/psychology] Chapter 19 self-evaluation: 68 open-book questions (Q1–Q68) to complete before position-sizing a live system; answers obtainable only after you answer, via position-sizing@iitm.com (p.310).
- [checklist/analysis] Q1–Q6 (Ch1–2 drills): name the 10 Golden Rules; 400 shares XYZ bought for $7,728 with a $2.20 drop-stop → total 1R; buy at $48 with a 25% trailing stop, high $62, exit at 25% off the high → R-multiple; corn bought $210.20, stop $209.50, high $406.50, 5,000 bu/contract → R-multiple; contracts affordable at 2% of $30,000; what happens to account equity by the time corn reaches its high (and the sizing problem that creates) (p.310).
- [table/analysis] Table 19-1 (derive R-multiples, expectancy, SQN from total risk incl. costs): 400 CSCO $31 / risk $800 / +$3,322; 80 IBM $80 / $750 / −$813; 300 VLO $50 / $1,000 / +$5,413; 400 HRB $48 / $800 / −$1,531; 500 IRF $58 / $700 / +$3,890; 400 ISIL $18 / $600 / −$976; 600 LSI $5.38 / $750 / +$4,961; 500 MYL $17.50 / $500 / −$367; 400 ORI $31 / $800 / −$2,314; 300 SRA $40.77 / $600 / +$1,571 (p.311).

### p.311 (actionable)
- [table/analysis] Table 19-2 (estimate expectancy/SQN when initial risk is unknown): 400 HRB $51 −$565; 80 IBM $80 −$499; 400 ISIL $16 +$9,782; 500 MYL $17.50 +$1,244; 400 ORI $31 +$1,345; 300 HD $46 +$344; 50 GOOG $245 +$2,389; 2000 FORD $13.22 +$4,500; 300 CREE $25 −$1,240; 300 GM $29 −$1,300 (ocr?) (p.311).
- [checklist/analysis] Q7–Q9 (Ch3): variables that determine the SQN; re-rating the same expectancy/SD system when the sample becomes 100 trades; SQN of Table 2-2 trades (p.311).
- [checklist/system_design] Q10–Q12 setup: best-estimate expectancy/SQN without initial risks; then rank ten systems — Systems 3-1..3-6 plus Table 19-3's four — and decide which you would trade and why (p.311-312).

### p.312 (actionable)
- [table/system_design] Table 19-3 four systems (OCR partially garbled): System 19-1 — mostly 1R/2R wins, one −3R, one very large R (60R (ocr?)); Exp 0.61, SD 3.19, 20 trades/mo. System 19-2 — 25×(−1R), 15×(−2R), 3×5R, 3×2R, 5×4R, 2×6R, 1×10R, 1×20R; Exp 1.37, SD 8.61, 30 trades/mo. System 19-3 — 35×(−1R), 12×(−2R), 1×(−5R (ocr?)), 13×1R, 10×2R (ocr?), 4×9R, 2×18R, 2×60R (ocr?); Exp 1.56, SD 6.91, 16 trades/mo. System 19-4 — 5×(−1R), 4×(−2R), 3×(−3R), 2×(−4R), 1×(−5R), 50×1R; Exp 0.23, SD 1.54, 28 trades/mo (p.312).
- [checklist/system_design] Q13–Q14 (Ch3): primary factors influencing SQN and how to engineer a high SQN; the potential impact of a price shock on your trading (p.312).

### p.313 (actionable)
- [checklist/psychology] Q15–Q24 (Ch4–5): the six questions to ask about your system; what makes a system reliable and what evidence an R-distribution needs; common-sense checks on a 50-trade backtest; how to know a system is valid; expecting performance across all six market types; information to extract before trading; overcoming the lotto bias and the need-to-be-right bias; which bias a stock-picking-guru advertisement reflects; what "fat tails" implies and which bias it contradicts (p.313).
- [checklist/psychology] Q25–Q26 (Ch6) streak/drawdown math: in a 30% win system, the losing streak you can expect with near-certainty in 100 trades; how the streak bias affects you; chance of ten straight losses in a 45% win-rate system over 100 trades; recovery math — 50% drawdown requires +100% to breakeven vs 25% drawdown requiring +33.3% (ocr? figures partly garbled) (p.313).
- [definition/sizing] Q27–Q28: define a low-risk idea; define position sizing and state its purpose (p.313).

### p.314 (actionable)
- [checklist/sizing] Q29–Q35 (Ch7–8): top four biases against correct position sizing plus a want-to-be-right strategy to avoid; the three equity-base methods and when to use each; which equity model market's-money sizing needs; why units-per-fixed-money is weak; Navallier's always-fully-invested equal-weight rebalancing (which model? which Golden Rule does it violate?); day-trade math — $50 stock, 40-cent stop, 0.6% of $30,000 → shares, plus the model's problem and the alternative that fixes it; $62 stock, 40-cent stop, $2.30 daily volatility, 2% of $50,000 → which model and share count (p.314).

### p.315 (actionable)
- [checklist/portfolio] Q36–Q42 (Ch9–10): define group risk and portfolio heat and why they matter; compute maximum portfolio heat for Systems 3-1..3-6 (Tables 3-4/3-5); a tactic (involving another sizing model) that safely raises portfolio heat; equity crossover sizing and when to use it; asset allocation vs position sizing — the primary difference; sizing under a mandate of 95% long with an S&P 500 outperformance objective; sizing firm money where −$5M = job loss and bonus depends on gains (p.315).
- [checklist/sizing] Q43–Q48 (Ch10–11): the major conclusion from comparing Chapter 10 models; five ways to phrase objectives (and how many are possible); why sizing must vary with objectives; what's wrong with biggest-return techniques; five systems each with expectancy 0.45 and 30 trades/mo (13.5R/month) can range from terrible to super; the assumptions embedded in simulator use (p.315).
- [checklist/sizing] Q49–Q51 (Ch12): five ways to vary a market's-money algorithm (pros/cons); four scaling-in techniques (pros/cons); fill-in — scaling-in models should usually be combined with another position sizing model, especially for a smooth equity curve (p.315).

### p.316 (actionable)
- [checklist/sizing] Q52–Q58 (Ch12–14): two-tier vs market's-money — which is better and why; dangers of fixed ratio position sizing; the 5 key assumptions that make FRPS reasonable; FRPS math (delta $5,000, increment factor 2 units, $1,000 risk/unit, currently 4 units → account increase needed to trade 5 units); with a 50% dampening factor, the drop needed to go from 5 back to 4 units; three position-sizing ways to cap drawdown at 20%; which martingale strategy actually works and why (p.316).
- [checklist/risk] Q59–Q64 (Ch15) — the avoid-list/Kelly/optimal-f exam: problem with sizing up when confident about one trade; flaw and bias in sell-half-at-breakeven; the umbrella term for most avoid-list strategies; biggest problems with fixed-fractional sizing based on hit rate; the Kelly Criterion's assumptions and why it fails for position sizing; the major problems with optimal f (p.316).

### p.317 (actionable)
- [checklist/psychology] Q65–Q68 (Ch16–18): lessons from the Chris Anderson interview; major problems with Monte Carlo simulation of an R-multiple distribution; questions to ask before buying Chapter 17 software; the steps to take before deciding how to position size (p.317).
- [process/psychology] Final exercise: invent a position sizing model not described in the book and send it to position-sizing@iitm.com (p.317).

### p.318 (actionable)
- [parameter/backtest] Appendix I simulator protocol: each major system entered into the simulator (R-multiples, expectancy, SD screenshots), a summary printout, and an optimal position sizing study of 10,000 simulations of 100 trades each, stepping size from 0.2% up to the level where the system breaks down (p.318).
- [parameter/backtest] Ruin/goal conventions: SQN1–SQN7 study ran 100 trades × 10,000 times with ruin = down 50% and goal = make 200%; earlier simulations' levels are not certain — any discrepancy traces to number of trades, number of simulations, or the risk/ruin levels chosen (p.318).
- [checklist/backtest] Appendix I inventory (26 systems) run in Know Your System software (not for sale): Systems 3-1..3-6; SQN1..SQN7; Systems 11-1..11-7 (all expectancy 0.35, vastly different SQNs); Systems 13-1..13-6 (used to test FRPS) (p.318).

### p.320 (actionable)
- [table/backtest] Section divider: simulator evaluations for Systems 3-1 through 3-6 follow on pp.321-332 (p.320).

### p.321 (actionable)
- [figure/backtest] System 3-1 distribution screenshot (OCR garbled): expectancy 0.80 (ocr?), SD 1.2 (ocr?), win% 20.0, win/loss ratio 6.67 (ocr?), 100 trades (ocr?) (p.321).
- [table/backtest] System 3-1 Summary (columns = avg−5σ / avg / avg+5σ (ocr?)): expectancy 0.32/0.79/1.26; win% 16.0/…/23.9; losing streak 15; drawdown(R) −38.4/…/−16.8 (ocr?); peak gain 47.0/89.5/…; ending gain …/125.9; prob. break-even-or-better 96.0%; trades to break even (95%) 87 (p.321).
- [checklist/backtest] Standard 13-field System-Summary template (identical across all 26 system evaluations): (1) Avg # Trades Per Month, (2) Win/Loss Ratio, (3) Expectancy, (4) Win %, (5) Losing Streaks, (6) Drawdown(R), (7) Peak Gain (R), (8) Ending Gain (R), (9) Prob. of Break Even or Higher (%), (10) # Trades For Break Even (95%), (11) 95% Drawdown Duration (Months), (12) Yearly Gain(R), (13) Avg Yearly Gain/Avg Drawdown — each field banded at avg−5σ/avg/avg+5σ (ocr?) (p.321).

### p.322 (actionable)
- [table/backtest] System 3-1 optimizer table (heavily garbled): rows Max Return / Med Return / Opt. Retire / <1% Ruin / 30% Ruin / Retire-Ruin vs risk% (x-axis to 30%, "Max Displayed Risk"); legible fragments — Opt. Retire ≈67.5 (ocr?), 30%-ruin row ≈35.5 (ocr?); companion plot = probability of objective & ruin vs risk% (linear/log toggle) (p.322).

### p.323 (actionable)
- [figure/backtest] System 3-2 distribution screenshot: expectancy 0.15, SD 1.16, win% 50.0, win/loss ratio 1.30, 100 trades (p.323).
- [table/backtest] System 3-2 Summary: expectancy −0.04/0.15/0.27; win% …/50.0/55.0; losing streak 6; drawdown(R) −12.3/−8.7/…; peak gain 8.2/18.6/26.4 (ocr?); ending gain 3.6/15.1/26.6; prob. BE-or-better 90.6%; trades to BE (95%) 147; 95% DD duration 2.0 months (p.323).

### p.324 (actionable)
- [table/backtest] System 3-2 optimizer (garbled): Med Return ≈312.3/131.3 (ocr?); Opt. Retire ≈165.4/101.0 (ocr?); <1% ruin ≈71.9/37.4 (ocr?); Retire-Ruin ≈58.7/74.3 (ocr?) at ~6.6% risk (p.324).

### p.325 (actionable)
- [figure/backtest] System 3-3 distribution screenshot: expectancy 0.10, SD 3.60, win% 90.0, win/loss ratio 0.10 (ocr? — summary shows 0.40), 100 trades — the high-hit-rate/big-loss-tail archetype (p.325).
- [table/backtest] System 3-3 Summary: 60 trades/mo; win/loss 0.40; expectancy −0.08 (ocr?)/0.10/0.23; win% 87.0/90.0/93.0; drawdown(R) −62.9 (ocr?)/−42.2/…; peak gain 3.5/19.1/34.8; ending gain −10.0 (ocr?)/…/29; prob. BE-or-better 45.4%; trades to BE (95%) 2968; 95% DD duration 49.5 months (p.325).

### p.326 (actionable)
- [table/backtest] System 3-3 optimizer (garbled): Opt. Retire ≈6.0/48.0/142.6/−35.5 (ocr?) at ~18% risk; ruin rows ≈4.0/0.4 (ocr?); Retire-Ruin ≈0.0 — despite a 90% win rate the retire prospects are poor (p.326).

### p.327 (actionable)
- [figure/backtest] System 3-4 distribution screenshot: expectancy 0.42, SD 5.38, win% 11.0 (ocr?), win/loss ratio 6.45, 35 trades (ocr?) (p.327).
- [table/backtest] System 3-4 Summary: expectancy −0.12/0.42/0.96; win% 13.8/17.6/24 (ocr?); drawdown(R) −51.4 (ocr?)/−36.6/−21.8; peak gain 61.6/106.2 (ocr?); ending gain −12.1/41.9/95.9; prob. BE-or-better 71.6%; trades to BE (95%) 416; 95% DD duration 83.2 months; yearly gain 254R; avg yearly gain/avg DD 0.7 (p.327).

### p.328 (actionable)
- [table/backtest] System 3-4 optimizer (garbled): Max Return 136.3; Med Return 97.3; Opt. Retire ≈129 (ocr?); <1% ruin ≈41.0 (ocr?); >0% ruin ≈40.6 (ocr?); Retire-Ruin ≈101/60/67.2 (ocr?) (p.328).

### p.329 (actionable)
- [figure/backtest] System 3-5 distribution screenshot: expectancy 4.10, SD 11.5 (ocr?), win% 11.0 (ocr?), win/loss ratio 10.00, 120 trades (ocr?) — the rare-huge-winner archetype (p.329).
- [table/backtest] System 3-5 Summary: expectancy 2.65/4.16/5.67; win% 8.?/10.1/13.1 (ocr?); losing streak 26; drawdown(R) −35.9/−26.5/−17.0; peak gain 276.6/425.0/…; ending gain 265.1/416.2/567.3; prob. BE-or-better 100.0%; trades to BE (95%) 29; 95% DD duration 13.4 months (ocr?) (p.329).

### p.330 (actionable)
- [table/backtest] System 3-5 optimizer (garbled): Med Return ≈62.8/31.6/187.6 (ocr?); Opt. Retire ≈121.6 with 3.6E+3 (ocr?) at ~12% risk; Retire-Ruin ≈99.1 (ocr?) (p.330).

### p.331 (actionable)
- [figure/backtest] System 3-6 distribution screenshot: expectancy 1.04 (ocr?), SD 4.3 (ocr?), win/loss ratio 3.00, 24 trades (ocr?) (p.331).
- [table/backtest] System 3-6 Summary: 35 trades/mo; win/loss 3.00; expectancy 0.21/1.05/1.89; win% 28.7/33.4/38.1 (ocr?); losing streak 10; drawdown(R) −…/−53.4 (ocr?)/−31.1; peak gain 5.7 (ocr?)/126.0/201.3; ending gain 21.0/105.0/198.9; prob. BE-or-better 89.8%; trades to BE (95%) 169; 95% DD duration 4.8 months (p.331).

### p.332 (actionable)
- [table/backtest] System 3-6 optimizer (garbled): Opt. Retire ≈26.0/41.6/97.8/−15.0 (ocr?) at ~22% risk; <1% and 30% ruin rows ≈42.0/20.0 (ocr?); Retire-Ruin ≈51 (ocr?) (p.332).

### p.334 (actionable)
- [table/backtest] Section divider: simulator evaluations for Systems SQN1 through SQN7 follow on pp.335-348; run per p.318 protocol — 100 trades × 10,000 sims, ruin −50%, goal +200% (p.334).

### p.335 (actionable)
- [figure/backtest] System SQN1 screenshots (expectancy/SD/win% cells unreadable): legible summary — prob. BE-or-better 85.0%; trades to BE (95%) 251; 95% DD duration 31.4 months; yearly gain 73.0R; avg yearly gain/avg DD 1.5 (ocr?) (p.335).
- [table/backtest] SQN1 remaining summary fields garbled — needs OCR (p.335).

### p.336 (actionable)
- [table/backtest] SQN1 optimizer (garbled): Max Return ≈12.3/36.5 (ocr?); Med Return ≈27.4/8.6/16.0/7.2 (ocr?); <1% and 30% ruin ≈4.8/0.6 (ocr?); risk axis 10–15% (p.336).

### p.337 (actionable)
- [figure/backtest] System SQN2 distribution screenshot: expectancy 0.82 (ocr?), SD 1.16 (ocr?), win/loss 0.62, 100 trades; distribution axis spans +20 to −1.0 to 0.0 (ocr?) (p.337).
- [table/backtest] SQN2 Summary: 8 trades/mo; win/loss 0.62; expectancy 0.46/… (ocr?); win% 67.5 band (ocr?); losing streak 3; drawdown(R) −10.5 (ocr?); peak gain 43.1 (ocr?); ending gain 16.4/31.9/4?.? (ocr?); prob. BE-or-better 9?.7 (ocr?); trades to BE (95%) 64; 95% DD duration 8.0 months; yearly gain 30.7R; gain/DD 2.8 (p.337).

### p.338 (actionable)
- [table/backtest] SQN2 optimizer (garbled): Med Return ≈73.6/368.4 (ocr?); Opt. Retire ≈17.7/447.1 (ocr?) at 22% risk; Retire-Ruin ≈6.?/27/48.2/200.1 (ocr?) (p.338).

### p.339 (actionable)
- [figure/backtest] System SQN3 distribution screenshot: expectancy 0.55 (ocr?), SD 4.9 (ocr?), win% 15.0, win/loss 1.12, 100 trades (p.339).
- [table/backtest] SQN3 Summary: win/loss 1.12; expectancy 0.30/0.45/0.59; win% 59.2/64.0/65.8; drawdown(R) −1?.7 (ocr?)/−4.5; peak gain 32.9/46.3/53.8; ending gain 30.4/44.6/58.7; prob. BE-or-better 99.8%; trades to BE (95%) 29; 95% DD duration 3.6 months; yearly gain 42.7R; gain/DD 5.4 (p.339).

### p.340 (actionable)
- [table/backtest] SQN3 optimizer (garbled): Max Return ≈39.8 (ocr?); large return values ≈865.4/845.3 (ocr?); risk axis to 100–150% (p.340).

### p.341 (actionable)
- [figure/backtest] System SQN4 screenshots (expectancy/SD garbled): summary shows win% 73.8 band (ocr?), losing streak 3, ending gain 81.8/106.1/130.4, prob. BE-or-better 100.0%, trades to BE (95%) 13, gain/DD 11.7 (ocr?) (p.341).
- [table/backtest] SQN4 expectancy/SD cells unreadable — needs OCR (p.341).

### p.342 (actionable)
- [table/backtest] SQN4 optimizer (garbled): Opt. Retire ≈9.7 (ocr?); >0% ruin ≈173 (ocr?); Retire-Ruin 99.7 with 2.4E+3 (ocr?); risk axis 30–250% (p.342).

### p.343 (actionable)
- [figure/backtest] System SQN5 distribution screenshot: expectancy 1.41, SD 2.83, win% 84.0, win/loss 1.03, 100 trades (p.343).
- [table/backtest] SQN5 Summary: 6 trades/mo; win/loss 1.03; expectancy 1.16/1.41/1.65; win% 80.3/84.0/87.6; losing streak 2; drawdown(R) −6.9/−4.4; peak gain 116.5/…/166.0; ending gain 116.0/140.7/165.4; prob. BE-or-better 100.0%; 95% DD duration 0.9 months; yearly gain 135.4R; gain/DD 19.7 (p.343).

### p.344 (actionable)
- [table/backtest] SQN5 optimizer (garbled): Max Return ≈108.6E+15 (ocr? — simulator overflow); Opt. Retire ≈100.0/3.5E+5/29.5 (ocr?) at 26% risk; <1% ruin ≈5.4 (ocr?); >0% ruin ≈100.8/15.7/97.5 (ocr?) at 36; risk axis 40–300% (p.344).

### p.345 (actionable)
- [figure/backtest] System SQN6 distribution screenshot: expectancy 1.90 (ocr?), SD 4.65 (ocr?), win% ≈81 (ocr?), 100 trades (p.345).
- [table/backtest] SQN6 Summary: 8 trades/mo; expectancy 1.90/2.19 (ocr?)/2.48; win% 7?.1/82.0/85.8 (ocr?); losing streak 2; drawdown(R) −7.1/−5.2/−3.3; peak gain 190.3/…/243.2; ending gain 189.7/218.7/247.8; prob. BE-or-better 100.0%; trades to BE (95%) 4; 95% DD duration 0.56 months; yearly gain 710.2R; gain/DD 40.5 (p.345).

### p.346 (actionable)
- [table/backtest] SQN6 optimizer (garbled): Med Return ≈219.9/130.6 (ocr?); <1% ruin ≈8.4/4.0 (ocr?); Retire ≈77.2/−13.7 (ocr?); risk axis 5–30% (p.346).

### p.347 (actionable)
- [figure/backtest] System SQN7 distribution screenshot: expectancy 3.07, SD 4.89 (ocr?), win% 90.0, win/loss 2.35, 100 trades (p.347).
- [table/backtest] SQN7 Summary: 8 trades/mo; win/loss 2.35; expectancy 3.07/3.42/3.78; win% 87.1 (ocr?)/90.1/93.0; losing streak 2; drawdown(R) −6.3/−4.5 (ocr?); peak gain 307.6/342.6/…; ending gain 307.3/342.4/…; prob. BE-or-better 100.0%; trades to BE (95%) 15; 95% DD duration 0.2 months; yearly gain 328.3R; gain/DD 73.8 (p.347).

### p.348 (actionable)
- [table/backtest] SQN7 optimizer, standard run (garbled): Med Return ≈32.2/78/761.8 (ocr?); Opt. Retire ≈100.0 at 0.5% risk (ocr?); Retire-Ruin 100.0/0.0/662.4/645.8 (ocr?) at 0.8% (p.348).
- [parameter/backtest] SQN7 re-parameterized optimizer run: goal 1000%, ruin 20% — Retire-Ruin ≈100.0/0.0/20.5/16.0 (ocr?); demonstrates that changing goal/ruin levels changes the optimal risk level (p.348).

### p.350 (actionable)
- [table/backtest] Section divider: simulator evaluations for Systems 11-1 through 11-7 follow on pp.351-364 — all expectancy 0.35 with 100 trades, differing SD/SQN (p.350).

### p.351 (actionable)
- [figure/backtest] System 11-1 distribution screenshot: expectancy 0.35, SD 3.71, win% 55.0, win/loss ≈1.5 (ocr?), 100 trades (p.351).
- [table/backtest] 11-1 Summary: win/loss 1.76; expectancy 0.38/0.75/1.11; win% 50.0/55.0/60.0; losing streak 5; drawdown(R) −19.2/−13.5/…; peak gain 4?.0/7?.?/11?.? (ocr?); ending gain 38.4/74.5/110.7; prob. BE-or-better 98.3%; trades to BE (95%) 53; 95% DD duration 5.3 months (p.351).

### p.352 (actionable)
- [table/backtest] 11-1 optimizer (garbled): Opt. Retire ≈26% risk with 48.1 return (ocr?); <1% ruin 85/1.0/146.0/121.8 (ocr?) at 12% risk; Retire-Ruin ≈26 (ocr?) (p.352).

### p.353 (actionable)
- [figure/backtest] System 11-2 distribution screenshot: expectancy 0.35, SD 5.19, win% 15.0, win/loss 0.45, 100 trades (p.353).
- [table/backtest] 11-2 Summary: win/loss 1.75 (ocr? — screenshot shows 0.45); expectancy −0.17/0.34/0.85; losing streak 19; drawdown(R) −49.6/−35.6/−21.7; peak gain 54.5/96.4 (ocr?); ending gain 34.2/85.4 (ocr?); prob. BE-or-better 73.4%; trades to BE (95%) 599; 95% DD duration 74.5 months; yearly gain 33.6R; gain/DD 0.9 (ocr?) (p.353).

### p.354 (actionable)
- [table/backtest] 11-2 optimizer (garbled): Max Return ≈50.3 (ocr?); Opt. Retire ≈59 (ocr?); little else legible (p.354).

### p.355 (actionable)
- [figure/backtest] System 11-3 distribution screenshot: expectancy 0.35, SD 3.6 (ocr?), win% 35.0, win/loss 2.31 (ocr? — summary shows 2.81), 100 trades (p.355).
- [table/backtest] 11-3 Summary: 8 trades/mo; win/loss 2.81; expectancy −0.02/0.34/0.70; win% 30.2/35.0/39.8; losing streak 9; drawdown(R) −26.5/−18.7/−11.0; peak gain 44.0/76.0; ending gain −1.8/34.4/70.5; prob. BE-or-better 82.8%; trades to BE (95%) 22 (ocr?); 95% DD duration 34.0 months; yearly gain 33.6R; gain/DD 1.8 (p.355).

### p.356 (actionable)
- [table/backtest] 11-3 optimizer (garbled): Opt. Retire ≈538 (ocr?); Retire-Ruin 13.0/538 (ocr?); little else legible (p.356).

### p.357 (actionable)
- [figure/backtest] System 11-4 distribution screenshot: expectancy 0.35, SD 2.0 (ocr?), win% 35.0, win/loss 1.26, 100 trades (p.357).
- [table/backtest] 11-4 Summary: 8 trades/mo; win/loss 1.26; expectancy 0.09/0.36/0.63; win% 50.0/5?.0/53.9 (ocr?); losing streak 5; drawdown(R) −22.9/−15.9/−9.0; peak gain 18.3/…/65.9; ending gain 8.8/25.0 (ocr?)/62.5; prob. BE-or-better 91.9%; trades to BE (95%) 138; yearly gain 33.6R; gain/DD 2.4 (ocr?) (p.357).

### p.358 (actionable)
- [table/backtest] 11-4 optimizer (garbled): Max Return 30.0; Opt. Retire ≈104.5 (ocr?) at 58; <1% ruin ≈6.1/0.9 (ocr?); >0% ruin ≈4.0/44.1 (ocr?) at 12 (p.358).

### p.359 (actionable)
- [figure/backtest] System 11-5 distribution screenshot: expectancy 0.35, SD 1.85, win% 60.0, win/loss ≈1.05 (ocr?), 100 trades (p.359).
- [table/backtest] 11-5 Summary: 8 trades/mo; win/loss 1.06; expectancy 0.17/0.35/0.53; win% 58.1/60.0/64.9 (ocr?); losing streak 5; drawdown(R) −9.? (ocr?)/…/−6.8; peak gain 38.5/55.0; ending gain 34.8/53.0; prob. BE-or-better 97.6%; yearly gain 33.6R; gain/DD 3.0 (p.359).

### p.360 (actionable)
- [table/backtest] 11-5 optimizer (garbled): Opt. Retire ≈74.?/85 (ocr?); Retire-Ruin ≈200.1/206.3 (ocr?) at 4.0% risk (p.360).

### p.361 (actionable)
- [figure/backtest] System 11-6 distribution screenshot: expectancy 0.35, SD 1.65, win% 80.0, win/loss 0.41, 100 trades (p.361).
- [table/backtest] 11-6 Summary: 8 trades/mo; expectancy 0.19/0.35/0.51; win% 76.0/80.0/84.0; losing streak 3; drawdown(R) −15.4/−11.0/−6.6; peak gain 23.7/38.4/5?.1 (ocr?); ending gain 19.1/…; prob. BE-or-better 98.4%; trades to BE (95%) 60; yearly gain 33.6R; gain/DD 3.0 (p.361).

### p.362 (actionable)
- [table/backtest] 11-6 optimizer (garbled): Med Return ≈70.3/144.3/487.9 (ocr?); Opt. Retire ≈65% risk with 471.4 return (ocr?); Retire-Ruin ≈3.0/806.2 (ocr?) (p.362).

### p.363 (actionable)
- [figure/backtest] System 11-7 distribution screenshot: expectancy 0.35, SD 1.19, win% 6?.0 (ocr?), win/loss 1.25, 100 trades (p.363).
- [table/backtest] 11-7 Summary: 8 trades/mo (ocr? — shows 6.00); win/loss 1.25; expectancy 0.24/0.35/0.46; win% 5?.?/60.0/64.9 (ocr?); losing streak 5; drawdown(R) −7.7 (ocr?)/−5.6; peak gain 25.6/36.4/47.2; ending gain 23.7/35.0/46.3; prob. BE-or-better 100.0%; trades to BE (95%) 28; 95% DD duration 4.5 months; yearly gain 33.6R; gain/DD 5.9 (p.363).

### p.364 (actionable)
- [table/backtest] 11-7 optimizer (garbled): Med Return ≈65.2 (ocr?); Opt. Retire ≈36.2 (ocr?) at 78; Retire-Ruin ≈96.1/0.5/954.0/689.2 (ocr?) at 6.8% risk (p.364).

### p.366 (actionable)
- [table/backtest] Section divider: simulator evaluations for Systems 13-1 through 13-6 follow on pp.367-378 — the systems used to test fixed ratio position sizing (p.366).

### p.367 (actionable)
- [figure/backtest] System 13-1 distribution screenshot: expectancy 0.15, SD 4.5 (ocr?), win% 20.0, win/loss 3.06 (ocr?), 100 trades (p.367).
- [table/backtest] 13-1 Summary: expectancy 0.21/0.15 (ocr?)/0.?; win% 22.6/27.0/31.4; drawdown(R) −45.9/−32.0/−18.2; peak gain 7.0/3?.1 (ocr?)/59.6; ending gain −20.9 (ocr?)/14.5/45.9; prob. BE-or-better 65.5%; trades to BE (95%) 1512; 95% DD duration 199.0 months; yearly gain 14.4R; gain/DD 0.4 (p.367).

### p.368 (actionable)
- [table/backtest] 13-1 optimizer (garbled): Max Return ≈1.3/97.9/693.7/−5.5 (ocr?) at 12.4% risk; <1% ruin ≈0.0/0.2/−12.8/7.5 (ocr?); Retire-Ruin ≈0.0 — no viable retire zone (p.368).

### p.369 (actionable)
- [figure/backtest] System 13-2 distribution screenshot: expectancy 1.25, SD 7.25, win% 31.2, win/loss 2.46, 115 trades (ocr?) (p.369).
- [table/backtest] 13-2 Summary: 8 trades/mo; win/loss 3.46 (ocr? — screenshot shows 2.46); expectancy 0.54/…/1.98; win% 26.6/…/35.9 (ocr?); drawdown(R) −57.2/−41.2/−25.2; peak gain 75.0/106.? (ocr?); ending gain 53.9/125.8/197.6; prob. BE-or-better 36.4% (ocr?); 95% DD duration 10.1 months; yearly gain 120.0R (p.369).

### p.370 (actionable)
- [table/backtest] 13-2 optimizer (garbled): Max Return ≈13.4/6.4 (ocr?) at 22; <1% ruin ≈0.8; Retire-Ruin ≈5.1 (ocr?) (p.370).

### p.371 (actionable)
- [figure/backtest] System 13-3 distribution screenshot: expectancy 0.04, SD 1.6 (ocr?), win% 80.0 (ocr? band), win/loss 0.26, 125 trades (ocr?) (p.371).
- [table/backtest] 13-3 Summary: expectancy −0.16/0.04/0.24; win% 76.0/80.0/84.0; losing streak 4 (ocr?); drawdown(R) −32.0/−21.8/−11.7; peak gain 4.6/16.9/25.2; ending gain −16.0/…/23.7; prob. BE-or-better 60.6%; trades to BE (95%) 6603; 95% DD duration 825.4 months; yearly gain 3.8R; gain/DD 0.2 (p.371).

### p.372 (actionable)
- [table/backtest] 13-3 optimizer (garbled): Med Return ≈50.2/−2.0 (ocr?); <1% ruin ≈0.5/66 (ocr?); little else legible (p.372).

### p.373 (actionable)
- [figure/backtest] System 13-4 distribution screenshot: expectancy 1.20 (ocr?), SD 2.65, win% 75.0, win/loss 1.38, 60 trades (ocr?) (p.373).
- [table/backtest] 13-4 Summary: 6 trades/mo (ocr?); win/loss 1.38; expectancy 0.96/…/1.? (ocr?); win% 70.7/75.0/7?.4 (ocr?); losing streak 3; drawdown(R) −6.7 (ocr?)/−4.3; ending gain 36.5/120.2/…; prob. BE-or-better 100.0%; trades to BE (95%) 9 (p.373).

### p.374 (actionable)
- [table/backtest] 13-4 optimizer (garbled): Med Return ≈20.5/61.9/135.6 (ocr?) at 16.5% risk; <1% ruin ≈98.5 (ocr?); >0% ruin ≈11.7/6.0 (ocr?) at 40; risk axis 150–250% (p.374).

### p.375 (actionable)
- [figure/backtest] System 13-5 distribution screenshot: expectancy 0.08, SD 2.02, win% 76.9, win/loss 0.27, 125 trades (ocr?) (p.375).
- [table/backtest] 13-5 Summary: 8 trades/mo; win/loss 0.27; expectancy −0.26/−0.07/0.13; win% 72.8/77.0/81.3; losing streak 3; drawdown(R) −38.8/−26.6/−14.2; peak gain 1.6/11.6/21.6; ending gain −27.5 (ocr?)/4.3 (ocr?)/12.9; prob. BE-or-better 38.6%; trades to BE (95%) 1876; 95% DD duration 234.5 months; gain/DD 0.3 (p.375).

### p.376 (actionable)
- [table/backtest] 13-5 optimizer (garbled): Opt. Retire ≈−22.8/54.0 (ocr?) at 66; <1% ruin ≈0.4/0.4 (ocr?); >0% ruin ≈6.0/−6.8/77.5 (ocr?); Retire-Ruin ≈0.0 — essentially no viable retire zone (p.376).

### p.377 (actionable)
- [figure/backtest] System 13-6 distribution screenshot: expectancy 0.07, SD 4.00, win% 30.6, win/loss 2.16, 95 trades (ocr?) (p.377).
- [table/backtest] 13-6 Summary: 10 trades/mo; win/loss 2.16; expectancy −0.64/−0.08/0.48; win% 24.1/30.5/3?.0 (ocr?); losing streak 15 (ocr?); drawdown(R) −45.0/…/−7.6 (ocr?); peak gain 0.2/17.6/…; ending gain 4.1/3.9 (ocr?)/23.9; prob. BE-or-better 44.0%; trades to BE (95%) 6743 (ocr?); 95% DD duration 874.3 months (p.377).

### p.378 (actionable)
- [table/backtest] 13-6 optimizer (garbled): Med Return ≈0.0; Opt. Retire ≈4.9/80.0 (ocr?); <1% ruin ≈−2.4/0.5 (ocr?); no meaningful retire zone (p.378).

### p.380 (actionable)
- [formula/analysis] t-test construction: t = (difference between the means ÷ standard deviation of all scores) × √N; asking whether an expectancy (mean R) makes money = asking if it is significantly greater than zero; SQN read against a t-table answers that question (p.380).
- [table/analysis] t-score table, one-tailed, rows = # trades / .25 level / .05 level / .025 level / .01 level: 10 → 0.703/1.833/2.262/2.821; 15 → 0.692/1.761/2.145/2.624; 20 → 0.688/1.729/2.093/2.539; 25 → 0.685/1.711/2.064/2.492; 30 → 0.683/1.699/2.045/2.462; 41 → 0.681/1.684/2.021/2.423; 61 → 0.679/1.671/2.000/2.390; 121 → 0.677/1.658/1.980/2.358; Infinite → 0.674/1.645/1.960/2.326 (rows 41/61/121 correspond to df 40/60/120) (p.380).
- [condition/analysis] Use the 0.05 level as the chance threshold (below 0.05 probability = significantly different from chance); one-tailed test because only positive expectancy matters; the 0.25 column was added so weak systems can at least be graded (p.380).

### p.381 (actionable)
- [example/analysis] Worked example: SQN 1.85 from 100 trades → use the 61-trade row (df = 60): 1.85 > 1.671 so significant at the 0.05 level, but < 1.980 so not at 0.025; footnote: N−1 degrees of freedom — 100 trades → 99 df (p.381).
- [warning/analysis] The t-score assumes a normal distribution, which is not true for most systems, especially those with large R-multiples — the t-score is "at best a rough estimate" (p.381).

### p.382 (actionable)
- [definition/analysis] Glossary A–C (key items): anti-martingale = increase size when you win, decrease when you lose; asset allocation is "really another term for position sizing" (the "how much" per asset class, obscured by the lotto bias into asset-class picking); ATR = average over X days of the largest of (1) today's high−low, (2) today's high−yesterday's close, (3) today's low−yesterday's close; backtesting = testing on prior data, usually one instrument at a time; best-case example = cherry-picked chart illustration that flatters a method (p.382).

### p.383 (actionable)
- [definition/sizing] Glossary C–D: contract units — corn = 5,000 bushels, gold = 100 oz; core equity = total equity minus each position's allocation, treated as gone until closed; dampening factor (Ryan Jones) = a number that moves delta down faster than it was moved up; delta = the FRPS account-ratio increment factor (delta up / delta down both exist); discretionary trading works best for those who build a systematic approach, then use discretion in exits and position sizing (p.383).

### p.384 (actionable)
- [definition/sizing] Glossary D–F: three equity models — total equity, core equity, reduced total equity; expectancy = mean R of the system's R-multiple distribution, best stated per dollar risked; expectunity = expectancy × opportunity (0.6R expectancy × 100 trades/yr = 60R); fixed ratio position sizing alters size to a ratio (delta) of the account rather than a percentage (p.384).

### p.385 (actionable)
- [definition/risk] Glossary F–L: group heat = total open risk controlled per correlated group (sector or commodity cluster); hit rate = reliability = % winners; initial risk (R) = entry price minus stop level; judgmental heuristics = decision shortcuts that create money-losing biases; gambler's fallacy = expecting a loss after a win streak / a gain after a loss streak; generalized ratio position sizing = adjusting the speed at which FRPS increases size (p.385).

### p.386 (actionable)
- [definition/sizing] Glossary L–M: low-risk idea = positive expectancy traded at a risk level that survives the short-term worst case so the long-term expectancy can be realized; market's money = core equity sized conservatively while profits are sized aggressively; martingale = increase size after losses (classic: double after each loss); MAE = maximum adverse excursion during a trade's life; maximum mean/median return = largest mean/median return across simulation runs (p.386).

### p.387 (actionable)
- [definition/system_design] Glossary M–O: negative expectancy systems include some highly reliable (high hit-rate) systems with occasional large losses; objectives = the goal and/or the worst-case drawdown to avoid — "the purpose of position sizing is to help you meet your objectives"; open risk = another word for portfolio heat; optimal f (Ralph Vince) = sizing determined by iteration on the worst-case loss experienced to date (p.387).

### p.388 (actionable)
- [definition/sizing] Glossary O–P: optimal target risk percentage = optimal portfolio heat ÷ number of trades likely to be on at once; optimal retire = the sizing percentage maximizing probability of reaching the stated goal; optimize warning — a highly optimized system "usually does a poor job of predicting future prices"; portfolio heat generally should not exceed 20%; position sizing (term coined in Trade Your Way to Financial Freedom) = the system component determining how large a position to hold throughout the trade, typically based on current equity; percent margin / percent risk / percent volatility model definitions (p.388).

### p.389 (actionable)
- [definition/backtest] Glossary P–R: postdictive error = using future data you should not know (e.g., buying on the open because you "know" the close); psychological loss = loss from natural biases, usually larger than 1R; R-multiple = any result expressed as a multiple of initial risk — every system is characterized by its R-multiple distribution (mean = expectancy, plus SD); R-value = initial risk per position; reduced total equity = subtract allocations but add back risk freed by raised stops; P/E note: S&P 500 century average ≈17 (p.389).

### p.390 (actionable)
- [definition/risk] Glossary R–S: retire-less-ruin = P(reaching goal) − P(worst-case drawdown); reward-to-risk ratio = avg yearly return ÷ max peak-to-trough drawdown, over 3 = excellent (or avg win ÷ avg loss); risk = entry-to-worst-case-exit distance, explicitly different from the academic variance definition; ruin = the drawdown level at which you would stop trading; scaling-in = keep adding size on preset criteria up to a maximum; scaling-out = reduce size when open risk or open volatility exceeds a preset level, keeping constant account risk (p.390).

### p.391 (actionable)
- [definition/system_design] Glossary S–T: a stop turns into a market order when hit — fill price not guaranteed (electronic stops are held by the broker's computer and released as market orders); a complete system = (1) setup conditions, (2) entry signal, (3) worst-case disaster stop, (4) profit-taking exit, (5) position sizing algorithm — and can equally be described by its R-multiple distribution; SQN = system-quality measure based on the statistical t-score, used as the basis for sizing to objectives; total equity = cash + total open position value (p.391).

### p.392 (actionable)
- [definition/entry] Glossary T–W: trailing stop moves only when the market moves in your favor, never backward; trade opportunity = how often the system opens positions (one of the six keys); two-tier position sizing = start at one level, switch on predetermined criteria; units-per-fixed-money model = e.g., one unit per $25,000 of account; six market types (up/down/sideways × quiet/volatile); volatility = price range per period, "one of the most useful concepts in trading"; validity = does it measure what it should (p.392).

### p.393 (actionable)
- [principle/risk] Worst-case scenario closing note: plan for the worst case through proper position sizing — this "will usually guarantee that you will survive as a trader" (p.393).

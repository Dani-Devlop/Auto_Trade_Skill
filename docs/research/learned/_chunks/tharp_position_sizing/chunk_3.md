# chunk_3 pages 201-300

## Coverage
- actionable: 93 pages (201-218, 222, 224-238, 240-277, 280-300)
- skipped: 7 pages (p.219 blank page [book p.200]; p.220 Part IV divider; p.221 near-blank [book p.202]; p.223 Chapter 15 title divider; p.239 Chapter 16 title divider; p.278 blank [no OCR text]; p.279 blank [no OCR text])

## Distilled notes

### p.201 (actionable)
- [table/sizing] Table 13-26 (Ch 13 close): effect of switch level on %Gain/%Drawdown, mandatory vs optional switch — 50%: 155.5 vs 222.9; 100%: 166.5 vs 222.9; 200%: 182.9 vs 222.9; 300%: 195.9 vs 222.9; 400%: 205.4 vs 222.9; 500%: 212.6 vs 222.9; 600%: 217.4 vs 222.9 (optional-switch result flat at 222.9 across all levels).
- [condition/sizing] Best %Gain/%DD with a great system: switch at higher levels; best of all when you don't switch until the percent-risk model produces the larger bet size.
- [warning/sizing] Table 13-26 results hold only for a great system; poor/marginal systems give bigger losses at high risk; even good systems produce rough equity curves with nasty drawdowns at high risk.
- [analysis/backtest] FRPS conclusions rest on many simulations with assumptions: one trade at a time, no correlated trades, fixed max risk from estimated MaxDD (vs real contracts: corn risk far below, full S&P far above the assumed level).
- [warning/risk] Using delta levels randomly without regard to drawdowns was dangerous: ~40% of fixed-ratio models "failed" (probability of ruin >25%); basing initial risk on estimated MaxDD made the problem disappear.
- [condition/sizing] Poor/weak systems: FRPS barely differs from straight percent risk; both show zero failure when initial bet size is based on pre-simulated maximum drawdown.

### p.202 (actionable)
- [principle/validation] Great system + MaxDD-based initial bet: FRPS still does not beat percent risk; main lesson "how important it is to simulate the maximum drawdown" to compute optimum bet size (p.202).
- [rule/sizing] FRPS beats percent risk only as a jump-start for a good system, switching to percent risk once it gives the larger bet; market's money models likely perform comparably and are simpler (p.202).
- [definition/sizing] GRPS (Generalized Ratio Position Sizing) = FRPS with adjusted speed of size increase; untested by Tharp, assumptions unverified (p.202).
- [checklist/sizing] Model 16 FRPS checklist step 1: do not use FRPS unless System Quality Number >= 2.5 — "your potential risk of ruin is just too high" (p.202).
- [checklist/sizing] Step 2: via historical testing determine worst-case dollar drawdown on the most expensive contract; simulate 100 trades several hundred times recording worst and average maximum drawdown in R (p.202).

### p.203 (actionable)
- [checklist/validation] Three ways to run the FRPS simulations: (a) marble bag of the R-multiple distribution, draw 100 with replacement, log worst R-drawdown, repeat 200-300 times; (b) Secrets of the Masters Trading Game v4.0 (auto-tracks R drawdowns); (c) write an Excel simulator (p.203).
- [rule/risk] Use the peak maximum drawdown across all simulations (not the average) — leeway in case the R-multiple distribution underestimates worst-case losses (p.203).
- [checklist/sizing] Step 3: decide how much initial capital you are willing to lose; the INC factor comes from dividing the max experienced drawdown into that amount; if max drawdown > amount willing to lose, you cannot use FRPS (p.203).
- [parameter/sizing] Step 4: set delta = half of the maximum drawdown from historical testing on the most expensive contract (p.203).
- [rule/risk] Step 5 circuit-breaker: if drawdown exceeds half your max simulated drawdown, stop real trading and paper trade until paper equity recovers by the amount of your maximum drawdown, then resume; also stop at any drawdown you define as ruin (p.203).
- [parameter/sizing] Dampening guidance: reduce size at the same speed you increased it (100% dampening) at least until very familiar with the method (p.203).
- [parameter/sizing] Max bet level per unit: book examples used $500-$2,000; beginners should use 0.5% of account as the smallest unit — i.e., never take a position with risk above 0.5% (defeats Ryan Jones' intent but safer) (p.203).

### p.204 (actionable)
- [rule/portfolio] Multiple correlated positions under FRPS: take the SQN portfolio-heat target risk % from the prior chapter's guidelines and divide by the maximum possible simultaneous positions — that quotient is the max bet size per unit (p.204).
- [rule/sizing] Revert to a straight percent-risk model when, as equity grows, FRPS total risk becomes smaller than percent risk (cf. Table 13-1); the market's-money→core-equity switching criteria can also be used (p.204).
- [analysis/sizing] FRPS is the most complex model; Tharp never traded it; only Chris Anderson (Ch 16) known to use it; author's understanding is simulation-derived only (p.204).

### p.205 (actionable)
- [table/sizing] Table 13-27 FRPS advantages: rapid size growth for small accounts; works well with delta based on worst historical drawdown + good system; beats simple percent risk for profit objectives (with delta > $2,000, good system); great jumpstart with precautions; controls exposure via expected MaxDD. Disadvantages: very complex; needs historical testing + simulation to set variables; dangerous with a poor system; bankruptcy potential with multiple positions during price shock; may not beat scaling-in or market's money; hard to get a feel; must use expected-MaxDD exposure control or it is very dangerous.
- [warning/risk] Footnote: professionals consider 3% risk per position "gun slinging"; Ryan Jones treats 10% per position as an everyday occurrence (p.205).
- [example/sizing] Footnote contract-value disparity: one corn contract ≈ $15,000 vs full S&P 500 ≈ $250,000 (S&P at 1,000); 1% risk = $150 (corn) vs $2,500 (S&P) (p.205).

### p.206 (actionable)
- [principle/psychology] Ch 14 premise: decide tolerable ultimate loss and peak-to-trough drawdown; design position sizing so the unacceptable decline cannot happen; decide how much "market's money" you will give back (thought ladder $150k→$360k→$240k→$150k→$70k) (p.206).
- [example/psychology] Client-perception example: $50k account climbs to $80k then falls to $60k = 25% peak-to-trough drawdown even though every trade was a winner; the client experiences a real $20k loss (p.206).

### p.207 (actionable)
- [example/psychology] Continuation: a year later account $52k → $28k (35%) peak-to-trough DD while showing 4% annual return and a 1-to-8.75 gain/drawdown ratio; money managers "wear the label" of their worst peak-to-trough drawdown for life (p.207).
- [principle/risk] The trading system has a small role in limiting drawdowns; most of the job falls on the position sizing strategy (p.207).
- [definition/sizing] Model 17 (SQN-based ruin limiting): simulate each system 100 trades × 10,000 at risk levels 0.2%→10% in 0.2% increments for systems SQN1-SQN7 (built in Ch 3); "breakdown" = probability of ruin exceeds 1% at the given drawdown level; the risk % just before breakdown is the 1% ruin level (p.207).

### p.208 (actionable)
- [table/risk] Table 14-1 — portfolio heat (%) with <1% chance of reaching the ruin drawdown, by SQN 1-7: 5% DD: 0.0/0.2/0.4/0.4/0.6/0.8/0.8; 10%: 0.0/0.4/0.8/0.8/1.2/1.8/1.8; 15%: 0.0/0.8/1.2/1.4/1.8/2.8/2.8; 20%: 0.2/1.0/1.8/1.8/2.6/3.8/3.8; 25%: 0.2/1.4/2.2/2.4/3.2/4.6/4.8; 30%: 0.2/1.8/2.6/2.8/3.8/5.8/5.8; 35%: 0.2/2.0/3.0/3.4/4.6/6.8/6.8; 40%: 0.4/2.4/3.6/4.0/5.6/7.6/7.8; 45%: 0.6/2.8/4.2/4.6/6.2/8.8/8.8; 50%: 0.6/3.2/4.8/5.2/6.8/9.4/9.8 (ruin levels 5%-50% in 5% steps) (p.208).
- [example/risk] Worked example: ruin = down 25%, SQN 4 → text states "we can risk 3% just before there is a 1% chance" while Table 14-1 row shows 2.4% (text/table mismatch, ocr?); SQN 1 → only 0.2% (p.208).
- [rule/risk] Usage rule: look up the ruin-level % for your SQN at your drawdown definition = portfolio heat; divide by max likely simultaneous positions to get per-position risk (p.208).
- [table/risk] Table 14-2 (p.209) announced: repeat study with ruin probability just under 10% — more leeway; SQN 4 at 25% ruin: text says 6.2% risk (table row shows 4.8%, ocr?); SQN 1 → 0.4% portfolio heat (p.208).

### p.209 (actionable)
- [table/risk] Table 14-2 — portfolio heat (%) with <10% chance of ruin drawdown, SQN 1-7: 5% DD: 0/0.4/0.8/0.8/1.4/2.4/4.8; 10%: 0/1.0/1.8/1.8/3.0/4.8/9.8; 15%: 0.2/1.6/2.6/2.8/4.6/7.4/14.8; 20%: 0.2/2.2/3.4/3.8/5.6/9.8/17.4; 25%: 0.4/2.8/4.2/4.8/6.6/12.4/18.2; 30%: 0.4/3.4/4.2/5.8/7.8/14.8/18.6; 35%: 0.6/4.0/6.0/6.8/8.8/16.6/18.6; 40%: 0.8/4.4/7.0/7.4/9.8/17.0/19.6; 45%: 0.8/5.0/7.8/8.6/10.8/17.6/19.6; 50%: 1.0/5.8/8.4/9.7/11.8/18.6/19.6 (p.209).
- [rule/portfolio] Correlated-position conclusion: SQN≈4, avoid 25% DD with 10% tolerance → no more than 6.2% total portfolio heat (text; table shows 4.8%, ocr?); 10 correlated positions → ≤0.62% each, and that still leaves ~10% ruin chance if strongly correlated; near-zero ruin tolerance → Table 14-1 heat 3.0% (text; table 2.4%, ocr?), 0.3% each at 10 positions (p.209).
- [rule/risk] Very low drawdown tolerance (1% chance of a 10% DD) demands a superb system, very few concurrent positions, or ~0.2% risk; suggestion: at least allow a 10% probability (use Table 14-2) (p.209).
- [parameter/risk] Ruin level also depends on worst-case loss in R: SQN1-5 systems used a 5R worst-case loss; smaller worst-case losses raise tolerable risk; conservatively use these tables even if you've never seen a loss worse than 3R (p.209).
- [parameter/risk] Portfolio heat ceilings by worst-case loss: 5R worst-case → ~20%; 2R worst-case → conceivably 50% (still divide heat across positions) (p.209).

### p.210 (actionable)
- [principle/sizing] No-ruin risk levels are tiny and offer little gain potential; the remaining models aim to preserve original capital while letting profits grow; market's money (Model 14) serves the same objective (p.210).
- [definition/sizing] Model 18 Two-Tier Position Sizing: guarantee you never hit ruin on core equity while pushing harder once profits exist (p.210).
- [rule/sizing] Market's-money two-tier variant: risk the <1% ruin level on core equity and the optimal target risk % on market's money; "be creative" — many variants exist (p.210).
- [rule/sizing] Optimal goal switch: at a critical equity level switch the risk % on entire equity — example: base 0.5% → switch to 2% when up 25%, on the premise a 20% DD back to breakeven is then unlikely (p.210).
- [setup/backtest] Example setup: System 13-2, simulate 100 trades × 10,000; objective = make 300% in 100 trades; stop trading (ruin) at 25% drawdown (p.210).

### p.211 (actionable)
- [table/sizing] Table 14-3 optimal bet size, System 13-2 (goal 300%, ruin 25%): Max Return 8.2% risk → 5.0% prob objective / 94.2% ruin, median 42.2%; Median 1.4% → 38.7%/32.6%, median 175.6%; Opt Retire 1.6% → 39.9%/38.5%, median 157.1%; <1% Ruin 0.2% → 0.0%/0.0%, avg 28.3%, median 26.8%; >0% Ruin 0.4% → 0.1% objective / 1.4% ruin, avg 64.2%, median 57.5%; Retire-Ruin 1.2% → 34.3%/26.7%, median 168.3% (average-gain cells garbled in OCR: 181.8?%, 393.2?%, 504.2%, 29.8?% — ocr?) (p.211).
- [rule/sizing] Two-tier decision from Table 14-3: base tier 0.4% risk (1.4% ruin chance, one trade at a time); second tier 1.2% (the max difference between retire and ruin optima; median optimum 1.4%, opt-retire 1.6%); 1.2% gives ~35% chance of reaching the goal from the start (p.211).
- [rule/sizing] Switch trigger: at 1.2% the simulator shows ~40% average drawdown → switch tiers only when up ≥40% ($100k → $140k); an immediate 40% DD from there lands at $84k, still above the $75k ruin line (p.211).
- [table/analysis] Table 14-4 market's money vs two-tier: MM advantage = risk more when you have profits (better odds of objectives); MM disadvantages = most money still risked at base level, always conservative on core, no huge jumpstart; two-tier advantages = conservative until up considerably; disadvantages = less likely to meet objectives, strong possibility of giving profits back once switched (p.211).

### p.212 (actionable)
- [principle/sizing] Two-tier jump may never occur; once it does you risk enough to give back all profits; Tharp's bias favors market's money (p.212).
- [warning/sizing] If the simulator assumes independent trades, any risk levels it produces are portfolio heat levels, not per-position risks (p.212).
- [rule/sizing] Model 19 multiple-tier example (System 13-2, 300% goal, 25% DD limit): start 0.4%; up 5% → 0.6%; up 10% → 0.8%; increment +0.2% for each additional 5% equity gain; cap at 1.2% total risk (p.212).
- [parameter/sizing] Dampening factors 100%/50%/25%: 100% = step back down one tier whenever you give back the full 5% increment (up only 5% again → back to 0.6%); 50% = downsize twice as fast (up 7.5% → 0.6%; down 10% → 0.4%); 25% works twice as fast again but is probably impractical with 5% increments (p.212).
- [definition/sizing] Model 20 Maximum R-Drawdown: avoid a 25% drawdown at ANY point of the equity curve (not merely from starting equity) by computing maximum drawdowns in R (p.212).

### p.213 (actionable)
- [table/risk] Table 14-5 probability of max R-drawdown, System 13-2 (10,000 sims of 100 trades; probability of a DD ≥ the R value): -12.1R → 100%; -29.1R → 76.4%; -38R → 50%; -48R → 25%; -60R → 10%; -71R (printed "-7TIR", ocr?) → 5%; -93R → 1% (median max DD = 38R).
- [formula/sizing] R-drawdown sizing: risk % = target drawdown % ÷ max R-drawdown at the accepted probability level — 25%/60R = 0.4% (10% chance of a 25% peak-to-trough DD); 1% chance level: 25%/93R ≈ 0.27% (printed 0.00269) (p.213).
- [process/sizing] Model 20 5-step procedure: (1) pick worst-case peak-to-trough DD to avoid; (2) simulate the system for the probability of various R-level max DDs (one-trade-at-a-time simulator recommended); (3) select max R-DD at the probability you accept; (4) divide Step 1 value by Step 3 → position sizing % risk; (5) with multiple correlated positions this figure is portfolio heat — adjust for number of positions (p.213).
- [definition/sizing] Model 21 Scaling Out to Smooth Equity Curves: monitor sizing periodically (weekly/daily/hourly) to hold exposure near constant; open risk = current value minus stop, summed over the portfolio (per Model 15 scaling-in discussion) (p.213).
- [parameter/risk] Example exposure caps: keep total open risk ≤3% of equity (so worst risk ≈3% except runaway markets); scale out of any position whose volatility exposure (ATR-based) exceeds ~2% of equity (p.213).
- [principle/risk] Monitor BOTH ongoing risk and ongoing volatility against total equity (Tom Basso method — fully computerized, checked at least every minute; book assumes a daily Excel check) (p.213).

### p.214 (actionable)
- [example/sizing] Open-risk monitoring example: $200k account, 4 long gold @ $400 with $390 stop → open risk $1,000/contract (10 pts × $100/pt) = $4,000; next day gold $440, stop $410, equity +$16,000 = $216,000; open risk now $3,000/contract ($30 × $100) = $12,000 total; 3% of $216k = $6,480 → keep only 2 gold contracts, sell 2 (p.214).
- [rule/exit] Do not raise the stop to keep the full position: position sizing is separate from the system — moving the stop merges exit with sizing; sell contracts instead to restore the risk limit while keeping trend participation (p.214).

### p.215 (actionable)
- [example/sizing] Open-volatility example: $200k account, buy corn $3.00; daily vol 8¢ = $400/contract (5,000 bu × 8¢); cap entry volatility at 1% of equity ($2,000) → 5 contracts; later corn $4.00, vol 20¢ = $1,000/contract; equity $225,000 → 2% cap = $4,500 < 5 × $1,000 → sell 1 contract (weekly check each Monday) (p.215).
- [principle/risk] Volatility trimming protects open profits and prevents giant daily equity swings (e.g., a $100k account grown to $500k in a runaway market might otherwise swing $100k/day) (p.215).
- [principle/sizing] Risk- and volatility-based scaling out smooth equity curves, allow full trend participation until stopped out, and peel positions as exposure grows; periodic monitoring works with any model and can combine risk + volatility simultaneously (p.215).
- [rule/exit] Do not buy back when open risk/volatility temporarily decrease: Basso never did — in a big trend these measures rise to the end, and a sudden decrease is usually temporary (re-entry risks whipsaw or serious setback) (p.215).

### p.216 (actionable)
- [definition/portfolio] Model 22 Basso-Schwager asset allocation applied to systems: a Martingale-style rebalancing worth using (p.216).
- [setup/backtest] Basso study: 720 CTAs, 79 in business in 1983; all 79,079 three-manager combinations, each manager 1/3 of assets from Jan 1983; group 1 static allocation through Dec 1993, group 2 rebalanced monthly to 1/3 each (money moved from best to worst performers) (p.216).
- [table/backtest] Basso results: static average annual return 13.27% vs rebalanced 12.62%; Martingale rebalancing cut max drawdown from 34.26% to 28.29%; return/DD ratio 0.53 rebalanced vs 0.46 static (higher SQN); levering the rebalanced group 1.211× matches the static group's DD with a 15.28% annualized return (p.216).
- [analysis/backtest] Schwager's two flaws in the Basso study (results "vastly understated"): (1) testing all 3-manager combos includes highly correlated groups, diluting rebalancing benefits; (2) no adjustment for negative return-to-risk ratios — lower drawdowns (better ratios) make the denominator more negative and depress the overall ratio (p.216).

### p.217 (actionable)
- [table/portfolio] Schwager rebalancing findings: low-correlation groupings stable across time periods; low-correlation groups show very large improvement with monthly rebalancing; 5-CTA groups cut risk 38.6% (=73% of possible risk reduction); 10-CTA groups 45.3% (=85.6% of possible) (p.217).
- [rule/portfolio] System-level application: trade at least five non-correlated systems in the market and rebalance funds monthly from best to worst performers — better reward-to-risk than unrebalanced trading or most single systems (p.217).
- [rule/portfolio] SQN-weighted allocations: e.g., systems with SQN 2.7 / 4.1 / 5.7 → allocate 10% / 30% / 60% of capital and rebalance monthly to those percentages; optionally shift allocations by market type (e.g., give the quiet-market system the majority when markets go quiet) (p.217).
- [analysis/sizing] Ch 14 conclusion (6 ruin-limiting methods): 1) SQN-based portfolio heat; 2) two-tier sizing (no-ruin level until profits, then aggressive); 3) multi-tier increases with optional dampening; 4) sizing from max R-drawdown; 5) scaling out on open risk and open volatility; 6) Martingale rebalancing across managers/systems adjusted by SQN and market type (p.217-218).

### p.218 (actionable)
- [principle/sizing] Method choice should depend on your objectives and comfort level; trading success still requires a business plan, systems you trust, and a sizing algorithm you believe meets your objectives (p.218).
- [warning/portfolio] Correlated positions traded at high risk "could easily produce financial ruin" even with a very good system (one-trade-at-a-time simulations hide this) (p.218, note).

### p.222 (actionable)
- [analysis/system_design] Part IV map: 9 uncovered models are deliberate — they are models to avoid (Ch 15 = 4 Martingale + 5 disliked strategies); Ch 16 = Chris Anderson interview (FRPS research, simulator, SQN origin); Ch 7 (software, late-2007, "not timeless"); Ch 18 = FAQ in 9 categories; Ch 19 = comprehension test (p.222).

### p.224 (actionable)
- [warning/sizing] Ch 15 scope: 4 Martingale models + 5 miscellaneous models that "either don't work or are dangerous" (p.224).
- [definition/sizing] Martingale = position size goes up when behind; casino double-up fails due to betting limits ($1 minimum vs ~$500 max) and long streaks in fairly random systems (p.224).

### p.225 (actionable)
- [table/sizing] Table 15-1 bet size after losing streaks (double-up from $1): streak 1→$2, 2→$4, 3→$8, 4→$16, 5→$32, 6→$64, 7→$128, 8→$256, 9→$512, 10→$1,024, 11→$2,048, 12→$4,096 (streak index garbled in OCR, recovered from doubling sequence) (p.225).
- [example/sizing] Bankroll math: with $250, after 5 losses you've lost $127 and the next bet ($128) exceeds your remaining $123 — 5-loss streaks come easily; with $5,000 and no table limits a 12-loss streak costs $4,095 with the next bet $4,096 to win $1 (>$8,000 risked for $1; needed >$3,000 of prior winnings to survive) (p.225).
- [warning/sizing] Larry Williams' Definitive Guide to Futures Trading recommends several Martingale strategies — the models that follow are his (p.225).

### p.226 (actionable)
- [rule/sizing] Model 23 (increase size when probability is out of line): requires a known base-rate win rate; e.g., a 60% system that delivers 10 trades at 40% accuracy → step up from 1 to 2 units and stay at 2 until 10 trades again match the expected probability (p.226).
- [analysis/sizing] Rationale = regression toward the mean: samples far from the population mean are followed by samples closer to it; with replacement (marble bag, and markets) per-draw probability never changes (p.226).
- [warning/sizing] Three flaws: (1) base rate may be over-estimated from a small sample (you think 65%, reality 55% — you raise risk exactly when the system is normal, which "could be disastrous"); (2) assumes the win rate holds under all market conditions; (3) rests on the Gambler's Fallacy — probability does not change after a streak in replacement-type processes (p.226).
- [warning/sizing] Untested illustrative variants (all deemed dangerous because the true population mean is never known in trading): percent-correct down 10% over 10 trades → +0.5% risk; down 20% → +1% risk; down 10% → +0.25% percent-volatility; down 10% → move toward optimal bet size (p.226).

### p.227 (actionable)
- [rule/sizing] Model 24 One Up, Back One (for systems winning much less than 50%): +1 unit after each loss, −1 unit after each win (1 contract → 4 straight losses → 5 contracts next trade); stop-increase condition is undefined (p.227).
- [example/sizing] A 30% system over 100 trades (30W/70L) ends at 41 units — "a sure road to bankruptcy" unless huge R wins rescue equity; only sensible variant = return to 1 unit at a new equity high; called one of the most dangerous methods ever presented (p.227).

### p.228 (actionable)
- [rule/sizing] Model 25 One Up, Back One v2: do not increase until 3 consecutive losses, then add one unit and run one-up-back-one until the three losers' losses are recouped; return to 1 unit once profitable again (p.228).
- [table/sizing] Table 15-2 worked example (9 trades, 7 losers; equity $100,000 → $101,044): units 1/1/1/2/3/4/3/4 with per-trade P/L -415, -675, -1,031, -798, -998, +814, -675, +1,631 (p.228).
- [setup/backtest] Streak study design: 40% win-rate system, ~300 trades/year; Monte Carlo ("Monte"), 5,000 iterations × 300 trades (1 year) and 5,000 × 1,500 trades (5 years); cumulative probability > 1 ⇒ near-certain to see at least one streak of that length or greater (p.228).

### p.229 (actionable)
- [table/backtest] Table 15-3 Monte Carlo streak probabilities, 40% system (5,000 sims; 300-trade discrete/cumulative | 1,500-trade discrete/cumulative): 1: 29.804/73.09 | 144.994/360.636; 2: 17.425/43.286 | 86.547/215.642; 3: 10.344/24.861 | 51.581/129.095; 4: 6.361/15.517 | 30.759/77.514; 5: 3.701/9.156 | 18.884/46.755; 6: 2.284/5.455 | 11.105/27.906; 7: 1.336/3.172 | 6.893/16.801; 8: 0.674/1.835 | 3.973/9.908; 9: 0.547/1.161 | 2.346/5.935; 10: 0.291/0.613 | 1.467/3.589; 11: 0.171/0.323 | 0.872/2.113; 12: 0.075/0.15 | 0.489/1.241; 13: 0.033/0.075 | 0.351/0.752; 14: 0.017/0.043 | 0.193/0.401; 15: 0.008/0.026 | 0.086/0.207; 17: 0.018/0.018 | 0.020/0.070; 23: 0.000/0.000 | 0.002/0.002 (streak-16 row missing in print/OCR) (p.229).
- [example/backtest] Reading the table: streak-of-7 discrete probability 1.336 → 6,680 occurrences in 5,000 yearly sims (near-certain in a year) → risking 5-7 extra units above baseline (5 if the streak began with the trigger triple, 7 if after it); streak ≥9 cumulative 1.161 → 5,805 occurrences; streak-of-17 discrete 0.018 → 90 occurrences (p.229).
- [warning/sizing] Five-year horizon: streak ≥12 is almost certain (6,205 occurrences in 5,000 sims) and 10 streaks of 23 straight losers occurred — Martingale position sizing "will eventually cause you to lose your entire trading stake" (p.229).

### p.230 (actionable)
- [rule/sizing] Model 26 Regression-toward-the-mean sizing: core risk 1% of a $100k account; trigger at a cumulative -20R; then risk at least 10% of remaining equity but never more than 5% of starting equity (assumes the original sample truly represents the population) (p.230).
- [example/sizing] Worked example: down 20R over 50 trades → equity $80k; algorithm says risk 20% of balance ($16,000) but the 5%-of-start cap ($5,000) binds → risk $5,000 (p.230).
- [warning/sizing] Four tunable variables (base risk; R-drawdown trigger; boosted percentage; start-equity cap) generate thousands of variants, all with three flaws: an unrepresentative/over-optimistic original sample → ruin; next-trade odds unchanged, so drawdown accelerates; mis-set variables set too high → ruin (p.230).

### p.231 (actionable)
- [warning/sizing] Do not optimize for largest average ending equity — it occurs at 90%+ ruin probability with low odds of reaching objectives; named examples: percent risk by win rate, Kelly Criterion, Ralph Vince's optimal f, intuitive sizing, Joe Ross method (p.231).
- [warning/psychology] Model 27 Intuitive position sizing: research shows "no correlation between the confidence people have in a future trade and the likelihood of it being a success" — if anything a slight negative correlation (p.231).
- [process/psychology] If you still believe in predictive confidence: journal every high-confidence trade with its outcome; after ≥30 such trades check the confidence-result relationship; only if strongly positive, raise size conservatively (e.g., 1% → 1.5-2%), and raise further only after 1-2 years of profits concentrated in those trades (p.231).

### p.232 (actionable)
- [warning/psychology] Most traders should avoid intuitive sizing: confidence is not predictive and oversizing high-confidence trades only raises ruin probability (p.232).
- [rule/exit] Model 28 Joe Ross method (futures): (1) open the position at max size (his rule: 5 contracts); (2) sell 3 contracts (60%) once profits cover all costs/initial risk of the full position; (3) raise remaining stops to breakeven while keeping normal system stops (p.232).

### p.233 (actionable)
- [warning/sizing] Ross method flaws: maximum risk on from trade one (opposite of scaling into a proven position); every loss (including gap/limit-move disasters) taken at full size; a 30R trend winner — the year-maker — is captured at only 40% size; equivalent to "cut your profits short and let your losses run" (p.233).
- [exception/exit] Viable exception: short-term hit-and-run trading (D.R. Barton / Brad Martin) that removes partial size once costs are covered — never 30R gains, win rates 60%+; Tharp's live test made ~5R vs Brad's ~11R via many small positions (p.233).
- [formula/sizing] Model 29 Percent Risk Based on Winning Percentage: F = [p − (1−p)] (p = win probability), assuming 1R wins and 1R losses (payoff ratio 1); Table 15-4 optimal risk: 80% → 60%, 75% → 50%, 70% → 40%, 65% → 30%, 60% → 20%, 55% → 10% — these "lead to quick ruin" (payoffs are never 1:1; accuracy estimates unknown; high-win-rate systems can carry negative expectancy) (p.233).
- [formula/sizing] Model 30 Kelly Criterion (Thorp's version, includes payoffs): Kelly % = W − [(1 − W)/R], where W = winning percentage and R = average winning trade ÷ average losing trade (p.233).

### p.234 (actionable)
- [example/sizing] Kelly example: W = 0.5, R = 2 → 0.5 − (0.5/2) = 0.25 → 25% of equity as the max-return bet; but a 50% system can be wrong 10-20 times in a row over many trials — you could never risk 25% unless you like huge drawdowns (p.234).
- [rule/sizing] Old Kelly practice (once taught by Tharp): take ~80% of Kelly (here 20%) and divide by the max number of concurrent trades; e.g., 10 positions → ~2% each, used as a max "portfolio heat"; no longer endorsed — systems like 99 × 1R losses plus one 1,000R winner make it lead to absolute ruin (p.234).
- [warning/sizing] Avoid Kelly entirely: (1) developed for two-outcome bets (2R win / 1R loss), not the multiple outcomes of trading; (2) it can grossly overestimate position size (p.234).
- [definition/sizing] Model 31 Optimal f (Ralph Vince): risk an "optimal fixed fraction" f of the largest historical loss; fixed-fractional = percent risk; Vince: Kelly applies only to win-loss data; trading for optimal profits means drawdowns most traders cannot accept (p.234).

### p.235 (actionable)
- [definition/sizing] Vince's optimal f definition (Portfolio Money Management, p.80, anchored quote): "there exists an optimal fixed fraction (f) between 0 and 1 as a divisor of your biggest loss" — divide biggest loss by f, then divide the stake by that result to get contracts (p.235).
- [warning/sizing] Three optimal-f problems: (1) built on the largest historical loss, it assumes your worst loss already happened (safer to assume it hasn't); (2) the worst case is a single trade — no protection against long losing streaks; (3) the iterative math is complex and Vince's notation (e.g., TWR) is hard to read (p.235).
- [formula/sizing] Optimal f mechanics: HPR on trade i = 1 + f × (return on trade i ÷ return on worst losing trade), where returns are % of equity and the denominator is the largest single loss (not the largest peak-to-trough equity DD); TWR = HPR1 × HPR2 × … × HPRn; test f from 0.01 to 1.00 and pick the f that maximizes TWR (p.235).

### p.236 (actionable)
- [example/sizing] Optimal-f worked example: sample returns 0.22, 0.12, -0.30, 0.15, -0.10; worst = -0.30 → HPRs = 1+f(0.733), 1+f(0.4), 1+f(1), 1+f(0.5), 1+f(-0.333); Table 15-6 TWR by f: 0.05 → 1.0125, 0.10 → 1.0197, 0.15 → 1.0214 (peak), 0.20 → 1.0171, 0.30 → 0.99 (p.236).
- [example/sizing] R-conversion of the sample: average loss 0.2 (= 1R) → R-multiples 1.1R, 0.6R, -1.5R, 0.75R, -0.5R; system stats: expectancy 0.09R, standard deviation 0.96R, SQN 0.21 (would be 0.94 over 100 trades at the same expectancy/SD) (p.236).

### p.237 (actionable)
- [table/sizing] Table 15-7 optimizer run (objective: 100% gain without 50% DD, 50 trades): Max Return 30% risk → 14.3% prob objective, 80.3% ruin, avg +225%, median -55.1%; Med Return 8.4% → 20.9%/13.6%, avg 45.9%, median 24.9%; Opt Retire 13.8% → 29.0%/37.9%, avg 81.3%, median 3.9% (p.237).
- [warning/sizing] At optimal f's ~15% risk: 50-trade average ending equity +89.9%, median negative, ruin probability 42.5%, objective probability 28.8%; simulation says best objective odds come at 13.8% risk (29% objective, 38% ruin) — "optimal f is suggesting that you risk 15% in a system that I'd recommend you totally avoid" (p.237).
- [analysis/sizing] Ch 15 conclusion: avoid Models 23-26 (Martingales; sole exception = Basso-Schwager rebalancing) and Models 27-31 (intuitive, Joe Ross — viable only for short-term experts, win-rate risk, Kelly, optimal f) (p.237).

### p.238 (actionable)
- [analysis/sizing] Model space: 31 position sizing models × 3 equity models = 93 combinations in this book; unseen methods are almost surely derivatives (e.g., thousands of market's-money variants) (p.238).
- [process/sizing] Recommended sequence: determine objectives first (cannot be overemphasized); pick a method you're attracted to, work with it until you understand it and feel confident, then trade it (p.238).

### p.240 (actionable)
- [analysis/system_design] Ch 16 frame: Chris Anderson's contributions = FRPS research, the drawdown-in-R concept, the System Quality Number, and the Know Your System simulator; interview originally conducted 2003 (p.240).

### p.241 (actionable)
- [principle/system_design] Anderson's five crucial success factors: (1) understand what you want and will endure (objectives); (2) pick a system matching those wants/comfort; (3) choose a system stable enough for the edge to work over time; (4) position size so you hit objectives without crossing your pain threshold; (5) detect when market conditions changed enough that you should not trade the system (p.241).
- [analysis/psychology] Tharp's counter: four of the five are psychological — poor loss-cutting/profit-riding prevents even producing a positive-expectancy R-multiple distribution (p.241).

### p.242 (actionable)
- [analysis/psychology] Anderson's audience already cuts losses (learned via backtesting); the residual disasters come from "mismatches between what they want (which typically they don't know) and what their system is likely to provide"; Tharp holds everything is ultimately psychological (p.242).

### p.243 (actionable)
- [rule/sizing] Anderson's FRPS delta/paper-trading assumption (not actually in Ryan Jones' book): after losing 1 delta, increment back to zero bet size ("paper trading"); resume only when back to the starting amount; a bad system reveals itself after a small loss at zero bet size (p.242-243).
- [example/sizing] Origin of his caution: a 23% drawdown early in automated trading at 0.75% risk (correlated baskets misunderstood); preferences — small risk on initial capital, rising risk funded by winnings, live proof before trusting a system (p.243).

### p.244 (actionable)
- [rule/sizing] Drawdown-in-R sizing logic: if your largest drawdown is ~15R and you will risk 10% of initial capital to prove a system, choose risk accordingly; observed systems ranged 5R-50R drawdowns — sizing a 50R system off 5R assumptions fails fast (p.243-244).
- [figure/validation] Figure 16-1: paths from a marble bag of 10 × +1.5R and 10 × −1R over 50 trades — some paths end above +40R (expectancy near 1.0), others at −20R (image from Know Your System software) (p.244).
- [principle/validation] Optimizing position sizing on a single backtest path produces results that fail on other paths; sizing across the full range of simulated paths yields a much more robust system (p.244).

### p.245 (actionable)
- [principle/validation] Simulation justification: a backtest is a sample of a random system; treat it as a marble bag and redraw in different orders (analogy: cell-phone signal processing estimates random multipath probabilities) (p.245).
- [principle/analysis] Markets are not completely random: a non-random exploitable part (human inefficiencies creating trends/extremes) coexists with a random part you must endure; buy-and-hold exploits the average upward drift (p.245).

### p.246 (actionable)
- [principle/backtest] Core simulation assumption: backtest R-multiples represent the system's true R-distribution; strengthen it by understanding the edge's stability and backtesting a large number of trades (larger samples are more representative) (p.246).
- [rule/sizing] Anderson's go-live rule of thumb: after testing and position sizing, it should seem unwise NOT to try the system with a small amount of money; increase risk only after real-money proof; if it fails, the total loss should be small (p.246).
- [condition/analysis] Deterioration pattern: solid systems usually fade to breakeven (lost edge) rather than go grossly negative; test across the six market types (up/down/sideways × volatile/quiet) and know each type's R-distribution and SQN; a market-type filter protects you (p.246).

### p.247 (actionable)
- [example/backtest] Late-1990s caveat: day-trading tech stocks had only bullish history, so "buy a strong open and hold to the close" tested beautifully with no view of other regimes; with limited statistics, rely on position sizing — small initial risk, markedly increase risk from winnings, and keep adding trades to the sample (p.247).
- [table/sizing] Table 16-1 logging format (gain/loss ÷ initial risk = R-multiple): $225/$100 = 2.25R; -$150/$40 = -3R (as printed; arithmetic implies -3.75R, ocr?); $100/$100 = 1R; -$100/$100 = -1R — record dollar result plus the stop-defined initial risk for every trade (p.247).

### p.248 (actionable)
- [checklist/analysis] Even a flawless backtest leaves two unknowns: (1) what if the marbles came in a different order; (2) what are the trader's goals and pain thresholds (p.248).
- [checklist/system_design] Three questions for any system (money-manager framing): is past performance good and likely to continue; how does performance compare to risk (15%/yr with 7.5% DDs = 2:1, and leverage can raise both); how long until you know it is broken (expect at least the longest average DD, e.g., 8 months) (p.248).
- [parameter/system_design] Anderson's personal acceptance criteria: yearly reward/risk ≥ 3:1, and drawdowns unlikely to last beyond 2.5 months; without the time factor you cannot match desired short drawdowns to what the system produces (most end-of-day+ systems run multi-month to multi-year DD durations) (p.248).

### p.249 (actionable)
- [parameter/backtest] Trading frequency drives recovery speed and annual reward/risk: many systems need 25-200 trades to recover from a long DD — 2 trades/month makes recovery very slow, 50/month caps it near 4 months; Anderson trades ~12/month and targets 25 (p.249).
- [example/risk] Drawdown-probability reading: simulate one year (120 trades at 10/month) × 5,000 trials → 10.5% of trials showed a 14.8R DD, so treat ~10.5% as next year's chance of such a DD and assume it won't get worse (if the sample represents the system) (p.249).
- [figure/analysis] Figure 16-2: simulator output of drawdowns in a system over one year (120 trades, 10/month, 5,000 trials; 10.5% of trials ≥ 14.8R DD; Know Your System software) (p.249).

### p.250 (actionable)
- [principle/system_design] Most traders' real goal: maximize returns while minimizing pain; most of trading time is spent in drawdowns; good evaluation metric = yearly gain ÷ average (or median) drawdown, coupled with drawdown duration (p.250).

### p.251 (actionable)
- [definition/validation] Standard deviation of R measures randomness of results: expectancy $50/trade (0.25R at $200 risk) with $300 SD implies frequent ±1 SD outcomes (a $250 loss or $350 gain) and a jagged equity curve; smaller SD relative to expectancy → smoother curve, shorter drawdowns (p.250-251).
- [formula/sizing] Edge ratio: expectancy/STDEV > 0.2 (STDEV < 5× expectancy) gives acceptable drawdown characteristics; over 100 trades that equals SQN 2.0 — statistically significant (t-distribution, better than chance) (p.251).
- [formula/analysis] Coefficient of variation = STDEV × 100 ÷ Expectancy (inverse of the edge ratio; formula garbled in print, ocr?); example: 4.82 × 100 / 0.8 = 602.5%; smaller coefficient → smoother equity and faster drawdown recovery (p.251).

### p.252 (actionable)
- [formula/sizing] Frequency math: yearly gain (no compounding) = expectancy × trades/month × 12 (0.5R × 10 × 12 = 60R); drawdown duration ≈ recovery trades ÷ trades/month (91 ÷ 10 = 9.1 months); raising frequency lifts gain and shortens duration without deepening the DD (p.251-252).
- [rule/portfolio] Multiple-systems rationale: if one marble bag (system) changes, another keeps working; more systems raise trade frequency while taking only high-quality trades; each system must stand alone and be uncorrelated — correlated baskets produce simultaneous losses (effectively an oversized single bet) (p.252).
- [warning/sizing] Buying power/margin can cap position sizing growth (especially under FRPS) and "significantly limited" Anderson's gains — watch margin usage when planning growth (p.252).

### p.253 (actionable)
- [example/sizing] New-system rollout example: marble bag 10 × -1.0R / 10 × +1.5R, 10 trades/month (50% win, expectancy 0.25R), typical DD 9R; ruin defined as -10% of initial capital; simulate 120 trades (1 year) × 5,000 (p.252-253).
- [example/sizing] Results: 0.6% bet → <0.2% ruin chance; 4.0% bet → best median return but 40% ruin (unacceptable); two-tier fix — start 0.6%, switch to 4% once up ≥15%: 2-year simulation gives 0.2% chance of stopping at -10% and +155% median gain (risked 10% to typically make 155%; this is Model 18 Two-Tier applied) (p.253).
- [figure/sizing] Figure 16-3: simulation output to determine the optimal bet size (Know Your System software) (p.253).

### p.254 (actionable)
- [analysis/system_design] Software incompatibility thesis: position sizing requires portfolio-level, time-period-by-time-period decisions, which stock-screening and system-optimization software cannot do; Trading Recipes (Bob Spear) = first serious attempt, but money management stayed an overlay (no time-dependent sizing such as scaling in/out); Windows successor = Mechanica (p.254).
- [analysis/system_design] Athena history: $12,500 English-developed package implementing the original Special Report on Money Management, linked to TradeStation, combined systems with multiple sizing models, thought in R-multiples, included channel-breakout and random-entry systems (p.254).

### p.255 (actionable)
- [warning/backtest] Key discovery: position sizing software can optimize to look superb on past data yet perform poorly live — hence the shift to simulators (p.255).
- [analysis/system_design] Know Your System not sold for two reasons: R-multiple simulation assumptions can be violated by real trading (ruinous conclusions if misunderstood) and Tharp's company lacks software support capability; Secrets of the Masters Game v4.0 adds R-multiple drawdown tracking (p.255).

### p.256 (actionable)
- [checklist/system_design] Six useful software categories: (1) trade tracking + expectancy/R-multiples; (2) simulation; (3) position sizing; (4) system-specific with sizing; (5) multipurpose with sizing; (6) advanced business platforms; screening/optimization-only tools excluded (p.256).
- [rule/system_design] Excel route: log R-multiples, compute mean/SD/SQN with built-in functions; pull data via Data → Import External Data → New Web Query (e.g., Yahoo! Finance history) (p.256).

### p.257 (actionable)
- [analysis/system_design] XLQ (qmatix.com): Excel add-in with 250+ financial formulas (ATR, moving averages, MACD, DMI+/−, fundamentals), $74 ($119 enhanced) with reduced yearly renewal, 45-day free trial, active Yahoo user group, COM interface (VB, C#, Access, C++, perl); Ken Long generates nightly ETF/fund reports in minutes (vs 6-8 hours by hand) (p.257).
- [analysis/system_design] Stator (stator-afm.com): strength = presenting past trades statistically/graphically, multiple systems, trading diary; NOT a position-sizing tester (no testing) — portfolio analysis software (reviewer Thorsten Reiss) (p.257).

### p.258 (actionable)
- [analysis/system_design] Stator capabilities: works with trading pools (multiple systems), stop/target management of open trades, tax module, extensive charts/system statistics including SQN, trading diary, numerous reports; three editions $55AU-$495AU (~$417US); 20+ free video tutorials (p.258).

### p.259 (actionable)
- [figure/analysis] Figure 17-1: StockTickr journal entry screen — open price/shares/stop/portfolio value fields auto-adjust the Percent Trade Risked and Percent Portfolio Risked values (p.259).
- [analysis/system_design] StockTickr: online trading journal tracking performance via the R/expectancy model; manual entry or API/broker plug-ins; defaults come from your history, and changing open price, shares, stop price, or portfolio value auto-updates the percent-risked fields (p.259).

### p.260 (actionable)
- [figure/analysis] Figures 17-2/17-3: StockTickr R-multiple table (hover price levels per R) and candlestick chart with entry/initial-stop/exit plotted for stop-discipline audit (p.260).
- [analysis/system_design] StockTickr continued: an "R table" (hover over the dollar icon) shows price levels for each R-multiple; journal columns include %Risked, Total % Risked, and Expectancy; auto-generated multi-timeframe charts plot entry/initial stop/exit to audit stop discipline, and you can query charts by traits (e.g., 15-minute bars for 3R+ trades) (Figures 17-2, 17-3) (p.260).

### p.261 (actionable)
- [figure/analysis] Figure 17-4: StockTickr calendar view — color-coded days (darker = more extreme R), day-level expectancy/win-rate summaries, click-through to that day's trades (p.261).

### p.262 (actionable)
- [figure/analysis] Figure 17-5: StockTickr monthly performance report (Total R, Win %, Expectancy, Profit, Trades, Shares; sample: November 2006 12.38R, 48.28% win, 0.43 expectancy, 29 trades) (p.262).

### p.263 (actionable)
- [figure/analysis] Figure 17-6: per-tag expectancy report (see next entry for values) (p.263).
- [analysis/system_design] StockTickr tags: assign multiple tags per trade and pull per-tag expectancy reports (sample: scalp 1.31 / 100% win / 4 trades; Good EPS 1.24 / 26.52% / 19; 30Min Bars 0.24 / 41.58% / 101; momentum -0.09; 15Min Bars -0.17; breakout -0.31) — slice what works and what doesn't (Figure 17-6) (p.263).
- [analysis/system_design] Secrets of the Masters Trading Game: Tharp's only software product; 3 levels free at www.iitm.com; purpose is experiential — no built-in models, you compute size outside the game and enter it per trade (you could even use the last 10 R-multiples as a volatility input) (p.263).

### p.264 (actionable)
- [analysis/system_design] Game v4.0 features: plug in your own R-multiple distribution and simulate one trade at a time; tracks peak drawdown in R (required by several models); new realism checkbox adds slippage, commissions, taxes, and psychological errors; Windows Vista compatible (p.264).
- [analysis/system_design] TradeSim (CompuVision, Australia): MetaStock add-on evolved into a true portfolio trading simulator/backtester processing trades in proper chronological order/sequencing, with portfolio-level dynamic money management and risk control (p.264).

### p.265 (actionable)
- [analysis/system_design] TradeSim sizing coverage: equal units (10% per unit), fixed dollar risk per position, percent risk, percent volatility, portfolio heat; scaling in/out only via multi-system workarounds; does NOT do market's money or fixed ratio; computes expectancy and supplies SD-of-R data (compute SD outside); does not output worst-case R-drawdown (p.265).
- [analysis/system_design] TradeSim Monte Carlo: up to 20,000 portfolio simulations producing risk of ruin, frequency distributions, and SDs of net profit, % wins, % losses, average DD, max DD, plus charts relating statistics (e.g., profit to drawdown) (p.265).

### p.266 (actionable)
- [analysis/system_design] TradeSim Enterprise extras: open equity curves (review individual trades), whole-portfolio review, slippage modeling by order type; editions standard $159 / professional $385 / enterprise $1,199 (V5.2.0 reviewed); excellent documentation + active forums (p.265-266).
- [analysis/system_design] Market System Analyzer (adaptrade.com, ~$199): sizing models include fixed shares/contracts, units per equity, percent risk, fixed ratio + a GRPS-style adjustable-speed variant (not book-style FRPS), margin target, leverage target, equity-curve crossovers; also ships methods Tharp rejects (optimal f, Kelly, Williams drawdown method); lacks time-dependent sizing (enter each scale in/out as a separate trade) (p.266).

### p.267 (actionable)
- [analysis/system_design] MSA analytics: Monte Carlo on the equity curve (not R-multiples) giving confidence levels for return rate, drawdown, return/DD, modified Sharpe; eight optimization objectives (max net profit, max rate of return, max avg trade $, max avg trade %, max profit factor, max return/DD, modified Sharpe, cap max DD at % of equity); trade dependency studies may be worth the price alone; input is total P/L per trade (risk can also be entered); free trial (p.267).
- [analysis/system_design] MTPredictor: trend-following resumption via trademarked Elliott Wave "Isolation Approach" (isolates the simple ABC correction-to-trend for small-risk/high-reward entries); five setups: TS1 resumption into Wave 3, TS2 into Wave 5, TS3 into an unspecified wave, TS4 non-specific resumption, DP divergence-confirmed swing (p.267).

### p.268 (actionable)
- [analysis/system_design] MTPredictor exits/sizing: auto-generated Elliott Wave profit targets or an ATR volatility stop (Wilder-adapted); percent-risk sizing calculator in both real-time and end-of-day versions (stocks/forex/futures); percent volatility and group/portfolio heat NOT supported; scaling in/out explained but not in software; no simulations (developer supports Adaptrade MSA) (p.268).
- [example/validation] MTPredictor evidence: 838 published day trades (Jul 26 2004-Jul 22 2005, $50,060 start, TS1/TS2/TS3 on US index futures + ETFs, ≥2x risk/reward filter, no slippage/commissions, R rounded to 0.25R) → expectancy 0.46R, SD 2.42R, SQN 5.52 (838 trades) or 1.91 normalized to 100 trades — "acceptable, makes money at better than a chance level" (p.268).
- [analysis/system_design] MTPredictor logistics: EOD version $1,995, real-time $2,495; moderate skill, no programming required; daily training reports focused on risk control and position sizing (p.268).

### p.269 (actionable)
- [analysis/system_design] AmiBroker: fully programmable; manual's PositionSize syntax — =1000 invests $1,000/trade, =-20 invests 20% of equity (minus = percent), =-100+RSI() ties investment to RSI (Tharp: nonsensical without a retracement context); "position sizing shrinking" invests anyway when cash is short; manual's "Tharp ATR based" example = 1% risk with a trailing-ATR stop (a risk + volatility hybrid) (p.269).

### p.270 (actionable)
- [analysis/system_design] AmiBroker coverage: ~9 of ~800 manual pages on sizing/portfolio testing; nothing on simulations or R-multiples; pyramiding examples (dollar-cost averaging, add when profit >5% / cut when loss >5%, partial scale-out at profit targets); $299 professional / $149 standard (one-time, incl. 4 upgrades); open AFL language, strong user group, multiple data feeds, steep learning curve; companion book: Howard Bandy, Quantitative Trading Systems (2007) (p.269-270).
- [analysis/system_design] OmniTrader Professional (Nirvana): ARM (Adaptive Reasoning Model, 1994) tests 120 built-in methods per symbol to find each security's "personality" and auto-generates signals; no R-multiple data published — do your own research (p.270).

### p.271 (actionable)
- [analysis/system_design] OmniTrader details: simulation mode is practice (not Monte Carlo); 2007 portfolio simulator sizes via fixed size, fixed price, fixed percent, price-to-equity, size-to-equity, optimal f, Kelly, percent risk, portfolio heat; no market's money, no scaling in/out; full statistics reporting, all-methods-at-once comparison, equity-curve smoothness views; versions: Stock $495, Futures $695, real-time $895, Professional $1,948 (p.271).
- [analysis/system_design] Trading Blox Turtle edition built-in systems: Turtle System, Triple Moving Average, Donchian (simplified Turtle-like without pyramiding) (p.271).

### p.272 (actionable)
- [analysis/system_design] Trading Blox Professional/Builder: add systems ADX, +DI/-DI, ATR Channel Breakout, Bollinger Breakout, Bollinger Counter Trend, Dual Moving Average, MACD, RSI, Stochastics, plus blocks (strength filter, MACD filter, group risk manager, profit target, pyramiding, gap-open-against, chandelier exits, percent risk and percent volatility sizing); Professional = minimum for all basic sizing algorithms; Builder adds custom-block programming; Monte Carlo shows possible DDs as % of equity (p.272).
- [figure/analysis] Figure 17-7: Trading Blox System Editor — drag available Blox (portfolio manager, entry signals, money manager, exit signals, risk manager) into the system assembly area (p.273).
- [analysis/system_design] Trading Blox block architecture: Portfolio Manager (securities/commodity/forex futures, dynamic market selection, exact contract specs), Entry block, Money Manager block (sizing algorithm), optional Risk Manager (stops + resizing open positions on risk criteria, scaling in/out), Exit block (accepts multiple criteria); System Editor is drag-and-drop (no programming), blocks shareable across systems (Figure 17-7) (p.272).

### p.273 (actionable)
- [figure/analysis] Figure 17-8: editing the Triple Moving Average system in Trading Blox — Money Manager risk step 0.5%→3% by 0.5%, MA lengths 150/70/20 days, ATR average 27→39 by 2, ATR stop 1.5→3.5 by 0.5, hold initial stops = True (p.274).
- [analysis/system_design] Trading Blox tester: runs one/many systems as a portfolio with per-system weights; global variables (interest rate, initial stop, slippage); per-system sizing rules; output statistics include the R-multiple distribution; parameter stepping runs whole test grids — example grid: risk 0.5%→3.0% by 0.5% while stepping MA lengths (150/70/20 days), ATR average 27→39 by 2, ATR stop 1.5→3.5 by 0.5 (Figure 17-8) (p.273-274).

### p.274 (actionable)
- [analysis/system_design] Trading Blox assessment: impressive conceptualization (systems + sizing + simulation integrated, mouse-click setup); devil's-advocate caveat — custom logic (e.g., trend-retracement-resumption with a stop under the retracement) may require the Builder language, whose learning curve is possibly steep (p.274).

### p.275 (actionable)
- [analysis/system_design] Trading Blox pricing: Turtle $995, Professional $1,995, Builder $2,990; www.tradingblox.com; best pick if you want minimal programming + built-in systems + sizing + simulation (p.275).
- [figure/analysis] Figure 17-9: Wealth-Lab position sizing screens — Raw Profit Only vs Portfolio Simulation options (Fixed Dollar Margin 10000; Percent of Equity 10%; Fixed Shares/Contracts 100) (p.276).
- [analysis/system_design] Wealth-Lab (Fidelity-owned; other data providers supported): drag-and-drop systems/indicators, true portfolio-level backtesting, portfolio optimization applied per symbol in one click, real-time scanning, automated execution via Fidelity; scale in/out claimed; pre-programmed sizing plus SimuScript for custom sizing algorithms; only ~5 manual pages on sizing (Figure 17-9) (p.275).

### p.276 (actionable)
- [analysis/system_design] Wealth-Lab reviewer praise: good decomposition of a trading system into addressable parts; best platform for programmers who want control; drag-n-drop indicator builder usable by non-programmers; reviewer preferred it over TradeStation; www.wealth-lab.com (p.276).
- [figure/analysis] Figure 17-10: Mechanica Rules Editor — STARTUPCASH 100000; NEWCONTRACTS = (TOTALEQUITY × 0.02) / STARTPRICE (p.277).
- [analysis/system_design] Mechanica Standard (Bob Spear): Windows successor to Trading Recipes (Tharp's former favorite); advanced multi-dimensional trading, enriched but easy programming language, help system with clickable cross-references; Rules Editor example: STARTUPCASH 100000; NEWCONTRACTS = (TOTALEQUITY × 0.02) / STARTPRICE — i.e., 2%-of-equity sizing in two lines (Figure 17-10) (p.276).

### p.277 (actionable)
- [analysis/system_design] Mechanica positioning: a unique collection of tools grown from Bob Spear's own research and the automation needs of CTAs/hedge fund managers, with years of real-world testing by others; Mechanica Pro has been in beta ~4 years and runs serious money for CTA firms (p.277).

### p.280 (actionable)
- [analysis/system_design] Mechanica Pro: for CTAs/multi-account managers — Order Manager with custom order/position reporting, batch automation, account-level error detection, minimal equity divergence across accounts; auto-rescales positions when clients add funds; can simulate option hedges with a defined pricing model; direct access to Bob Spear; $25,000 one-time + optional $4,500/yr maintenance (waived year 1); System's Developer Edition adds anti-piracy security (p.280).

### p.281 (actionable)
- [analysis/system_design] PowerST (Bob Bolotin): professional EOD strategy tester for advanced researchers — integrated portfolio-level testing across multiple markets and systems, advanced portfolio-level money management testing, forward trade signal generation, highly flexible/customizable optimization; any missing analysis is user-programmable; developer adds customer-requested features and sample code (p.281).

### p.282 (actionable)
- [analysis/system_design] PowerST facts: $25,000 + $1,000/month maintenance; used (and sworn by) by the hedge fund manager behind the R-multiple chart on p.260 of Trade Your Way 2nd Ed.; for trading-business software, evaluate PowerST or Mechanica before commissioning custom programming (p.282).
- [checklist/system_design] Software choice by programming skill (Ch 17 conclusion): no programming/low aptitude → MTPredictor, OmniTrader, Trading Blox Turtle/Professional; some aptitude + simplest language → Mechanica Standard or Pro (Wealth-Lab possible but Fidelity-limited; Blox Builder language harder); good programming → Mechanica, Trading Blox Builder, AmiBroker, PowerST (p.282-283).

### p.283 (actionable)
- [analysis/system_design] Final software guidance: Mechanica or Trading Blox Builder include simulation (PowerST likely too); for a complete trading-business platform check PowerST and Mechanica Pro before custom programming; reviews were questionnaire-based — Tharp personally tried only XLQ (p.282-283).

### p.284 (actionable)
- [checklist/analysis] Ch 18 FAQ structure — nine question categories: miscellaneous; expectancy vs position sizing; misunderstanding a model; position sizing and risk of ruin; account size and liquidity; multiple accounts; how-do-I-size / evaluate my method; evaluate this form of sizing; math questions (generally not answered) (p.284).
- [principle/backtest] Randomness: markets have fat tails (the 1987 Black Monday one-day move has a once-in-10,000-years probability on a random model); simulation must sample randomly from an accurate population estimate (p.284).

### p.285 (actionable)
- [principle/backtest] Losing-streak lengths depend on the system's win rate, not on the random-sampling method; a streak with a 2% chance per trade becomes near-certain within ~300 trades (p.285).
- [principle/validation] R-multiple thinking suits short-term traders best (larger samples across market types estimate the population more accurately); the claim that long-term trades are more random is false — if anything the opposite (p.285).
- [analysis/risk] All-in position sizers split ~1/3 blow up within 6 months, 1/3 down substantially, 1/3 huge gains; leaderboard "top 10" are the lucky third (two-thirds of them down/broke within another 6 months); long-term success = objectives + consistent sizing so the low-risk idea survives the worst case (p.285).

### p.286 (actionable)
- [example/sizing] Sizing-for-objectives example: 50% win / 2:1 payoff system → expectancy 0.5R, SD 1.58R, SQN 3.16 over 100 trades; goal +200% in 50 trades with ruin at -25% DD; 10,000-sim sweep finds the best objective-minus-ruin spread at 6% risk (64.8% objective, 10% ruin) and max retiring odds at 7.4% risk (69.8%); ruin odds keep rising beyond that (p.286).
- [figure/sizing] Figure 18-1: average & median return % vs risk % sweep (0.2%→30% in 0.2% steps, 10,000 50-trade periods) showing the retire/ruin optimum and where returns collapse (p.286).

### p.287 (actionable)
- [analysis/system_design] Why no in-house software: Tharp's company is a coaching/education business; Athena and Know Your System were outside-developed and support failed; he no longer even has a working Athena copy; Chapter 17 lists vendor alternatives (p.287).
- [warning/system_design] Adoption reality check: most conference attendees have never heard of position sizing; portfolio managers must stay ~97% invested (no stops) and bank traders often don't know their loss limits; fewer than 1 in 10 traders can produce their last-50-trade R-multiple distribution — without it, no meaningful sizing algorithm is possible (0.5-1% conservatism aside) (p.287).

### p.288 (actionable)
- [principle/sizing] Even among those with an R distribution, ~9 of 10 lack clear trading objectives — without detailed objectives position sizing is meaningless (p.288).
- [principle/sizing] Positive expectancy = a positive average R-multiple and has nothing to do with position sizing; a low-risk idea applies sizing so the expectancy can be realized over many trades (no circular argument) (p.288).
- [rule/entry] Fundamental sequencing: never enter a trade until you have determined where you would abort it (the initial stop) (p.288).

### p.289 (actionable)
- [process/sizing] Portfolio-manager remediation sequence: (1) always define the initial stop first; (2) compute SQN from past results (use average loss as 1R if no stops existed); (3) position size by objectives per the book's guidelines; (4) drop Kelly (binary-data-only); (5) prepare the portfolio for market-wide price shocks (e.g., September 11, 2001) (p.289).
- [rule/sizing] Stops come from the system ("where you think you are wrong"), never from position sizing; for a long-term investor a 25% stop can be reasonable; wanting 1% risk → 4% position per stock × 25 stocks = fully invested (p.289).
- [rule/sizing] Systems without a natural stop: (a) set a worst-case-scenario stop and use it for sizing (you may exit earlier); or (b) use volatility position sizing on daily volatility; still need expectancy, SQN, and objectives first (p.289).

### p.290 (actionable)
- [process/sizing] Institutional question answered: determine the system + R-multiple distribution → stops; then SQN; then objectives; sizing then follows the book's guidelines; "Your system determines your stops, not your position sizing" (p.290).
- [rule/risk] Trading company capital: base sizing on the answer to "How much money could I lose before I'd get fired?" (or fire yourself) — position size so that loss NEVER happens (p.290).

### p.291 (actionable)
- [definition/sizing] R vs C clarification: R = risk per unit (set by the stop); C = total position risk (set by the percent-risk model) in the CPR framework; conflating them causes confusion (p.291).
- [example/sizing] Fixed-$R sizing examples (R = $100): $10 stock with $9.30 stop → $100/$0.70 = 142 shares ($1,420 invested); $1 stock with $0.80 stop → $100/$0.20 = 500 shares ($500 invested) — unequal dollar exposure is fine if stops are sound; equal-dollar sizings are more likely to be the problem (p.291).
- [rule/sizing] Uneven-exposure fix: base stops and sizing on volatility — e.g., a trailing stop at 1.5× weekly volatility (number "plucked from air," test your own) with positions sized at 1% of that volatility → fairly equal performance across stocks (p.291).

### p.292 (actionable)
- [example/sizing] Account-size requirement (Table 8-3): a $1M account needs ≥2.5% risk per position to avoid rejected trades and still endures a ~30% DD; 1% of $1M ($10,000 risk) equals 10% of a $100k account and still yields many rejected trades — leveraged futures trend systems need capital, while unleveraged equity versions can run smaller (p.291-292).
- [definition/sizing] Percent risk vs percent volatility: the risk model sizes off the stop; the volatility model sizes off the 20-day ATR with no hard stop (the 21-day channel breakout remains the exit); example — $50 stock, $2 stop, $4 ATR, 1% of equity = $1,000 → 500 shares (risk) vs 250 shares (volatility; total risk halved); with volatility-based stops (Turtles) the two models coincide, equalizing both risk and volatility exposure across positions (p.292).

### p.293 (actionable)
- [definition/sizing] Risk definition error: risk is only what you are willing to lose ($2, not price + loss = $52); volatility is $4, not $54 — adding the stock price implies risking more than 100% of your money (p.293).
- [definition/sizing] Margin call vs rejected trade (Athena-era tables): a margin call fired when equity fell below the fed-in margin levels; a rejected trade occurred when computed position risk ($5,000) exceeded allowed risk parameters ($3,000); the max DD column is assumed to be maximum peak-to-trough drawdown (p.293).
- [warning/sizing] FRPS pre-answered FAQ: Tharp is least comfortable with FRPS; without strong math skills or if it doesn't make sense — avoid it; market's money achieves similar ends; only Chris Anderson known to use it (p.293).

### p.294 (actionable)
- [example/sizing] Tight-stop day-trade example: $50 stock, 1% risk = $1,000, 10¢ stop → 10,000 shares ($500,000 notional, margin-breaking); daily volatility $3 → $1,000/$3 = 333 shares ($16,650) — volatility sizing keeps tight-stop trades tradable while retaining the 10¢ stop (p.294).
- [warning/risk] Percent-risk curve shape: probability of achieving objectives rises to a maximum then "drops precipitously," while ruin probability climbs continuously to 100% as position size grows (p.294).

### p.295 (actionable)
- [warning/risk] Doubling position size can cross the ruin cliff: with a 5R loser, 10% risk gives big losses but survival; 20% risk gives a 100% chance of hitting zero once the 5R loss arrives; average return improves up to a point then degrades — the degradation curve is much steeper than the improvement curve (p.294-295).
- [rule/sizing] If you make money at 4% you should make money at 1-2%; profits appearing only at larger sizes indicate costs eating a too-small account (or a sizing error); identify SQN and objectives before raising risk; the ruin cliff "could be close at 4%" depending on methodology (p.295).

### p.296 (actionable)
- [figure/risk] Figure 18-2: probability of the objective peaks at 6.7% risk (with >20% ruin probability there); objective and ruin probabilities are equal near 8% risk; ruin reaches 100% at 20% risk (system has a 5R loser) (p.296).
- [warning/risk] One-trade-at-a-time simulators make these curves portfolio-heat readings for correlated portfolios; correlated stop-out events (e.g., February 28, 2007: market fell through the 50-day MA in one day, hitting many stops) happen several times per year (p.296).
- [warning/risk] Traders outperforming you at much larger size are pre-ruin lucky — the huge loss that wipes them out will eventually arrive (p.296).

### p.297 (actionable)
- [parameter/sizing] Small-account ladder: trade tiny amounts live first to verify test R-multiples (commissions may be excluded from the sizing test); once confirmed and SQN ≥ 3.0, 2% position sizing is possible — but only ONE position at a time (p.297).
- [rule/sizing] Minimum size: no minimum position size exists; the real constraint is minimum ACCOUNT size for short-term trading — $10,000 is below it; $25,000-$50,000 is much safer; at $10,000 use a long-term consistent-growth approach (p.297).

### p.298 (actionable)
- [example/sizing] $3,000-account cost math: two round trips/month ≈ $28 ≈ 1% of equity per month (excluding slippage/spread) → 12-15% yearly return needed just to break even; begin real trading at ≤0.5% risk per position until proven; treat the $3,000 as tuition (p.298).
- [parameter/risk] Absolute maximum sizing (ideal conditions, SQN ≥ 10 system, no ruin tolerated): portfolio heat ≤ 25%, divided across max concurrent positions; a fully-won, scaled-into position should never exceed 5-6% total risk; these are ideal-condition ceilings — futures price shocks can still ruin (p.298).

### p.299 (actionable)
- [rule/microstructure] Large-size execution: learn order-handling to hide your size (Curtis Faith's Turtles, $31M for Richard Dennis, moved markets); consider alternative venues such as VWAP crosses (price guaranteed for any size); every strategy has a capacity ceiling (cf. Basso's capacity answer) (p.299).
- [example/sizing] Small-account return potential: professional scalpers acting as their own broker can make ~100%/month on ~$25,000 (capped at 1,000 shares); ~$100k futures traders can reach 1,000%/year pushing the envelope (with huge drawdown years); an S&P day-trader client recycled $200k → $1M annually, handing 75% to a hedge fund each time $1M was hit because size broke his system; execution via a paid floor trader was critical (p.299).

### p.300 (actionable)
- [analysis/sizing] Size-vs-return ceilings: nimble funds under ~$50M with great systems/execution/sizing can make 100%/year; a CBOT floor firm did it with floor traders + many specialists + many systems + strong sizing; $1B+ funds top out near ~20% average (except 1999-type conditions); one fund with 100+ PhDs made >$7B day-trading in 2006; mega-funds live on fees and set success = beating averages 80% can't beat; newsletters are capped by subscriber liquidity and monthly cadence (best value-based ones ≈20%) — accounts ≤$50M with the book's principles and controlled psychology are the ones that can make 100%+ (p.300).

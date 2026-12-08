# chunk_8 pages 1051-1208

## Coverage
- actionable: 103 pages (1051-1069, 1071-1103, 1110, 1112-1153, 1155-1159, 1161-1163)
- skipped: 55 pages (1070 garbled OCR noise, no usable text; 1104-1109 rotated GASP-solution figure printouts (Fig 24.4 parts), OCR unusable; 1111 Appendix 1 divider page; 1154 rotated trig-regression plot, OCR garbled; 1160 rotated FFT spectrum plot, OCR garbled; 1164 rotated pentagon chart, OCR garbled; 1165-1180 bibliography; 1181-1184 About-the-CD-ROM product/installation docs (p.1184 blank); 1185-1204 index; 1205-1208 no text layer / OCR fragments)

## Distilled notes

### p.1051 (actionable)
- [principle/risk] Classic ruin math assumes equal win/loss size; trend-following (conservation-of-capital) loses more often than it wins, so ruin formulas must handle unequal profit/loss sizes and probabilities.
- [definition/risk] Unequal-payoff ruin inputs: total capital Cr, ruin cutoff Cp (Cp<Cr), risked capital Cr−Cp, expected return per trade E=Σ(PLi·pi), expected squared return E2=Σ(PLi²·pi) (Gehm, Quantitative Trading & Money Management).
- [figure/risk] Fig 23.10 (p.1051): risk of ruin vs invested capital — ruin probability climbs steeply as the committed share of capital rises.

### p.1052 (actionable)
- [parameter/risk] Vince spreadsheet risk of ruin: R = ((1−P)/P)^(MaxRisk/A) with AvgWin, AvgLoss, Investment, ProbWin, ProbLoss, MaxRisk (max fraction of investment that can be lost, e.g. .25).
- [definition/risk] Supporting terms: AvgWin%=|AvgWin/Investment|, AvgLoss%=|AvgLoss/Investment|, Z = ProbWin·AvgWin% − ProbLoss·AvgLoss%, A = sqrt(ProbWin·AvgWin%² + ProbLoss·AvgLoss%²), P = .5·(1 + Z/A) (Vince 1990, from Griffin's blackjack work).

### p.1053 (actionable)
- [checklist/risk] Worked example: AvgWin $400, AvgLoss $200, $10,000 investment, 40% wins, MaxRisk 25% → risk of ruin ≈ 10.16% on historic data; varying the investment changes R.
- [exception/risk] If P=1 the risk of ruin is 100%; P must never exceed 1 — guard the computation.
- [process/sizing] Compounding: add positions only from accumulated profits (profit confirms the plan); timing is key — expect quick profits after each add, real remaining potential, clear risk; ideal on sustained basing formations.

### p.1054 (actionable)
- [principle/sizing] Compounding is easier in stocks ($10-50/share: 100 Dell at $25, each 1¢ move earns $25 = one new share) than futures (mini-S&P $5,000 margin, ~4:1 leverage; needs ~200 pts × $50 = $10,000 profit just to add 1 contract).
- [rule/sizing] Upright (scaled-down) pyramid: add half the prior position each time — 20 lots → +10+5+2+1 = 38 total (~2× initial); plan the max position in advance; conservative variant adds 25% per step, usually on pullbacks after profitable moves.
- [principle/sizing] Any pyramiding advantage: an initial loss falls on the smallest position size.

### p.1055 (actionable)
- [figure/sizing] Fig 23.11 (a-c): compounding structures — (a) scaled-down upright pyramid (light compounding), (b) equal additions = inverted pyramid (max leverage), (c) reflecting pyramid (leverage + profit-taking).
- [rule/sizing] Equal-size adds double P/L rate after the first add, quadruple after three; a 25% reversal from the start erases all profits; never let one failed secondary purchase offset the entire profits of prior purchases.
- [principle/sizing] Adding equal dollar amounts (based on new market value) shrinks adds as price rises, grows them as it falls; if price level tracks volatility, this adds equal risk.

### p.1056 (actionable)
- [condition/sizing] Maximum compounding reinvests all profits continuously — most inverted, most fragile; demands constant monitoring, a well-defined stop-loss at all times, and a profit objective (prices never trend forever).
- [rule/exit] Reflecting pyramid (long IBM at $70, $8 expected): add until full commitment at +$4 (half the expected profit), reduce above $74, fully close at $78 — generalize as: full commitment below expected profit, full liquidation above average profit.

### p.1057 (actionable)
- [table/sizing] Table 23.5/23.6 (book numbering duplicated) compounding comparison, 10 lots, $100/pt: no pyramiding = lowest equity but best early equity/risk; scaled-down ends 63 lots, equity 3210; equal adds 60 lots, equity 2100; reflecting ends flat at target, equity 840 on 100 risk.
- [principle/analysis] Equity trends: plot system daily/weekly returns at constant size — trend systems show 1-2 profit surges/year, otherwise slow bleed; sizing up mid-trend means being fully invested at the cycle top, losses then hit a bigger base than profits built.
- [condition/risk] Shrinking size after a losing streak means entering the profitable period with less capital than the losing period had — recovery then needs disproportionately larger profits.

### p.1058 (actionable)
- [figure/analysis] Fig 23.12 (a,b): returns/liquidated value and reward-risk vs price level — reflecting pyramid clearly best ratio near "1/2 expected return"; equal additions highest profit but worst ratio.

### p.1059 (actionable)
- [analysis/money] 100%-gain/50%-loss cycles repeated twice a year: on a fixed original stake ($10k) each cycle nets +100%/yr regardless of phase order; if profits are continuously reinvested into size, the identical cycles net exactly zero — effort for no return.
- [principle/money] In futures most profit is excess capital sitting as reserves; the reserve-to-equity ratio is the management key — during losing phases proportionally MORE of equity is at risk.

### p.1060 (actionable)
- [rule/money] Ride the natural pattern: hold position count fixed, let reserves grow in profit phases and keep size into the next drawdown; redistribute margin/reserve back to the original split only once the drawdown slows/stabilizes (table: $25,000 → $12,500/$12,500), so the next profit phase starts on a larger base.
- [process/analysis] Trading on equity trends: apply a moving average to the equity curve as if it were price; equity buy signal = system trending (take/hold all its signals, or redistribute margin/reserve), equity sell signal = stop trading the system and hold cash.

### p.1061 (actionable)
- [definition/sizing] Optimal f = optimal fixed fraction of the account to put at risk per trade; below it you lose peak profit, above it you assure eventual ruin; two levels — portfolio vs cash equivalents, and per-market commitment (critical with futures leverage).
- [condition/risk] Since losing 50% of portfolio when 50% invested is rare, ~50% invested is defensible; cutting to 25% improves confidence but shrinks both risk and return — too-small investments stop being attractive.
- [exception/validation] Monte Carlo block-shuffling is unfairly severe on trend systems: it detaches the end-of-trend loss (proportional to trend size) from the trend that produced it; still, real history probably understates future risk.

### p.1062 (actionable)
- [rule/risk] Required gain = loss% ÷ (1 − loss%): a 50% loss needs a 100% gain to restore value.
- [definition/sizing] Kelly growth function G(f) = P·ln(1+B·f) + (1−P)·ln(1−f), where B = ratio of average winning return to average losing return; optimal f maximizes G (Kelly 1956; Vince pp.79-86).
- [process/operations] Varying leverage needs three decisions: when to change leverage, how much to increase on profits, how much to cut after losses exceed a designated amount.

### p.1063 (actionable)
- [rule/sizing] Optimal f via geometric mean: test f from .01-1.0, maximize Π(1 + f·(−return/largestLoss))^(1/n) over all trades; that f is the fraction of total account to invest per trade.
- [parameter/sizing] Simple form f = (p·(PLR+1) − 1)/PLR (PLR = avg profit/avg loss): p=.50, PLR=2 → f=.25 (25% of capital); because f is a fraction of current equity, 4 straight 25% losses leave −57.8%, not −75%; theory of runs says ~1 run of 6 losses per 100 trades will occur.

### p.1064 (actionable)
- [exception/sizing] Elder's critique: optimal f keeps changing because it uses every historic trade; trading bigger than f ⇒ eventual ruin, smaller ⇒ profits fall geometrically — simpler to trade a fixed amount with a reserve large enough for extreme moves.
- [checklist/risk] Optimal f's practical lessons: never average down; never meet margin calls; liquidate the worst position first.
- [principle/risk] Sizing off average past risk/return can end tragically — a loss twice the expected one plus another in a volatile stretch can exhaust capital regardless of statistics; price shocks exceed averages; the less risked, the safer.

### p.1065 (actionable)
- [principle/validation] Expected vs actual: standard stats (P/L ratio, reliability, risk) from small historic samples have unknown predictive quality; when a losing streak exceeds the expected maximum, decide whether it is inside the system's profile or the system has failed (e.g., MA system 33% reliability, 4:1 P/L, first 10 trades losers — stop?).
- [definition/analysis] Binomial probability: Bernoulli random walk; Pascal's triangle gives position probabilities, far edges give run probability (1/2)^n — Fig 23.13.

### p.1066 (actionable)
- [parameter/validation] B(L:p,n) = n!/(l!·(n−l)!)·p^l·(1−p)^(n−l); example: probability of 4 losses in first 5 trades with p=.667 → ≈33% (.32954).
- [rule/validation] Loss-count expectations: 2.3-4.4 losses per 5 trades, 5.2-8.2 per 10, 8.2-11.8 per 15; ~8% chance of 13+ losses in 15 trades — more than 12 losses in 15 trades suggests the method may be broken.
- [exception/analysis] Price changes/returns are skewed with fat tails, so Poisson or skewed distributions fit trading performance better than the symmetric Pascal/binomial.

### p.1067 (actionable)
- [table/validation] Table 23.6: probability of a specific number of losses for 5/10/15 trades at 33% loss rate — means 3/6/10, ranges 2.3-4.4, 5.2-8.2, 8.2-11.8; 0-loss day only ~1%, all-loss ~13% in 5 trades; evaluating the maximum (not minimum) loss count is the practical test.

### p.1068 (actionable)
- [rule/validation] Chi-square test χ² = Σ(O−E)²/E; sampling error ≈ 1/√N (25 trades → 20% error, 100 → 10%); actual 20% reliability vs expected 35% → χ² = 6.43+3.46 = 9.89, significant between 1% and 0.1%.
- [parameter/validation] 1-degree-of-freedom significance cutoffs: P>10.83 highly significant (0.1%), P>6.64 significant (1%), P>3.84 probably significant (5%); Table 23.7 lists χ² distributions for 1-10 cases.

### p.1069 (actionable)
- [analysis/analysis] Runs analysis (Table 23.8): actual price-run lengths vs random expectation; total χ² = 5.47 → ~55% probability, not significant — runs taken together match chance; runs of 4-5 days differ most (11% by chance).
- [exception/analysis] Highly significant runs appear only at the extremes (e.g., 20-day trends) once asymmetry is weighted (1-day reverse runs are negligible) — price movement is not a simple random-run, equal-payout process.

### p.1071 (actionable)
- [principle/money] Chapter 24 thesis: trading profits across diverse markets always improve return-to-risk when properly allocated; path = logical market selection → Excel Solver classic allocation → genetic-algorithm solution (GASP) on trading return streams.
- [definition/money] Vocabulary: assets = markets/vehicles traded; investment class = similar market group (utilities, tech, rates, FX...); returns = daily net returns (% change, excl. initial investment); equity = account value including initial investment.

### p.1072 (actionable)
- [definition/money] More terms: information/return ratio = returns vs risk; objective function = the success metric (max return or max return ratio); passive investment = buy-and-hold benchmark; string = one candidate allocation row in the GA pool (e.g., 5% × 20 assets vs 3%/7% split).

### p.1073 (actionable)
- [principle/risk] Diversification reduces systematic risk but can never remove market risk (price shocks, catastrophes); benefits are greatest when markets AND decision methods are unrelated.
- [checklist/operations] Four diversification objectives: (1) offset daily losses across markets/systems, (2) guarantee participation in major moves without picking winners, (3) offset single-system/single-trade failure (9/11: short Raytheon+long IBM vs long bonds flight-to-safety), (4) cap per-group exposure (10 classes → 1/10 each).
- [principle/money] Financials (rates, FX, index) are fundamentally interlocked: strong GDP → bonds down, dollar up, stocks up (unless rate-sensitive); a weaker dollar raises oil/gold/grains (world-priced goods keep local value), so rates → FX → commodities is one chain.

### p.1074 (actionable)
- [principle/risk] Outside shocks, most commodities/stocks move independently day to day — but after a dollar/rates shock everything correlates: money moves the market, not fundamentals; there is no diversification during a crisis.
- [figure/risk] Fig 24.1 (p.1074): risk vs number of assets — perfect diversification gives risk = 1/N (2 assets → 50%); realistic diversification tops out near 50% risk reduction and flattens beyond ~4 assets.
- [condition/money] Multiple strategies diversify only if uncorrelated: MA, ARIMA, point-and-figure all trend-follow — equal sensitivity (trades/year) means identical positions at the same time.

### p.1075 (actionable)
- [checklist/entry] Four low-correlation strategy families: (a) trend-following (MAs, point-and-figure, breakouts), (b) countertrend/mean-reversion (stochastics, contrary opinion, Hilbert), (c) spreading (pairs, sector-neutral, interdelivery, intercommodity, arbitrage, product — market-neutral), (d) fundamental (value, supply/demand, P/E).
- [rule/sizing] Balanced risk: equal contract value is flawed — corn $3×5000=$15,000 vs S&P 1100 = $275,000 → 18 corn per 1 S&P; a depressed cheap market gets the biggest position though least likely profitable; if a strategy prefers volatility, equal-risk sizing cuts returns — dynamic allocation may be required.
- [principle/money] The negative side: diversification usually lowers total profit (GE vs Amazon, gold vs crude never earn in parallel); the payoff is a better return/risk ratio.

### p.1076 (actionable)
- [principle/money] A zero-return system (System B) negatively correlated to a high-return system (A) can cut combined risk by >50% while halving average return — with a return-ratio objective the 2-asset portfolio beats either asset alone.
- [rule/money] Count effective assets via correlations: 5 equity-index + 5 fixed-income futures = effectively 2 assets; classic portfolio allocation is its own field; globalization has raised cross-market correlations, driving interest in frequent allocation rebalancing.

### p.1077 (actionable)
- [definition/money] Portfolio expected return E(R) = Σ wi·E(Ri); variance σp² = Σ σi²wi² + ΣΣ wiwj·Cij with Cij = Corr(i,j)·σi·σj; two-asset case: σp² = w1²σ1² + w2²σ2² + 2w1w2C12.
- [principle/validation] Same return → prefer smaller variance; same variance → prefer higher return (efficient frontier logic); but mean-variance stats can bury the single fatal correlated event — also examine maximum portfolio loss and assume the historic worst will be exceeded.

### p.1078 (actionable)
- [process/money] Spreadsheet portfolio evaluation: monthly S&P (AROR 16.41%, σ 3.32%) vs Lehman Treasury (7.65%, 2.61%); 60/40 portfolio → AROR 13.13%, σ only 2.71% (risk grew ~14% of the difference, not 40%), ratio 4.84 ≈ S&P's 4.94 — combined risk drops sharply.
- [process/money] Excel Solver portfolio recipe: paste return series (zeros on no-trade days), equal initial weights (1/3 each), net portfolio return column, objective = return ratio over 1000 days.

### p.1079 (actionable)
- [table/money] Table 24.1: 48 months (1994-97) of S&P vs LBTI monthly returns and cumulatives — cum 79.02% vs 32.64%, portfolio 60.47%; ratios 4.94 / 2.93 / 4.84.

### p.1080 (actionable)
- [parameter/validation] Annualization: AROR = sum(returns)/(count/252); annualized σ = stdev(returns)·√252; return ratio = AROR/σ — computed on ~1,000 daily returns (e.g., 1.2547/0.8529 → 1.4710).
- [checklist/operations] Solver setup: target cell H7 (return ratio); Equal to = Max; by changing cells = weight cells $B$5:$D$5; constraints Σweights = 1 and each weight ≥ 0 (for shorts bound each between −1 and +1).

### p.1081 (actionable)
- [rule/money] Solver result: ratio 1.81 (vs 1.47 equal weight) with 77% S&P, 18% bonds, 5% Cinergy — a large improvement from minutes of work.

### p.1082 (actionable)
- [principle/operations] Solver limits: ignores cross-correlations, liquidity, professional constraints; too slow beyond ~50 assets; passive stock optimization rebalances quarterly on ~1 year of prices.
- [definition/money] GASP = Kaufman's Genetic Algorithm Solution to Portfolios, built for return streams with many zero (no-position) periods that break Markowitz mean-variance; MPT allows negative weights summing to 1, GASP defaults to positive-only.

### p.1083 (actionable)
- [principle/validation] Active-trading special case: allocate on TRADING returns, not prices — two stocks rising together look correlated on price while the system is long one and short the other (strongly negatively correlated in return space); profit together = positive, one profits = negative.

### p.1084 (actionable)
- [exception/validation] Standard deviation breaks on intermittent returns: a system in the market 50% of days shows σ ≈ half the price σ (25% in market → quarter); σ rewards not trading — two streams with identical 1% σ can carry very different simultaneous live risk (50% active in 2% market vs 25% active in 4% market).
- [exception/validation] Covariance/correlation has the same flaw: two strategies holding positions only 3% of days still get correlations computed across every day; the intent is risk while both are ACTIVE together.

### p.1085 (actionable)
- [exception/sizing] Selective strategies (in market 10-20%): stepped equity, low AROR relative to portfolio, high σ relative to return — mean-variance drops them (low beta) even though they have the highest payout per day in market during high-volatility periods and add diversification.
- [analysis/risk] Risk-measure menu: (1) σ of returns — penalizes volatile-but-profitable methods; (2) residuals of a linear regression — forces straight-line equity, suppresses prolonged gains; (3) semi-variance of daily drawdowns — only loss days, no agenda on profit shape.

### p.1086 (actionable)
- [definition/risk] GASP objective OF = AROR/σD, where σD = standard deviation of daily drawdowns (semi-variance): DD_i = prior equity high − current equity, counted only on days that are not new highs.
- [parameter/risk] Target risk level = probability of losing X% over a horizon (e.g., 0.1% chance of −10% in 10 years), measured by σ, semi-variance, or Ulcer Index; specify BOTH min and max risk or the optimizer drifts to tiny allocations with unacceptable returns.

### p.1087 (actionable)
- [principle/money] Optimal portfolio = highest return ratio on the efficient frontier; rational investor accepts only more return at equal risk or less risk at equal return; the optimum is where the line from the risk-free rate (RF=5%) tangents the frontier — point A moves right as RF rises.
- [rule/operations] Liquidity constraint: never allocate beyond ~1% of average daily volume; express limits as absolute units (500,000 MSFT shares, 5,000 SP minis) because % of investment doesn't translate to shares.

### p.1088 (actionable)
- [process/operations] Constrain diversification hierarchically: optimize stocks within sectors, then optimize the sector subportfolios — 10 optimizations of 10 assets are far faster than 1 of 100 (exponential cost) and encode known group correlations the return history misses.
- [process/operations] GASP six steps: (1) initialization, (2) objective-function calculation, (3) completion test, (4) propagation, (5) mating, (6) mutation; loop 6→2 until 3 is satisfied.

### p.1089 (actionable)
- [process/operations] Preparation: build each asset's return series (index prices by daily % change, or strategy P/L in $ converted to %), align evaluation start dates (Table 24.3: 5 assets — stocks, SPY, fixed income, currency, energy futures).
- [rule/operations] Common trading units: weights assume equal test investments — a $2M-based asset needs half the allocation of $1M-based assets; easiest fix is generating all return series on equal, even-value investments.

### p.1090 (actionable)
- [process/operations] Index dollar returns to 100, then apply % change day by day (Table 24.4) so all assets are comparable percentages.
- [parameter/operations] Pool size: as large as possible — 5,000 strings for portfolios under ~25 assets; a 5-asset whole-percent search is 100⁵ ≈ 10 billion combinations.

### p.1091 (actionable)
- [process/operations] Create a string: uniform random 0-1 per asset (RAND()), divide each by the sum → normalized weights totaling 1; apply constraints by rejection (e.g., asset A ≤ 10% discards 16 of 18 sample portfolios — acceptable, generation is cheap); do NOT draw A from RANDBETWEEN(0,.10) — post-rescaling can still exceed 10%.
- [table/operations] Tables 24.5/24.6: raw random draws and normalized weights for 18 pool portfolios (weights sum to 1.000).

### p.1092 (actionable)
- [rule/operations] Group liquidity: after individual asset caps, draw a random group utilization (e.g., .40 of a 1,000-contract group max) and rescale that group's allocations to it, still honoring each asset's individual cap.
- [rule/risk] Risk band constraint: reject random portfolios whose risk falls outside the required range (e.g., AROR >20% is achievable only with 5-20% annualized risk) — avoids low-risk/low-return dead solutions.

### p.1093 (actionable)
- [process/validation] Evaluate every string each cycle: daily portfolio return R = Σ wi·Ri (first indexed day returns the weights themselves); AROR = (total return/n)·√252; compute σ on return CHANGES (stdev doesn't reliably detrend); example: 1.85% over 18 days → OF = 1.51.

### p.1094 (actionable)
- [table/validation] Table 24.7: left part = weighted asset returns; right part = portfolio return series and change-in-returns columns feeding AROR/risk/ratio.
- [rule/risk] Rescale unit allocations (contracts, not %) to target VaR: multiply all weights by target/actual (15% target ÷ 5% actual = ×3), allow ±5% tolerance per portfolio, then discard any portfolio that busts a liquidity cap.

### p.1095 (actionable)
- [table/validation] Table 24.7 right part: 18-day portfolio equity 101.85, AROR 1.85, ratio 1.51 — annualizing doesn't change relative ranking of allocations.
- [rule/operations] Completion tests: convergence (best OF unchanged for 2-3 cycles) or a fixed iteration count; prefer rerunning the entire GA 3-5 times with fresh random pools — matching results (weights or OF) confirm a global rather than local maximum.

### p.1096 (actionable)
- [process/operations] Propagation = survival of the fittest: index-sort portfolios by OF (sort just the number+OF columns, never the full asset lists — much faster); the widest gaps between OF values sit at the top, and that's what drives reproduction odds.

### p.1097 (actionable)
- [process/operations] Propagation method (Borgiel): compute midpoints between adjacent OFs; draw uniform random numbers across the OF range (RANDBETWEEN on 100× scaled values); each draw copies the portfolio whose OF is nearest the draw into the new pool — the fittest string tends to dominate; target ≈ removing the worst 10% per cycle.

### p.1098 (actionable)
- [exception/operations] Accelerating propagation (multiplied copies or integer-OF copies) risks too many duplicate strings → reduced diversity → local maximum instead of global.
- [process/operations] Mating: select two unused parents at random, draw a random split point a among the assets, swap the left segments (assets 1..a) of the two parents → two unique offspring.

### p.1099 (actionable)
- [rule/operations] After mating: renormalize each offspring's weights to total 1; re-impose group liquidity caps (a split inside a group can bust its total, e.g., 1,400+1,500+1,500 > 4,000 → rescale); individual asset caps are unaffected by the swap.
- [rule/operations] Mate ALL portfolios in the pool — partial mating (20-40%) risks losing the best combination and converging early to a suboptimal solution; duplicates and combinatorics make full mating safe and profitable.

### p.1100 (actionable)
- [process/operations] Mutation: replace one gene (one weighting factor) with a fresh random 0-1 in ~10% of portfolios (band 5-15%); honor individual and group liquidity caps, then renormalize; too much mutation destroys the best results, too little converges to strings already in the pool; then re-evaluate the whole pool.

### p.1101 (actionable)
- [process/operations] Optimal subsets (s of S assets): zero-weight non-chosen assets at initialization; propagation unchanged (OF only); mating only between parents with the SAME number of active assets on each side of the split (else offspring violates s) — unmatched portfolios are discarded; mutation swaps one active asset for a zero-weighted one, keeping count s.
- [principle/operations] Subsets are suboptimal by design (more assets always improve the ratio slightly) but are far faster and practical; the GA will constantly try to smuggle extra assets in — you must police it.

### p.1102 (actionable)
- [rule/operations] Rounding allocations to whole percents cuts the search space from 10,000! to 100! for 100 assets with no practical loss (0.001% allocations are meaningless); many near-optimal allocations differ only in the 2nd-3rd decimal — GASP consistently returns near-optimal.
- [process/validation] Verify a global maximum: run 5 independent passes (fresh random pools) of 50-100 cycles each — more efficient than one 500-cycle run (convergence happens by ~50 cycles at 10-15% mating/mutation rates); identical OF with very different allocations = multiple near-equal peaks.

### p.1103 (actionable)
- [process/operations] GASP example: 19 Nasdaq-100 strategy return streams (trend/mean-reversion/both × long-only/short-only, e.g. LTMM), May 1995-Jun 2002 (7.16 yrs); subset 12 of 19, $10M, pool 5,000, mutation 10%, risk = semi-variance of drawdowns, target risk 16.7% loss at 99.74% confidence, 100 cycles × 3 passes; allocations output in CONTRACT counts via known margin and margin-to-equity ratio.
- [analysis/operations] Columns carry alternate risk measures (Std, StdR residuals, StdD semi-variance, Mdd% max drawdown) so one pool can be ranked by any measure; ~80% of the OF improvement comes in the first 15 cases, the rest by case 59, nothing after; final solution is rescaled to the target confidence level.

### p.1110 (actionable)
- [analysis/validation] Three passes: best OF 17.315 → 17.801 → 17.894 while AROR barely moved (49.46% → 50.95%); allocations that look different actually weight the same strategies (LMMB 107 → 121 contracts, SBBB 69 → 57); 10-12 assets used each pass; 3×100 cycles took 85 minutes on a 1.7 GHz Pentium 4.
- [principle/validation] Test interval: rolling 6-month windows only see current conditions; start data ~1997 to capture bull + bear + sideways; the window must span full seasonal cycles or out-of-season assets (heating oil vs unleaded gasoline, winter/summer resort stocks) show artificially low risk and shift risk out-of-phase.

### p.1112 (actionable)
- [table/validation] Table A1.1: Normal curve areas table opens the probability-distribution reference tables (table body not rendered in this digest).

### p.1113 (actionable)
- [table/validation] Table A1.2: Student t-distribution critical values by df (one-tail .025/.01/.005 columns; df=1 → 12.706/31.821/63.657; df=40 → 2.423/2.704; df=∞ → 1.282/2.326); source Hoel, Elementary Statistics, 3rd ed.

### p.1114 (actionable)
- [table/operations] Table A1.3: uniform random numbers (40 rows × 10 five-digit columns) for manual sampling/simulation; source Martin, Computer Modeling and Simulation (1968).

### p.1115 (actionable)
- [process/operations] Appendix 2: FORTRAN LSTSQ (Kaufman 1986) solves 2-variable least squares — Y on X, or Y on sequential time if X omitted; enter Y,X pairs, extra <return> ends input; optional data print and sampled-solution print (start, end, increment).

### p.1116 (actionable)
- [process/operations] LSTSQ offers plotted fits with 9-char axis names and four plot types (1 linear, 2 logarithmic, 3 exponential, 4 curvilinear); then the main program listing (max 100 points, opens printer device PRN).

### p.1117 (actionable)
- [process/operations] Subroutine RA2V (Regression Analysis for 2 Variables) runs all four fits with linear/power/log transformations, holding coefficients ZA(4), ZB(4), correlations ZR(4).

### p.1118 (actionable)
- [process/analysis] RA2V prints each fit as LINEAR Y=A+B·X, CURVI Y=A+B·X+C·X², LOG ln(Y)=A+B·ln(X), EXPON ln(Y)=A+B·X with r² and residual SD; sample-results mode takes start/end/step for X.

### p.1119 (actionable)
- [process/operations] Sample results evaluate all four fits at each X (Y1 linear, Y2 curvi, Y3 log→exp-transformed, Y4 exponential) and plot any of them (curvilinear passes the C term, others set TC=0).

### p.1120 (actionable)
- [definition/analysis] LSTSQ2: second-order (curvilinear) regression Y = A + B·X + C·X² with S = SD of residuals — the engine behind fit type 4.

### p.1121 (actionable)
- [parameter/analysis] Curvilinear solution using centered sums: B = (SXY·SX2X2 − SYX2·SXX2)/(SXX·SX2X2 − SXX2²), C = (SYY·SXX2 − SYX2·SXX)/(SXX·SX2X2 − SXX2²)... A = Ȳ − B·X̄ − C·X̄²; REGVAL function back-transforms log-form fits to normal form by fit TYPE.
- [definition/analysis] REGVAL type map: 1 = linear Y=A+B·X; 2 = log Y=exp(A+B·lnX); 3 = exponential Y=exp(A+B·X).

### p.1122 (actionable)
- [process/analysis] BSTFIT (basic linear regression, ITYPE 1/2/3 selects linear, log-log, or semilog transform) accumulates sums, solves slope/intercept, correlation, and residual SD in one pass.

### p.1123 (actionable)
- [parameter/analysis] BSTFIT formulas: B = (N·ΣXY − ΣX·ΣY)/(N·ΣX² − (ΣX)²), A = (ΣY − B·ΣX)/N, r² = (N·ΣXY − ΣXΣY)²/((N·ΣX²−(ΣX)²)(N·ΣY²−(ΣY)²))×100, SD = √(Σ(Y−Ŷ)²/(N−1)); demo = corn price vs soybean price pairs.

### p.1124 (actionable)
- [analysis/analysis] Corn/soybeans fits: LINEAR Y = .214 + .839·X (r² 84.2), CURVI Y = 1.003 + .523·X + .002·X², LOG ln(Y) r² 86.3, EXPON weakest — all four printed side-by-side over sampled X values.

### p.1125 (actionable)
- [figure/analysis] Regression plots (corn vs soybeans): LINEAR panel (A=+.274, B=−.339, C=+.900 as printed) and LOG panel with fitted curves over the price scatter.

### p.1126 (actionable)
- [figure/analysis] Two more corn/soybean panels: EXPON A=−.373, B=.195 and CURVI A=2.310, B=.325, C=.002 — visual confirmation of fit quality across the 2.75-7.5 soybean range.

### p.1127 (actionable)
- [analysis/analysis] Soybeans vs time (X omitted → sequential numbers): LINEAR Y = .560 + .011·X (r² ~8.3), CURVI Y = .684 + ... + .004·X², LOG and EXPON variants — regression against time detrends the series.

### p.1128 (actionable)
- [analysis/analysis] Soybean time-regression sample results table: all four fits printed per time step; curvilinear/log trend the inflation drift, linear accumulates ~.95 by end.

### p.1129 (actionable)
- [figure/analysis] Soybean price vs YEARS plot (0-26.6 yrs) with LINEAR fit — the long inflationary uptrend with seasonal scatter around it.

### p.1130 (actionable)
- [figure/analysis] CURVI soybean trend plot (A=1.527, B=.085, C=.000) — smooth quadratic fit to 26+ years of prices; demonstrates regression-on-time detrending.

### p.1131 (actionable)
- [definition/analysis] Appendix 3: a matrix is an m×n element array; three elementary row operations (scale a row, interchange rows, add/subtract rows) never change the solution; direct algebraic solution vs convergence method — the computer makes convergence (many cheap calculations) the preferred route.

### p.1132 (actionable)
- [process/analysis] Row operations map to equation operations: multiply/divide both sides by a value, interchange any two equations, add/subtract two equalities; write a 3-equation system as a 3×4 coefficient matrix [a|b].

### p.1133 (actionable)
- [process/analysis] Gaussian elimination recipe: divide pivot row by its leading element, scale it by the target row's leading element, subtract — zeroing one column at a time until the matrix is the identity with solutions in the last column.

### p.1134 (actionable)
- [analysis/analysis] Worked reduction of [[2,4,8|34],[6,5,2|22],[3,6,5|30]] through pivoting → x1=1, x2=2, x3=3.

### p.1135 (actionable)
- [process/analysis] Markov chain as linear equations: with A=P(clear), B=P(cloudy), C=P(rainy) and transition probabilities per state, add the constraint A+B+C=1 and solve the 3×3 matrix by row reduction.

### p.1136 (actionable)
- [analysis/analysis] Weather Markov solution: P(clear)=.4000, P(cloudy)=.4250, P(rainy)=.1750; MATRIX program generalizes Gaussian elimination to up to 10 equations × 10 unknowns (Kaufman 1986).

### p.1137 (actionable)
- [process/operations] MATRIX program flow: read size N (≤10), read coefficient rows and constant vector, then row-by-row: divide by pivot, zero out column I in every other row via FACTOR subtraction, print solution vector.

### p.1138 (actionable)
- [analysis/analysis] Sample MATRIX printout reproduces the 3×3 example (rows 2/4/8, 6/5/2, 3/6/5; constants 34/22/30 → solution 1,2,3). Convergence method intro: build a frequency matrix of next-day up/neutral/down counts after a 5-day up/neutral/down trend (e.g., after Up: 70/40/30 of 140).

### p.1139 (actionable)
- [process/analysis] Transition matrix T = each frequency row ÷ its total: after Up → .500/.285/.214; after Neutral → .400/.240/.360; after Down → .241/.311/.448; matrix multiplication Cij = Σk Aik·Bkj, with a cell-by-cell spreadsheet formula (G1 = A1·D1 + B1·D2 + C1·D3).

### p.1140 (actionable)
- [rule/analysis] Iterate I(n) = I(n−1)·T until every element moves <.001 — the converged matrix holds the long-term (stationary) probabilities of the Markov chain.

### p.1141 (actionable)
- [process/analysis] Appendix 4 TRIG1: single-frequency trigonometric regression solving Chapter 11 cycle problems; output pipeline = input data → linear-regression detrend (copper +.267¢/quarter inflation bias) → detrended data → intermediate α/ω/T → normal-equation constants → cycle from detrended data → final cycle with trend added back; copper cycle ≈ 8.4 quarters (≈2⅓ years).
- [analysis/analysis] Corn test (monthly cash 1964-83): detrend y = .989 + .01x — only ~1¢/bu/month inflation despite the 1973 and 1980-81 bulls.

### p.1142 (actionable)
- [analysis/analysis] Corn cycle result: period 21.4 months, last highs Aug 1983, last lows Sep 1982 — clearly not seasonal, so either dominated by supply-demand stocks or distorted by the two nonseasonal rallies (1973, 1980) that took ~3 years to revert to the seasonal pattern; TRIG1 program listing begins.

### p.1143 (actionable)
- [parameter/analysis] TRIG1 core math: D(i) = Y(i) − (A + B·i); ALPHA = Σ D(i)·(D(i−1)+D(i+1)) / Σ D(i)²; omega W = arccos(ALPHA/2); period T = 360/W (degrees).

### p.1144 (actionable)
- [process/analysis] Normal-equation sums (COS2, COSSIN, YCOS, SINCOS, SIN2, YSIN) solve for TA, TB of R(i) = TA·cos(ωi) + TB·sin(ωi); LINREG subroutine returns A, B, SD for detrending.

### p.1145 (actionable)
- [process/analysis] LINREG internals: M=N−1 points, B=(M·SXY−SX·SY)/(M·SX²−SX²), A=(SY−B·SX)/M, SD=√(SSR/M) on residuals; copper quarterly input data table shown.

### p.1146 (actionable)
- [analysis/analysis] TRIG1 copper output: linreg A=28.889, B=.267; Sum C² = 6338.4, Sum C×D = 9282.2, Alpha = 1.464; omega .7°, period T = 480.5 units as printed (OCR-garbled; narrative cycle ≈8.4 quarters); fitted detrended cycle oscillates ≈ ±2.

### p.1147 (actionable)
- [analysis/analysis] Final TRIG1 table adds the trend line back to the fitted cycle — the tradeable reconstruction of price = trend + cycle.

### p.1148 (actionable)
- [process/analysis] TRIG2 (two-frequency trigonometric regression) extends TRIG1: same detrend step, then solves TWO omegas simultaneously via a 4×4 coefficient matrix and Gaussian-elimination subroutine MTX; output steps mirror TRIG1 (a1,b1,a2,b2 from the matrix solution).

### p.1149 (actionable)
- [parameter/analysis] Two-frequency algebra: α2 = (SDP·SC2 − SCP)/(SD2·SC2 − SCD), α1 = (SCP − α2·SCD)/SC2, T = √(α1² + 8·(1 + α2/2)), ω1 = arccos((α1+T)/4), ω2 = arccos((α1−T)/4).

### p.1150 (actionable)
- [process/analysis] TRIG2 builds 16 trig sums (C2W1, CW1SW1, CW1CW2, CW1SW2, S2W1, SW1CW2, SW1SW2, C2W2, CW2SW2, S2W2, YCW1, YSW1, YCW2, YSW2 + duplicates), prints the coefficient matrix, solves via MTX, then R(i) = A1·cos(W1·i) + B1·sin(W1·i) + A2·cos(W2·i) + B2·sin(W2·i) plus trend.

### p.1151 (actionable)
- [process/operations] MTX subroutine: 4×4 Gaussian elimination — divide each row by its pivot, then zero the pivot column in all other rows by FACTOR multiplication/subtraction; returns the solution vector in C.

### p.1152 (actionable)
- [analysis/analysis] TRIG2 copper results: linreg A=28.889, B=.267; intermediate sums (SC2 11396.7, SCD 8153.0, SCP 10475.1, SD2 6126.9, SDP 5499.2); Alpha1=.151, Alpha2=.898, Omega1=.47°, Omega2=2.52° — two cycles fitted simultaneously.

### p.1153 (actionable)
- [analysis/analysis] TRIG2 4×4 coefficient matrix (diagonal ≈34, off-diagonals <1) and solution vector (A1=3.635, A2=−.930 among them); detrended fit oscillates ≈ ±2 with final trend-added results per quarter.

### p.1155 (actionable)
- [process/analysis] Appendix 5: FFT based on Cooley-Tukey (1965, IBM Watson); program published by John Ehlers (TASC Sept 1986, appended to "A Comparison of the Fourier and Maximum Entropy Methods"); original explanation in Hutson/Warren TASC Jan 1983 (reprinted Sept 1986).

### p.1156 (actionable)
- [parameter/analysis] Ehlers FFT (Apple ][ BASIC) reads CSI/Compu-Trac data files; analysis length N must be a power of two ≥32 and ≤1024, strictly less than the file length — else "OOPS — run again".

### p.1157 (actionable)
- [process/analysis] Data converter maps price fields from each record (99999 sentinel = missing → reuse previous value) into array F; spectrum-analysis section precomputes bit-reversal reordering of the array.

### p.1158 (actionable)
- [process/analysis] FFT core: nested L/J/I loops with twiddle factors W1=cos(Z), W2=sin(Z) and butterfly operations A(R,S)±U; amplitudes computed as √(real² + imag²) for each frequency bin.

### p.1159 (actionable)
- [process/analysis] FFT output prints "PERIOD (DAYS)" vs "RELATIVE AMPLITUDE (DB)" (1000·log10 scaling); program totals 152 lines / 3304 bytes.

### p.1161 (actionable)
- [process/analysis] Appendix 6 pentagon construction (Gann geometry): draw diagonal D connecting the top and bottom of the major price move — it forms the upper-left edge of the pentagon; swing arcs right from both endpoints — Fig A6.1.

### p.1162 (actionable)
- [rule/analysis] Pentagon from a diagonal: side S = 0.618 × D; set the compass to S from each endpoint of D, arcs cross to give the three missing vertices; bisect any two sides to find the center and circumscribe the circle. From a SIDE instead: S connects the move's extremes toward upper-left — Fig A6.2.

### p.1163 (actionable)
- [rule/analysis] Pentagon from a side: diagonal D = S/0.618; arcs of radius D from both endpoints of S cross at the opposite vertex P3; small arcs of radius S from P3 give the last two vertices; perpendicular-bisector construction (arcs > half-length from each endpoint) locates the center.

### p.1070 (skipped: garbled OCR noise, no usable text layer)
### p.1104-1109 (skipped: rotated GASP-solution figure printouts (Fig 24.4 parts a-c, best-pass pages), OCR garbled; gist: pass printouts with contract allocations per strategy, ObjF and risk columns, best pass 30)
### p.1111 (skipped: Appendix 1 title/divider page)
### p.1154 (skipped: rotated trig-regression plot page, OCR garbled)
### p.1160 (skipped: rotated FFT spectrum plot page, OCR garbled)
### p.1164 (skipped: rotated pentagon-construction chart, OCR garbled)
### p.1165-1180 (skipped: bibliography)
### p.1181-1184 (skipped: About the CD-ROM product/installation documentation; p.1184 blank/no text)
### p.1185-1204 (skipped: index)
### p.1205-1208 (skipped: no text layer / OCR fragments)

## Recall audit
Closed-book summaries written from memory first (no notes), then diffed against the digest text:

1. Risk-of-ruin spreadsheet (p.1052): R = ((1−P)/P)^(MaxRisk/A), P = .5(1+Z/A), Z = ProbWin·AvgWin% − ProbLoss·AvgLoss%. — MATCH.
2. Kelly objective (p.1062): G(f) = P·ln(1+B·f) + (1−P)·ln(1−f), B = avg-win/avg-loss return ratio. — MATCH.
3. Simple optimal f (p.1063): f = (p(PLR+1)−1)/PLR; p=.5, PLR=2 → 25%; fractional-of-current-equity so 4 straight losses = −57.8%, not −75%; ~one run of 6 losses per 100 trades. — MATCH.
4. Elder's three practical rules (p.1064): never average down, never meet margin calls, liquidate worst position first. — MATCH.
5. Chi-square cutoffs (p.1068): 10.83 = 0.1%, 6.64 = 1%, 3.84 = 5% (1 df); 20% actual vs 35% expected reliability → χ²=9.89. — MATCH.
6. Diversification math (p.1074): perfect diversification risk = 1/N (2 assets → 50%); realistic portfolios max ≈50% reduction; gains taper past ~4 assets. — MATCH.
7. Solver result (p.1081): ratio 1.81 vs 1.47 equal-weight; 77% S&P, 18% bonds, 5% Cinergy. — MATCH.
8. GASP objective (p.1086): OF = AROR/σD with σD = stdev of daily drawdowns below prior equity highs, new-high days excluded. — MATCH.
9. Liquidity rule (p.1087): allocation ≤ ~1% of average daily volume; constraints as absolute units. — MATCH.
10. Corn/soybean risk-balance example (p.1075): corn $3 → $15,000 contract value vs S&P $275,000 → 18 corn per 1 S&P. — MATCH (275/15 ≈ 18.3).

Diff findings and fixes applied to the notes above:
- FIX 1 (p.1067): initial note cited "mean 3/6/10, sd ~1.5"; digest gives the ranges 2.3-4.4 / 5.2-8.2 / 8.2-11.8 losses (sd value garbled in OCR) — replaced sd claim with the printed ranges.
- FIX 2 (p.1060): initial note said redistribution "40/60 split" following prose; the worked table shows $25,000 → $12,500/$12,500 (original 50% split) — note corrected to the table's figures.

drift=0 after 2 corrections over 10 summaries.

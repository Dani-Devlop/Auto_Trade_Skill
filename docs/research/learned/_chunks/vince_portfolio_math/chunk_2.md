# chunk_2 pages 111-220

## Coverage
- actionable: 110 pages (111-220)
- skipped: 0 pages (none)

## Distilled notes

### p.111 (actionable)
- [formula/validation] Chi-square distribution pdf (Eq 2.51 tail, text layer partial): K = the chi-square variable X²; V = degrees of freedom (single input parameter); EXP( ) = exponential function; GAM( ) = standard gamma function. (verify against print)
- [formula/validation] Gamma function properties: GAM(0)=1; GAM(1/2)=√π=1.772453851; GAM(N)=(N−1)·GAM(N−1), hence GAM(N)=(N−1)! for integer N.
- [definition/validation] Sum of M independent squared random variables JM = K²₁+K²₂+…+K²M has the Chi-Square Distribution with M degrees of freedom; df alone determines shape: 1 df ≈ severely asymmetric (Exponential-like, A=1), 2 df ≈ declining line, 3 df begins unimodal, large df → Normal per Central Limit Theorem.

### p.112 (actionable)
- [formula/validation] Pearson chi-square statistic (2.52): X² = Σᵢ₌₁ᴺ (Oi−Ei)²/Ei; N = total number of bins, Oi = events observed in bin i (always integers), Ei = events expected in bin i (may be non-integers). Large X² → unlikely the two samples share a population; small X² → likely same population.
- [formula/validation] Yates' correction (2.53) for non-integer expected values: X² = Σᵢ₌₁ᴺ (ABS(Oi−Ei) − .5)²/Ei.
- [definition/validation] Significance level here = number between 0 (distributions different) and 1 (distributions same); we can never be 100% certain either way.

### p.113 (actionable)
- [process/validation] Java snippet converts (number of bins, chi-square statistic) → significance level via confidenceLevel = 1.0 − b·f using factorial/gamma recursion (a *= e; e −= 1; multiply by 1.77245374942627 if nbins odd) and a do-while series (c *= chiSquareStatistic/d; f += c; d += 2) — avoids incomplete gamma functions. Printed code has defects ("nbons", nbins = nmbrOfBins − 3) — verify against print before reuse.

### p.114 (actionable)
- [table/validation] Chi-square value → significance table (df × .20/.10/.05/.01): df1: 1.6/2.7/3.8/6.6; df2: 3.2/4.6/6.0/9.2; df3: 4.6/6.3/7.8/11.3; df4: 6.0/7.8/9.5/13.3; df5: 7.3/9.2/11.1/15.1; df10: 13.4/16.0/18.3/23.2; df20: 25.0/28.4/31.4/37.6.
- [rule/validation] Degrees of freedom for the test = number of bins − 1 − number of population parameters estimated from the sample statistics.
- [condition/validation] For valid df, each expected bin count Ei must be ≥ 5; otherwise reduce bins until all expected counts ≥ 5; merge tail bins as "all less than"/"all greater than".
- [warning/backtest] Bin count/range are arbitrary; re-run binned tests with several different binnings so results are not artifacts of one binning choice; chi-square test also extends to 2×2 (any N×M) contingency tables.

### p.115 (actionable)
- [definition/validation] Student's (t) Distribution: use instead of Normal for fewer than 30 samples of a near-Normal population; symmetric, single parameter = degrees of freedom, usually N−1; thicker tails, lower peak than Normal; approaches Normal as df→∞; at df=1 it is the Cauchy distribution.
- [condition/validation] t moments: mean does not exist at df=1; mean = 0 for V>1 (2.55); variance infinite for V<3; Variance = V/(V−2) for V>2 (2.54), V = degrees of freedom.
- [example/backtest] Infinite variance intuition: measured variance of daily closing prices keeps growing as the sample window lengthens — variance increases without bound with sample size; ln(C0/C1) log price changes are sometimes modeled with the Student's distribution.

### p.116 (actionable)
- [formula/validation] t variate construction: with Z standard normal and J chi-square with V df, T = Z/(J/V) follows Student's t — text layer lost the radical; standard form T = Z/√(J/V) (verify against print). Sample form: T = √N·(X̄−U)/S, X̄ = sample mean, S = sample standard deviation, N = sample size, U = population mean.
- [formula/validation] Student's t pdf (2.56): N′(X) = [GAM((V+1)/2) / (√(V·P)·GAM(V/2))] · (1+X²/V)^(−(V+1)/2); P = pi = 3.1415926536. (verify against print)
- [process/validation] Java snippet StudentsT2TailProbs(zScore, degreesOfFreedom) computes two-tailed t probabilities (atan/cos recursion, ×0.6366197723657157 for odd df); results converge to Normal Eq (2.22) values as df→∞.

### p.117 (actionable)
- [formula/validation] F Distribution (Snedecor's F): for independent chi-square variables A (df M) and B (df N), F = (A/M)/(B/N) has the F Distribution with M and N degrees of freedom; used in hypothesis testing.

### p.118 (actionable)
- [formula/validation] F density (2.57) as printed: Γ((M+N)/2)·(M/N)^(M/2) / [Γ(M/2)·Γ(N/2)·(1+M·X/N)^((M+N)/2)] — the X^(M/2−1) numerator term appears lost in the text layer; verify against print. M, N = df of first/second parameter.
- [formula/backtest] Multinomial distribution (2.58) (discrete, M outcomes per trial vs Binomial's two): N′(X) = N!·∏ᵢ(1/Ni!)·∏ᵢ(Pi^Ni); N = total trials, Ni = occurrences of outcome i, Pi = probability of outcome i (ΣPi = 1), M = outcomes per trial. (verify against print)
- [example/backtest] Die worked example: P(exactly one 1, two 2s, three 3s in 10 fair rolls; remaining 4 rolls "other" p=3/6) = (10!/(1!·2!·3!·4!))·(1/6)¹·(1/6)²·(1/6)³·(3/6)⁴ = 12600·0.000001341 = .0168966 — exact probability, not cumulative.

### p.119 (actionable)
- [definition/backtest] Multinomial uses more than one random variable, so its cumulative density cannot be drawn in two dimensions; such multi-variable distributions exist but are not used further in the text.
- [formula/backtest] Stable Paretian (a.k.a. "Pareto-Levy") characteristic function (2.59): ln(N′′(U)) = i·D·U − V·ABS(U)^A·Z, where Z = 1 − i·B·(U/ABS(U))·tan(A·3.1415926536/2) when A ≠ 1 (book prints "><" for ≠), and Z = 1 + i·B·(U/ABS(U))·(2/3.1415926536)·log(ABS(U)) when A = 1; i = imaginary unit √−1. (verify against print)
- [parameter/backtest] Stable Paretian parameter limits (2.60)–(2.62): 0 < A ≤ 2; −1 ≤ B ≤ 1; 0 ≤ V. Four parameters: A (kurtosis, "characteristic exponent"), B (skewness), D (location), V (scale).

### p.120 (actionable)
- [definition/backtest] Stable Paretian shapes: A=2 → Normal; A=1 → Cauchy; for A<2 tails are higher than Normal and total tail probability grows as A decreases; variance is infinite when A<2; the mean exists only if A>1.
- [definition/backtest] B = index of skewness: B=0 perfectly symmetrical; larger |B| = more skew; when A=2 the skewness term W(U,A) equals 0, so B has no effect (Normal regardless of B). Scale: V = C^A, so C = V^(1/A); at A=2 V is one-half the variance; at A=1 (Cauchy) V = semi-interquartile range. Location D: arithmetic mean is unbiased estimator of D at A=2; the median is at A=1.
- [condition/backtest] Stable Paretian CDFs have no known closed form → parameter evaluation and work with the distribution are difficult.
- [principle/backtest] A, B, C, D correspond to the 4th, 3rd, 2nd, 1st moments respectively — power to model fat-tailed/infinite-variance real data (economics, social science). When A<2 the Central Limit Theorem is inapplicable — critical fact if you plan to use the CLT.

### p.121 (actionable)
- [principle/backtest] Stable Paretian is invariant under addition: sums of independent stable variates with characteristic exponent A are stable with ≈ same A → the Generalized Central Limit Theorem (limiting form = stable Paretian, applies even with infinite variance, A<2). Incomes (unlike heights) are stable Paretian; hence many believe price changes are stable Paretian.
- [analysis/validation] Haight's "Index to the Distributions of Mathematical Statistics" (J. Research NBS-B, 65B No.1, pp.23–60, Jan–Mar 1961) catalogs known distributions in 10 types (Normal; Type III; Binomial; Discrete; on (A,B); on (0,∞); on (−∞,∞); Misc Univariate; Misc Bivariate; Misc Multivariate). Mapping of chapter's distributions: Chi-Square/Exponential = Type III; Binomial/Geometric/Bernoulli = Binomial; Poisson/Hypergeometric = Discrete; Rectangular = (A,B); F and Pareto = (0,∞); Student's = (−∞,∞); Multinomial = Misc Multivariate; no clean categorization exists (Normal is arguably a subclass of Student's).

### p.122 (actionable)
- [principle/sizing] Ch.3 Reinvestment: "reinvesting trading profits can turn a winning system into a losing system" (but never vice versa) — happens when returns are not consistent enough. Worked example System A (+50% then −40%): no reinvestment +10%; with reinvestment −10% (100→150→90).
- [example/sizing] System B (+15% then −5%) also nets +10% without reinvestment but makes money with reinvestment (100→115→109.25).
- [rule/sizing] Changing the order/sequence of trades does not affect the final outcome — true on BOTH nonreinvestment and reinvestment bases (contrary to most people's misconception); demonstrated with reversed-sequence tables for A and B.

### p.123 (actionable)
- [example/sizing] Sequence-reversal tables: System A reversed (−40 then +50) → 110 without reinvest, 90 with; System B reversed (−5 then +15) → 110 and 109.25 — identical to forward order; order-invariance confirmed.

### p.124 (actionable)
- [example/sizing] Four-trade System A under all four possible sequences (two +50%, two −40%): every sequence ends at 120 (no reinvestment) or 81 (reinvestment) — final equity is sequence-independent in all four tables.

### p.125 (actionable)
- [example/risk] Drawdowns of the four sequences: no-reinvest vs reinvest — Seq1: 40% vs 46%; Seq2: 27% vs 46%; Seq3: 40% vs 64%; Seq4: 80% vs 64%. Conclusion: reinvestment trading is never the best on absolute drawdown.
- [principle/risk] Side benefit: drawdowns as a percent of account equity are always LESS with reinvestment (each loss is followed by smaller size, buffering the DD).
- [principle/sizing] Why reinvest anyway: compounding converts linear account growth into geometric growth; without it you can do little better in the future than today; a good system's reinvested profits outpace nonreinvestment and the gap widens with time.

### p.126 (actionable)
- [warning/psychology] A losing trade/streak is inevitable after a prolonged equity run-up, and under reinvestment you then hold the most contracts — losses will be bigger; likewise after a losing streak you hold fewest contracts when the win comes. No statistical reason streaks portend losses (independent trials); unavoidable; accept it as part of the game for correct money management's long-run rewards.

### p.127 (actionable)
- [table/sizing] Consistency-vs-growth stat tables. System A (+50,−40,+1,+1): no-reinvest vs reinvest — PercentWins .75/.75; AvgTrade 3/−2.04775; ProfitFactor 1.3/0.86; StdDev 31.88/39.00; AvgTrade/StdDev .09/−.05. System B (+15,−5,−1,−1): .25/.25; 2/1.768981; 2.14/1.89; 7.68/7.87; .26/.22.
- [formula/backtest] Profit Factor (3.01) = (Avg Win/Avg Loss) × PercentWinners/(1−PercentWinners).
- [rule/sizing] Under reinvestment the standard deviation always goes up (AvgTrade/StdDev tends down), and Profit Factor is never higher than in nonreinvestment trading.

### p.128 (actionable)
- [table/sizing] System C (bank account, 1% per period, 4 periods): no-reinvest ends 104; reinvest 104.0604; PercentWins 1.00; ProfitFactor infinite both; StdDev 0.00 → 0.01; AvgTrade/StdDev infinite → 89.89.
- [rule/sizing] To maximize profits under reinvestment, pick the system by the "right mix" of profitability and consistency — NOT by win%, total dollars, average trade, consistency (avg/SD or lowest SD), profit factor, or lowest drawdown (those criteria would pick the bank account).
- [definition/sizing] Terminal Wealth Relative examples (start $100, 4 trades): System A TWR = 91.809; System B = 107.0759; System C = 104.0604.

### p.129 (actionable)
- [table/sizing] Geometric means (Nth root of TWR, N=4): System A 0.978861; System B 1.017238; System C 1.009999 — System B best under reinvestment.
- [formula/sizing] TWR = ∏ᵢ₌₁ᴺ HPRᵢ (3.02); Geometric Mean = TWR^(1/N) (3.03); N = total trades; HPR = holding period return = 1 + rate of return (1.10 = +10% per period); TWR = final stake / starting stake (dollars of end value per dollar of initial stake, compounded).
- [formula/sizing] Geometric Mean = exp((1/N)·log(TWR)) (3.03a), log = base-10 log of TWR.
- [principle/sizing] Highest geometric mean = highest utility for a reinvestment trader; GM < 1 means the system loses money on a reinvestment basis; use realistic slippage and commissions when computing geometric means.

### p.130 (actionable)
- [formula/sizing] Estimated geometric mean (3.04): EGM = √(Arithmetic Mean² − Population Std Dev²) — square the mean HPR, subtract squared population SD of HPRs, take the square root; very close approximation, used interchangeably with true GM throughout the text. Example HPRs 1.00, 1.50, 1.00, .60: arith mean 1.025, popSD .3191786334, EGM .9740379869, actual GM .9740037464.
- [formula/backtest] Variance = (1/(N−1))·Σᵢ(Xᵢ−X̄)² (sample variance); population variance substitutes (N) for (N−1); SD = √variance; the Chapter-1 Normal-PDF SD formula is NOT what is used here.

### p.131 (actionable)
- [example/backtest] Worked population-SD procedure on HPRs 1.00/1.50/1.00/.60: (1) mean = 4.1/4 = 1.025; (2) deviations −.025, .475, −.025, −.425; (3) squares .000625, .225625, .000625, .180625; (4) sum = .4075; (5) multiply by 1/N for population (1/(N−1) for sample).

### p.132 (actionable)
- [formula/backtest] Continued: population variance = (1/4)·.4075 = .101875; population SD = √.101875 = .3191786334; EGM = √(1.025² − .3191786334²) = √.94875 = .9740379869; actual GM = ⁴√(1.00·1.50·1.00·.60) = .9740037464.
- [principle/sizing] HOW BEST TO REINVEST: reinvestment is required to maximize a profitable situation, but 100% reinvestment is rarely the wisest allocation.

### p.133 (actionable)
- [formula/sizing] Mathematical Expectation = Σᵢ₌₁ᴺ Pi·Ai (P = probability of winning/losing, A = amount won/lost, N = outcomes); two-to-one coin toss: (2·.5)+(1·−.5) = .5 expected per toss (if stake not stepped up).
- [principle/sizing] KEYSTONE RULE: in an independent trials process with mathematical expectation ≤ 0, no money-management technique, betting scheme, or progression can turn it into a positive-expectation game (applies to one market system at a time; positive ME required for money management to work).
- [exception/portfolio] Trading multiple market systems simultaneously breaks the keystone rule's scope: a negative-ME system can be included yet raise the group's net ME above the pre-inclusion group ME — even above any individual component's ME.

### p.134 (actionable)
- [example/sizing] Betting 100% of stake: $1 → win $2 → stake $3 → lose everything on next toss; constant $1 bets → +$1 (stake $2); the optimal approach lies between.
- [principle/sizing] Four desirable properties of a money-management strategy: (1) make as much as mathematically possible in a favorable game; (2) consider the growth-vs-security trade-off; (3) take likelihood of winning into account; (4) let amounts winnable/losable influence bet size. If you have an edge over N bets but don't know which/when/how much, you're best off risking the same PERCENTAGE of stake on every bet.
- [example/sizing] Flawed-coin setup: wins $1 per $1 bet 2 of 3 tosses, never HHH or TTT → sample space exactly HHT, HTH, THH; the loss location is unknown.

### p.135 (actionable)
- [example/sizing] Unequal staking ($2 first bet, $1 after): HHT/HTH → $4, THH → tapped out; sum $4, average $1.33. Optimal equal fraction = 1/3 of stake per bet → ≈$1.41 profit on EVERY sequence (sum $4.23) — bet the same fraction of stake on each bet when loss timing is unknown (fraction calculation covered later).
- [warning/sizing] Martingale (double bet after each loss until a win recovers +1 unit): after 10 straight losses the 11th bet is 1,024 units; ME in % unchanged but in units multiplied 1,024× — negative expectation multiplied 1,024 times over; a bet ceiling (house limit or inadequate capital) eventually ends the progression; foolish with positive ME, futile otherwise.

### p.136 (actionable)
- [warning/sizing] What actually stymies the martingale is the NUMBER of bets required to reach the maximum bet size (one reason house minimums exist); the small martingale (watered-down version) is also ultimately a loser — a sum of negative-expectancy bets must have negative expectancy.
- [rule/sizing] Small martingale procedure: maintain a "progression list"; bet = first list value + last list value; on a WIN cross off first and last values; on a LOSS append the next integer (2, 3, 4, …) to the list; start list = [1]; cycle ends when +1 unit is won; if list = [2], convert to [1,1]. Worked cycles: [1]→W ends; [1] L, [1,1] bet 2 W; [1] L, [1,1] 2 L, [1,1,2] 3 W, [1] 1 W; longer cycle [1] L, [1,1] 2 L, [1,1,2] 3 L, [1,1,2,3] 4 W, [1,2] 3 L, [1,2,3] 4 W, [1,1] 2 L, [1,1,2]… continuing until ahead 1 unit.

### p.137 (actionable)
- [warning/sizing] Antimartingale (increase bet after each win): ultimately loses all units once a loss occurs if 100% of stake is on each bet — even in a positive-ME game.
- [principle/sizing] Fixed fractional trading IS a small antimartingale, and it is the optimal betting system PROVIDED positive mathematical expectation; footnote (critical): it maximizes growth but forces severe, protracted drawdowns, and like the antimartingale it leaves you a loser more frequently per performance period than constant-bet or martingale betting.
- [example/sizing] Reserve strategy worked example (base bet + 50% of winnings; bet size frozen after a win; recapitalized to base+50% after a loss): $1, $1, $1, $1.50 bets on W W L W → total winnings $2.50; still falls short of fixed fraction long-term.
- [analysis/backtest] Other staking systems: base bet + square root of winnings; adding contracts after losses/streaks/drawdowns repeatedly proves a very poor money-management method in computer simulations (akin to martingale); past trades have no effect on the present trade in an independent trials process. Ziemba study (footnote: Gambling Times, June 1987, pp.46–47,80): 1,000 seasons × 700 horse races, $1,000 start — proportional betting superior; the Kelly-optimal proportion far outperforms any other proportion.

### p.138 (actionable)
- [analysis/backtest] Ziemba simulation outputs compared: seasons tapped out, seasons profitable, seasons >$5,000/$10,000/$100,000, min/max/mean/median terminal amounts — conclusion: betting a fixed fraction of bankroll is far and away the best staking system.
- [rule/sizing] All long-stream staking studies agree: in an independent-trials process with an edge, increase bet size as stake increases; optimally the bet is a fixed fraction of the entire stake.

### p.139 (actionable)
- [principle/sizing] Staking systems cannot overcome a house advantage — they only increase total action — TRUE only for negative ME; with positive ME the question becomes how best to exploit the expectation (answer: fixed-fraction reinvestment).

### p.140 (actionable)
- [principle/sizing] Ch.4 Optimal f: reinvesting returns never raises the mathematical expectation as a percentage (it raises dollar expectation geometrically — which is why we reinvest); footnote: too-high reinvestment relative to outcome dispersion can sabotage a positive-ME system. For an independent trials process, exploit a positive ME by reinvesting a fixed fraction of total stake; footnote: dependent trials also favor proportional betting but with a VARIABLE fraction per bet (set by each bet's probabilities/payoffs).
- [rule/sizing] AXIOM: for any independent-trials situation with an edge (positive ME), there exists an optimal fixed fraction f between 0 and 1 as a divisor of your biggest loss, to bet on each and every event.

### p.141 (actionable)
- [figure/sizing] Figure 4.1 "The curve of optimal f": f curve is cupped downward from 0 to 1; the highest point is the fraction to bet each event to maximize winnings.
- [definition/sizing] f is NOT the percentage of stake to bet: it is the divisor of your biggest loss — divide your total stake by (biggest loss/−f) to get number of bets/contracts. Margin has nothing whatsoever to do with the mathematically optimal number of contracts.
- [warning/sizing] Most people wrongly imagine f rises linearly ("more risk ⇒ more reward" via mirror-image reasoning); past some point in a positive-expectancy game, more total action works AGAINST you; that point depends on the system's profitability AND consistency (its geometric mean) because returns are reinvested.

### p.142 (actionable)
- [formula/risk] Required gain to recoup a loss (4.01): Required Gain = (1/(1 − loss in percent)) − 1; a 20% loss needs a 25% gain to recoup; 30% needs 42% — this is asymmetrical leverage.
- [figure/sizing] Figure 4.2 "Asymmetrical leverage": plot of required recovery gain vs loss size — gains needed to recoup grow faster than losses.
- [principle/sizing] Fixed-fractional traders have more contracts on when they take a loss than when they take a win, which amplifies asymmetrical leverage and curves the f function; the peak f = the contract amount that goes into losses and comes out with maximum end-of-sequence growth. Figure 4.2 "Asymmetrical leverage". The f value at the curve peak = optimal f (f always lowercase).
- [analysis/sizing] Kelly Betting System: application of John L. Kelly Jr.'s 1956 idea (footnote: "A New Interpretation of Information Rate," Bell System Technical Journal, July 1956, pp.917–926).

### p.143 (actionable)
- [formula/sizing] Kelly criterion growth function (4.02): G(f) = P·ln(1+B·f) + (1−P)·ln(1−f); bet the fixed fraction f that maximizes G(f); P = probability of winning bet/trade, B = ratio of amount won on winning bet to amount lost on losing bet, ln base e = 2.71828…
- [formula/sizing] Kelly for equal-size wins and losses (4.03): f = 2·P − 1; example stream −1,+1,+1,−1,−1,+1,+1,+1,+1,−1 (6 winners of 10): f = (.6·2)−1 = .2.

### p.144 (actionable)
- [formula/sizing] Kelly for uniform-but-unequal win/loss sizes (4.04): f = ((B+1)·P − 1)/B; two-to-one coin toss: f = ((2+1)·.5−1)/2 = .25; VALID ONLY IF all wins are the same size and all losses are the same size.
- [example/sizing] Mixed-size sequence +9,+18,+7,+1,+10,−5,−3,−17,−7: naive Kelly with P = 5/9 = .555 and B = avg win/avg loss = 9/8 = 1.125 gives f = ((1.125+1)·.555−1)/1.125 = .159444 ≈ .16 — but the true optimal f for this sequence is .24 (shown later in chapter); averaging wins/losses into Kelly is the common trader error.

### p.145 (actionable)
- [rule/sizing] Applying Kelly when wins are not all the same amount and/or losses are not all the same amount is a mistake — it will not yield optimal f.
- [formula/sizing] When all wins are equal and all losses are equal (any sizes), optimal f = Mathematical Expectation / B (4.05); the numerator equals the two-outcome ME from Chapter 1.
- [formula/sizing] THE CORE OPTIMAL-f MACHINERY (trading, variable trade sizes): HPR = 1 + f·(−trade/biggest loss) (4.06); TWR = ∏ᵢ₌₁ᴺ (1 + f·(−tradeᵢ/biggest loss)) (4.07); Geometric Mean = TWR^(1/N) (4.08) (Nth root of the TWR).

### p.146 (actionable)
- [formula/sizing] Geometric mean also computable as exp((1/N)·log(TWR)); searching for highest TWR and highest geometric mean give the same f — both are maximized at the same f value.
- [process/sizing] Brute-force f search: loop f = .01 to 1.0 step .01; as soon as a TWR is less than the previous TWR, the previous f is optimal; computer-easy, hand-tedious for many trades.
- [process/sizing] Iterative f search: bounded at f=0 and f=1.00; start at f=.10, step up an arbitrary amount (example +.10) as long as TWR keeps increasing; when TWR drops (f=.30 < f=.20), bounds become [.20,.30]; repeat to converge. Worked f=.10 pass on trades 9,18,7,1,10,−5,−3,−17,−7 (biggest loss −17): HPRs 1.052941, 1.105882, 1.041176, 1.005882, 1.058823, 0.970588, 0.982352, 0.9, 0.958823 → TWR = 1.062409 (product of all HPRs).

### p.147 (actionable)
- [table/sizing] TWR ladder for the 9-trade sequence: f=.20 → TWR 1.093231; f=.30 → 1.088113; f=.25 → 1.095387 (HPR tables printed for each f).

### p.148 (actionable)
- [table/sizing] f=.23 → TWR 1.095634; f=.24 → TWR 1.095698 (highest) → optimal f = .24 for this sequence.
- [checklist/sizing] TO SUMMARIZE (the process): 1) take the trade listing of a market system; 2) find optimal f by testing f values 0→1 or by iteration — optimal f is the one yielding the highest TWR; 3) take the Nth root of that TWR (N = total trades) = geometric mean, used for apples-to-apples system comparison and for contract sizing.

### p.149 (actionable)
- [formula/sizing] Convert f to a dollar amount: bet one unit per (biggest loss / −f) dollars; biggest loss −$100 with f=.25 → $400 per unit; coin-toss sequence +2,−1 → f=.25, biggest loss −$1 → $1 bet per $4 of stake; betting more or less NEVER results in greater gain (after 10 bets, every $4 of starting stake becomes $9).
- [rule/sizing] With uniform win sizes and uniform loss sizes, all three methods agree (Kelly 4.03, Kelly 4.04, highest-TWR search); the highest-TWR method always meets the four desirable money-management properties regardless of constraints.
- [parameter/sizing] Think in UNITS (one $5 chip, one futures contract, one 100-share unit), not dollars; dollars allocated per unit = largest loss ÷ (−optimal f).

### p.150 (actionable)
- [rule/sizing] Margin is meaningless for optimal sizing: per-unit profits/losses are the product of one unit's exposure, identical whatever the margin; loss size is not limited to margin.
- [example/sizing] Spreadsheet logic for TWR/GM (f=.5, biggest loss −50): col A = trade P&L; B = A/ABS(biggest loss); C = B/f; D = C+1; E = E_prev·D (E1 = 1); last E = TWR; Nth root = geometric mean. Rows 15/−5 give E = 1.15, 1.0925; TWR 1.0925^(1/2) = geometric mean 1.045227.

### p.151 (actionable)
- [definition/sizing] Geometric average trade = mathematical expectation per contract per trade under fixed-fraction trading — captures the drag of losers occurring with many contracts and winners with few; geometric mean − 1 = percent expectation per trade (GM 1.025 = 2.5% per trade irrespective of size); GM-average-trade is NEVER greater than the arithmetic average trade; judge systems on geometric average trade AND PRR, not just average trade.
- [formula/sizing] Geo. Avg. Trade (4.09) = G·(biggest loss/−f), where G = geometric mean − 1; biggest loss always negative. Example: GM 1.017238, biggest loss −$8,000, f=.31 → (0.017238)·(25,806.45) = $444.85.

### p.152 (actionable)
- [process/sizing] SIMPLER TWR METHOD (no explicit HPRs): starting value = |largest loss| ÷ test f (e.g., −600/.01 = $60,000); then chain working values: current W = (previous W ÷ starting value)·current trade + previous W (first trade's previous W = starting value); TWR = last working value ÷ starting value. Example P&Ls +100, −500, +1500, −600 at f=.01: 60100 → 59599.166667 → 61089.14583 → 60478.25437 → TWR = 60478.25437/60000 = 1.007970906.

### p.153 (actionable)
- [example/sizing] Same method at f=.02: starting value 30,000 → working values 30100, 29598.33, 31078.2465, 30456.68157 → TWR = 1.015222719; iterate f upward until TWR peaks; answers identical to the HPR method.
- [principle/sizing] VIRTUES OF OPTIMAL f: mathematical fact — facing the same favorable sequence, the optimal-f bettor's stake vs any other money-management bettor's stake grows ever larger, with wealth ratio → ∞ as probability → 1; expected time to reach a prespecified fortune is LESS with optimal f than any other system.

### p.154 (actionable)
- [table/sizing] Cost of Kelly-misuse over repeated passes of the 9-trade sequence: passes 1/10/40/100 (bets 9/90/360/900) — TWR f=.24: 1.096, 2.494, 38.694, 9313.312; TWR f=.16: 1.085, 2.261, 26.132, 3490.761; after 900 bets f=.16 made only 37.5% of what f=.24 made; at 999 trades f=.16 = 33.6% of f=.24.
- [rule/sizing] The Kelly formula must be specific to a single bet; averaging wins and losses across a trade stream cannot produce the true optimal f (f=.16 vs true .24 here).

### p.155 (actionable)
- [principle/sizing] Optimal f's edge is negligible short-run but grows geometrically with time/action; give the program time — do not expect short-run miracles.

### p.156 (actionable)
- [figure/sizing] Figures 4.3–4.6 construction: plot f values 0→1 at .05 intervals (X) vs TWRs (Y); each column's start value = biggest loss ÷ (−f); one unit bet per start value in stake; cell recursion = previous cell ÷ starting value × current bet + previous cell; TWR = last cell ÷ start value; 40-bet sequences differ per graph.
- [example/sizing] NON-QUANTUM (fractional) bets are allowed in the simulations: +1.2,−1 at f=.05 → start value 20; after +1.2 stake = 21.2 units, next bet = 21.2/20 = 1.06 units — fractional bets keep outcomes independent of starting stake size.
- [rule/sizing] Axiom: the greater the initial stake relative to the starting value (biggest loss/−optimal f), the closer integer betting comes to fractional betting (400-unit example: 21 vs 21.2 units = .952381% difference vs 6.0% at one start value); fractional betting represents the average of all possible integer-bet initial bankrolls, so the graphs are the composite of all integer-bet graphs.

### p.157 (actionable)
- [figure/sizing] Figure 4.3 (20 trials of +1.2,−1 = 40 bets), TWR row by f .05–.45: 1.15, 1.17, 1.06, 0.85, 0.60, 0.37, 0.20, 0.09, 0.04 (start values 20.00, 10.00, 6.67, 5.00, 4.00, 3.33, 2.86, 2.50, 2.22); full per-event equity table printed.

### p.158 (actionable)
- [table/sizing] Figure 4.3 columns f=.5–1.0: TWRs decay to 0 (equity destroyed as f approaches 1 with repeated +1.2/−1 cycles).
- [rule/sizing] With fractional bets allowed, TWR is identical regardless of starting stake: 20 units or 400 units (20 start values) both end TWR 1.15 at f=.05.
- [figure/sizing] Figure 4.4: same construction for +1.5,−1; Figure 4.5 (+2,−1): optimal f = .25 where TWR = 10.55 after 40 bets (20 sequences); betting 15% away from .25 dramatically cuts TWR (next page).

### p.159 (actionable)
- [figure/sizing] Figure 4.4 TWR row by f .05–.45: 1.52, 1.99, 2.24, 2.19, 1.85, 1.35, 0.84, 0.44, 0.19 (peak at f=.15 for +1.5,−1 over this sequence).

### p.160 (actionable)
- [table/sizing] Figure 4.4 columns f=.5–1: TWRs 1.00, 0.32, 0.08, 0.01, then .00 — rapid destruction.
- [analysis/sizing] +2,−1 lesson: at f=.1 or f=.4 (15% either side of optimal .25) TWR = 4.66 — less than half the 10.55 at .25 after only 40 bets; f=.1 → one bet per $10; f=.4 → one bet per $2.50 — BOTH make the same, while f=.25 (one bet per $4) makes more than twice either; in a 50/50 game paying 2:1, f=.5 breaks even and f>.5 loses — overbetting means eventual tap-out.

### p.161 (actionable)
- [figure/sizing] Figure 4.5 (20 trials of +2,−1) TWR row by f .05–.45: 2.41, 4.66, 7.37, 9.65, 10.55, 9.65, 7.37, 4.66, 2.41 — symmetric TWR pairs on either side of the .25 peak; full 40-event equity table printed.

### p.162 (actionable)
- [table/sizing] Figure 4.5 columns f=.5–1: TWRs fall from 1.00 at f=.5 toward 0.
- [example/sizing] Figure 4.6 game (+5,−1, 50/50): $2.50 stake per unit grows to $127,482 at optimal f=.4 after 40 bets; missing optimal by 20% (f=.6 or f=.2) yields less than ONE-TENTH of that; the game's ME = (5·.5)+(1·−.5) = 2, yet any f > .8 LOSES money in this extremely favorable game — correct quantity is terribly underrated.

### p.163 (actionable)
- [figure/sizing] Figure 4.6 (20 trials of +5,−1) TWR row by f .05–.45: 31.09, 404.27, 2812.80, 12089.26, 35065.14, 72570.64, 110897.31, 127482.36, 110897.31 (peak at f=.40; start values 20, 10, 6.67, 5, 4, 3.33, 2.86, 2.50, 2.22).

### p.164 (actionable)
- [table/sizing] Figure 4.6 columns f=.5–1: TWRs 72570.64, 35065.14, 12089.26, 2812.80, 404.27, 31.09, 1.00, 0.01, .00, .00, 0.00 — f=.8 exactly breaks this 5:1 game; f=.85+ destroys it.
- [rule/risk] DRAWDOWN AND LARGEST LOSS WITH f: f=1.00 → tapped out as soon as the biggest loss hits; f is bounded at 0 (nothing at stake) and 1 (lowest stake that loses 100%).
- [principle/risk] In independent trials the sequence producing a drawdown is arbitrary; you must assume the extreme worst case — all losses bunching together; experiencing one $2 drawdown in 6 tosses is no benchmark (next sequence is equally likely to be anything).

### p.165 (actionable)
- [figure/sizing] Figure 4.7 (10 sequences at −1, then 30 at +1) TWR row by f .05–.45: 2.59, 6.08, 13.04, 25.49, 45.49, 74.01, 109.43, 146.34, 175.66; full 40-event table printed.

### p.166 (actionable)
- [figure/sizing] Figure 4.7 columns f=.5–1: TWRs 374.51, 317.48, 232.30, 142.00, 69.12, 24.86, 5.83, 0.70, 0.03, .00, 0.00 — peak at f=.5 (text: you make LESS at f=.55 than at f=.5).
- [principle/risk] A $5 drawdown in 20 tosses predicts nothing about the next 20 — independent trials; the only estimating tool is losing-streak probabilities; drawdown is an absolute worst-case extreme question ("how far out on the adverse tail is the limit?") — answer: NO limit; all future tosses could go against you; assuming a maximum expected drawdown is an illusion propagated for peace of mind with no statistical significance.

### p.167 (actionable)
- [warning/risk] Under fixed-fractional trading, drawdown is absolutely meaningless as a design target — it is also a function of WHEN it happens (how big the account was when the DD began); drawdown under fixed fraction ≠ drawdown under constant-contract basis; measure a system's downside by its BIGGEST LOSING TRADE instead. DD is a sequence phenomenon (max DD on one trade = that trade is also the biggest loss).
- [rule/risk] THE WORST-CASE DD PROPERTY: the drawdown you can expect with fixed fractional trading, as a percentage retracement of equity, historically would have been AT LEAST AS MUCH AS f percent — f=.55 → historical DD ≥ 55% of equity (45% left at the trough). Mechanism: at optimal f, hitting the biggest loss alone produces DD = f (e.g., f=.55 with one contract per $10,000 → biggest loss $5,500 × contracts held → 55% equity loss at that instant); the DD may continue beyond it.
- [principle/risk] The better the system, the higher the f; the higher the f, generally the higher the drawdown (DD% can never be less than f).

### p.168 (actionable)
- [warning/risk] The paradox: a system good enough to generate a high optimal f will also show high drawdowns; optimal f gives maximum geometric growth AND "enough rope to hang yourself."
- [example/risk] CONSEQUENCES OF STRAYING FROM OPTIMAL f: blackjack "count the fives" system — edge up to ~3.6% with no fives remaining; optimal f ranges 0 → about .075–.08 per hand depending on fives left (dependent trials → variable fraction per deck scenario); $500 stake at $5 table: f=.08 → bet $40 on the next hand ($500/$62.50·$5, $62.50 = $5 max loss ÷ .08); betting $45 instead decreases performance with no benefit; the penalty grows geometrically with the length of the game.

### p.169 (actionable)
- [warning/risk] Betting $100 in the same blackjack situation puts you far right of optimal f — a losing situation over time even with perfect card knowledge; being near optimal f matters more than the size of your edge per hand.
- [figure/sizing] Figures 4.8–4.11: equity curves of 21 trades 1,2,1,−1,3,2,−1,−2,−3,1,−2,3,1,1,2,3,3,−1,2,−1,3 (optimal f = .6, biggest loss −3 → one unit per 5 in stake) from 10 units: constant contract = no growth/no roller-coaster; f=.3 (one unit per 10) slightly better; f=.6 (one per 5) far more growth; f=.9 (one per 3.33) rockets until drawdowns 7–12 then is beaten down so low recovery takes far longer, if ever.
- [rule/risk] Even AT optimal f, 80–95% equity erasure in bad drawdowns is not unusual for a market system; the distinguishing feature is recovery in short order to higher ground.

### p.170 (actionable)
- [parameter/sizing] Capitalization and adherence: optimal f requiring one contract per $5,000 → a $10,000 account adjusts quantity every 50% equity change; a $500,000 account every 1% — larger accounts can follow optimal f far more accurately; real-life dollars required per contract = the GREATER of initial margin or the optimal-f dollar amount (biggest loss/−f).
- [principle/sizing] Being at the right f matters more than how good the system is (provided it is profitable one-contract); trade-off for adhering finely: more frequent realignment (hourly > daily > weekly) is better but raises commissions, slippage, fees, and human-error costs; ideally realign near-continuously subject to those trade-offs; integer-quantity reality argues small accounts favor market systems requiring small equity fractions per contract, at the cost of multiples' execution costs (e.g., corn vs S&Ps).

### p.171 (actionable)
- [figure/sizing] Figure 4.8 caption: "Equity curve for 21 trades on a constant contract basis"; Figure 4.9 caption: "Equity curve for 21 trades with f = .30, or 1 contract for every 10 units in the stake" (charts referenced from p.169 discussion).

### p.172 (actionable)
- [figure/sizing] Figure 4.10 caption: "Equity curve for 21 trades with f = .60, or 1 contract for every 5 units in the stake"; Figure 4.11 caption: "Equity curve for 21 trades with f = .90, or 1 contract for every 3.33 units in the stake."

### p.173 (actionable)
- [principle/sizing] Constant-contract trading can never deliver geometric growth (and nobody realistically keeps constant size through quadrupling or halving), so "what quantity on the next trade" is inevitable for everyone; selecting an arbitrary quantity is a costly mistake — optimal f is factual and mathematically correct.
- [rule/sizing] Usable f range = zero to optimal f: higher f in range → greater return AND greater risk (DD extent, NOT frequency); lower f → less risk/return but higher probability the account is profitable (constant-contract accounts are more often profitable than fractional-f ones). Ziemba's Kelly articles: at smaller profit targets, HALF KELLY was more apt to reach the target before halving than full Kelly → fractional f = less variance in final outcome after X bets; picking any fraction in [0, optimal f] lets you set any risk/return trade-off.
- [example/sizing] Half-f implementation: divide the account into two equal parts, keep one in cash, apply optimal f to the trading half; also achievable via diversification into other markets/systems.

### p.174 (actionable)
- [warning/sizing] There is a price for being LEFT of the peak too (too few contracts): drawdowns reduce arithmetically but returns reduce GEOMETRICALLY — the price is not as steep as overshooting, so "if you must err, err to the left."
- [principle/sizing] Fractional f makes sense judged on time to reach a specific goal: often takes little longer than full f (depends on goal height and chosen fraction); if the priority is minimizing (time to goal × potential DD % retracement), fractional f is most likely right.
- [example/sizing] EQUALIZING OPTIMAL f setup: stream +2, −3, +10, −5 → raw optimal f = .17 (one unit per $29.41); but the P&Ls came from prices $20 (first two trades) and $50 (last two) while current price is $100 — raw dollar P&Ls are a poor proxy for the next trade's distribution; equalize to percentages first.

### p.175 (actionable)
- [formula/sizing] Equalization formulas: P&L% = Exit Price/Entry Price − 1 for longs (4.10a); P&L% = Entry Price/Exit Price − 1 for shorts (4.10b); or P&L% = P&L in Points/Entry Price for both (4.11). Adjust for costs: lower the exit price (longs, 4.10a) or raise it (shorts, 4.10b) by commissions+slippage; using (4.11), deduct commissions+slippage (in points) from the numerator.
- [example/sizing] Equalized stream for +2,−3,+10,−5 (all long): +.1, −.15, +.2, −.1; optimal f on equalized data = .09.
- [formula/sizing] f$ conversion (4.12): f$ = Biggest % Loss × Current Price × $ per Point ÷ (−f); example: (−.15 × 100 × 1)/−.09 = $166.67 → buy one share per $166.67 of equity (biggest % loss −.15, current price $100, $1 per point).

### p.176 (actionable)
- [example/sizing] Unit-size scaling: 100-share unit only changes $-per-point (100) → f$ = $16,666.67 per 100 shares; if price falls to $3: f$ = (−.15×3×1)/−.09 = $5 per share.
- [rule/sizing] Equalized optimal f does NOT change with current price (stays .09); f$ changes CONTINUOUSLY with price — with equalized f, position-size adjustments become more likely beneficial as price moves (raw-data f$ would not decline as a long stock declines).
- [formula/sizing] Equalized by-products all change: arithmetic average trade = mean % trade × current price (avg +.05 → $5/trade at $100; $.15 at $3); GAT = G·(Biggest Loss/−f) equivalently GAT = (geometric mean − 1)·f$.

### p.177 (actionable)
- [formula/sizing] Equalized threshold to the geometric: T = AAT/GAT × Biggest Loss/−f (4.13) = AAT/GAT × f$ (4.13a); T = threshold, AAT = arithmetic average trade, GAT = geometric average trade, f = optimal f (0–1); all three variables (AAT, GAT, f$) change continuously with the underlying's price.
- [formula/sizing] Daily HPR for portfolio work (4.14): Daily HPR = D$/f$ + 1; D$ = dollar gain/loss on 1 unit from previous day = (Tonight's Close − Last Night's Close) × Dollars per Point; f$ computed with LAST NIGHT'S CLOSE as the current price. Example: close $99 vs prior $102, biggest % loss −.15, f=.09 → f$ = (−.15×102×1)/−.09 = 170; Daily HPR = (−3/170)+1 = .9823529412.

### p.178 (actionable)
- [table/sizing] Equalized-vs-raw demonstration on the +2,−3,+10,−5 stream with price path 20→50, $10,000 start: equalized method (f=.09; f$ $33.33 then $83.33; shares 300, 318, 115.752, 129.642) ends $10,155.31; raw method (f=.17, f$ $29.41; shares 340.02, 363.14, 326.1, 436.98) ends $10,666.71 — the RAW f was better historically; but had all trades occurred at the current price ($100), the equalized optimal f would have made more.
- [principle/sizing] Equalize-or-not is a matter of beliefs, not mathematical fact: is a $2 move in a $20 stock equivalent to a $10 move in a $100 stock (percentage vs absolute pertinence)?

### p.179 (actionable)
- [principle/sizing] Author's position: probably better off with equalized data; trades made at dramatically different prices may not represent present trading regardless of equalization; if equalized vs raw optimal f differ materially, you are likely using too much data; when a real difference exists, OPT FOR THE EQUALIZED data — it is the fairer proxy for the next trade's outcome distribution (though raw f was the true optimum historically).
- [condition/sizing] Chronology matters: long buy 80/sell 100 = +25%; short sell 100/cover 80 = +20% — same prices, different percentage outcomes; assume future chronology resembles past; ignoring chronology (using exit price in the denominator for shorts) reduces the history's information content.

### p.180 (actionable)
- [principle/risk] Trade risk is a function of the trade's chronology — a further reason to keep (4.10a/b) chronology-sensitive formulas.
- [process/sizing] FINDING OPTIMAL f VIA PARABOLIC INTERPOLATION: maximize TWR in one dimension over f∈[0,1]; valid ONLY when the f curve has a single local extreme (Figure 4.12 shows a two-extreme failure case); input three (f, TWR) coordinate points and find the parabola's abscissa (4.15) as printed: ABSCISSA = X2 − .5·[(X2−X1)²·(Y2−Y3) − (X2−X3)²·(Y2−Y1)] / [(X2−X1)·(Y2−Y3) − (X2−X3)·(Y2−Y1)] (radical/paren placement reconstructed — verify against print).

### p.181 (actionable)
- [process/sizing] Interpolation procedure: superimpose a parabola over the f curve, recompute the abscissa, swap in the new curve point, repeat until successive abscissas differ by less than TOL; TOL = .005 typical (matches brute-force accuracy). Seed points: (0,0) and (1.0,0) plus an on-curve point at f = 1−TOL = .995. Example trades −1,−3,3,5: TWR(.995) = .017722 → first abscissa .5.
- [figure/sizing] Figure 4.12: "A function with two local extremes" — parabolic interpolation fails when more than one local extreme exists in the search range; the f curve's single peak is why the method is valid here.
- [table/sizing] Parabolic interpolation pass table (example −1,−3,3,5): pass 1 abscissa .5 (TWR 1.145833), then .499439 (1.146363), .426923 (1.200415), .410853 (1.208586), .387431 (1.218059), .375727 (1.22172), .364581 (1.224547), .356964 (1.226111), .350489 — convergence extremely rapid; the more peaked the TWR curve (more plays), the faster convergence.

### p.182 (actionable)
- [figure/sizing] Figure 4.13: parabolic interpolation illustrated on TWRs of 20 sequences of +2,−1 (optimal f .25): draw parabola through A(0,0), B (on-curve point), C(1,0); take abscissa → find its TWR → point D; redraw through A,B,D → abscissa → TWR → point E; continue until converged on the peak at f=.25.

### p.183 (actionable)
- [process/sizing] Zero-denominator patch (Java): dm = (x2−x1)·(y2−y3) − (x2−x3)·(y2−y1); if (dm == 0.0) dm = .00001; then abscissa = x2 − 0.5·(((x2−x1)²·(y2−y3) − (x2−x3)²·(y2−y1))/dm) — "fast and dirty" patch that does not detract from integrity.
- [formula/sizing] Local-minimum variant (upward-opening function, e.g., Y = X²): same abscissa equation but with a PLUS sign on X2 instead of minus; still requires exactly one local minimum in range.

### p.184 (actionable)
- [formula/sizing] THE NEXT STEP — probability-weighted HPR (4.16): HPR = (1 + ((A/W)/f))^P, where A = outcome of the scenario, P = probability of the scenario, W = worst outcome among all n scenarios, f = test f value (bracket layout reconstructed — verify against print).
- [formula/sizing] Scenario TWR (4.17): TWR = ∏ᵢ₌₁ᵀ (1 + ((Ai/W)/f))^Pi over T scenarios; geometric mean HPR (4.18): G = TWR^(1/Σpi) (root index = sum of probabilities). Footnote: in this formulation TWR has no special meaning — merely an interim value for finding G, kept for consistency (unlike the 1990 formulations).

### p.185 (actionable)
- [formula/sizing] Combined scenario form (4.18a): G = [∏ᵢ₌₁ᵀ (1 + ((Ai/W)/f))^Pi]^(1/ΣPi); T = number of different scenarios; W = worst outcome of all n scenarios. Properties: reduces to the Kelly answers for Bernoulli data; reduces to the trade-stream formulas when each of T trades gets probability 1/T; maximizes expected log growth of any starting quantity with exponential growth.
- [analysis/risk] SCENARIO PLANNING rationale: professional forecasters are notoriously wrong; people are over-optimistic individually AND in groups; straight-line single-outcome forecasting leaves decision-makers extremely vulnerable to unpleasant surprises.

### p.186 (actionable)
- [definition/risk] A scenario = one possible forecast, a story about one way the future might unfold; scenario planning = a collection of scenarios covering the spectrum (complete coverage impossible — cover as many as possible); it prepares you for the unexpected and recognizes "certainty is an illusion."
- [process/risk] Scenario-planning procedure (qualitative part): brainstorm possible scenarios (raw-material shortage, competitor failure, new competitor, demand surge, war, nuclear war…); assign each scenario a goal — which need not be positive (bleak scenario → goal = damage control); draw up contingency plans per scenario; it forces plans before the fact.
- [principle/sizing] Hand-in-glove fit with optimal f: existence confines you to one scenario at a time, so scenario planning forces today's resource-allocation decision under tomorrow's possible scenarios — quantifying scenario planning is "the true heart" of it.

### p.187 (actionable)
- [checklist/sizing] Scenario quantification prerequisites: 1) define each UNIQUE scenario; 2) assign a probability 0–1 that is unique/non-cumulative (overlapping scenarios must be netted: bankruptcy .15 including foreign-competition-takeout .07 → amend bankruptcy to .08); 3) the sum of all scenario probabilities must equal EXACTLY 1 (not 1.01, not .99); 4) assign each scenario a numeric outcome result (dollars, utility units — output units = input units); 5) at least one scenario must have a NEGATIVE outcome — mandatory; 6) arithmetic mathematical expectation (Σ outcome×probability, Eq 1.01a) must be > 0 to apply optimal f (footnote: later portfolio use allows negative-ME components).

### p.188 (actionable)
- [warning/risk] Cover ~99% of the outcome spectrum; broaden scenarios to keep the count manageable; AVOID the classic 3-scenario pitfall (optimistic / pessimistic / unchanged) — too crude, as useless as finding optimal f from only 3 trades; correct scenario count = "as many as you can and still manage them."
- [table/risk] Coin toss as a 2-scenario spectrum: Heads .5/+2; Tails .5/−1. XYZ Manufacturing country-entry example table: War .1/−$500,000; Trouble .2/−$200,000; Stagnation .2/$0; Peace .45/$500,000; Prosperity .05/$1,000,000; Sum 1.00.

### p.189 (actionable)
- [example/sizing] XYZ validity check: probabilities sum to 1, at least one negative result, arithmetic ME = (.1·−500,000)+(.2·−200,000)+… = $185,000 > 0 → technique usable. Note: single-most-likely-outcome planning would act as if peace were certain.
- [process/sizing] Scenario-HPR computation at a test f (walkthrough at f=.01): worst outcome ÷ −f = −500,000/−.01 = 50,000,000 (negative÷negative = positive); each scenario outcome ÷ that divisor (War: −500,000/50,000,000 = −.01); add 1 (1 + −.01 = .99); raise to the scenario's probability: .99^.1 = .9989954713.

### p.190 (actionable)
- [example/sizing] Remaining scenario HPRs at f=.01: Trouble −200,000/50,000,000 = −.004 → .996^.2 = .9991987169; Stagnation 1.0; Peace 1.004487689; Prosperity 1.000990622; multiply all → interim TWR = 1.003667853.

### p.191 (actionable)
- [example/sizing] Since ΣPi = 1, geometric mean = TWR (raise to power 1); loop f (.02, .03, …) until the geometric mean peaks: optimal f = .57 with GM = 1.1106; capital commitment = worst outcome ÷ −f = −500,000/−.57 = $877,192.35; committing less than this = beyond the peak (the too-many-contracts condition); committing more = the too-few-contracts condition; re-derive as scenarios/outcomes/probabilities evolve.
- [rule/sizing] Three legitimate sources of scenario sets: 1) outcomes a given trade may take (single item only — violates uniform holding-period rule for portfolios); 2) a known distribution of price outcomes (e.g., Normal: scenario "between +2 and +3 SD over next holding period" has probability .9986 − .9772 = .0214); 3) distributions of possible monetary outcomes for trading ONE unit under the given market approach over the next holding period — the author's preferred method, lending itself to portfolio construction.

### p.192 (actionable)
- [rule/sizing] Whatever the source: constantly update scenarios, outcomes, and probabilities as conditions change; always enter the next holding period at what the formulas CURRENTLY say is optimal (blackjack-deck analogy). For stock-market scenarios, the resulting f IS the correct equity percentage to hold in the market (f=.65 → 65% in stocks, 35% cash) for greatest long-run geometric growth; output accuracy is only as good as scenario/probability/payoff inputs.
- [example/risk] The same scenario process doubles as an alternative parametric per-trade technique (fundamentals-based trades; municipal bond held short of maturity; commodity trade decisions).

### p.193 (actionable)
- [table/sizing] Soybean trade scenario table (cents/bushel): Best-case outcome .05/+150; Quite likely .4/+10; Typical .45/−5; Not good .05/−30; Disastrous .05/−150 → optimal f = .02 → one contract per $375,000 of equity ($7,500 biggest loss ÷ .02) = risking 2% of stake on the trade.
- [rule/sizing] For each trade — whatever the decision basis (Elliott Wave, weather…) — maximize long-run geometric growth by assuming the same scenario parameters repeat infinitely; going right of the peak (one contract per $300,000) makes LESS long-run than one per $375,000; when a decision offers multiple scenario sets, pick the set with the GREATEST geometric mean at its optimal f.

### p.194 (actionable)
- [example/sizing] White-vs-black decision example: WHITE scenarios A .3/−20, B .4/0, C .3/+30 → ME $3.00, optimal f .17, GM 1.0123; BLACK scenarios A .3/−10, B .4/+5, C .15/+6, D .15/+20 → ME $2.90, optimal f .31, GM 1.0453. BLACK is the correct decision despite lower arithmetic ME: 4.53% vs 1.23% per play — with reinvestment black makes more than 3× white's average growth.

### p.195 (actionable)
- [rule/sizing] Choose by greatest ARITHMETIC ME only when the money risked will NOT be reinvested; since money made/lost affects future stake, decide by greatest GEOMETRIC MEAN — treating each contest as if played infinitely into the future (dependent-trials/blackjack analogy).
- [principle/sizing] Generalization: whenever an event's outcome affects subsequent events, maximize for greatest geometric expectation; only when outcomes have no effect on later events maximize arithmetic expectation. Arithmetic ME ignores dispersion between scenario outcomes → can mislead under reinvestment; the geometric method is inherently more conservative (geometric mean ≤ arithmetic mean, so it never positions larger than the ME-based choice) and superior asymptotically.

### p.196 (actionable)
- [rule/sizing] Creating scenarios from empirical data bins = a HYBRID between empirical and parametric optimal-f techniques ("parametric techniques" vs the earlier "Empirical Techniques"); if the distributional form is known, use it with its probabilities.
- [figure/sizing] Figure 4.14: scenario spectrum for a simple coin toss in which tails wins; Figure 4.15: scenario spectrum with multiple scenarios (probability mass plotted across the worst-to-best scenario axis).
- [definition/sizing] SCENARIO SPECTRUM: a set of scenarios aligned left-to-right from worst outcome to best, with probabilities ranging 0%–100%; XYZ spectrum with Prob×Result column: War −$50,000; Trouble −$40,000; Stagnation $0; Peace +$225,000; Prosperity +$50,000; Expectation $185,000.

### p.197 (actionable)
- [checklist/risk] A VALID scenario spectrum satisfies: A. at least one scenario with a negative result; B. probabilities sum to exactly 1.00; C. scenarios within the spectrum do NOT overlap/encapsulate each other (stagnation = peace with zero growth; peace = peace with at least some growth — separate, not nested).
- [rule/portfolio] CRITICAL: all scenarios in a spectrum must pertain to outcomes of ONE holding period (day/week/quarter/month/year — any length, but decided); all scenario spectrums used together must be for the SAME holding-period length (one day chosen → every scenario in every spectrum addresses the next day).

### p.198 (actionable)
- [formula/sizing] Ch.5 Characteristics of Optimal f — OPTIMAL f FOR SMALL TRADERS JUST STARTING OUT (5.01): A = MAX{(Biggest Loss/−f), (Margin + ABS(Drawdown))}; A = dollars to allocate to the FIRST contract; f = optimal f (0–1); Margin = initial speculative margin for the contract; Drawdown = historic maximum drawdown (one-unit basis).

### p.199 (actionable)
- [process/sizing] Small-account procedure: allocate A to contract #1; each day subtract A from equity, divide the remainder by (Biggest Loss/−f), round DOWN to integer, then ADD 1 → number of contracts. Worked example (f=.4, biggest loss −$3,000, max DD −$6,000, margin $2,500): A = MAX{7500, 2500+6000} = $8,500; equity $22,500 → 22,500−8,500 = 14,000; 14,000/7,500 = 1.867 → INT = 1 → +1 = 2 contracts (plain optimal f would have said 3).
- [principle/sizing] Rationale: account can experience the full historic max drawdown again and still cover initial margin on another trade; unlikely to start trading at the beginning of a new historic DD; works at any equity size (larger equity → answers converge; less likely to fall to one contract).

### p.200 (actionable)
- [formula/sizing] THRESHOLD TO GEOMETRIC (5.02): T = AAT/GAT × Biggest Loss/−f; T = equity level at which to switch from constant-contract to the next fixed-fractional contract; AAT = arithmetic average trade, GAT = geometric average trade, f = optimal f (0–1). By-product of the optimal-f calculation; 2:1 coin toss: AAT .50, GAT .2428, biggest loss −1, f .25 → T = .50/.2428 × 4 = 8.24 → go to two bets at $8.24 equity, not $8.
- [principle/sizing] Why: at $8 equity, two bets yield 2×.2428 = $.4856/play vs $.50 from one bet — better to wait; optimal f assumes infinitely divisible contracts which real life forbids; the trough of the threshold-to-geometric curve occurs AT the optimal f (lowest equity level to step up).

### p.201 (actionable)
- [figure/sizing] Figure 5.1: "Threshold to the geometric for 2:1 coin toss" — trough of the curve at the optimal f.
- [rule/sizing] Threshold with unit size > 1: valid ONLY if you do NOT trim back units on the downside before switching into the geometric mode (pre-switch trading is assumed constant-unit). Example: 400-unit stake, f$ = $4 → start with 100 bets; threshold $8.24 → 101 bets at equity $404.24; conversion formula (5.02a): Converted T = EQ + T − (Biggest Loss/−f).

### p.202 (actionable)
- [example/sizing] Converted T worked: 400 + 8.24 − (−1/−.25) = 400 + 8.24 − 4 = 404.24; trade constant 100 contracts until equity hits $404.24, regardless of remaining equity; if equity drops below the threshold after crossing, revert to constant 100-contract basis until the threshold is crossed again.
- [warning/sizing] Drawback: you cannot trim back below the geometric threshold on the downside; advancing 2→3 contracts is invalid unless you accept never trimming; not trimming → lower TWR asymptotically than full optimal f, greater drawdowns, higher risk of ruin.

### p.203 (actionable)
- [rule/sizing] Threshold-to-geometric is beneficial ONLY when: starting from the lowest denomination (one contract → two), arithmetic average trade > 2× geometric average trade, and fractional units are impossible to trade; precursor to "Continuous Dominance" (Chapter 10).
- [principle/portfolio] ONE COMBINED BANKROLL VS SEPARATE BANKROLLS: trading multiple market systems simultaneously does better asymptotically with ONE combined bankroll for sizing (hence daily recapitalization of subaccounts). Worked example: two 2:1/50% systems, $100 split $50/$50, POSITIVE correlation, f = $1 per $4 per bank → each bank +21.19140, total +$42.38.

### p.204 (actionable)
- [example/portfolio] Same two systems from a COMBINED bank of 100 (f = $1 per $8 of combined stake), positive correlation → total net profit still $42.38; SEPARATE bankrolls under NEGATIVE correlation → also $42.38 total (each bank +21.19140) — separate banks are correlation-insensitive.

### p.205 (actionable)
- [example/portfolio] COMBINED bank under NEGATIVE correlation → net profit $102.73 on $100 (vs $42.38 for separate banks) — dramatically improved; conclusion: with fixed fractional trading, operate from a single combined bank.
- [example/sizing] TREAT EACH PLAY AS IF INFINITELY REPEATED (dependency): like-begets-like system, 2:1 payoff; after a WIN, P(win) = .55 → f = ((2+1)·.55−1)/2 = .325.

### p.206 (actionable)
- [formula/sizing] After a LOSS the system's next-play win probability is .45 → f = ((2+1)·.45−1)/2 = .175 (note: book prose says "45% chance of the next play's being a loss" while the formula uses .45 as the win probability — treat .45 as P(win|loss); verify against print). Bet one unit per 3.076923077 units of stake after a win; one unit per 5.714285714 units after a loss (biggest loss −1 ÷ −f).
- [rule/sizing] If P(win|loss) = .3: ME = (.3·2)+(.7·−1) = −.1 → negative ME → no optimal f → don't take the play; bet the optimal amount only after wins; with dependency present, SEGREGATE the market system's trades by dependency and treat each segregated set as a separate market system.
- [example/portfolio] Simultaneous wagering: two 2:1/50% systems, correlation zero (irrelevant to the point): traded together the joint optimal f = .23 → one bet per 4.347826087 units; when System B (trading only 2/3 of the time) sits out, use the standalone optimum for the lone play (f=.25, one per 4) — apply to each configuration the f that maximizes it as if infinitely repeated.

### p.207 (actionable)
- [example/portfolio] 1,000-unit combined-bank demonstration: (a) all plays at joint f (1 per 4.347826087): 770.00 → 947.10 → 1,164.93 → 1,700.80 → 918.43 → 1,763.39; (b) lone-A plays at A's own optimum (1 per 4), simultaneous plays at joint f: 750.00 → 922.50 → 1,134.67 → 1,702.01 → 919.09 → 1,764.65 — a slight gain from per-play optimization, growing as trades elapse (footnote: joint optimal-f method is Chapter 9's).

### p.208 (actionable)
- [principle/portfolio] Portfolio extension: trade at the optimal levels for the combination of components actually in the market at the time (or the single component alone), as if that combination were traded an infinite number of times into the future.
- [analysis/portfolio] EFFICIENCY LOSS IN SIMULTANEOUS WAGERING: two zero-correlation 2:1 games played simultaneously, f = 1 per 4.347826 → bank 100 ends 156.86 after 4 simultaneous plays; the SAME 8 outcomes played sequentially in one game (System C, f = 1 per 4.00) ends 160.18 — same optimal-f basis, different result.

### p.209 (actionable)
- [principle/portfolio] Cause of the efficiency loss: inability to recapitalize after every single wager (simultaneous 2-bet case recapitalizes 3 times vs 7 in the sequential 8-bet case). Positive (+1.00) correlation case: joint optimal f = 1 per 8.00 → bank 100 → 126.56 after 4 plays.

### p.210 (actionable)
- [principle/portfolio] Perfect +1.00 correlation: TWR 1.2656 → geometric mean 1.2656^(1/4) = 1.06066 — IDENTICAL to the single-bet case at its own optimum; as correlation drops below +1.00 the growth rate INCREASES; adding any positive-ME market system never decreases total growth per time period, no matter how high the correlation. −1.00 correlation: no losing play possible → optimal bet is infinitely large (illustrated conservatively at 1 per 4 → 160.18).

### p.211 (actionable)
- [warning/portfolio] Two takeaways: (1) efficiency loss exists in simultaneous betting/portfolio trading (no recapitalization between components' outcomes); (2) combining positive-ME systems never reduces growth per period — but with many systems (e.g., 10) a simultaneous loss round can be TERMINAL because size could not be trimmed between the losses.
- [rule/portfolio] Gain from adding a market system to the portfolio iff: correlation < 1 with positive ME, OR negative ME with low-enough correlation to the other components to more than compensate; marginal geometric-mean benefit per added system decreases while efficiency loss grows — past some point another system does more harm than good.
- [formula/sizing] TIME REQUIRED TO REACH A SPECIFIED GOAL: from EGM identity, SD² = AHPR² − EGM² (i.e., SD = √(AHPR² − EGM²); EGM = √(AHPR² − SD²) — radicals lost in text layer, verify); and AHPR = 1 + (ME/f$) (5.03), ME = arithmetic expectation in units, f$ = biggest loss/−f.

### p.212 (actionable)
- [example/sizing] 2:1 coin-toss values: AHPR = 1 + (.5/4) = 1.125; SD² = 1.125² − 1.06066² = .140625364 → SD = √.140625364 = .3750004853 (an ESTIMATE — derived via estimated GM; not exact but close enough).
- [formula/sizing] Fractional-f HPR conversions: FAHPR = (AHPR − 1)·FRAC + 1 (5.04); FSD = SD·FRAC (5.05); FGHPR = √(FAHPR² − FSD²) (5.06); FRAC = fraction of optimal f being solved for.

### p.213 (actionable)
- [example/sizing] Half f (FRAC=.5) of the coin-toss game: FAHPR = (1.125−1)·.5+1 = 1.0625; FSD = .3750004853·.5 = .1875002427; FGHPR = √(1.0625² − .1875002427²) = √1.093749909 = 1.04582499 → half f = .125 (one bet per $8) vs full f .25 (one bet per $4): 1.125/1.06066/.3750004853 → 1.0625/1.04582499/.1875002427.
- [formula/sizing] Expected number of trades to reach a goal (5.07): T = ln(Goal)/ln(Geometric Mean); Goal = target as a TWR multiple on starting stake; equivalently T = log base geometric-mean of the Goal (5.07a); trades elapsed used interchangeably with time.

### p.214 (actionable)
- [example/sizing] Doubling the stake (Goal=2): full f → T = ln2/ln1.06066 = 11.76993 trades; half f → T = ln2/ln1.04582499 = 15.46996 trades — 31.44% longer to reach the goal, for half the drawdown and half the variance.
- [warning/sizing] But compounding diverges: after 12 plays full f = 2.02728259× vs half f = 1.712017427×; at 16 trades half f doubles (2.048067384×) while full f = 2.565777865×; by trade 100: half f 88.28796546× vs full f 361.093016×. "Time truly is of the essence" — T-bills reach a goal with minimum drawdown/variance too; the only thing fractional f sacrifices is time-to-goal, and time is everything; smaller fraction → smoother equity curve, less time in worst-case drawdown.

### p.215 (actionable)
- [rule/system_design] COMPARING TRADING SYSTEMS: performance is two-dimensional — (a) geometric mean at the optimal f (higher = superior) and (b) the optimal f itself (lower = superior, since f = minimum expected historical drawdown as % equity retracement); geometric mean implies nothing about drawdown; optimal f implies nothing about return; systems can also be compared across different f fractions (one at half f vs another at full f).
- [example/system_design] System A (GM 1.05, f=.8) vs System B (GM 1.025, f=.4): A at half f has the same 40% minimum historical DD as B at full f, yet A's GM at half f still exceeds B's GM at full f → A is superior.
- [principle/system_design] Positive ME (GM > 1 at optimal f) remains the prerequisite for "make all the money you want through money management"; the RATE of growth = GM at the f level employed; the variability en route = a function of the f employed.

### p.216 (actionable)
- [warning/sizing] TOO MUCH SENSITIVITY TO THE BIGGEST LOSS: recurring criticism — today's contract count should not hinge on one past bad trade; volatility-adjustment algorithms assume the |largest loss| grows faster than volatility (quadratic-ish, usually measured as average daily range or |daily net change| of recent weeks) — but the relationship is NOT deterministic (volatility X today ⇒ largest loss ≈ X·Y, not exactly).
- [example/sizing] Footnote: options and known-max-loss situations solve this — buying puts/calls against (or instead of) the underlying floors the loss; if maximum possible loss is known in advance (day trade), f$ = dollars at risk per unit ÷ f exactly; example: f=.4, today's stop $900 → one unit per $2,250 of equity.

### p.217 (actionable)
- [warning/risk] Exogenous shocks: overnight events can lock-limit against you for days (or gap enormously without price limits) with no prior volatility telegraph — such events are as old as trading itself; do NOT "shrink" the largest historical loss to reflect current low volatility; a future loss larger than the historical largest is always possible regardless of current volatility.
- [rule/risk] Empirical optimal f is unavoidably a function of the past largest loss; the remedy is parametric techniques that BUDGET for a greater future loss; scenario planning is one such solution, applicable to empirical or parametric derivation.
- [definition/risk] THE ARC SINE LAWS AND RANDOM WALKS (setup for drawdown study): applicability requires the P&L stream to be near-random (test by runs test and linear/serial correlation coefficient); the more the stream deviates from random, the less these laws pertain.

### p.218 (actionable)
- [condition/risk] Arc sine law assumptions: win/loss amounts known in advance, equal, and constant ($1 per play); 50% win / 50% loss; mathematical expectation zero — exact ONLY for that simplified game; apply to trading "in spirit."
- [definition/risk] Positive territory = equity curve above the X axis, or on the X axis when the previous point was above; negative territory = below, or on the axis coming from below. Intuition says time above/below should split ~50/50 — it does not.
- [formula/risk] First arc-sine distribution (5.08): Prob ∼ 1/π × 1/√(K·(N−K)) — probability of spending K of N events in positive territory (∼ = equality in the limit as K or N−K → ∞; radical placement reconstructed — verify against print). Footnote: K=0 and K=N probabilities obtained by summing K=1…N−1, subtracting from 1, halving the remainder.

### p.219 (actionable)
- [table/risk] N=10 toss probabilities of K periods in positive territory: K0 .14795; K1 .1061; K2 .0796; K3 .0695; K4 .065; K5 .0637; K6 .065; K7 .0695; K8 .0796; K9 .1061; K10 .14795 — being positive exactly 5 of 10 is the LEAST likely single outcome; all-or-none (K=0 or K=10) the most likely.
- [formula/risk] First arc sine law (5.09): for fixed A (0<A<1), as N→∞, Prob{(K/N) < A} = (2/π)·sin⁻¹(√A); good approximation even at N=20; implications: with probability .1 the equity curve spends 99.4% of the time on one side of origin; with probability .2 → 97.6%; with probability .5 → more than 85.35% on one side — "just how perverse the equity curve of a fair coin is."

### p.220 (actionable)
- [principle/risk] Second arc sine law: the maximum (or minimum) of the equity curve most likely occurs at the ENDPOINTS and least likely at the center — same distribution as time spent on one side; the probability of the max/min at point K is again Eq (5.08); N=10 table identical to p.219 (.14795 at K=0/10 down to .0637 at K=5).
- [analysis/risk] TIME SPENT IN A DRAWDOWN (section opens): because trading violates the arc-sine assumptions (unequal/variable payoffs, non-random streams), the laws do not apply in the pure sense — but they do apply in spirit (drawdown time is dominated by extremes at the ends of the equity curve, not the middle).

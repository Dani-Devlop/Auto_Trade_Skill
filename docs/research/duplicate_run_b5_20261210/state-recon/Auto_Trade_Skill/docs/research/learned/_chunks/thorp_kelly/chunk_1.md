# chunk_1 pages 1-44

Source: Edward O. Thorp, "The Kelly Criterion in Blackjack, Sports Betting, and the Stock Market," Handbook of Asset and Liability Management, Vol. 1, ch. 9 (Elsevier, 2006), pp. 385-428 (pdf pages 1-44). This is the PARAMETRIZED-KELLY source: all Kelly sizing formulas captured with variables, units, and scope.

## Coverage
- actionable: 42 pages (2-43)
- skipped: 2 pages (1: title page + table of contents only, no substantive content; 44: references/bibliography)

## Distilled notes

### p.2 (actionable)
- [definition/portfolio] Kelly criterion defined as maximizing the expected value of the logarithm of wealth ("maximize expected logarithmic utility"); aliases: geometric mean maximizing portfolio strategy, growth-optimal strategy, capital growth criterion. Use for alias resolution. (p.2)
- [principle/sizing] Two-stage framing of gambling/investing: stage 1 find positive-expectation bets (excess risk-adjusted return); stage 2 decide how much capital to bet. Chapter subject is stage 2, money management. (p.2)
- [analysis/portfolio] Practical pedigree: Thorp initiated practical Kelly use for blackjack card counting (Beat the Dealer, 1962) and reports 30 years / ~$80 billion worth of securities "bets". (p.2)

### p.3 (actionable)
- [definition/psychology] Alternative sizing objectives: (a) minimize probability of total loss within N trials; (b) maximize probability of reaching a fixed goal on/before N trials (Browne 1996); (c) utility maximization. Kelly = utility U(x) = log x with log 0 = -infinity, non-decreasing. (p.3)
- [warning/analysis] Log utility is unbounded above, so a modified St. Petersburg paradox still applies even to the Kelly criterion — do not treat Kelly as paradox-free. (p.3)
- [principle/sizing] Blackjack even-money, one-hand-at-a-time Kelly recipe: bet a fraction of current capital equal to your expectation; in practice adjusted DOWN for negative-EV "waiting bets", for higher variance from payoffs above 1:1, and for multi-hand play. (p.3)
- [analysis/system_design] Intellectual lineage: Bernoulli (log x, St. Petersburg) -> Kelly 1956 (remarkable properties of log) -> Breiman 1961 (general proofs) -> Markowitz 1959 (securities application) -> McEnally 1986 (finance view/history). Thorp learned of Kelly via Claude Shannon at M.I.T., 1960. (p.3)

### p.4 (actionable)
- [formula/sizing] Setup: even-money bets on a biased coin, win prob p > 1/2, lose prob q = 1-p, initial capital X0, bet Bk on trial k, Tk = +/-1: Xk = X_{k-1} + Tk*Bk and E(Xn) = X0 + sum_k (p-q)E(Bk). Maximizing E(Xn) forces Bk = all capital; ruin probability 1 - p^n -> 1 as n -> infinity. Units: fraction of capital per trial. Scope: even-money independent trials. (p.4)
- [rule/risk] Bold betting (maximize expected gain) gives almost-sure ruin; timid betting (minimum bet, minimizes gambler's ruin per Feller) also minimizes expected gain. Both extremes unattractive — motivates an intermediate, asymptotically optimal strategy (Kelly 1956). (p.4)
- [formula/sizing] Fixed-fraction betting Bk = f*X_{k-1}, 0 <= f <= 1 (capital assumed infinitely divisible): after n trials Xn = X0(1+f)^S (1-f)^F where S = wins, F = losses, S+F = n. For 0 < f < 1, Pr(Xn = 0) = 0, so gambler's-ruin ruin is impossible; "ruin" is redefined as lim_{n->inf} Pr(Xn <= eps) = 1 for arbitrarily small eps > 0. (p.4)
- [condition/backtest] Infinite divisibility assumption: harmless in practice; with a minimum bet unit, standard-sense ruin becomes possible but is "negligible" when the minimum bet is small relative to initial capital (Thorp & Walden 1966). (p.4)

### p.5 (actionable)
- [formula/sizing] Growth-rate definitions (even money): realized rate G_n(f) = (1/n) log(Xn/X0) = (S/n) log(1+f) + (F/n) log(1-f); expected rate g(f) = E G(f) = p log(1+f) + q log(1-f). Maximizing g(f) is equivalent to maximizing E log Xn for fixed n. Units: log-growth per trial (dimensionless; multiply by trials for total log growth). (p.5)
- [formula/sizing] Even-money discrete Kelly fraction: g'(f) = (p - q - f)/[(1+f)(1-f)] = 0 gives f* = p - q. Second derivative g''(f) = -p/(1+f)^2 - q/(1-f)^2 < 0, so the maximum is unique. Scope: even-money payoffs only. (p.5)
- [formula/risk] Value at optimum and overbet boundary: g(f*) = p log p + q log q + log 2 > 0; there is a unique f_c with 0 < f* < f_c < 1 and g(f_c) = 0; g(f) -> -infinity as f -> 1 (a full-capital loss wipes out the bankroll). (p.5)
- [figure/sizing] Figure 1: canonical graph of g(f) vs f — starts at g(0)=0, unique peak at f*, crosses zero at f_c, plunges to -infinity as f -> 1. The reference picture for explaining overbetting risk. (p.5-6)
- [formula/analysis] Theorem 1 (Kelly advantages; (i)-(iii),(vi) proved in Thorp 1969, (iv),(v) in Breiman 1961): (i) g(f) > 0 => Xn -> infinity a.s.; (ii) g(f) < 0 => Xn -> 0 a.s.; (iii) g(f) = 0 => limsup Xn = infinity and liminf Xn = 0 a.s.; (iv) Kelly wealth versus any "essentially different" strategy grows without bound in ratio; (v) Kelly asymptotically minimizes expected time to reach any fixed goal C; (vi) with per-trial win prob p_i (1/2 < p_i < 1), E log Xn is maximized by fraction f_i* = p_i - q_i each trial, even when edges change trial to trial. (p.5-6)

### p.6 (actionable)
- [figure/sizing] (Fig. 1 rendered here; see p.5 note.) Axis labels garbled in OCR but the shape/turning points are the content. (p.6)
- [rule/risk] Interpretation of Theorem 1: f in (0, f_c) => fortune exceeds any fixed bound eventually except finitely many terms; f > f_c => ruin almost sure; f = f_c => a.s. wild oscillation between 0 and +infinity (explicitly contradicts a claim that Xn -> X0 at f = f_c). "Essentially different" strategy = one where E ln Xn* - E ln Xn grows faster than the s.d. of ln Xn* - ln Xn, so P(Kelly ahead) -> 1. (p.6)
- [formula/sizing] Theorem 1(vi) generalized Kelly-per-trial rule: choose fraction f_i* = p_i - q_i on trial i to maximize E log(1 + f_i U_i); validity for time-varying probabilities. Scope: even-money binomial returns per trial. (p.6)

### p.7 (actionable)
- [example/sizing] Example 2.1 (p = .53, even money): f* = .53 - .47 = .06 — bet 6% of current capital per play; betting less grows slower; betting more (up to f_c) also grows slower. Solving .53 log(1+f) + .47 log(1-f) = 0 gives f_c = .11973 — beyond ~12% fraction, downward fluctuations drive capital to zero a.s. g(f*) = .001801 per bet; doubling time: .001801n = log 2 => n ~= 385 bets. (p.7)
- [formula/sizing] Unequal payoff Kelly: win b units per unit wagered with prob p, lose 1 unit with prob q, with pb - q > 0: g(f) = p log(1 + b f) + q log(1 - f); maximizing gives f* = (b p - q)/b. Scope: one binary payoff per trial, loss capped at stake. (p.7)
- [formula/sizing] General binary Kelly: win b w.p. p, lose a w.p. q; expectation m = b p - a q; if m > 0 then f* = m/(a b). Covers cases where loss exceeds stake (futures, short sales, credit); motivated by E.L. Bruce short squeeze (Thorp & Kassouf 1967). (p.7)
- [condition/backtest] Discrete-bet objection handled: with a minimum allowed bet, ruin in the standard sense is possible but negligible when min bet << initial capital; this section follows Rotando & Thorp (1992). (p.7)

### p.8 (actionable)
- [formula/risk] Brownian-motion line-crossing formula (3.1), the workhorse: for standard Brownian motion X(t), P( sup_{0<=t<=T} [X(t) - (a t + b)] >= 0 ) = N(-alpha - beta) + e^{-2ab} N(alpha - beta), where alpha = a*sqrt(T), beta = b*sqrt(T), N = standard normal CDF. Thorp: "the most useful single fact" he knows for gambling and financial-derivative problems (from Howard Tucker, 1974; derivation in Appendix B). Scope: continuous-time diffusion approximation. (p.8)
- [parameter/sizing] Goal-problem setup: i.i.d. trials Y_i = +1 w.p. p > 1/2 (p < 1 assumed), -1 w.p. q; fixed fraction f, 0 < f < 1; bankroll V_k after k trials, V0 = 1 w.l.o.g.; goal C > 1; target quantity P(V_k >= C for some 1 <= k <= n). (p.8-9)
- [figure/analysis] Figure 2: geometry of Brownian motion crossing the line a*t + b starting at (0, b); reused in Appendix C for expected goal time. (p.8)

### p.9 (actionable)
- [formula/sizing] Per-trial log-growth moments with fraction f: E ln(1 + Y f) = p ln(1+f) + q ln(1-f) =: m = g(f); Var[ln(1 + Y f)] = s^2 = p q { ln[(1+f)/(1-f)] }^2. Both dimensionless per trial; f is a fraction of bankroll. (p.9)
- [formula/sizing] Aggregate and reduction to BM: over n trials drift = m*n, variance = s^2*n; V_k >= C iff sum_{i<=k}[ln(1+Y_i f) - m] >= ln C - m k. Continuous approximation: replace by BM with T = s^2 n, b = ln C, a = -m/s^2, hence alpha = m*sqrt(n)/s and beta = ln C/(s*sqrt(n)) in formula (3.1); approximation good only for large n (normal approximation to binomial). (p.9-10)

### p.10 (actionable)
- [parameter/sizing] Substitution recap into (3.1): T = s^2 n; b = ln C; a = -m/s^2; alpha = m*sqrt(n)/s; beta = ln C/(s*sqrt(n)). This is the recipe for all goal/reachability computations. (p.10)
- [example/sizing] Example 3.1 (Hecht-optimal fraction): C = 2, n = 10^4 trials, p = .51, q = .49, f = .0117, m = .000165561, s^2 = .000136848 => P(reach double within n trials) = .9142. (p.10-11)

### p.11 (actionable)
- [example/sizing] Example 3.2 (Kelly fraction): same game, f = .02: m = .000200013, s^2 = .000399947 => P(reach double within 10^4 trials) = .9214 — Kelly fraction beats the Hecht fraction .0117 on this criterion. (p.11)
- [formula/risk] Probability of EVER being reduced to fraction x of initial bankroll (3.2): Prob(V_k <= x for some k >= 1) = x^(2m/s^2), equivalently e^{2ab} with a = -m/s^2, b = ln x. Variables: x in (0,1) is the surviving-fraction threshold; m = g(f) log-drift per trial; s^2 = p q {ln[(1+f)/(1-f)]}^2 log-variance per trial. Continuous approximation; core fractional-Kelly risk law. (p.10-11)
- [example/risk] Example 3.3: p = .51, f = f* = .02 => 2m/s^2 = 1.0002 ~= 1, so Prob(.) ~= x — AT FULL KELLY the exponent is 1 (drawdowns are heavy-tailed in probability terms). (p.11)
- [rule/risk] Fractional-Kelly motivation #1: cautious Kelly users report "the frequency of substantial bankroll reduction to be uncomfortably large" (p.11); they underbet below f*, and the growth-rate penalty for moderate underbetting is small — also a safety margin against edges worse than believed. (p.11)
- [formula/risk] End-of-horizon (not ever-crossing) probability (3.3): P(X(T) >= aT + b) = 1 - N(alpha + beta) = N(-alpha - beta). For Example 3.1 (f = .0117) P = .7947; for Example 3.2 (f = .02) P = .7433. Note: "optimal" depends on the criterion (Hecht's end-of-period criterion vs Kelly's growth) — the two criteria rank fractions differently. Hecht (1995) used computerized search for p - q = .02 games. (p.11)

### p.12 (actionable)
- [condition/sizing] Goal-maximizing strategies are generally NOT fixed-fraction: optimal fraction varies with time remaining and distance to goal (Browne 1996 continuous solution). Extreme illustrations: n = 1, C = 2 requires f > (2 - X0)/X0 (success prob p); n = 10, C = 1024, X0 = 1 forces f = 1 every trial (success prob p^10; Kelly and all other strategies fail). Kelly optimizes long-run growth, not deadline-goal probability. (p.12)
- [formula/sizing] Expected number of trials to reach goal C > X0 = 1 (continuous approximation): n(C, f) = (ln C)/g(f) for any fixed fraction f; g(f) has a unique maximum at f*, so n(C,f) has a unique minimum at f = f*. Deviations from f* lengthen expected goal time measurably. (Derivation completed in Appendix C, p.43.) (p.12)
- [formula/analysis] Realized (random) growth coefficient over n trials: G(f) = (Wn/n) ln(1+f) + (1 - Wn/n) ln(1-f), Wn = number of wins; E G(f) = g(f) (3.4); Var G(f) = (p q / n) { ln[(1+f)/(1-f)] }^2 (3.5); G(f) approximately normally distributed. Enables distributional statements about Xn. (p.12)

### p.13 (actionable)
- [table/analysis] Example 3.4 (p = .51, f* = .02, N = 10,000): g/s and Pr(G(f) <= 0): f = 1.5 f*: g = .000150004, s = .0001, P = .067; f = f*: g = .000200013, s = .0002, P = .159; f = 0.5 f*: g = .000149977, s = .0003, P = .309. Takeaway: half Kelly has ~31% chance of a losing 10k-trial run; full Kelly ~16%; 1.5x Kelly ~7% (but see drawdown laws — higher g means worse tails). (p.13)
- [formula/analysis] Head-to-head strategy comparison, Case 1 (SAME game/trials: same coin tosses, same blackjack series, same sports book, same index fund): E(G(f2) - G(f1)) = p ln[(1+f2)/(1+f1)] + q ln[(1-f2)/(1-f1)]; with a = ln[(1+f2)/(1-f2)] and b = ln[(1+f1)/(1-f1)] (log-odds logs), Var(G(f2) - G(f1)) = (p q / n)(a - b)^2; difference approx normal. (Reconstruction of garbled OCR; verified numerically against Table 1 values.) (p.13-14)
- [formula/analysis] Case 2 (independent games, e.g., different tables): same mean; Var(G(f2) - G(f1)) = (p q / n)(a^2 + b^2) (independence adds variances); V1 < V2 always (a, b > 0), so dominance is slower to observe across independent tracks than on the same track. (p.13)

### p.14 (actionable)
- [formula/analysis] P(Kelly leads after n trials) > 1/2 within normal-approximation accuracy because g(f*) - g(f) > 0 for f != f*. SMALL-n exceptions: n = 1 — any f > f* beats Kelly with prob p; n = 2 — f > f* wins w.p. p^2 (> 1/2 iff p > 1/sqrt(2) ~= .7071) and f < f* wins w.p. 1 - p^2 (> 1/2 iff p < .7071); at n = 2 Kelly loses more than half the time to some other f unless p = 1/sqrt(2). (p.14)
- [table/analysis] Table 1 (comparing strategies; p = .51, n = 10^4; columns f1, f2, g2-g1, s1, (g2-g1)/s1, sqrt(R)): (.01,.02): .00005001, .0001, .50, 2.236; (.03,.02): .00005004, .00010004, .50, 3.604; (.03,.01): .00000003, .00020005, .00013346, 1.581. Takeaway: f* = .02 leads its neighbors .01/.03 by only ~0.5 s.d. after 10,000 trials — near-symmetric behavior around the optimum. (p.14)
- [formula/analysis] Variance-ratio shortcut: R = V2/V1 = (a^2 + b^2)/(a - b)^2, s2 = s1*sqrt(R); power-series approx sqrt(R) ~= sqrt(f1^2 + f2^2)/|f1 - f2| (gives 2.236, 3.606, 1.581 — agrees extremely well). sqrt(R) measures how much more slowly f2 dominates f1 in independent-game (Case 2) comparisons vs same-game (Case 1). (p.14)

### p.15 (actionable)
- [table/risk] Table 2 (the long run; (g2-g1)/s after n trials, p = .51): (.01 vs .02) and (.03 vs .02): .5 at n=10^4, 1.0 at 4x10^4, 2.0 at 16x10^4, 5.0 at 10^6 — Kelly's edge over neighbors grows only as sqrt(n); "the long run" for a given dominance level can be enormous. (p.15)
- [rule/risk] The time for f* to dominate a specified neighbor at a specified probability "can vary without limit" — each application needs separate analysis. Real-world observers usually see Case 2 (independent) comparisons, which slow observed dominance by factor R (or sqrt(R) in s.d.), further obscuring Kelly's superiority. (p.15)
- [example/risk] Edge quality vs edge size: game 1 edge 1.0%, game 2 edge 1.1%, unit bets: (E2 - E1)/s = .001*sqrt(n)/sqrt(2) reaches 1 (84% confidence) only at n = 2,000,000 trials — yet picking the higher-expectation game is obviously important. Small edges take very long runs to justify empirically. (p.15)
- [analysis/system_design] Blackjack Kelly specifics: payoffs not 1:1, variance generally > 1, so Kelly fraction < coin-toss fraction at equal expectation; payoff-type frequencies (splits, doubles, blackjacks) shift with player advantage — method: bin payoff probabilities by ex ante expectation and solve the Kelly equations numerically for near-optimal sizing. (p.15)

### p.16 (actionable)
- [formula/sizing] Waiting-bet model, Case 1 (bet f0 fixed on unfavorable situations, choose f on favorable): g(f) = .5[.51 log(1+f) + .49 log(1-f)] + .5[.49 log(1+f0) + .51 log(1-f0)] (5.1). The f0 term is constant, so f* = p - q = .02 on favorable situations; with a spectrum of favorable situations, f_i* = p_i - q_i per situation; with a betting-spread constraint f_i <= k*f0 (k = max-bet multiple of min-bet), solution is f_i <= min(f_i*, k*f0). (p.16)
- [formula/sizing] Linked-bet model, Case 2 (bet f on favorable, a*f on unfavorable, 0 <= a <= 1): g(f) = .5[.51 log(1+f) + .49 log(1-f)] + .5[.49 log(1+af) + .51 log(1-af)] (5.2). a = 0 => f* = .02 (usual Kelly); a = 1 (fair game overall) => f* = 0. (p.16)
- [formula/sizing] Edge dilution by waiting bets: overall expected gain / expected bet = .02(1 - a)/(1 + a); as a goes 0 -> 1, optimal Kelly fraction falls continuously .02 -> 0. Linked sizing (Case 2) is what real players need: max bet is capped as a multiple of min bet, both scaling with bankroll. (p.16)

### p.17 (actionable)
- [table/sizing] Table 3: f* versus a for the Case-2 model (p - q = .02 favorable situations): a = 0 -> .0200; .1 -> .0178; .2 -> .0154; .3 -> .0128; 1/3 -> .0120; .4 -> .0103; .5 -> .0080; .6 -> .0059; .7 -> .0040; .8 -> .0024; .9 -> .0011; 1.0 -> .0000. Reference point: a = 1/3 = 3:1 betting spread gives overall edge .01 and f* = .012001. (p.17)
- [rule/sizing] Why Cases 1 and 2 differ: with linked bets, the unfavorable-situation term of g is negative and decreasing moderately fast near f = .02 while the favorable term is flat there — shaving f slightly raises the unfavorable term more than it costs in the favorable term, so f* < .02; the larger a, the more f must shrink. Spectra of favorable situations need multivariable optimization. (p.17)

### p.18 (actionable)
- [example/portfolio] Sports-betting field test (1994, first 4.5 months): $50,000 test bankroll, Kelly-sized bets, 101 betting days; profit $123,000 (~$68,000 Type 1 sports + ~$55,000 Type 2) versus model-expected ~$62,000 + ~$27,000 = ~$89,000; at most ~$34,000 attributable to luck since expectations were deliberately conservative. (p.18)
- [rule/risk] Conservative edge estimation justified by asymmetric penalty: "using too large an f* and overbetting is much more severely penalized" (p.18) than using too small an f* and underbetting — deliberately underestimate edges when sizing. (p.18)
- [figure/portfolio] Figures 3 and 4: betting logs (total profit vs expected profit) for Type 2 and Type 1 sports over the 101-day test; both cumulative curves finish well above expectation with drawdowns contained (max bankroll invasion ~ $10,000, per p.19). (p.18)

### p.19 (actionable)
- [parameter/portfolio] Execution statistics of the sports system: typical expectation ~6%; total action ~$2,000,000 (~$20,000/day); 5-15 bets/day; individual bets a few hundred to several thousand dollars, scaling up as bankroll grew; never more than a few thousand behind; max invasion of bankroll ~$10,000. Stopped for operational reasons: on-site Nevada presence required, risky cash/ticket transport, poor economic competitiveness vs other operations. (p.19, 21)
- [formula/sizing] Simultaneous independent bets, Example 6.1 (two independent favorable coins, fractions f1, f2, win probs p1, p2): g(f1,f2) = p1 p2 ln(1+f1+f2) + p1 q2 ln(1+f1-f2) + q1 p2 ln(1-f1+f2) + q1 q2 ln(1-f1-f2). Solving dg/df1 = dg/df2 = 0: f1 + f2 = c = (p1 p2 - q1 q2)/(p1 p2 + q1 q2); f1 - f2 = d = (p1 q2 - q1 p2)/(p1 q2 + q1 p2); f1* = (c+d)/2, f2* = (c-d)/2 (6.1). Passes symmetry check (1<->2 maps set into itself). (p.19)
- [formula/sizing] Edge-parameter form (6.2) with m_i = p_i - q_i: c = (m1 + m2)/(1 + m1 m2); d = (m1 - m2)/(1 - m1 m2); f1* = m1(1 - m2)/[2(1 - m1 m2)]; f2* = m2(1 - m1)/[2(1 - m1 m2)]. Shows the reduction factors versus solo Kelly m_i; for small edges these factors are ~1, so simultaneous independent bets need only moderately smaller fractions. (p.19)

### p.20 (actionable)
- [formula/sizing] Identical independent simultaneous bets: p1 = p2 = p, d = 0, f* = f1* = f2* = c/2 = (p - q)/[2(p^2 + q^2)] = m/(1 + m^2) per bet — versus f* = m when betting the same coins sequentially. E.g., m = .02: .02/(1.0004) ~= .01999 per coin simultaneously. (p.20)
- [formula/sizing] Correlated identical coins, Example 6.2 (joint distribution in Table 4, parameter c = P(++), b = P(+- or -+), m = p - q): Var(X_i) = 1 - m^2; Cov(X1,X2) = 4c - (1 - m)^2; Cor(X1,X2) = [4c - (1-m)^2]/(1 - m^2); by symmetry f1 = f2 = f and g(f) = (c + m) ln(1 + 2f) + c ln(1 - 2f); optimum f* = m/[2(2c + m)]. Constraint 0 <= c <= (1 - m)/2. (p.20)
- [table/sizing] Table 5: per-bet f* rises as correlation falls: Cor = +1 (c = (1-m)/2) => f* = m/2; Cor = 0 (c = (1 - m^2)/4) => f* = m/(1 + m^2); Cor = -(1-m)/(1+m) (c = 0) => f* = 1/2. Negative correlation substantially raises the Kelly fraction per bet. (p.20)
- [rule/portfolio] Correlation in practice: blackjack hands at the same table have pairwise correlation ~.5 (Griffin 1979, p.142) -> substantially reduce Kelly fraction per hand; security correlations range from ~-1 to ~1, and hedging (offsetting positions with added expectations and canceling risk) can push the optimal fraction very high. (p.20)

### p.21 (actionable)
- [rule/sizing] Covariance/correlation is NOT enough for simultaneous-bet Kelly: exact or near-exact f* requires the entire joint distribution to construct g — correlation is only a summary statistic. (p.21)
- [example/portfolio] Perfect-negative-correlation limit (Table 6 with a = 0, Cor = -1): g(f) = ln(1 + 2 m f) increases without bound in f — a "sure thing"; bet as much as possible. Model of classic securities arbitrage: buy the underpriced, short the overpriced equivalent. Instance: 1983 — bought $330M "old" AT&T, shorted $332.5M when-issued "new" AT&T + seven sisters; largest NYSE block trade to that date (Dec 1, 1983). (p.21)
- [condition/portfolio] Securities Kelly formulation: many outcomes -> continuous distributions; maximize g(f) = E ln(1 + f X) = integral ln(1 + f x) dP(x); for n securities f and x are n-vectors, f·x scalar product; hard constraints 1 + f·x > 0 (log defined) and sum f_i = 1 (or c > 0); g concave -> solvable; optional constraints f_i >= 0 (no shorts), f_i <= M_i or f_i >= m_i (position limits), sum |f_i| <= M (leverage/margin cap). (p.21-22)
- [rule/sizing] Capacity constraint: sometimes there is not enough of a good bet to deploy the full f*, forcing underbet that reduces growth AND risk; mostly a gaming-world issue, rare in large securities markets. (p.22)

### p.22 (actionable)
- [formula/sizing] Continuous-approximation construction: X two-point, P(X = m + s) = P(X = m - s) = .5 (E X = m, Var X = s^2); one-period wealth V(f) = V0(1 + r + f(X - r)) with r = riskless rate (e.g., T-bills) on the un-bet fraction. Split the period into n independent steps (m/n, s^2/n, r/n each), compound: g(f) = r + f(m - r) - s^2 f^2/2 + O(n^{-1/2}) (7.1). (p.22)
- [formula/sizing] Limiting instantaneous growth rate (7.2): g_infinity(f) = r + f(m - r) - s^2 f^2/2. Variables/units: m = instantaneous drift of the security, s^2 = instantaneous variance rate, r = instantaneous cash rate (all per year in log terms), f = fraction of capital in the security (unbounded: f > 1 = leverage, f < 0 = short sale). Holds for ANY bounded return variable with mean m, variance s^2; g_infinity exactly parabolic in f. (p.22-23)

### p.23 (actionable)
- [formula/sizing] Core continuous Kelly formula set (7.3): f* = (m - r)/s^2; g_infinity(f) = r + f(m - r) - s^2 f^2/2; g_infinity(f*) = (m - r)^2/(2 s^2) + r; Var(G_infinity(f)) = s^2 f^2; Sdev(G_infinity(f)) = s f; t_k * g_infinity(f) = k^2 s^2 f^2 / g_infinity(f*); t_k = k^2 s^2 f^2 / [g_infinity(f*)]^2 (time for V(f) to be k standard deviations above V0, k = 1 -> 84%, k = 2 -> 98%). This is THE parametrized-Kelly sizing block. (p.23)
- [formula/risk] Continuous overbet boundary: the t-measures increase with f up to f+ = positive root of s^2 f^2/2 - (m - r) f - r = 0, and f+ > 2 f*. Beyond f+, more leverage only lengthens the time to reach any given growth level. (p.23)
- [formula/portfolio] CAPM/Sharpe connection: market portfolio at tangency (s0, m0); Sharpe ratio S = (m0 - r0)/s0; g_infinity(f*) = S^2/2 + r — max growth rate depends (for fixed r) only on the Sharpe ratio (Quaife 1995). (p.23)
- [rule/sizing] Leverage decision rule from (7.3): f* = 1 exactly when m = r + s^2 (hold market, no borrowing/lending); m > r + s^2 => leverage; m < r + s^2 => split between T-bills and market. Kelly investor dynamically reallocates as forecasts of m, r, s^2 and prices change f*. (p.23-24)
- [formula/portfolio] Effective utility in (s, m) plane: g_infinity(1) = m - s^2/2, so all portfolios with m - s^2/2 = C (constant) share the same growth rate; continuous Kelly behaves as if U(s, m) = m - s^2/2 — screen portfolios by maximizing m - s^2/2 (Kritzman 1998 for related intro). (p.24)

### p.24 (actionable)
- [formula/sizing] Zero-cash-rate special case (7.4), r = 0: f* = m/s^2; g_infinity(f) = m f - s^2 f^2/2; g_infinity(f*) = m^2/(2 s^2); Var(G_infinity(f)) = s^2 f^2; Sdev = s f. (p.24)
- [formula/risk] Significance-time equation (7.5): t * g_infinity(f) = k * t^{1/2} * Sdev(G_infinity(f)); solving gives t_k. Interpretation: expected log-growth needed before P(V >= V0) hits the k-s.d. level (k=1: 84%; k=2: 98%). (p.24)
- [formula/risk] Fraction-normalized form (7.6), f = c f* (c = fraction of full Kelly), r = 0: t * g_infinity(c f*) = k^2 c/(1 - c/2); t(k, c f*) = k^2 s^2 / [m^2 (1 - c/2)^2]. Remarkable: the expected-growth threshold t*g_infinity = k^2 c/(1 - c/2) is INDEPENDENT of m and s. (p.24)
- [warning/risk] The long run is LONG at full Kelly: P(V >= V0) = 84% only after t*g_infinity = 2 (V = V0 e^2) and 98% after t*g_infinity = 8 (V = V0 e^8 ~= 2981); at 10%/yr instantaneous growth that is 80 years; at 20%, 40 years. (p.24)
- [principle/sizing] Half Kelly cuts waiting times to one third: f = f*/2 gives t*g_infinity = 2/3 (84%) and 8/3 (98%) — e.g., 6.7 and 26.7 years at 10% growth — while keeping 3/4 of the max growth rate. Growth-rate give-up is small; risk reduction is large. (p.24)

### p.25 (actionable)
- [formula/risk] Fractional-Kelly tradeoff formulas (r = 0, f = c f*, 0 < c < 2): relative growth g_infinity(c f*)/g_infinity(f*) = c(2 - c); relative risk Sdev(G_infinity(c f*))/Sdev(G_infinity(f*)) = c; relative time to the same expected total growth = 1/[c(2 - c)]; relative spread for the same expected growth = 1/(2 - c) >= 1/2 — even tiny c cannot cut relative spread below one half. (p.25)
- [condition/backtest] Idealization assumptions for the continuous model: prices change "continuously" (no jumps), portfolios revised continuously, no transactions costs (market impact, commissions, overhead) and no taxes. Deviations = the "almost real world" of 7.2. (p.25)
- [formula/sizing] General r != 0 with f = c f* (7.7): c f* = c(m - r)/s^2; g_infinity(c f*) = (m - r)^2 (c - c^2/2)/s^2 + r; Sdev(G_infinity(c f*)) = c(m - r)/s; t(k, c f*) = k^2 c^2 ((m-r)^2/s^2) / [ ((m-r)^2/s^2)(c - c^2/2) + r ]^2. Substituting mu = m - r reduces to (7.6), so r>0 results map onto r=0 statements about P(ln(V(t)/V0) > r t). (p.25)
- [example/portfolio] Example 7.2 S&P 500 (m = .11, s = .15, r = .06): full Kelly f* = 2.22 (borrow!), g_infinity(f*) = .115, Sdev = .33, t*g_infinity(f*) = .96 k^2, t = 8.32 k^2 years — 84% probability V > V0 after 8.32 years, median e^{.96} ~= 2.61. Unlevered f = 1 (c = .45): g_infinity(1) = m - s^2/2 = .09875, Sdev = .15, t = 2.31 k^2 years. (p.25)

### p.26 (actionable)
- [formula/risk] Risk monotonicity in c: h(c) = t*g_infinity/(k^2) = k^2/(1/c + r s^2/((m-r)^2 c^2) - 1/2) and t(c) both increase with c up to c = 2 (i.e., 2 f*), actually up to 1 + sqrt(1 + (m-r)^2/(r s^2)); so conservative c <= 2 reaches any target P(Vn > V0) sooner, and for c < 1 the growth sacrifice near f* is relatively small. (p.26)
- [parameter/portfolio] Rate inputs: T-bill proxy r ranged 2.90% (1993) to 14.71% (1981) over 1975-1997 (Ibbotson Yearbook); large connected investors might borrow at broker's call + ~1% (approx T-bills + 1%); prime rate 6%-19% same period. m tends to move inversely with r, so f* and g_infinity fluctuate — long-term index investor needs periodic re-estimation of f* and of desired leverage/cash. (p.26)
- [formula/risk] Borrowing-rate haircut: with investor borrowing rate rb = r + 2% = .08 replacing r in (7.7) when f* > 1: f* falls 2.22 -> 1.33, g_infinity(f*) = .100, Sdev = .20, t*g_infinity(f*) = .4 k^2, t = 4 k^2 years. Using the borrowing rate in f* = (m - rb)/s^2 sharply cuts optimal leverage. (p.26)
- [formula/risk] Taxes (7.7T), constant continuous tax rate T on gains and equal-rate refund on losses (government as T-share partner): c f* = c(m - r)/[s^2 (1 - T)]; growth = pre-tax formula with r -> r(1 - T) (reduction rT); Sdev unchanged; t(k, c f*) slightly increased. c f* amplifies by 1/(1 - T): 45% combined marginal rate (high-income California) => factor 1/.55 = 1.82 — but the required extra leverage typically violates margin regulation and discontinuity risk rises rapidly with leverage. (p.26-27)

### p.27 (actionable)
- [figure/risk] Figure 5 "Penalties for choosing f = fe != f* = ft": three g(f) curves for true edge m_t = .5 m_e, 1.0 m_e, 1.5 m_e (m_e = estimated m; vertical axis in units m_e^2/2 s^2, 0-2.0); vertical lines and arrows show growth loss (LOSS1, LOSS2) for the three choices f = .5 fe*, fe*, 1.5 fe*. THE fractional-Kelly risk picture. (p.27-28)
- [example/risk] Figure-5 numbers: choosing f = .5 f* ("half Kelly") gives g = .25 (max, no loss) if m_t = .5 m_e; g = .75 (loss .25) if m_t = m_e; g = 1.25 (loss 1.0) if m_t = 1.5 m_e. DISASTER case: f = 1.5 fe* with m_t = .5 m_e (overbet +50% AND edge overestimated 2x) => g = -.75 => ruin. (p.27)
- [warning/risk] f = f* with m_t = .5 m_e gives g = 0: increasingly wild oscillations up and down around initial capital; during large downswings bettors "will generally either quit or be eliminated by a minimum bet size requirement" (p.27) — g = 0 is already fatal in practice. (p.27)
- [rule/risk] Lesson 1 (estimation error): to the extent m_e is an uncertain estimate of m_t, assume m_t < m_e and choose f < fe* by enough to keep g > 0. Why estimates skew high: regression toward the mean; non-stationary m and s; economic changes; data-mined systems (m_t may be far below m_e); rule changes (commissions, tax, margin, insider laws); working systems attract capital that compresses exceptional edges. (p.27)
- [analysis/psychology] Even blackjack, where probabilities are computable/simulable to any accuracy, has m_t < m_e in practice: player fatigue and errors, calculation/application mistakes, fixed shuffle point, non-random and preferential shuffling, cheating. (p.28)

### p.28 (actionable)
- [rule/sizing] Lesson 2 (fractional-Kelly recommendation): subject to Lesson 1, choose f in the range .5 fe* <= f < f* — protects against g <= 0 with a growth reduction "likely to be no more than 25%" (p.28). The standard operational sizing band. (p.28)
- [condition/system_design] Sports betting shares the securities caveats with its own rule-change risks: expansion teams; basketball three-point rule; overtime tie-breakers; changed bats/balls/gloves/racquets/surfaces — all shift the true edge m_t. (p.28)
- [figure/risk] (Fig. 5 rendering detail on p.28: LOSS1/LOSS2 arrows, axis ticks .5-2.0 on f/fe*, -1.0 to 2.0 on g; OCR garbled but content covered by p.27 note.) (p.28)

### p.29 (actionable)
- [example/portfolio] Example 7.3 Berkshire Hathaway: 1964 ($20) to 1998 ($70,000) = 3500x, ~27% annualized (~24% instantaneous); assume forward m = .20, s = .15, r = .06 (smaller drift argued via regression to mean, size, management aging; counterargument: late-year compounding stayed high but spread vs S&P narrowed). Equations (7.3)/(7.7): f* = 6.22, g_infinity(f*) = .495, Sdev = .93, t*g_infinity(f*) = 1.76 k^2, t = 3.54 k^2 years. Unlevered f = 1 (c ~= .1607): g_infinity = .189, Sdev = .15, t = .63 k^2 years. (p.29)
- [warning/risk] Real-world leverage caps: f* = 6.22 inadvisable because prices jump — Oct 1987 crash: S&P -23% in one day turns 2.0x leverage into 2.85x before any rebalance. Conservative f = 2.0 (current Reg-T max initial leverage) gives g_infinity(2) = .295. (p.29)
- [table/portfolio] 30-year median wealth multiples for the Berkshire example: f = 1 -> V/V0 ~= 288; f = 2 -> ~= 6,974; f = 6.22 -> ~= 2.86 x 10^6 — leverage differences produce enormous generational differences (Quaife alternative estimate s = .24 for 1980-97 invites re-run). (p.29)
- [formula/risk] Section 3 machinery transfers to levered portfolios because log-growth is (scaled) Brownian motion with drift in both: Prob(V(t)/V0 <= x for some t) = x^(2 g_infinity / Var(G_infinity)) (7.8), 0 < x < 1. (p.29)

### p.30 (actionable)
- [formula/risk] Full-Kelly drawdown law (7.9): with r = 0 and f = f*, 2 g_infinity / Var(G_infinity) = 1, so Prob(V/V0 <= x for some t) = x — the exponent-1 law. For 0 < r < m and f = f*, the exponent becomes 1 + 2 r s^2/(m - r)^2 (positive first derivative in r), so P(.) decreases as cash yield r rises, tending to 0 as r -> m. (p.30)
- [warning/validation] Errata history: earlier versions of this chapter had the exponents in (3.2)/(7.8)/(7.9) off by a factor of 2; Don Schlesinger's June 19, 1997 www.bjmath.com post prompted correction. Lesson: verify exponents in secondhand Kelly formulas against this corrected text. (p.30)
- [formula/risk] Double-or-half goal probabilities (Schlesinger, r = 0): (7.10) at f = f*: Prob(V(t, f*) reaches y V0 before x V0) = (1 - x)/(1 - (x/y)), with V0 initial, y > 1 > x > 0. (7.11) for f = c f*, 0 < c < 2: [1 - x^(2/c - 1)]/[1 - (x/y)^(2/c - 1)]. Most general (7.12): [1 - x^a]/[1 - (x/y)^a] with a = 2 g_infinity / V(G_infinity) = 2M/V, M and V the drift and variance per unit time of the log-wealth diffusion (via gambler's ruin + diffusion limit, Cox & Miller 1965). (p.30)
- [example/risk] Doubles-before-halving odds: full Kelly with x = 1/2, y = 2: Prob = 2/3; visualized as a random walk on capital multiples V_n = 2^n V0 (log space steps of log 2) with p = 2/3, q = 1/3 — compact risk picture of full Kelly. (p.30-31)

### p.31 (actionable)
- [formula/risk] Half-Kelly goal odds: c = 1/2 in (7.11) gives Prob(V(t, f*/2) doubles before halving) = 8/9, while g_infinity(f*/2) = .75 g_infinity(f*) — "half Kelly" keeps 3/4 of growth with far less big-loss chance. (p.31)
- [formula/risk] Drawdown exponent law as function of Kelly fraction (7.13): Prob(V(t, c f*)/V0 <= x for some t) = x^(2/c - 1). c = 1 (full Kelly) => Prob = x; c = 1/2 (half Kelly) => Prob = x^3. Headline numbers: probability of EVER losing half the starting capital = 1/2 at full Kelly but 1/8 at half Kelly. (p.31)
- [principle/psychology] Behavioral anchor for fractional Kelly: gambling/investment experience and reports from blackjack players and teams suggest most people strongly prefer the safety and psychological comfort of half Kelly or nearby, giving up ~1/4 of growth rate. (p.31)
- [table/portfolio] Table 7 (XYZ case-study inputs; logs of monthly wealth relatives, 3/31/92-6/30/97, 63 months): monthly mean/sd — Berkshire .0264/.0582, BioTime .0186/.2237, S&P500 .0146/.0268, T-bills .0035/.0008; annualized mean/sd — .3167/.2016, .2227/.7748, .1753/.0929, .0426/.0028; monthly correlations: BRK-BTIM -.1581, BRK-SP500 .2954, BRK-Tbills .0257, BTIM-SP500 -.0237, BTIM-Tbills .1773, SP500-Tbills .2610. (p.31)
- [analysis/portfolio] Case-study context: XYZ Corp (pseudonym), summer 1997 cash windfall; portfolio 54% in Biotime (BTIM, NASDAQ biotech) due to personal relationships; officers felt uniquely qualified to evaluate BTIM and wanted to keep a "significant" position; also held Berkshire (BRK) since 1991. (p.31-32)

### p.32 (actionable)
- [condition/portfolio] Case-study constraints (8.1): security universe limited to BTIM, BRK, Vanguard 500 Index, T-bills; short T-bills used as proxy for margin debt (actual broker rate ~2% higher, ignored); margin requirements 50% initial and 30% maintenance (securities sold down whenever equity < 30% of securities value); CAPM logic says market-portfolio + borrowing/lending only, but Quaife and Thorp judged BRK a superior alternative based on long experience. (p.32)
- [analysis/validation] Input read of Table 7: BRK has both higher mean and lower sd than BTIM (dominates singly), but BRK-BTIM correlation -.1581 suggests adding some BTIM to BRK is diversifying — expect BRK-heavy optimum with a BTIM slice. (p.32)

### p.33 (actionable)
- [table/portfolio] Table 8 Kelly-optimal allocations under borrowing assumptions: No borrowing: BRK .63, BTIM .37, S&P 0, T-bills 0 (growth mean .36, sd .29). 50% margin: BRK 1.50, BTIM .50, S&P 0, T-bills -1.00 (mean .62, sd .45). Unrestricted borrowing: BRK 6.26, BTIM 1.18, S&P 12.61, T-bills -19.04 (mean 2.10, sd 2.03). (p.33)
- [warning/validation] Do NOT deploy unrestricted-borrowing outputs: assumptions only approximate (no jumps, no continuous rebalancing, transactions cost, borrowing rate > T-bill, after-tax returns differ, nonstationary return process, uncertain point estimates); because overbetting is much more harmful than underbetting, "fractional Kelly" is prudent to the extent the Kelly calculations embed uncertainty. Data window (part of 1982-1997, greatest bull market ever) inflates means — regression expected. (p.32-33)
- [example/validation] Sensitivity test (Quaife): conservative price-relative (not log) inputs BRK (1.15, .20), BTIM (1.15, 1.0), S&P 500 1926-1995 Ibbotson (1.125, .204), Table-7 correlations => fractions BRK 1.65, BTIM .17, S&P .18, T-bills -1.00; growth mean .19, sd .30. Outputs move violently with input assumptions — re-run Kelly outputs under conservative inputs before sizing. (p.33)
- [example/portfolio] Recommendation vs outcome: 50%-margin reallocation recommended to board 8/17/97; board did nothing, sold some BTIM 10/9/97 into cash, bought 10 BRK only 2/9/98 (+$140k by 3/31/98). Actual policy +73.5%; recommended policy would have made +117.6% (no rebalance) and +199.4% (one rebalance 10/6/97) — shortfalls $475,935 and $1,359,826. Execution delay and skipping rebalance were the costly errors. (p.33)

### p.34 (actionable)
- [analysis/portfolio] Three levers identified in the case: (1) leverage level, (2) initial allocation, (3) rebalancing over time — each potentially decisive; rebalancing mattered both for mix and for maintaining margin as prices rose (cf. "The Avalanche Effort" appendix, Thorp & Kassouf 1967). Also: with both BRK +60.4% and BTIM +62.9% over .62 years, initial BRK/BTIM proportions mattered little this time, but rebalancing and margin-level adjustment did. (p.33-34)
- [formula/portfolio] Portfolio Kelly theory (8.1): riskless asset (T-bills) fraction f0 plus securities fractions f1..fn with f0 + ... + fn = 1; r = riskless rate (assumed also for borrowing/lending/short proceeds); C = (s_ij) covariance matrix of securities, M = (m1,...,mn)^T drift vector, F = (f1,...,fn)^T, R = (r,...,r)^T: portfolio drift m = r + F^T (M - R); portfolio variance s^2 = F^T C F. (p.34)
- [formula/portfolio] Multi-asset Kelly solution (8.2): maximize g_infinity(f1,...,fn) = m - s^2/2 (quadratic): F* = C^{-1} [M - R]; g_infinity = r + (F*)^T C F* / 2; requires det C != 0. Uncorrelated special case (C diagonal): f_i* = (m_i - r)/s_ii — reduces to (7.3) single-asset Kelly at n = 1. (p.34)
- [formula/portfolio] Margin quantification for the case: expected median gain from 50% margin vs no margin ~= $1,080,736 x [exp(.62 x .62) - exp(.36 x .62)] = $236,316, i.e., 21.9% over the .62-year window — still large despite the board's reluctance. (p.34)

### p.35 (actionable)
- [condition/portfolio] Singular-covariance trap: BRK.B introduced (A convertible to 30 B, not reverse; B has fewer votes/no charity assignment; market prices A ~= 30 B). If the price ratio were exactly 30:1, the two securities would have identical covariances with everything => det C = 0 and C^{-1} does not exist — drop redundant/near-redundant instruments before solving (8.2). (p.35)
- [formula/portfolio] Initial margin constraint (8.3): |f1| + ... + |fn| <= 1/q for initial margin requirement q, 0 <= q <= 1 (e.g., q = .5 => gross exposure <= 2); feasible set closed and bounded. (p.35)
- [formula/portfolio] Differential-rate adjustment (8.4.1)/(8.4.2): borrowing rate rb = r + e_b (e_b >= 0), rate paid on short-sale proceeds rs = r - e_s (e_s >= 0); define f+ = sum of positive f_i (long fraction), f- = sum of |negative f_i| (short fraction), x+ = max(x,0), x- = max(0,-x). Case 1, f+ <= 1: m = r + sum f_i (m_i - r) - e_s f-. Case 2, f+ > 1: m = r + sum f_i (m_i - r) - e_b (f+ - 1) - e_s f-. The adjusted m feeds (8.1)/(8.2). (p.35)
- [example/portfolio] Thorp's live Kelly track record: private institutional investor began Kelly allocation Nov 3, 1969 (his convertible-hedging limited partnership); first 20 months +39.9% vs Dow +4.2%; contemporaneous competitor Markowitz dropped out after a couple of years. (p.35)

### p.36 (actionable)
- [example/portfolio] Long-run record through May 1998 (28.5 years): partnership and continuations compounded ~20%/year, sd ~6%, ~zero market correlation ("market neutral"); $10,000 tax-exempt -> ~$18 million; ~$80 billion total action, ~1.25 million bets averaging ~$65,000, hundreds of concurrent positions — a "moderately long run" making excess performance unlikely to be chance. (p.35-36)
- [principle/sizing] Conclusion #1: long-term compounders should consider the Kelly criterion to asymptotically maximize expected compound growth of wealth; investors with less intermediate-risk tolerance may use a lesser (fractional) criterion. (p.36)
- [rule/risk] Conclusion #2 (final sizing rule): "long term compounders ought to avoid using a greater fraction" (p.36) — never overbet; and because future probabilities are uncertain, cut the investment fraction further, enough to prevent a significant risk of overbetting. (p.36)

### p.37 (actionable)
- [formula/analysis] Appendix A integral family used to derive moments of the goal-time distribution: I_n(a^2, b^2) = integral_0^inf x^n exp[-(a^2 x^2 + b^2/x^2)] dx; base case I0(a^2,b^2) = integral exp[-(a^2 x^2 + b^2/x^2)] dx; symmetry I_{-2}(a^2, b^2) = I0(b^2, a^2); integration-by-parts recursion I0 = 2 a^2 I2 - 2 b^2 I_{-2}; closed forms I0(a^2,b^2) = (sqrt(pi)/(2|a|)) e^{-2|ab|} and I_{-2}(a^2,b^2) = (sqrt(pi)/(2|b|)) e^{-2|ab|}; all even n solvable from I0, I2, I_{-2} (I2 closed form partly garbled in OCR). (p.36-37)
- [condition/analysis] Purpose of Appendix A: purely supporting math for Appendix C's expected-time-to-goal derivation; no new sizing content beyond the closed forms above. (p.37)

### p.38 (actionable)
- [formula/analysis] Appendix B derivation of (3.1) (from Howard Tucker / Paranjape & Park): for standard BM X(t), a != 0, b > 0: P(X(t) <= a t + b for 0 <= t <= T | X(T)) = 1 - exp{-2b(aT + b - X(T))/T} if X(T) <= aT + b; = 0 if X(T) > aT + b. Taking expectations and evaluating the two Gaussian integrals yields (B.1); theorem provenance: Sten Malmquist (Ann. Math. Stat. 25, 1954, pp. 523-533), stated in Paranjape & Park (J. Appl. Prob. 10, 1973). (p.37-38)
- [formula/risk] Ever-crossing limits from (B.1): a > 0, T -> inf: P(ever rises above line a t + b) = e^{-2ab}; a < 0: P = 1; a = 0, b > 0 reduces to a known BM supremum formula (Tucker 1967, p. 261; OCR of that special-case formula garbled). (p.38)

### p.39 (actionable)
- [formula/risk] Final form of the crossing formula with alpha = a sqrt(T), beta = b sqrt(T): P(sup[X(t) - (a t + b)] >= 0, 0 <= t <= T) = N(-alpha - beta) + e^{-2ab} N(alpha - beta) (alpha, beta > 0); complement P(never above) = N(alpha + beta) - e^{-2ab} N(alpha - beta); sanity bound P(.) < N(-alpha-beta) + N(alpha-beta) < 1 verified. This is exactly formula (3.1) used on p.8-10. (p.38-39)

### p.40 (actionable)
- [formula/analysis] Appendix C tool integrals (Abramowitz & Stegun 7.4.33 / 7.4.3): indefinite (C.1) integral exp{-(a^2 x^2 + b^2/x^2)} dx = (sqrt(pi)/(4a)) [e^{2ab} erf(a x + b/x) + e^{-2ab} erf(a x - b/x)] + C, a != 0; definite (C.2) integral_0^inf exp{-(a^2 t^2 + b^2/t^2)} dt = (sqrt(pi)/(2a)) e^{-2ab}, a > 0, b > 0. (p.39-40)
- [formula/analysis] Definite integral from 0 to x (C.3): F(x) = (sqrt(pi)/(4a)) { e^{2ab}[erf(ax + b/x) - 1] + e^{-2ab}[erf(ax - b/x) + 1] }; verified by differentiating (erf'(z) = 2 exp(-z^2)/sqrt(pi)). (p.40)

### p.41 (actionable)
- [condition/analysis] First-crossing distribution behavior for the case of interest a < 0, b > 0: F(T) = P(X(t) >= a t + b for some t <= T) satisfies lim_{T->0} F = 0, lim_{T->inf} F = 1 (proper distribution function); for a > 0, lim_{T->inf} F(T) = e^{-2ab} < 1; for a = 0, F(T) -> 1; for b = 0, F(T) = 1. Density positivity f(T) > 0 makes F monotone — justifies using the a < 0 formula. (p.41)

### p.42 (actionable)
- [formula/risk] First-crossing time density (a < 0, b > 0; intermediate constants OCR-garbled, normalization reconstructed): f(T) = F'(T) = (b/sqrt(2 pi)) T^{-3/2} e^{-ab} exp{-(a^2 T + b^2/T)/2} > 0 for all T. Expected time to goal: E_infinity = integral T f(T) dT = b/|a| for a < 0, b > 0 (via I0 closed form). (p.41-42)
- [formula/analysis] Moment integral route: E_infinity = 2 b e^{-ab} integral T^{-1/2} exp{-(a^2 T + b^2/T)/2} dT, reduced by substitution T^{1/2} = x to the Appendix-A I0 family; final result E_infinity = b/|a|. (p.42)

### p.43 (actionable)
- [formula/sizing] Expected time to reach a goal, assembled (continuous approximation, even-money coin): E_infinity = b/|a| in variance units with a = -m/s^2, b = ln(lambda), lambda = C/X0 = normalized goal; m = p ln(1+f) + q ln(1-f) = g(f); s^2 = p q {ln[(1+f)/(1-f)]}^2; Kelly fraction f* = p - q with g(f*) = p ln 2p + q ln 2q. For m > 0: E_infinity = (ln lambda) s^2 / g(f). Since s^2 variance units = 1 trial, expected number of trials n(lambda, f) = (ln lambda)/g(f) — uniquely minimized at f = f* because g(f) is uniquely maximized there (matches p.12). (p.42-43)
- [analysis/risk] Zero-edge corollary: for a fair coin (no drift) and finite capital, the expected time to ruin is INFINITE — consistent with Feller's gambler's-ruin duration D = z(a - z) (z = initial capital, a = goal), lim_{a->inf} D = +inf. (p.43)
- [condition/validation] Sanity checks on E_infinity(a,b): -> 0 as lambda -> 1 (goal = start); increases as lambda increases; increases as |m| decreases; -> +inf as m -> 0+; also E_infinity = b/|a| equals the point where the line aT + b crosses X(t) = 0 (Fig. 2). n(lambda, f) -> inf as lambda -> inf and as m -> 0. (p.43)
- [analysis/validation] Discrete-to-continuous bridge: n(lambda, f) has its unique minimum at f* in the continuous case, hence f* is asymptotically least-expected-time in the discrete case it approximates (justified via CLT / normal approximation to the binomial; note the trials here are asymmetric — unequal positive/negative step sizes). (p.43)

### p.44
Skipped: pure references/bibliography (Associates First Capital through Wong; Kelly 1956, Breiman 1961, Rotando & Thorp 1992, Thorp 1969/1971 are the key cited primaries).

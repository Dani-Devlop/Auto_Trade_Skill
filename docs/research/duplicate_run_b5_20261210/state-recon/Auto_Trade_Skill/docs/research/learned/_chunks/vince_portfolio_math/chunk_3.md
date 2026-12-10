# chunk_3 pages 221-330

## Coverage
- actionable: 108 pages (221-228, 230-252, 254-283, 284-330)
- skipped: 2 pages (p.229 blank page, p.253 blank page)

## Distilled notes

### p.221 (actionable)
- [rule/psychology] Arc-sine laws applied to trading: treat each trade as +1 win or −1 loss; the equity "expectation line" slope = (wins − losses)/(wins + losses), not zero. Example: 3 wins, 1 loss → (3−1)/(3+1) = .5 slope = mathematical expectation under this convention (p.221).
- [principle/psychology] First arc-sine law: expect to spend far more trades on ONE side of the expectation line than the other. Second law: maximum deviations above/below expectation are most likely near the beginning or end of the equity curve, least likely mid-curve; a late minimum below a rising expectation line can exceed the maximum above it (p.221).

### p.222 (actionable)
- [example/sizing] Dispersion vs expectation worked pair: System A = 10% wins, 28:1 W:L, ME 1.9, f=.0678, geomean 1.0441768; System B = 70% wins, 1:1, ME .4, f=.4, geomean 1.0857629. B (¼ the ME) makes ~2× per bet at optimal f (8.58% vs 4.42% of stake per bet) (p.222).
- [formula/sizing] Recoup-50%-drawdown exercise: geomean^x = 2.0 → A needs x≈16.5 trades, B needs x≈9 trades (p.222).
- [warning/sizing] Misconstrued growth function: TWR = HPR^T is valid ONLY when HPR is constant. Footnote: must use the GEOMETRIC average HPR in HPR^T, never the arithmetic; the two coincide only when SD of HPRs = 0 (p.222).

### p.223 (actionable)
- [formula/sizing] Estimated geometric mean (EGM): G = √(A² − S²) = √(A² − V), where G = geometric mean HPR, A = arithmetic mean HPR, S = population SD of HPRs, V = variance of HPRs. Text layer lost the radical — (verify against print) (p.223).
- [example/sizing] TWR is the multiplicative product of HPRs: coffee example, optimal f = 1 contract per $21,000 equity; trades −$210, +$210 → HPRs .99 and 1.01 → TWR = 1.01×.99 = .9999 (net loss despite zero arithmetic ME) (p.223).

### p.224 (actionable)
- [figure/sizing] Figure 5.2 "Pythagorean Theorem in money management" — right triangle with hypotenuse A, legs G and S (p.224).
- [formula/sizing] Rewrite EGM as A² = G² + S² (Pythagorean identity). Maximizing leg G: any increase in S requires an equal increase in A to offset; when S=0, A=G, recovering TWR=(1+R)^T (p.224).
- [rule/risk] Equivalence rule: a reduction of the standard deviation of trades by any amount is equivalent to an EQUAL increase in arithmetic average HPR (and vice versa) — true whether or not trading at optimal f (p.224).

### p.225 (actionable)
- [formula/portfolio] FUNDAMENTAL EQUATION OF TRADING: TWR = (A² − S²)^(T/2) (eq. 5.10a), where T = number of periods/HPRs, A = arithmetic mean HPR, S = population SD of HPRs (p.225).
- [rule/risk] If A ≤ 1 (ME ≤ 0), TWR can never exceed 1 regardless of S and T; as T→∞, result →0 — "it is simply a matter of time until we go broke" (p.225).
- [rule/risk] Each +1 in T multiplies the coefficient (TWR) by the geometric mean; increasing T is never the problem — add markets, trade shorter-term systems (p.225).
- [rule/exit] Cutting losses short helps only while S falls faster than A; past that point you exit too many would-be winners and A drops more than S. Likewise trimming big winners (e.g., via offsetting option positions) helps if it cuts S more than A (p.225).

### p.226 (actionable)
- [rule/system_design] Fundamental equation dictates methodology changes (tighten/loosen stops, set targets); such needed changes mark inefficiencies in execution or in the trading program itself (p.226).
- [analysis/sizing] Why f is optimal (proof 1): maximizing the geometric mean each holding period → the log-sum of HPRs, by the weak law of large numbers / CLT, yields "almost certainly higher terminal wealth" than any other decision rule over a sufficiently long trial (p.226).
- [condition/sizing] Rolle's Theorem setup (proof 2): any positive-expectation TWR(f) function crosses the f-axis twice — at f=0 (footnote: actually an infinitesimally small f above 0, since TWR(0)=0) and at the f where variance in computed HPRs exceeds (AHPR − 1) — giving interval [a,b] with a relative extremum inside (p.226).

### p.227 (actionable)
- [analysis/sizing] Uniqueness proof: dTWR/df is continuous on the interval; Pythagorean constraint (A and variance move in opposite directions as f varies) guarantees exactly ONE peak — one optimal f, where dTWR/df = 0 (p.227).
- [formula/sizing] Worked derivative (eq. 5.11, garbled in text layer — verify against print) for +2/−1 coin toss at f=.25: sum of product-rule terms = (1.5×−1)+(2×.75) = 0 → slope zero exactly at optimal f=.25 (p.227).

### p.228 (actionable)
- [formula/sizing] dTWR/dT (eq. 5.12) = (A²−S²)^(T/2) × ln(A²−S²); peaks when A²−S²=1, i.e., A²−1 = S² (variance) (p.228).
- [principle/sizing] Optimal f is indifferent to T: A and S are not functions of T, so the f maximizing estimated TWR is the same value for ANY horizon T (p.228).

### p.230 (actionable)
- [definition/analysis] Three growth functions: linear (flat-line growth rate), exponential (linear growth rate), hyperbolic (exponential growth rate). Axes: for growth functions Y=quantity, X=time; for growth rates Y=quantity-change-per-time, X=quantity (p.230).
- [principle/psychology] Population framing: linear growth → members easily coexist; sets up competition/survival concepts for exponential and hyperbolic cases (p.230).

### p.231 (actionable)
- [figure/analysis] Figure 6.1 "The three growth functions" — lines B, C, D are functions; their rates A, B, C sit immediately to their left (p.231).
- [definition/analysis] Hyperbolic growth reaches a singularity (vertical asymptote, infinitely large); exponential just grows ever larger. In hyperbolic growth a mutation with selective advantage can hardly establish itself (population already growing too fast) (p.231).
- [rule/analysis] Functional links between competing species in exponential/hyperbolic growth can cause: (1) increased competition, (2) mutual stabilization, or (3) extinction of all members (p.231).

### p.232 (actionable)
- [principle/psychology] "Trading is exponential, not hyperbolic" — trading becomes hyperbolic only with an unlimited-funds sponsor paying on promised performance (managed money); that sponsor's caveat defines the money manager's problem (p.232).
- [definition/sizing] Prior chapters sought ASYMPTOTICALLY dominant f: the single f maximizing geometric growth with certainty as holding periods → infinity, assuming independent trades (p.232).
- [rule/sizing] Horizon-dependence: 1 play → maximize arithmetic average HPR (f=1.0); infinite plays → maximize geometric mean (optimal f). Truly optimal f is a FUNCTION of the number of finite holding periods you will play; it starts at 1.0 (positive-ME game) and converges to optimal f as horizon →∞ (p.232).

### p.233 (actionable)
- [process/sizing] EACG tree method (2:1 coin-toss, optimal f=.25): enumerate outcome combinations as a branching tree (2 branches/node = 2 scenarios), compute HPRs per node per candidate f, TWRs down the tree, geomean = TWR^(1/n) at each terminal node, average → EACG (p.233).
- [example/sizing] Quit-after-2-plays optimum: allowing different f for play 1 vs play 2, both converge to .5 — bet .5 on each of the first two plays to maximize EACG (p.233).

### p.234 (actionable)
- [rule/sizing] Uniform-f fact: the f optimal for maximizing growth — finite OR infinite streams — is uniform across plays (p.234).
- [figure/sizing] Quit-after-2 HPR tree at f=.5 (tree numbers garbled in text layer — verify against print): outcomes +2/−1 scaled by f=.5 give terminal TWRs 4, 1, 1, .25 (p.234).

### p.235 (actionable)
- [example/sizing] EACG(quit after 2) = (2.0+1.0+1.0+.5)/4 = 4.5/4 = 1.125 — betting .5 per play maximizes it; betting 1.0 on play 1 (the 1-play optimum) does NOT maximize 2-play EACG (p.235).
- [rule/sizing] Quit-after-1 rule: optimal f = the f maximizing arithmetic mean HPR = 1.0 for positive-expectation games, 0.0 for negative-expectation games; for positive-expectation games the EACG-optimal f decreases toward the geometric-mean-maximizing f as quit-horizon grows (p.235).

### p.236 (actionable)
- [rule/sizing] Uniform f is a function of intended quit point: quit after 1 → 1.0; after 2 → .5/.5; infinite → .25/.25... The key word is INFINITELY, not indefinitely — all streams are finite, so the conventional optimal f is slightly suboptimal; the EACG-maximizing f sits slightly ABOVE it (heavier positions) (p.236).
- [figure/sizing] Three-toss combination tree for the quit-after-3 example (tree garbled — verify against print) (p.236).
- [principle/sizing] Landscape caveat: the leverage-space landscape is a function of the quit horizon; the landscapes projected in this book are the asymptotic altitudes (p.236).

### p.237 (actionable)
- [example/sizing] Quit after 3 tosses: computer iteration gives EACG-maximizing f = .37868; per-toss HPRs at that f: win 1.757369, loss .621316 (p.237).
- [figure/sizing] 3-toss HPR/TWR tree (numbers partially garbled — verify against print) (p.237).

### p.238 (actionable)
- [table/sizing] 3-toss EACG computation: sum of 8 terminal geomeans = 8.742641 → EACG = 1.09283. Terminal geomeans (TWR^(1/3)) bracketed: (1.757365), (1.242641/1.242644/1.242639), (.87868 variants), (.621318) (p.238).
- [checklist/sizing] Verification protocol: re-derive with pen/paper or computer allowing NONuniform f; you get the same answers — f is uniform but a function of game length (p.238).

### p.239 (actionable)
- [checklist/sizing] Three EACG conclusions: (1) EACG-maximizing f is always uniform play-to-play; (2) for positive-ME games it starts at 1.0 (arithmetic-mean-maximizer), diminishes each play, asymptotically approaches optimal f; (3) all streams finite → trading "optimal f" is always ever-so-slightly suboptimal, with the difference diminishing each holding period (p.239).
- [table/sizing] EACG quit-schedule table (2:1 coin toss): HPR# 1→f 1.0; 2→.5; 3→.37868; 4→.33626; 5→.3148; 6→.3019; 7→.2932; 8→.2871; ∞→.25 ("this is the value we refer to as the optimal f") (p.239).
- [figure/analysis] Figure 6.2 "Optimal f as an asymptote" (referenced p.239, printed p.240) (p.239).

### p.240 (actionable)
- [figure/analysis] Figure 6.2 "Optimal f as an asymptote" (p.240).
- [principle/portfolio] Continuous-dominance techniques (later chapters) approximate EACG maximization when there is an active/inactive equity split — i.e., anytime someone trades less aggressively than optimal f (p.240).
- [principle/portfolio] Older mean-variance risk-return models disregard leverage and its workings almost entirely — a reason to prefer the new portfolio model (p.240).
- [definition/psychology] Utility theory motivation: geometric mean maximizers are criticized as maximizing only the ln (wealth) case of utility; the book aims to show geometric mean maximization applies regardless of one's utility preference function (p.240).

### p.241 (actionable)
- [warning/psychology] If an investor's utility function is other than ln, markets are a poor place to deal with it — you are on the n+1-dimensional leverage landscape regardless and pay real-currency consequences for suboptimality (p.241).
- [example/psychology] Airport example: $500 in hand, must have $600 ticket; offered 50% win $100 / 50% lose $500 — a GOOD bet because mathematical expectation of UTILITY is positive even though expectation of wealth is negative; good bets are judged on utility expectation (p.241).
- [definition/psychology] Expected Utility Theorem: investors hold a utility-of-wealth function U(x) and choose investments maximizing it; only when U(x) = ln x does expected-utility selection coincide with wealth maximization (p.241).

### p.242 (actionable)
- [definition/psychology] Characteristic 1: utility functions are unique up to a positive linear transformation — adding/subtracting/multiplying/dividing by a positive constant (e.g., 25+ln x, 7·ln x, ln x/1.453456) selects the same investments (p.241-242).
- [definition/psychology] Characteristic 2: nonsatiation — more preferred to less; U′(x) > 0 (eq. 6.01); the preference curve never slopes downward; ln x has U′(x) = x^−1 (p.242).
- [definition/risk] Characteristic 3: risk posture defined by U″(x) on a fair gamble (win $1/lose $1 coin toss): risk-averse → negative U″ (rejects), risk-seeker → positive U″ (accepts), risk-neutral → U″=0 (indifferent). ln x is risk-neutral with U″(x) = −x^−2. Footnote warning: investors SHOULD reject fair gambles — finite bankroll has a lower absorbing barrier; repeated acceptance of fair gambles → ruin with probability approaching certainty (p.242).
- [figure/psychology] Figure 6.3 "Three basic types of utility functions" (printed p.243) (p.242).

### p.243 (actionable)
- [figure/psychology] Figure 6.3 "Three basic types of utility functions" — concave/convex/linear curves keyed to U″(x) (p.243).
- [formula/risk] Characteristic 4 — absolute risk aversion: A(x) = −U″(x)/U′(x) (eq. 6.02); A′(x) > 0 increasing (holds fewer $ in risky assets as wealth grows), = 0 constant, < 0 decreasing (holds more $). ln x: A(x) = x^−1, A′(x) = −x^−2 < 0 → decreasing absolute risk aversion (p.243).

### p.244 (actionable)
- [formula/risk] Characteristic 5 — relative risk aversion (percent-of-wealth in risky assets): R(x) = (−x·U″(x))/U′(x) = x·A(x) (eq. 6.03); R′(x) > 0/0/< 0 = increasing/constant/decreasing relative RA. ln x: R(x) = 1, R′(x) = 0 → constant relative risk aversion (p.244).
- [analysis/psychology] Alternate arguments: R. C. Wentworth contends the mean in Expected Utility Theorem is an ad hoc assumption; players act to maximize the MODE instead — the "survival hypothesis" (p.244).
- [principle/psychology] Wentworth mapping: "one-shot" risky decision + expansion into equivalent time series → identical observed behavior (vs utility theory's nonlinear U(x) step); supported by biology experiments (bumblebee nectar search); book takes no position on utility theory's validity (p.244-245).

### p.245 (actionable)
- [process/psychology] FINDING YOUR UTILITY PREFERENCE CURVE (adapted from Tewles, Harlow & Stone, The Commodity Futures Game, 1977): first pick two extreme outcome values, one positive one negative, each 3-5× larger than the largest win/loss you'd typically expect on the next trade (p.245).
- [parameter/psychology] Worked extremes: expect best-case win $5,000, worst-case loss $3,000 → set extremes +$20,000 upside, −$10,000 downside (p.245-246).
- [definition/psychology] Certainty equivalent = an amount you would accept in lieu of a trading opportunity, or an amount you might pay to sidestep one (p.246).

### p.246 (actionable)
- [process/psychology] Table setup: column 1 "Probabilities of Best Outcome" = 1.0 → 0 in .1 steps (10 rows); column 2 "Probabilities of Worst Outcome" = 1 − col 1; column 3 Certainty Equivalent (row 1 = best outcome value, last row = worst outcome value); column 4 Computed Utility (p.246).
- [process/psychology] Fill-in semantics: row 1 CE = $20,000 means you'd take $20,000 cash instead of a 100% +$20,000 trade; last row CE = −$10,000 means you'd PAY $10,000 to avoid a 100% −$10,000 trade; mid-rows: cash value that makes you forgo e.g. 90% +$20k / 10% −$10k (example answer: $15,000) (p.246).
- [warning/psychology] Use real-money framing: "this is real money with real buying power... rewards or consequences... immediate and in cash" (paraphrase, p.246).

### p.247 (actionable)
- [formula/psychology] Computed Utility = U·P(best outcome) + V·P(worst outcome) (eq. 6.04), with U = 1.0 and V = −1.0 on the first pass; row 2 example: 1×.9 − 1×.1 = .8 (p.247).
- [table/psychology] First-pass table (example): CE values $20,000 / 15,000 / 10,000 / 7,500 / 5,000 / 2,500 / 800 / −1,500 / −3,000 / −4,000 / −10,000 map to computed utilities 1.0, .8, .6, .4, .2, 0, −.2, −.4, −.6, −.8, −1.0 (p.247).
- [process/psychology] Plot certainty equivalents (X) vs computed utilities (Y) → your utility curve (Figure 6.4); then repeat the test with NEW best/worst outcomes chosen from the prior table's certainty equivalents (p.247).

### p.248 (actionable)
- [figure/psychology] Figure 6.4 "Example utility function" — CE on X, computed utility on Y (p.248).
- [table/psychology] Second-pass example: best $10,000 (utility .6 → U=.6), worst −$4,000 (utility −.8 → V=−.8); CE column 10,000 / 8,000 / 6,000 / 5,000 / 4,000 / 2,500 / 500 / −1,000 / −2,000 / −3,000 / −4,000 with utilities .6, .46, .32, .18, .04, −.10, −.24, −.38, −.52, −.66, −.80 (p.248).
- [analysis/psychology] Scattering of repeated passes = inconsistencies in your decisions; usually worse near the extremes (areas where you lack experience winning/losing money) (p.248).

### p.249 (actionable)
- [checklist/psychology] Curve diagnosis: shape should be checked against the five characteristics; imperfect curves are common and "warrant careful analysis." Most conducive form for wealth maximization: straight line pointing up, decreasing absolute risk aversion, constant relative risk aversion, near-indifference to any gamble with even the slightest positive arithmetic ME; less than that → reflect and possibly make personal changes (p.249).
- [principle/portfolio] Utility and the new framework: regardless of your utility preference curve you are somewhere in the leverage space (Fig. 9.2 single game; n+1 dimensions for multiple games) and reap/pay consequences accordingly (p.249).
- [rule/sizing] Non-ln utility still maximizable: substitute utils for dollars per scenario; the utility-optimal f differs from wealth-optimal f, and as equity grows the utility-based f decreases each holding period if you become more risk-averse in satisfaction terms (p.249).

### p.250 (actionable)
- [rule/sizing] Uniformity rule restated: utility preference ln (wealth maximization) → optimal f uniform play-to-play; utility preference other than ln → a NONUNIFORM optimal f (in dollars) from one holding period to the next is called for (p.250).
- [process/sizing] Utils procedure: a util = unit of satisfaction; scenario set must include negative-util scenarios; arithmetic ME of the scenario set must be positive in utils (or negative if it improves the component mix); each new holding period, update scenario outcomes in utils as equity changes → new optimal f → divide by largest losing scenario (in utils) for f$ (in utils) → contracts; track cumulative utils as the equity surrogate (p.250).
- [example/sizing] 2:1 coin toss: if a $2 win is truly 2× as valuable as a $1 loss, wealth-optimal f=.25 also maximizes utility (p.250).

### p.251 (actionable)
- [example/sizing] Non-ln utility example: $2 win worth only 1.5× a $1 loss → assign utils −1 (tails) and +1.5 (heads) → optimal f = .166666 (bet 16⅔% per play to maximize geometric average utility); contracts = cumulative utils ÷ .166666; translate back to a dollar-f to locate yourself on the wealth curve (you sit at f=.166666 on a wealth curve peaking at .25 → suboptimal for wealth, optimal for utility) (p.251).
- [rule/sizing] One holding period, or fresh money each period → maximize ARITHMETIC expected utility; reusing money → maximize geometric expected growth (of wealth or utility — same mathematics); both curves exist in n+1 space; for wealth maximizers the two curves coincide (p.251).
- [process/sizing] Update loop: after a profitable period, re-elicit utils (example: win scenario now 1.4 utils with more wealth) → new optimal f → nonuniform dollar-f across periods (p.251).

### p.252 (actionable)
- [warning/psychology] Forewarning for non-ln users: substituting utils yields a nonuniform optimal f, but you STILL pay the wealth consequences of being off-peak in the n+1-dimensional leverage space; ideally your utility preference function is ln (p.252).

### p.254 (actionable)
- [principle/risk] Optimal-f drawdown paradox: the better the market system, the higher f — and historical drawdown at optimal f can never be lower than f; greater geometric growth ⇒ count on severe drawdowns. Diversification buffers drawdown while staying near the f-curve peak (no need to trim to half-f) (p.254).
- [principle/portfolio] Catalytic effect: while one market system is in drawdown, another performs strongly, canceling the drawdown — the recovering system restarts with no less equity than when its drawdown began (p.254).
- [principle/portfolio] Optimal portfolio mixes are stable: a quantifiable optimal mix exists; past optimal mixes are more likely to stay near-optimal than past system parameters (which change quickly); optimal mixes (and optimal fs) change slowly; correlations between market systems tend to remain constant (p.254-255).

### p.255 (actionable)
- [principle/portfolio] Markowitz (Yale UP, 1959 monograph): sound portfolio management is about COMPOSITION, not individual stock selection; diversification is effective only to the extent correlations are negative (p.255).
- [definition/portfolio] Rational-investor premise: prefer same return with less risk, or more return with same risk; portfolios where yield can rise with no risk increase, or risk falls with no yield loss, are INEFFICIENT portfolios (p.255).

### p.256 (actionable)
- [figure/portfolio] Figure 7.1 — two positively correlated market systems (ρ=+1.00): portfolio variance at least as high as either component — a poor choice (p.256).
- [figure/portfolio] Figure 7.2 — two negatively correlated market systems (A & C): portfolio variance LESS than either alone — a good choice (p.256).

### p.257 (actionable)
- [figure/portfolio] Figure 7.3 risk/reward relationships: Portfolio C is dominated — same return less risk (Portfolio A) or more return same risk (Portfolio B) (p.257).
- [definition/portfolio] Efficient frontier = portfolios on the upper-left edge where yield can't rise without risk rising and risk can't fall without yield falling; efficient portfolios. Frontier extremes hold few components; the middle is usually well diversified. Choice along the frontier is personal (risk aversion) — but "later on, we'll see that there is an exact optimal spot" (p.257).

### p.258 (actionable)
- [principle/portfolio] Markowitz quantified risk for the first time as variation in a portfolio's returns — a definition many have challenged (p.258).
- [setup/portfolio] E-V problem definition: cash account, stocks fully paid (no margin); find lowest expected risk for given expected gain; inputs are RETURNS (dividends + capital appreciation/depreciation over the holding period, as %) and variance of those returns (p.258).
- [warning/validation] Footnote assumption: generating distributions must have FINITE variance; techniques valid only to that extent. Fama (Management Science 11, 1965, pp.404-419) gives parametric efficient-frontier methods for stable Paretian returns with common characteristic exponent when components depend on one market index; infinite-variance case not covered here (p.258).

### p.259 (actionable)
- [table/portfolio] Four-asset example (holding period = 1 year): Toxico E=9.5% V=10%; Incubeast Corp. E=13% V=25%; LA Garb E=21% V=40%; Savings account E=8.5% V=0%. HPR/SD transform: 1.095/.316227766; 1.13/.5; 1.21/.632455532; 1.085/0 (p.259).
- [rule/portfolio] Time horizon is irrelevant as long as it is CONSISTENT across all components (all yearly, or all daily, etc.) — same frame for returns, variances, and correlations (p.259).
- [warning/risk] E-V limits: doesn't differentiate catastrophic-loss probability from variance; Markowitz himself: E-V portfolio is optimal only if investor utility is a function of expected return and variance ONLY (higher moments — skewness, kurtosis — may matter) (p.259-260).

### p.260 (actionable)
- [figure/portfolio] Figure 7.4 — the upper-right quadrant of the Cartesian plane (E vertical, V horizontal) (p.260).
- [warning/risk] "Risk is far broader, and its definition far more elusive" than variance (paraphrase); E-V variance-as-risk retained here for the classical treatment; more in Chapter 12 (p.260).
- [process/portfolio] Input estimation: empirical history, pure estimation, or best — a combination. Regression variant: linear regression on past returns for expected return; variance computed from each past point's deviation from what WOULD HAVE BEEN PREDICTED for it (not from the fitted regression line) (p.260-261).

### p.261 (actionable)
- [rule/portfolio] Correlation inputs must use the SAME time frame as the E/V inputs (yearly data for yearly E/V, daily for daily); and they are correlations of RETURNS (price gains + dividends), NOT of underlying prices (p.261).
- [table/portfolio] Correlation grid: T-I −.15, T-L .05, T-S 0, I-L .25, I-S 0, L-S 0 (T=Toxico, I=Incubeast, L=LA Garb, S=Savings) (p.261).

### p.262 (actionable)
- [formula/portfolio] Covariance: COV(a,b) = R(a,b) × Sa × Sb (eq. 7.01), Sa/Sb = √variance of expected returns. Example: COV(T,I) = −.15 × .316227766 × .5 = −.02371708245 (p.262).
- [formula/portfolio] Inverse: R(a,b) = COV(a,b)/(Sa × Sb) (eq. 7.02) (p.262).
- [formula/portfolio] COV(x,x) = 1 × Sx × Sx = Sx² = Vx (eq. 7.03): a security's covariance with itself is its variance (p.262).

### p.263 (actionable)
- [table/portfolio] Covariance matrix: T: .1, −.0237, .01, 0; I: −.0237, .25, .079, 0; L: .01, .079, .4, 0; S: all 0 (p.263).
- [formula/portfolio] Constraint 1: Σ(i=1..N) Xi = 1 (eq. 7.04), N = number of securities, Xi = percentage weighting; each Xi must be NONNEGATIVE (zero or positive) in this cash-account formulation (p.263).
- [formula/portfolio] Expected return (the E in E-V): Σ Ui·Xi = E (eq. 7.05), Ui = expected return of the ith security (p.263).
- [formula/portfolio] Portfolio variance (the V): V = ΣΣ Xi·Xj·COVi,j (eq. 7.06a) — sum of each security's variance contribution plus all pairwise covariances (p.263).

### p.264 (actionable)
- [formula/portfolio] Equivalent V forms: 7.06b V=ΣΣXi·Xj·Ri,j·Si·Sj; 7.06c V=Σ(Xi²·Si²)+2·ΣΣ(j>i)Xi·Xj·COVi,j; 7.06d same with correlations; all four equivalent; final V always a positive number (p.264).
- [formula/portfolio] Lagrangian method: F(X,Y,L) = H(X,Y) + L·G(X,Y) (eq. 7.07) — L is an undetermined slack variable; solve ∂F/∂X = ∂F/∂Y = ∂F/∂L = 0 simultaneously for relative extremes (p.264).
- [example/portfolio] Lagrange worked example: maximize X·Y s.t. X+Y−20=0 → F=X·Y+L(X+Y−20); Y=−L, X=−L, −2L=20 → L=−10, X=Y=10, max product 100 (p.264-265).
- [formula/portfolio] Multi-constraint form: F(X,Y,Z,L1,L2) = H + L1·G1 + L2·G2 (eq. 7.08) — 5 equations in 5 unknowns (p.265).

### p.265 (actionable)
- [formula/portfolio] Portfolio problem as Lagrangian T: T = V + L1·(ΣXi·Ui − E) + L2·(ΣXi − 1) (eq. 7.11); constraints restated as eq. 7.09 (ΣXi·Ui − E = 0) and 7.10 (ΣXi − 1 = 0); minimum-variance portfolio found by setting ALL first-order partials to zero (p.265-266).
- [formula/portfolio] ∂T/∂X1 = 2X1·COV1,1 + 2X2·COV1,2 + 2X3·COV1,3 + 2X4·COV1,4 + L1·U1 + L2 (eq. 7.12); setting = 0 and dividing by 2 gives the standard row form: ΣXj·COV1,j + .5·L1·U1 + .5·L2 = 0 (p.266).

### p.266 (actionable)
- [formula/portfolio] Row forms for X2..X4 (analogous); ∂T/∂L1 = eq. 7.09 and ∂T/∂L2 = eq. 7.10 (p.267).
- [formula/portfolio] Generalized N-component case: N+2 equations in N+2 unknowns; the 4-component matrix = [returns row; weights-sum row; N covariance rows with .5·L1·Ui + .5·L2 terms] (p.267).

### p.267 (actionable)
- [formula/portfolio] 3-component generalized form shown (returns row =E; sum row =1; 3 covariance rows) (p.267).
- [process/portfolio] Procedure: pick target E, then all input variables are determined → build the coefficients matrix (p.267).

### p.268 (actionable)
- [setup/portfolio] Augmented matrix = coefficients matrix fused with answer column (right-hand-side vector). Matrix for N=4 (6 rows). Row 1: .095 .13 .21 .085 | E; Row 2: 1 1 1 1 | 1; Rows 3-6: covariance rows with L1 column = Ui (.095/.13/.21/.085) and L2 column = 1. Expected returns entered as RAW decimals, not HPRs (p.268).
- [process/portfolio] Set L1=L2=0 in the first two rows; plug chosen E (example .14) into row 1 answer → solve N+2 unknowns (p.269).

### p.269 (actionable)
- [definition/analysis] Primer: polynomials, degrees (term degree = sum of exponents); first-degree polynomial = linear equation (graphs straight), quadratic = parabola; only linear equations are used here (p.269).

### p.270 (actionable)
- [process/portfolio] Row-equivalent matrices method (a.k.a. Gauss-Jordan procedure / Gaussian elimination): build augmented matrix; apply elementary transformations via row operations until the coefficients matrix becomes the IDENTITY matrix (diagonal ones); answers then read directly from the right-hand-side vector (p.270).
- [rule/portfolio] Footnote: the resulting weights give minimum V for given E only to the extent the inputs (E, V per component, every pairwise correlation) are accurate and variance in returns is finite (p.270).

### p.271 (actionable)
- [checklist/portfolio] The three permissible row operations: (1) interchange any two rows; (2) multiply any row by any nonzero constant; (3) multiply any row by a nonzero constant and add to corresponding entries of another row (p.271).
- [process/portfolio] Prescribed sweep: for each diagonal cell k — rule 2 (scale row k by 1/diagonal value to make it 1), then rule 3 on every other row (take negative of that column's value in row k, multiply across row k, add) until the column is zeroed; skip rows already 0 in that column (p.271-272).

### p.272 (actionable)
- [process/portfolio] Worked elementary transformations 1-2 on the E=.14 matrix: row1 × (1/.095) → [1, 1.3684, 2.2105, .8947, 0, 0 | 1.47368]; then zero column 1 in rows 2-5 via row_i + (−value×row1) (p.272).

### p.273 (actionable)
- [process/portfolio] Elementary transformations 3-4: row2 × (1/−.36842) → 1 on diagonal; zero column 2 elsewhere (row1 + (−1.368421×row2), etc.) (p.273).

### p.274 (actionable)
- [process/portfolio] Elementary transformations 5-6 (and 7-8 on p.274-275): diagonalize columns 3 and 4 the same way (p.274).

### p.275 (actionable)
- [table/portfolio] Identity matrix obtained after 12 elementary transformations; solution at E=.14: X1=.12391, X2=.12787, X3=.38407, X4=.36424; L1 = −1.3197/.5 = −2.6394; L2 = .11217/.5 = .22434 (Lagrangians divided by .5 per the generalized form) (p.275).
- [process/portfolio] Interpreting results: for the given E/V/correlation inputs this weight set yields the LOWEST variance for a 14% expected return (p.275).
- [rule/portfolio] Optimal = minimum-variance-at-that-E, conditional on input accuracy (p.275-276).

### p.276 (actionable)
- [table/portfolio] Dollar allocation of $50,000: Toxico .12391 → $6,195.50; Incubeast .12787 → $6,393.50; LA Garb .38407 → $19,203.50; Savings .36424 → $18,212.00 (p.276).
- [rule/portfolio] Real-world slop: fractional shares impossible; odd lots marked up → often better to buy the round lot (300 vs optimal 319.675 shares) — implementation deviates from theoretical optimum (p.276).
- [principle/portfolio] Larger equity → implementation closer to theoretical optimum: $5M fund deviates ~0.2% (31,900 vs 31,967.5 shares); $50K account deviates ~6.5% (p.276).

### p.277 (actionable)
- [definition/portfolio] L1 interpretation: L1 = −δV/δE — the marginal variance in expected returns; with L1=−2.6394, V changes at rate 2.6394 units per unit of E instantaneously at E=.14 (p.277).
- [definition/portfolio] L2 interpretation: restate constraint as ΣXi = M (dollar amount invested); then L2 = δV/δM — the marginal risk of increased/decreased investment (p.277).
- [example/portfolio] Portfolio variance at E=.14 via eq. 7.06a: sum of all Xi·Xj·COVi,j terms = .0725872809 → minimum V = .0725872809 (p.277).

### p.278 (actionable)
- [rule/portfolio] NEGATIVE-WEIGHT DELETION RULE (critical): whenever any of the first N rows of the right-hand-side vector is ≤ 0, "pull that row + 2 and that column out of the starting augmented matrix" and re-solve — i.e., delete the negative component's Xi column AND its covariance row (row i+2). If either of the LAST TWO rows' answers (the Lagrangians) is ≤ 0, do nothing — Lagrangians are allowed to be negative (p.278).
- [example/portfolio] E=.18 first pass: X1=.21401, X2=.22106, X3=.66334, X4=−.0981 (disinvest 9.81% in savings), L1=−2.639, L2=.22434 → X4 negative (p.278).
- [example/portfolio] E=.18 after deleting column 4 + row 6: X1=.1283688, X2=.1904699, X3=.6811613, L1=−2.38/.5=−4.76, L2=.210944/.5=.4219 (p.279).

### p.279 (actionable)
- [example/portfolio] Multiple deletions (E=.1965): first pass shows X1 (Toxico) and X4 (Savings) negative → delete column 1 + row 3 (Toxico) AND column 4 + row 6 (Savings) → solution: Incubeast .169, LA Garb .831, L1=−2.97/.5=−5.94, L2=.2779695/.5=.555939 (p.279-280).
- [rule/portfolio] Bookkeeping warning: when pulling rows/columns you must remember which rows correspond to which variables, especially with multiple deletions — annotate rows with "Pertains to" labels (p.279).

### p.280 (actionable)
- [process/portfolio] Alternative solver — inverse matrix: augment the IDENTITY matrix (not the RHS vector) onto the coefficients matrix; row-reduce; the transformed right side becomes C^−1 (p.280-281).
- [table/portfolio] C^−1 for the 4-asset example (columns 1-2 shown): row1 [2.2527, −.1915]; row2 [2.3248, −.1976]; row3 [6.9829, −.5935]; row4 [−11.5603, 1.9826]; row5 [−23.9957, 2.0396]; row6 [2.0396, −.1734] (p.281).

### p.281 (actionable)
- [formula/portfolio] Closed-form weights from the inverse: optimal weight_i = E·C^−1[i,1] + S·C^−1[i,2] (S = sum of weights = 1); e.g. .14×2.2527 + 1×(−.1915) = .1239 Toxico; similarly .1279, .3841, .3641; Lagrangian rows: multiply the row result by 2 (.5·L1 = E·(−23.9957)+S·2.0396 = −1.319798 → L1 = −2.6395; L2 = .2243) (p.282).
- [rule/portfolio] With C^−1 in hand you can solve for ANY E instantly — provided all weights come out positive; if any weight is negative, rebuild the coefficients matrix WITHOUT that item and recompute the inverse (p.282).
### p.282 (actionable)
- [rule/portfolio] Short-sale setup begins: expected return of a short = expected % gain on the decline MINUS dividends going ex-date over the holding period (p.282).

### p.283 (actionable)
- [rule/portfolio] Short-sale correlation adjustment: multiply by −1 every linear correlation coefficient involving a stock you are shorting; short BOTH members of a pair → coefficient unchanged (−.15 × −1 × −1 = −.15) (p.283).
- [process/portfolio] To solve for E when you know V: iterate using the chapter's techniques (no closed form given) (p.283).
- [analysis/portfolio] Further matrix methods exist (Cramer's Rule, Simplex Method, Simplex Tableau) — more involved, not needed here; reference: Childress, Sets, Matrices, and Linear Programming. Footnote: all transactions assumed in a cash account; margin interest not calculated even for shorts (p.283).

### p.284 (actionable)
- [principle/portfolio] Chapter 8 goal: combine optimal f with classical portfolio theory; study the geometry of portfolio construction (p.284).
- [setup/portfolio] CML construction: Point A = risk-free return (usually 91-day Treasury bills) at SD=0; Point B = tangent portfolio (the single efficient-frontier portfolio touched by a line from the risk-free point). Segment AB = mixes of portfolio B and the risk-free asset; any point on AB dominates the efficient frontier at the same risk (higher return, same risk) (p.284-285).

### p.285 (actionable)
- [figure/portfolio] Figure 8.1 "Enhancing returns with the risk-free asset" (p.285).
- [definition/portfolio] Capital Market Line (CML): the ray from (0, RFR) tangent to the efficient frontier at B; to the RIGHT of B it represents borrowing to invest further in B — dominating frontier portfolios at equal risk (p.285).
- [principle/portfolio] Point B is usually a very well-diversified portfolio (mid-frontier where the tangent touches); frontier extremes have few components (p.285).

### p.286 (actionable)
- [definition/portfolio] Separation Theorem (Tobin 1958): investment decision vs financing decision are distinct; all rational investors want the same portfolio, differing only in leverage along the CML (p.286).
- [formula/portfolio] Tangent portfolio selection: Tangent Portfolio = MAX{(AHPR − (1+RFR))/SD} (eq. 8.01) — the brace contents are the SHARPE RATIO (expected excess return ÷ SD of HPRs); the highest-Sharpe portfolio is where the CML is tangent for that RFR. AHPR = E coordinate, SD = V coordinate (as SD, not variance) (p.286).
- [principle/validation] Sharpe ratio × √(number of periods derived over) = t statistic → confidence level that AHPR exceeds RFR by more than chance, assuming finite variance (p.286).
- [setup/portfolio] Worked context: quarterly HPRs; RFR = 1.5%/quarter ≈ 6%/year (p.286-287).

### p.287 (actionable)
- [example/portfolio] Sharpe computation example: (1.002 − (1+.015))/.00013 = −.013/.00013 = −100 (negative below the RFR point) (p.287).
- [table/portfolio] Efficient-frontier + CML table (RFR=.015): Sharpe peaks at .502265 at coordinates (1.03, .02986) → the tangent portfolio; table columns: AHPR, SD, Eq.(8.1a) Sharpe, Percentage in tangent portfolio, CML AHPR (p.287-288).

### p.288 (actionable)
- [formula/portfolio] Percentage in tangent portfolio: P = SX/ST (eq. 8.02), SX = SD coordinate of the CML point, ST = SD of tangent portfolio. Example: .08296/.02986 = 2.7782 = 277.82% (fully invested plus $1.7782 borrowed per $1 invested) (p.288).
- [table/portfolio] Table continuation: AHPR 1.05 / SD .08296 / Sharpe .421902 / 277.82% / CML AHPR 1.0567 (p.288).

### p.289 (actionable)
- [formula/portfolio] CML AHPR: ACML = AT·P + (1+RFR)·(1−P) (eq. 8.03); inverse: SD = P·ST (eq. 8.04) (p.289).
- [formula/portfolio] GEOMETRIC conversion of the frontier: GHPR = √(AHPR² − V), V = variance coordinate = SD² (radical lost in text layer — verify against print). With reinvestment, the efficient frontier must be evaluated on GHPR, not AHPR (p.289).

### p.290 (actionable)
- [figure/portfolio] Figure 8.2 "The efficient frontier with/without reinvestment" — AHPR vs GHPR frontiers (p.290).
- [formula/portfolio] Geometric optimal portfolio condition: AHPR − 1 − V = 0 (eq. 8.05a), equivalently AHPR − 1 = V (8.05b), AHPR − V = 1 (8.05c), AHPR = V + 1 (8.05d); AHPR = E coordinate, V = variance (SD²) coordinate (p.290).

### p.291 (actionable)
- [warning/risk] Geometric-optimal drawdown paradox: portfolio variance is positively correlated with drawdown; geometric optimal has E = V (E = AHPR−1) ⇒ high drawdowns; the higher the GHPR, the greater the equity retracements. Diversification should therefore be aimed at the HIGHEST geometric mean, not the lowest drawdown — the two pull in opposite directions (p.291).
- [definition/portfolio] Geometric optimal portfolio = where a line from (0,0) with slope 1 intersects the AHPR efficient frontier (p.291).
- [formula/portfolio] TWR projections: GTWR = GHPR^N; ATWR = 1 + N·(AHPR − 1) (constant-contract, no reinvestment). Examples: GHPR 1.0154^50 = 2.15; AHPR 1.03 → 1 + 50×.03 = 2.5 after 50 trades (p.291).

### p.292 (actionable)
- [figure/portfolio] Figure 8.3 — frontiers a few trades later; GTWR line approaching ATWR (p.292).
- [principle/portfolio] Growth crossover: at some N the geometric TWR overtakes the arithmetic; with more trades geometric becomes infinitely greater (p.292).
- [formula/portfolio] Trades to reach a goal: T = ln(Goal)/ln(Geometric Mean), Goal = TWR multiple on starting stake (p.292).

### p.293 (actionable)
- [figure/portfolio] Figure 8.4 — geometric TWR has overtaken arithmetic (p.293).
- [example/portfolio] Matching-horizon example: T = ln(1.031)/ln(1.01542) = .035294/.0153023 = 1.995075 ≈ 2 trades for the geometric optimal portfolio (GHPR 1.01542) to reach the same-V arithmetic portfolio's 1-trade level (AHPR 1.031) (p.293).
- [formula/portfolio] Geometric/arithmetic equality (implicit, iterate): GHPR^N = 1 + N·(AHPR − 1) (8.08a) ⇔ 1 + N·(AHPR−1) − GHPR^N = 0 (8.08b) ⇔ 1 + N·AHPR − N − GHPR^N = 0 (8.08c) ⇔ N = (GHPR^N − 1)/(AHPR − 1) (8.08d); solution only by iteration (p.293-294).

### p.294 (actionable)
- [example/portfolio] Crossover point: for GHPR 1.01542 / corresponding AHPR 1.031, N = 83.49894 trades — after ~83.5 elapsed trades the geometric TWR overtakes the arithmetic at that variance coordinate (p.294).
- [formula/portfolio] CML for GHPR: CMLG = √(CMLA² − VT·P) (eq. 8.09; radical lost in text layer — verify against print), where VT = variance coordinate of the tangent portfolio, P from eq. 8.02 (p.294).
- [rule/portfolio] For any given RFR the tangent portfolio and the geometric optimal portfolio are usually NOT the same (p.294).

### p.295 (actionable)
- [figure/portfolio] Figure 8.5 "AHPR, GHPR, and their CML lines" (p.295).
- [formula/portfolio] Equality condition: tangent = geometric optimal ONLY when RFR = GHPR_OPT − 1 (eq. 8.10). If RFR > GHPR_OPT − 1, geometric optimal lies LEFT of (less variance than) the tangent; if RFR < GHPR_OPT − 1, tangent lies left; tangent never has a higher GHPR than the geometric optimal (p.295).
- [rule/portfolio] The tangency point for the GHPR CML occurs at the SAME SD coordinate as for the AHPR CML (p.295).

### p.296 (actionable)
- [formula/portfolio] GHPR tangent portfolio: Tangent = MAX{(GHPR − (1+RFR))/SD} (eq. 8.11) — substitute GHPR for AHPR in 8.01 (p.296).
- [table/portfolio] Constrained geometric optimal portfolio (4 assets): found at E = .1688965 and V = .1688965 (satisfying 8.05); GHPR = 1.094268; composition: Toxico 18.89891%, Incubeast 19.50386%, LA Garb 58.58387%, Savings account .03014% (p.296).

### p.297 (actionable)
- [process/portfolio] Iteration to geometric optimal: test E (about halfway between the highest and lowest AHPRs; −1 noted as a good starting point as printed); solve the matrix; if resulting variance > E, lower E next pass; if variance < E, raise E; repeat until eq. 8.05 is satisfied (p.296-297).
- [definition/portfolio] NIC (non-interest-bearing cash) definition for the matrix: arithmetic average daily HPR = 1.0; population SD (and variance and covariances) of daily HPRs = 0; correlation coefficients to every other market system = 0 (p.297).

### p.298 (actionable)
- [rule/portfolio] Unconstrained-portfolio technique: add NIC as a component and set the sum-of-weights constraint S arbitrarily high — a good initial value is 3 × the number of market systems (excluding NIC): 4 systems → S = 12. The gap between S and the realized weight sum becomes NIC's weight; NIC is a null entry, not actually invested (p.297-298).
- [setup/portfolio] NIC must be included as the LAST, Nth market system of N in the starting augmented matrix (p.298).
- [table/portfolio] 5-component parameter table adds NIC (E as HPR 1.00, SD 0); covariance table gains an all-zero row/column for NIC (p.297-298).

### p.299 (actionable)
- [formula/portfolio] Unconstrained generalized form: row 2 answer = S (the sum-of-weights constraint, e.g., 12); row 1 answer = E; N covariance rows (p.298-299).
- [warning/portfolio] Degenerate-solution rule: any component with ZERO variance and AHPR > 1 (the savings account) becomes the whole optimal portfolio levered to the required E → remove it and restart; re-solving with Toxico/Incubeast/LA Garb/NIC and S=9 gives E = V = .2457, GHPR = 1.142833 (p.299).
- [rule/portfolio] NIC-presence test: if NIC is NOT among the geometric-optimal components, raise S and re-solve — repeat until NIC appears; NIC's presence certifies the portfolio is unconstrained; NIC's percentage magnitude is irrelevant since it isn't invested (p.300).

### p.300 (actionable)
- [table/portfolio] Unconstrained geometric optimal portfolio (E=V=.2457, GHPR=1.142833): Toxico 102.5982%, Incubeast 49.00558%, LA Garb 40.24979%, NIC 708.14643% — weights >100% are legitimate under leverage (p.300).
- [rule/portfolio] Correlation extremity: with only 2 components, ρ = −1 and both positive expectation ⇒ the portfolio never has a losing period ⇒ an infinite number of contracts is required (weights →∞); the lower the correlations, the higher the required percentages; the gap to S is filled by NIC (p.300).
- [principle/portfolio] Unconstrained frontiers: unconstrained AHPR frontier = leverage without reinvestment; unconstrained GHPR frontier = leverage with reinvestment; the unconstrained geometric optimal (greatest geometric growth) is found via eq. 8.05a-d (p.299).

### p.301 (actionable)
- [formula/sizing] Daily HPR = (A/B) + 1 (eq. 4.14 restated): A = dollars made or lost that day, B = optimal f in dollars; time length (day/week/month/quarter/year) is free but must be IDENTICAL for all components and for the correlation computations; example: f$=2,000 market system makes $100 in a day → HPR = 1.05 (p.300-301).
- [formula/sizing] Equalized-data version: Daily HPR = D$/f$ + 1, where D$ = (Tonight's Close − Last Night's Close) × Dollars per Point, and f$ is the current optimal f in dollars computed with the current price variable = last night's close; do not mix equalized and non-equalized market systems in one portfolio (p.301).
- [process/portfolio] Input construction: expected return for a component = (arithmetic average of its periodic HPRs) − 1; variance input = variance of those periodic HPRs; correlation coefficients = between the periodic HPRs of each pair (p.301).

### p.302 (actionable)
- [warning/portfolio] CRITICAL INPUT RULE: portfolios whose parameters are derived from current component PRICES are not truly optimal — "To discern the truly optimal portfolio you must derive the input parameters based on trading one unit at the optimal f for each component" (≤12-word quote, p.301-302); price-based parameters are arbitrary; you cannot be more at the peak of the f curve than optimal f itself (p.302).
- [rule/sizing] WEIGHT vs QUANTITY: "weight and quantity are not the same thing" (p.302). Reflect portfolio weights back into optimal fs: adjusted f$ = f$ / weight. Example: Toxico $2,500/1.025982 = $2,436.69; Incubeast $4,750/.4900558 = $9,692.77; LA Garb $5,000/.4024979 = $12,422.43 → trade 1 contract per adjusted-f$ of equity (100 shares = 1 contract for stocks); disregard margin for now (addressed later) (p.302).
- [rule/sizing] Equalized-data caveat: if you equalize, your f$ changes daily per the previous day's close (per eq. 2.11) (p.302).

### p.303 (actionable)
- [analysis/sizing] Adjusted-f proof of optimality: f values are NOT actually changed — trading f$ on (weight × 100%) of equity ≡ trading (f$/weight) on 100% of equity; example: f$=2,000 with weight .5 → 50% of account at full f$ ≡ 100% at $4,000 adjusted f$; a computational shortcut, still optimal (p.302-303).
- [principle/portfolio] In nonleveraged (unmargined stock) portfolios weighting and quantity are synonymous; in leveraged portfolios (futures) they are genuinely different; optimal QUANTITIES are what we seek, derived from optimal WEIGHTINGS (p.303).
- [process/portfolio] Detrending for correlations: two positively-drifting equity curves show slight positive correlation spuriously; fix = fit a least-squares regression line to each equity curve, take point-by-point differences from the line, convert the detrended equity curve back to daily (noncumulative) equity changes, compute correlations on that. VALID only for correlations of daily equity changes, never prices (prices and daily equity changes can be linked, e.g., long-term MA crossover systems); always use with caution (p.303).

### p.304 (actionable)
- [warning/backtest] Detrend failure mode: infrequently trading systems (two day-trading systems, 1 trade/week each on different days) get INFLATED positive correlation after detrending — rising regression lines make most zero-change days negative differences, manufacturing high correlation (p.303-304).
- [rule/backtest] The daily AHPR and the standard deviation of HPRs must ALWAYS be figured off NONdetrended data; detrended data is for correlation inputs only (p.303-304).
- [principle/portfolio] Unconstrained frontiers are ONE portfolio at different leverage: weight ratios are constant for any E; example at E=.1: Toxico .4175733, Incubeast .1994545, LA Garb .1638171; at E=.3: 1.252726, .5983566, .49145 — same ratios (Toxico/Incubeast = 2.0936, Toxico/LA Garb = 2.5490, Incubeast/LA Garb = 1.2175). (Not true for constrained frontiers.) (p.304)

### p.305 (actionable)
- [rule/portfolio] Finding the unconstrained geometric optimal, method 1: find the constrained portfolio (sum of weights = 1) whose SECOND Lagrangian multiplier L2 = 0 (by iteration); that portfolio is the one levered up/down for every E; the E satisfying eq. 8.05 then gives the unconstrained geometric optimal (p.305).
- [rule/portfolio] Method 2 — L1 criterion: the portfolio along the UNconstrained AHPR frontier that is geometric optimal has FIRST Lagrangian multiplier L1 = −2 (eq. 8.12); L1 = instantaneous rate of change of variance w.r.t. expected return, sign reversed (L1=−2 ⇒ variance changing at rate 2 opposite return) (p.305).
- [rule/portfolio] Footnote identity: the geometric optimal portfolio has L2 = 0 when constrained to sum=1, L1 = −2 when unconstrained, and also L2 = 0 when unconstrained (p.305).

### p.306 (actionable)
- [formula/sizing] Optimal q: multiply the constrained tangent portfolio's weights by q, approximated by q = (E − RFR)/V (eq. 8.13), E = arithmetic expected return of the tangent portfolio, V = its variance; eq. 8.13 is a very close approximation of the true optimal q (p.306).
- [table/portfolio] Unconstrained geometric optimal for the q example: weights Toxico 1.025955, Incubeast .4900436, LA Garb .4024874; AHPR = 1.245694, variance = .2456941; Sharpe ratio = .49568 (RFR assumed 0) (p.306).

### p.307 (actionable)
- [table/portfolio] Constrained tangent portfolio at RFR=0 (sum=1, no NIC): Toxico .5344908, Incubeast .2552975, LA Garb .2102117; AHPR = 1.128, variance = .066683; Sharpe ratio .49568 — IDENTICAL to the unconstrained geometric optimal's Sharpe (p.306-307).
- [example/sizing] q worked: scale factor = .245694/.128 = 1.9195; q = (.128 − 0)/.066683 = 1.919529715; multiplying tangent weights by 1.9195 reproduces the unconstrained geometric optimal (.5344908→1.025955, .2552975→.4900436, .2102117→.4035013) (p.307).
- [rule/sizing] RFR conventions: always assume RFR = 0 for futures (no actual borrowing/lending to lever); with stocks the leverage used may also require RFR = 0 (p.307).

### p.308 (actionable)
- [formula/risk] Nominal → effective annual rate: E = (1 + R/M)^M − 1 (eq. 8.14), R = nominal annual rate, M = compounding periods/year; example 9% nominal monthly → (1.0075)^12 − 1 = .093806898 (p.308).
- [parameter/risk] Weekday count: 365.2425/7×5 = 260.8875 weekdays/year; daily RFR = .093806898/260.8875 = .0003595683887 (p.308).
- [rule/sizing] When you actually pay interest to lever: input the (daily) RFR into the Sharpe ratio eq. 8.01 and into optimal q eq. 8.13 to move from the constrained tangent portfolio to the unconstrained geometric optimal (p.307-308).

### p.309 (actionable)
- [rule/portfolio] RFR > 0 direct unconstrained solve: subtract the RFR from each component's expected return EXCEPT NIC (NIC stays expected return 0 / AHPR 1.00), set sum-of-weights arbitrarily high, include NIC, solve → unconstrained geometric optimal at that RFR (p.308-309).
- [warning/portfolio] No CML lines may be placed on UNconstrained AHPR/GHPR frontiers (the frontier is one portfolio at different leverages); CML lines are meaningful only on constrained (sum of weights = 1) frontiers (p.309).

### p.310 (actionable)
- [analysis/portfolio] Chapter 9 framing: since the 1950s portfolios were optimized as risk vs return (max return, min risk) — the old paradigm (Kuhn, The Structure of Scientific Revolutions, on paradigm maturity); risk was never adequately defined — variance → possibly infinite/undefined → dispersion isn't risk, calamitous loss is (p.310).

### p.311 (actionable)
- [figure/portfolio] Figure 9.1 "Conceptual view of the old framework, left, with the new, right" (p.311).
- [principle/portfolio] New framework input superiority: inputs are SCENARIOS of different outcomes per market/market system (a more accurate approximation of the real return distribution), closer to how managers think ("a y% chance of an x% gain or loss"), and can include far-out slim-probability tail scenarios (p.311-312).
- [principle/portfolio] Footnote: Chapter 12 will juxtapose the leverage-space portfolio to its respective drawdown to truly maximize return for a given level of "risk" (p.311).

### p.312 (actionable)
- [principle/portfolio] Model mechanics: each market system gets a SPECTRUM of scenarios; the model discerns optimal allocations across MULTIPLE simultaneously traded scenario spectrums (p.312).
- [example/sizing] Correlation's effect on simultaneous f (two 2:1 coin-toss games; single-game optimal f=.25): ρ = +1.0 → bet (.25−x) and x, total exposure never exceeds .25 — no more than single-game exposure (p.312).
- [example/sizing] ρ = −1.0 → optimal f = .5 for EACH game (net exposure 1.0 = 100%) since a losing simultaneous sequence is impossible even for one play (p.312).
- [example/sizing] ρ = 0 → optimal bet = .23 on EACH game (total .46 per play) — EXCEEDS the single-game .25; "diversification clearly does not reduce risk; rather, it increases it" when managed for optimal growth (≤12-word quote, p.312): the 1-in-4 chance both plays lose means an immediate 46% drawdown (p.312).

### p.313 (actionable)
- [warning/risk] Correlation instability principle: in market-price environments, when a large move occurs in one component, pairwise correlation increases, often dramatically; "when the big moves come, things tend to line up and move together" (≤12-word quote, p.313); in incidental periods (most periods) correlations revert toward zero (p.312-313).
- [setup/validation] Correlation instability STUDY design: 8 markets — crude oil (CL), gold (GC), corn (C), S&P 500 Cash Index (SPX), Exxon (XOM), Ford (F), Microsoft (MSFT), Pfizer (PFE); continuous back-adjusted futures contracts; daily data Jan 1986–May 2006 (~20 years); each market reduced to daily % of previous day; means/SDs computed on a ROLLING 200-day window up to each date (avoiding the error of perfect foreknowledge); effective start after build-up = October 19, 1987; 4,682 trading days; mid-Sept 2001 calendar alignment slop acknowledged as immaterial (p.313).

### p.314 (actionable)
- [example/risk] CL-GC: all days ρ = .18168; on days CL moves > 3σ (57 days) ρ = .60607; on days CL moves < 1σ (3355 days) ρ = .08755 (p.314).
- [example/risk] F-PFE: all days ρ = .15209; when SPX moves > 3σ ρ = .74669; when SPX < 1σ ρ = .02532 (p.314).
- [example/risk] C-MSFT: all days ρ = .02210; when GC > 3σ ρ = .24606; when GC < 1σ ρ = .01157 (p.314).
- [example/risk] Negative exaggeration too: GC-SPX all days ρ = −.14057; when CL > 3σ ρ = −.49034; when CL < 1σ ρ = −.10906 (p.314).

### p.315 (actionable)
- [table/risk] Full correlation panels: "All days" (4682 of 4682 points) and "CL beyond 3 sigma" (57 of 4682) — all 28 pairwise correlations per panel (e.g., SPX-F .44748 all days vs .75084 on CL>3σ days; CL-SPX −.06337 vs −.48893) (p.315).

### p.316 (actionable)
- [table/risk] Panels: "CL within 1 sigma" (3355 points), "GC beyond 3 sigma" (49 points), "C beyond 3 sigma" (63 points) — e.g., SPX-MSFT .46447 all days vs .81407 on GC>3σ days (p.316).

### p.317 (actionable)
- [table/risk] Panels: "GC within 1 sigma" (3413), "C within 1 sigma" (3391), "SPX beyond 3 sigma" (37), "XOM beyond 3 sigma" (31) — on SPX>3σ days: SPX-XOM .88049, SPX-F .88544, SPX-MSFT .93530, SPX-PFE .87857, F-MSFT .86785 (p.317).

### p.318 (actionable)
- [table/risk] Panels: "SPX within 1 sigma" (3366), "XOM within 1 sigma" (3469), "F beyond 3 sigma" (43), "MSFT beyond 3 sigma" (39), "F within 1 sigma" (3513), "MSFT within 1 sigma" (3788) — within-1σ panels collapse toward 0 for non-equity pairs (p.318).

### p.319 (actionable)
- [warning/risk] Study conclusion: big moves in one market amplify correlations among others (USD denomination only a partial cause); the correlation parameter "fails us at those very times when we are counting on it the most" (≤12-word quote, p.319); a single correlation coefficient composites incidental and high-volatility periods → misleading as the sole joint-movement parameter (p.319).
- [analysis/validation] Fat-tail check within the study: normal expectation = 68.2689% of 4,682 points within 1σ → 3196.35 expected, but MORE observed in every case; 0.26998% expected beyond 3σ → 12.64 expected, but FAR more observed — consistent with fat tails; shortfall appears between |1| and |2| sigma (p.319).
- [warning/sizing] Correlation-error consequence: if you believe ρ=0 between two 2:1 games and bet .23+.23=.46, but true ρ=+1 (optimal total .25), you are far RIGHT of the f-curve peak (p.319).
- [principle/portfolio] New model's answer: disregard correlation as a solitary parameter; address the JOINT PROBABILITIES of two scenarios (one from each pairwise component) occurring simultaneously, as price history dictates (p.319).

### p.320 (actionable)
- [principle/portfolio] Distribution generality: the new model holds for ANY distribution of returns — old models' normal assumption thinned the tails and under-accounted extreme outcomes; scenarios can bin any density shape, even Stable Paretian; ask "what is the probability of these scenarios occurring?" not distance-from-mode questions (p.320).
- [definition/portfolio] Leverage redefined: leverage = how you PROGRESS your quantity through time as account equity changes — equivalent to borrowing; example: with $1M, buy 100 XYZ at $50, then buy 100 more before profits cover the cost — the buy/sell SCHEDULE is leverage whether borrowed or own money is used (p.320).

### p.321 (actionable)
- [definition/portfolio] Leverage's two senses: (1) degree of borrowing to take a position; (2) the schedule/progression upon which further positions are taken or removed — applies to ALL assets including conservative bond funds, where the accumulation schedule matters as much as timing/selection (p.321).
- [principle/portfolio] Derivatives proliferation made the old 2-D E-V framework ill-equipped; the modern environment demands a leverage-focused allocation framework — the main reason the new framework is superior (p.321).

### p.322 (actionable)
- [principle/portfolio] The new framework is a MAP of leverage space: it shows the consequences/payoffs (ending multiple vs peak, minimum expected drawdown) of any position-progression schedule — visibility old frameworks lacked (p.321-322).
- [figure/portfolio] Figure 9.2 "Two-to-one coin toss game, 40 plays. Ending multiple of starting stake betting different percentages of stake on each play" (p.322).
- [checklist/portfolio] Superiority summary: (1) focus on the dynamics of leverage; (2) straightforward scenario inputs, "unperverted by the misuse of the delusional correlation coefficient parameter," working on any return distribution; (3) consequences of actions readily visible (p.322).

### p.323 (actionable)
- [rule/sizing] Two simultaneous 2:1 coin-toss games: uncorrelated → bet 23% on each; perfect positive correlation → 12.5% on each; ≥25% on each → you go broke with probability approaching certainty as game length grows (p.322-323).
- [principle/portfolio] n+1 landscape: trading more than one market system puts you in an n+1-dimensional terrain (n = number of market systems) with a SINGLE peak; 2 games → 3-D landscape (peak at .23/.23 for ρ=0); 3 games → 4-D; only one peak regardless of dimensions (p.323).
- [figure/portfolio] Figure 9.3 "Two-to-one coin toss—one play" (p.323).

### p.324 (actionable)
- [figure/portfolio] Figure 9.4 "Two-to-one coin toss—10 plays" (p.324).
- [principle/portfolio] As plays elapse the peak gets higher and the gap between the peak and any other point grows — true for any number of markets, even one (p.324).
- [warning/portfolio] Missing the peak in n+1 dimensions → you go broke FASTER than in the single game; an f value can be assigned to any trader in any market with any method at any time; missing the single-game peak yields at best a fraction of due profits plus worse drawdowns — or ruin despite an extremely profitable system (p.324).

### p.325 (actionable)
- [figure/portfolio] Figure 9.5 "Two-to-one coin toss—40 plays" (p.325).
- [principle/portfolio] Trading a portfolio of markets/systems MAGNIFIES the effect of missing the peak in n+1 space (p.325).

### p.326 (actionable)
- [example/portfolio] Old vs new framework on two simultaneous 2:1 games (all pairwise ρ=0): new framework peak = 23%/23%; old E-V inputs (E=.5, V=2.25) output .5 for both games — but if a game is $1 stake, .5 is way beyond the .23 optimal (p.325-326).
- [rule/portfolio] The correct leverage-aware answer: .5 of .46 of the account; old mean-variance models say nothing about leverage (either sense), nothing about your location in the n+1 landscape, and nothing about other important points (e.g., points of inflection, next chapter) (p.326).

### p.327 (actionable)
- [principle/portfolio] Residence in the n+1 landscape is as important as your market systems, timing, or trading ability (p.327).
- [process/portfolio] Mathematical optimization = maximizing/minimizing an objective function over parameter(s) via iterative search; for a single market system, even a brute-force scan (all f from 0 to 1.0 by .01) works, with a Chapter-4 geometric-mean-HPR function as objective; the returned (f, value) pairs are coordinates in n+1 space (p.326-327).

### p.328 (actionable)
- [formula/portfolio] OBJECTIVE FUNCTION (eq. 9.01, exponent garbled in text layer — verify against print): G(f1…fn) = (Π k=1..m HPRk^Probk)^(1/Prob), where n = number of scenario spectrums (market systems/components), m = product of scenario counts across spectrums, Prob = Σ of all m Probk, Probk = probability weight of the kth combination (p.328).
- [formula/portfolio] Component HPR (eq. 9.02): HPRk = 1 + Σ(i=1..n) (fi × (−PLk,i / BLi)), where fi = f value for component i (fi > 0, may exceed 1.0), PLk,i = outcome profit/loss of component i for combination k, BLi = worst outcome of scenario spectrum i (p.328).

### p.329 (actionable)
- [formula/portfolio] Joint-probability estimate (eq. 9.03): Probk = (Π over all pairs i<j of P(ik | jk))^(1/(n−1)); P(ik|jk) = joint probability of the scenarios in spectra i and j for combination k (p.328-329).
- [process/portfolio] Odometric enumeration of k = 1..m: all spectrums start at their worst (leftmost) value; the rightmost spectrum cycles through all its values, then the next-rightmost increments — like a car odometer; 3 coins × 2 scenarios = 8 combinations (p.329).
- [formula/portfolio] Pairwise joint probabilities needed at any k: n!/(n−2)!/2 → 2 spectra: 1; 3: 3; 4: 6; 5: 10 (p.329).

### p.330 (actionable)
- [example/portfolio] Eq. 9.03 worked: n=3 spectra (A,B,C), each 2 outcomes, all pairwise joint probabilities .25 → Prob1 = (.25 × .25 × .25)^(1/(3−1)) = .015625^(1/2) = .125 (p.330).
- [warning/portfolio] Eq. 9.03 validity limits: it assumes all elements move randomly w.r.t. each other (pairwise ρ = 0); it is INVALID with more than two spectrums unless all pairwise correlations are 0 — pairwise probabilities cannot infer a triple joint probability (example: P(A&B)=.5, P(A&C)=.6, P(B&C)=.1 — the triple probability could be anything from 0 to 1 depending on when they co-occur) (p.330).
- [rule/portfolio] Requirement: derive ACTUAL joint probabilities from empirical data, or accurately approximate them, for ≥3 simultaneous spectra; (9.03) used as a proxy only in the chapter's examples (p.330).

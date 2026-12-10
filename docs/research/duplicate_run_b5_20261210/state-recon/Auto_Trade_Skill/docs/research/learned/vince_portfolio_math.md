# Learned: The Handbook of Portfolio Mathematics (Ralph Vince, Wiley 2007)

**book_id:** vince_portfolio_math · **author:** Ralph Vince · **source sha256:** `c1af6f615f19…` · **pages:** 445 (pdf; book ≈ pdf − 23) · **distilled entries:** 1036 · **figure notes:** 83 · **needs_ocr pages:** 7

## Honesty notes
- Own-language distillation; no long excerpts (verbatim <=12 words); raw PDF never committed.
- All page cites below are **PDF pages**; book page ≈ pdf − 23 (pdf p.111 = book p.88). Chunk files cite the same pdf pages.
- Text layer loses radicals, superscripts and stacked exponents in many equations; every corrupted formula carries a "(verify against print)" flag in the chunks and below. Affected: (1.04), runs-test Z radical, (1.05), (1.08), (2.14), (2.15b), (2.21) decimal drop, (2.24)–(2.26), (2.38), (2.51), t-variate radical, (2.56), (2.57) numerator term, (2.58), (2.59) operator, (4.15), (4.16), (5.08), EGM radicals, (5.11), (9.01)/(9.04) exponent stack, FGHPR radicals, (12.01) exponent placement.
- needs_ocr pages (7, all chunk 3): 227, 233, 234, 236, 237, 238, 328 — uniqueness-derivative page, EACG trees and schedule numbers partially garbled, eq 9.01 exponent garbled.
- Figure notes: 83 per chunk JSON (distinct figures); the S4 kind tally shows 89 `figure` entries because Fig 6.2, 6.3 and 10.1 each received a duplicate cross-reference note (6 extra) — numbers reconcile: 89 − 6 = 83.
- Per-page notes (S4) + per-chunk closed-book recall audits (S8) live in committed chunk files: docs/research/learned/_chunks/vince_portfolio_math/ (chunk_1..4).
- 100% page accounting below (actionable + skipped = 445); skipped pages listed with reasons.

## Coverage (S2/S3)
| chunk | pages (pdf) | actionable | skipped | entries | figures | needs_ocr |
|---|---|---|---|---|---|---|
| chunk_1 | 1–110 | 91 | 19 | 281 | 32 | 0 |
| chunk_2 | 111–220 | 110 | 0 | 237 | 17 | 0 |
| chunk_3 | 221–330 | 108 | 2 | 271 | 19 | 7 |
| chunk_4 | 331–445 | 105 | 10 | 247 | 15 | 0 |
| **total** | 1–445 | **414** | **31** | **1036** | **83** | **7** |

- actionable pages: 414 of 445; skipped 31; actionable + skipped = 445 (pages total) — no missing pages.
- skipped reasons: chunk_1 — title/copyright/TOC pages, blanks, epigraph, preface narrative, Part I divider (19). chunk_2 — none. chunk_3 — two blank chapter-separator leaves, pdf 229 & 253. chunk_4 — blank leaves (pdf 387, 389, 439), Part II "Practice" divider (388), index pages 440–445 (book pp.417–422).
- chapter map (pdf): Ch.1 dependency tests 15–64 · Ch.2 distributions 66–121 · Ch.3 reinvestment 122–139 · Ch.4 optimal f (empirical + scenario) 140–197 · Ch.5 characteristics of optimal f 198–228 · Ch.6 growth functions, EACG, utility 230–252 · Ch.7 classical E–V portfolio theory 254–283 · Ch.8 portfolio geometry, CML, geometric optimal 284–309 · Ch.9 Leverage Space framework 310–336 · Ch.10 dilution, dynamic fractional f, insurance, margin, continuous dominance 346–386 · Ch.11 what professionals do 390–399 · Ch.12 risk of ruin/drawdown, the new model 400–438 · Postscript 438 · Index 440–445.

## Entry kinds (S4)
| kind | count |
|---|---|
| formula | 195 |
| rule | 142 |
| example | 125 |
| principle | 121 |
| definition | 90 |
| process | 67 |
| figure | 89 (83 distinct; see honesty notes) |
| table | 60 |
| warning | 58 |
| analysis | 32 |
| parameter | 28 |
| condition | 9 |
| checklist | 10 |
| exception | 3 |
| setup | 6 |
| note | 1 |
| **total** | **1036** |

## Doctrine areas (S5)
| area | count |
|---|---|
| portfolio | 279 |
| sizing | 231 |
| analysis | 194 |
| risk | 138 |
| validation | 94 |
| system_design | 33 |
| psychology | 36 |
| backtest | 27 |
| exit | 2 |
| entry | 1 |
| microstructure | 1 |
| **total** | **1036** |

## Definitions (own language, cites = pdf pages)
- **Risk = probability of ruin**: "Risk is the probability of being ruined" (p.15) — touching or penetrating a lower barrier on equity; variance/semivariance rejected as risk proxies except in rare situations. Goal of the whole book: maximize return for a given level of drawdown (p.15).
- **Ruin / drawdown**: ruin = hitting the lower absorbing barrier (p.15); drawdown is a sequence phenomenon — "one permutation of many permutations" (p.21, 164) — and under fixed-fractional trading is meaningless as a design target because it depends on when it happens (p.167).
- **Allocation = relative leverage** between portfolio components; money management and portfolio construction are one exercise (p.18). **Leverage** = how you progress quantity through time as equity changes — the buy/sell schedule, whether borrowed or own money (p.320-321).
- **Independent vs dependent trials**: fixed vs variable probability statement from event to event; sampling with/without replacement (p.28-29). Trading is nonstationary (p.49).
- **ME (mathematical expectation)**: Σ Pi·Ai — probability-weighted outcome (p.29-30).
- **HPR / TWR / G**: HPR = holding-period return = 1 + rate of return; TWR = terminal wealth relative = ∏ HPR = final/starting stake; G = geometric mean = TWR^(1/N) (p.129, 145).
- **f vs f$**: f is NOT the percent of stake bet; it is the divisor of your biggest loss — one unit per (biggest loss / −f) dollars of equity (p.141, 149). f$ = that dollar amount (p.175); with equalized data f$ changes continuously with price (p.176).
- **Weight vs quantity**: "weight and quantity are not the same thing" (p.302) — synonymous only in unleveraged cash-account portfolios; quantities are derived from weights via adjusted f$ = f$ / weight (p.302-303).
- **Scenario / scenario spectrum**: one possible forecast with probability and outcome; a spectrum = scenarios aligned worst-to-best, probabilities summing to exactly 1, ≥1 negative outcome, no overlap, one common holding period (p.186-188, 196-197).
- **Optimal f (asymptotic)**: the single f maximizing geometric growth with certainty as holding periods → ∞, independent trades assumed (p.232). **EACG** = expected average compound growth — optimal f is a function of the quit horizon (p.232-239).
- **GHPR / AHPR / FGHPR**: geometric vs arithmetic mean HPR; FAHPR/FSD/FGHPR = dilution transforms at a fraction FRAC of optimal f (p.212, 350).
- **Dilution**: trading below the optimal allocation to smooth the equity curve (p.346). **Static fractional f** = fixed fraction; **dynamic fractional f** = split equity with a constant inactive dollar amount (p.347-348).
- **NIC**: non-interest-bearing cash pseudo-component (HPR 1.0, zero variance/covariance) used to certify an unconstrained portfolio (p.297-300).
- **Threshold to the geometric**: equity level at which adding the next constant contract stops beating fixed-fractional trading (p.200-201).
- **Geometric average trade**: expectation per contract per trade under fixed fraction — captures winners-with-few/losers-with-many drag; never exceeds arithmetic average trade (p.151).
- **Efficiency loss**: simultaneous betting cannot recapitalize between each component outcome, so growth per period is lower than sequential play (p.208-209).
- **RR(b) vs RD(b)**: RR = probability of touching/penetrating a FIXED lower barrier at b × initial stake (does not migrate); RD = probability of a (1−b) regression from equity HIGHS — the practitioner's drawdown risk (p.412).
- **GRR (growth-risk ratio)**: TWR_T ÷ Σ fᵢ — growth over the equity fraction lost if all worst cases manifest (p.377).
- **f shift / polymorphic landscape**: the n+1 terrain's peak moves as markets and methods change character (p.366, 384).
- **Continuous dominance**: always trade the technique with the highest instantaneous growth rate — constant contract → static f → dynamic f (p.369-371).
- **ln utility**: the utility curve of one who maximizes returns-to-risk; nearly all real utility preferences are ln within a drawdown constraint (p.18-20).

## FORMULAS — parametrized (variables + units + cites; corrupted spots flagged)
### Ch.1 — probability, expectation, dependency tests (pdf 26–64)
- (1.01) Probability = odds for ÷ (odds for + odds against). P ∈ [0,1]. (p.26)
- (1.02) Odds (against, to one) = 1/P − 1. (p.27)
- (1.03) ME = (1 + A)·P − 1. P = win probability (dimensionless); A = win/loss payoff ratio (dimensionless); two-outcome events only; ME in fraction of stake per play. Example: win $2/lose $1 coin flip → ME = .5. (p.29)
- (1.03a) **ME = Σ(i=1..N) Pi·Ai**. Pi = probability of outcome i; Ai = amount won or lost (currency); N = outcomes. Preferred general form — handles any outcome count. (p.30)
- (1.03b) Pari-mutuel show/place ME = ((Wi/W)/(Si/S))·(1 − takeout) − 1. Wi = dollars bet on horse i to win; W = total win pool; Si = dollars on i to show/place; S = total show/place pool; takeout = house cut (fraction). All currency → dimensionless ratio. (p.46-47)
- (1.04) **Binomial SD of end results = √(N·P(1−P))**. N = trials; P = event probability; SD in outcome counts. N=10, P=.5 → SD = 1.58113883. [radical lost in text layer — verify against print] (p.36)
- Runs test (trade-sequence dependency): inputs N = total trades, X = 2·(total wins)·(total losses), R = number of runs (sign changes, $0 P&L counts as loss); **Z = [N·(R − .5) − X] / √[X·(X − N)/(N − 1)]** [radical lost — verify against print]; Z in SDs → two-tailed confidence limit (p.51-53). Minimum 30 closed trades (p.50); negative Z ⇒ wins beget wins; positive Z ⇒ alternation (p.53); one-tailed CL = 1 − (1 − A)/2 (p.53); minimum acceptable CL = 95.45% (p.54); work only the sequence, then separately test size dependency (p.55). Worked: 12 trades → Z = .9082951063 (p.52-53).
- (1.05) Pearson r = Σ[(X−X̄)(Y−Ȳ)] / √(Σ(X−X̄)²·Σ(Y−Ȳ)²) [mangled in text layer — verify against print]; r ∈ [−1, 1]; lagged version: Y = P&L skewed one trade (p.56-57).
- (1.06) Expected turning points = 2/3·(N − 2); (1.07) variance = (16N − 29)/90, Z = (actual − expected)/SD → two-tailed CL; fewer turning points ⇒ like begets like (p.62).
- (1.08) Expected count of phase length D: E(D) = 2·(N − D − 2)·(D² + 3D + 1)/(D + 3)! [exponent grouping mangled — verify against print]; chi-square with 2.5 df (p.63).
- (1.09) Fisher Z = .5·ln((1+r)/(1−r)); (1.10) V = 1/(N − 3); (1.11) Z = .5·ln((1+r)/(1−r)) / √(1/(N−3)); r=.25, N=100 → Z = 2.515523856 (>98.8% two-tailed). N ≤ 30 → Student's t with N−1 df. (p.63-64)

### Ch.2 — distributions (pdf 66–121)
- (2.02) Geometric mean G = (Π Xi)^(1/N); (2.03) harmonic 1/H = (1/N)·Σ(1/Xi); (2.05) ordering H ≤ G ≤ A (p.69-70).
- (2.06)–(2.13): MAD M = (1/N)·Σ|Xi − A|; variance V = (1/N)·Σ(Xi − A)² (sample forms swap 1/N → 1/(N−1)); (2.08) Mean − Mode = 3·(Mean − Median); (2.09)/(2.10) Pearson skewness; (2.11) moment skewness S = (1/N)·Σ((Xi−A)/D)³; (2.13) kurtosis K = (1/N)·Σ((Xi−A)/D)⁴ − 3; D = population SD (p.71-74).
- (2.14) Normal pdf N'(X) = 1/(S·√(2π))·EXP(−(X−U)²/(2S²)); (2.15a/b) standard N'(Z) = .398942·EXP(−Z²/2); (2.16) Z = (X − U)/S; (2.17)–(2.20) MAD↔SD conversions: M = S·.7978845609, S = M·1.253314137 [radicals lost — verify against print] (p.77-82).
- (2.21) One-tailed area N(Z) = 1 − N'(Z)·(1.330274429·Y⁵ − 1.821255978·Y⁴ + 1.781477937·Y³ − .356563782·Y² + .31938153·Y), Y = 1/(1 + .2316419·ABS(Z)) [text drops the decimal: "1 + 2316419" — verify against print]; N(2) = .9772499478; (2.22) two-tailed within ±Z: 1 − (1 − N(|Z|))·2; Z=2 → .9544998957 (p.83-86).
- (2.23)–(2.26) higher derivatives of N'(Z) (completeness only) [exponents partially lost — verify against print] (p.88-89).
- (2.27)–(2.30) Uniform: pdf 1/(B−A); mean (A+B)/2; variance (B−A)²/12 (p.93-94).
- (2.31) Bernoulli variance = P·Q; (2.32) Q = 1 − P [text prints "Q=P−1" — verify against print] (p.95).
- (2.33) Binomial pdf = (N!/(X!(N−X)!))·P^X·Q^(N−X); (2.35) cdf; (2.36) mean NP; (2.37) variance NPQ (p.96-97).
- (2.38) **Binomial lower boundary** L = P − Z·√(P(1−P)/(N−1)) [radical lost — verify against print]; P = win rate (dimensionless), Z = SDs, N = events. 51% system, N=100, Z=3 → L = .3592744819 (p.98-99). Solving for required N at target P: N−1 = P(1−P)·(Z/(P_target−P))² → 22,492 trials for 99.865% confidence of ≥51% (p.100-101).
- (2.39)–(2.42) Geometric: pdf Q^(X−1)·P; mean 1/P; variance Q/P² (p.101-102). Hypergeometric = binomial without replacement; binomial approximation acceptable at 100:1 population:sample (p.103-104).
- (2.43)–(2.46) Poisson: pdf (L^X·EXP(−L))/X!; mean = variance = L (p.105-106). (2.47)–(2.50) Exponential: pdf A·EXP(−A·X), cdf 1 − EXP(−A·X), mean 1/A, variance 1/A²; Poisson rate L ⇒ exponential A = 1/L (p.108-109).
- (2.51) Chi-Square pdf [badly mangled — verify against print]; GAM(½)=√π (p.110-111). (2.52) X² = Σ(Oi−Ei)²/Ei; (2.53) Yates: Σ(|Oi−Ei| − .5)²/Ei; df = bins − 1 − estimated parameters; require every expected count ≥ 5 (merge bins otherwise); re-run with several binnings (p.112-114).
- (2.54)–(2.56) Student's t: variance V/(V−2) for V>2, infinite below; T = Z/√(J/V) [radical lost — verify against print]; use for <30 samples (p.115-116). (2.57) F density [X^(M/2−1) term lost — verify against print] (p.117-118). (2.58) Multinomial die example = .0168966 (p.118). (2.59) Stable Paretian characteristic function [printed "><" for ≠ — verify against print]; parameters 0 < A ≤ 2, −1 ≤ B ≤ 1, D location, V scale; A=2 Normal, A=1 Cauchy; variance infinite for A<2; CLT inapplicable for A<2 (p.119-121).

### Ch.3 — reinvestment (pdf 122–139)
- (3.01) Profit factor = (avg win/avg loss)·(%W/(1−%W)) (p.127).
- (3.02) **TWR = ∏(i=1..N) HPRᵢ**; (3.03) **G = TWR^(1/N)**; (3.03a) G = exp((1/N)·log(TWR)); HPR = 1 + per-period return (p.129).
- (3.04) **EGM = √(AHPR² − SD²)** — estimated geometric mean from arithmetic mean HPR and population SD of HPRs (dimensionless); worked: HPRs 1.00/1.50/1.00/.60 → EGM .9740379869 vs true GM .9740037464 (p.130-132).
- Keystone rule: in independent trials with ME ≤ 0, no money-management scheme creates profit (single system); multiple simultaneous systems can legitimately include a negative-ME component that raises the group ME (p.133).
- Fixed fractional trading = small antimartingale, optimal provided positive ME; Ziemba's 1,000-season horse-racing study: proportional (Kelly-optimal) betting far outperforms any other proportion (p.137-138).

### Ch.4 — optimal f (pdf 140–197)
- (4.01) Required gain to recoup = (1/(1 − loss%)) − 1; 20% loss needs 25% (asymmetrical leverage) (p.142).
- (4.02) Kelly growth G(f) = P·ln(1 + B·f) + (1−P)·ln(1 − f); P = win probability, B = win/loss payoff ratio (dimensionless) (p.143). (4.03) f = 2P − 1 (equal sizes); (4.04) f = ((B+1)·P − 1)/B (uniform sizes); (4.05) f = ME/B; valid ONLY for uniform win sizes and uniform loss sizes (p.143-145). Averaging mixed-size wins/losses into Kelly is the classic error: f = .16 vs true .24 on the 9-trade stream (p.144, 154).
- (4.06) **HPRᵢ = 1 + f·(−tradeᵢ/BL)**; (4.07) **TWR = ∏(i=1..N) HPRᵢ**; (4.08) **G = TWR^(1/N)**. f ∈ (0,1) dimensionless; tradeᵢ, BL in currency (BL = biggest loss, negative); HPR dimensionless per trade; N = trades. The f maximizing TWR maximizes G (p.145-146).
- f$ (per-unit allocation) = biggest loss ÷ (−f) (currency); units, not dollars (p.149, 175). Margin is irrelevant to optimal sizing (p.150, 170: fund with the GREATER of margin or f$).
- (4.09) Geometric average trade = G·(BL/−f) where G = geometric mean − 1 (currency/trade); example: GM 1.017238, BL −$8,000, f=.31 → $444.85 (p.151).
- (4.10a/b) Equalized P&L% = Exit/Entry − 1 (long) or Entry/Exit − 1 (short), commissions netted into the exit; (4.11) P&L% = points P&L/entry price; (4.12) **f$ = Biggest % Loss × current price × $ per point ÷ (−f)** (p.175-176). Equalized f does not change with price; f$ does (p.176). Equalize-or-not is a belief choice; author opts for equalized data when they differ (p.178-179).
- (4.13) Threshold to the geometric T = (AAT/GAT)·(BL/−f) (currency of stake) (p.177, 200). (4.14) Daily HPR = D$/f$ + 1; D$ = (tonight's close − last night's close) × $ per point; f$ uses last night's close (p.177, 301).
- (4.15) Parabolic-interpolation abscissa over f ∈ [0,1] — valid only for a single local extreme (Fig 4.12); converged on f = .35-ish for the −1,−3,3,5 example (reconstructed; verify against print) (p.180-183).
- (4.16) **Scenario HPR = (1 + ((Aᵢ/W)/f))^Pi**; (4.17) scenario TWR = ∏(i=1..T)(1 + ((Aᵢ/W)/f))^Pi; (4.18/4.18a) **G = [∏(i=1..T)(1 + ((Aᵢ/W)/f))^Pi]^(1/ΣPi)**. Aᵢ = scenario outcome (currency or utils), W = worst outcome (negative), Pi = scenario probability, f dimensionless; exponent layout reconstructed — verify against print (p.184-185).
- Scenario prerequisites: unique scenarios; probabilities sum to exactly 1; ≥1 negative outcome; arithmetic ME > 0 (single system); ~99% spectrum coverage; avoid the 3-scenario optimistic/pessimistic/unchanged trap (p.187-188). XYZ example: optimal f = .57, GM = 1.1106, one unit per $877,192.35 (p.189-191). Soybeans: f = .02 → one contract per $375,000 (p.193). Decide between scenario sets by greatest geometric mean, not ME (p.194-195).

### Ch.5 — characteristics of optimal f (pdf 198–228)
- (5.01) First-contract allocation A = MAX{(BL/−f), (Margin + |historic max DD|)} (currency); worked: $8,500 for f=.4, BL −$3,000, DD −$6,000, margin $2,500 → 2 contracts at $22,500 equity, not 3 (p.198-199).
- (5.02) Threshold to the geometric T = (AAT/GAT)·(BL/−f); 2:1 toss → T = 8.24; (5.02a) converted T for a running constant-unit stake = EQ + T − (BL/−f) → $404.24 on a 400-unit stake (p.200-202). Beneficial only from the lowest denomination, with AAT > 2×GAT, fractional units impossible (p.203).
- Combined vs separate bankrolls: one combined bank + negative correlation → $102.73 profit on $100 vs $42.38 separate — operate from a single combined bank (p.203-205).
- (5.03) AHPR = 1 + (ME/f$) (dimensionless; ME in currency per unit per play) (p.211). SD² = AHPR² − EGM² [radicals lost — verify against print] (p.211-212).
- (5.04)–(5.06) Fractional-f transforms: FAHPR = (AHPR − 1)·FRAC + 1; FSD = SD·FRAC; **FGHPR = √(FAHPR² − FSD²)** (dimensionless) (p.212-213).
- (5.07) **T = ln(Goal)/ln(G)** — expected trades/periods to reach a TWR-multiple goal; (5.07a) T = log base G of Goal. Doubling a stake: full f (G 1.06066) → 11.76993 trades; half f (G 1.04582499) → 15.46996 trades — 31.44% longer, half the drawdown/variance; after 100 trades half-f has made 88.29× vs 361.09× — "time truly is of the essence" (p.213-214).
- Compare systems two-dimensionally: (a) higher geometric mean at optimal f wins; (b) LOWER optimal f wins (f = minimum expected historical drawdown as % retracement); a high-GM/high-f system can dominate at half-f (p.215).
- **Worst-case drawdown property**: under fixed-fractional trading the historical drawdown as % equity retracement would have been AT LEAST f percent (f=.55 → ≥55%); mechanism: at optimal f the single biggest loss alone produces DD = f, and DD can continue past it (p.167). Better system ⇒ higher f ⇒ higher expected drawdown (p.168); 80–95% erasure en route is not unusual even at optimal f (p.169). If you must err, err LEFT of the peak: left of peak, drawdowns shrink arithmetically but returns shrink geometrically — still cheaper than overshooting right (p.174).
- (5.08) First arc-sine distribution: Prob(K of N in positive territory) ∼ (1/π)·1/√(K·(N−K)) [radical placement reconstructed — verify against print]; endpoints by sum-and-halve (see errata); N=10 table: K0/K10 .14795 … K5 .0637 (p.218-219). (5.09) Prob{(K/N) < A} = (2/π)·sin⁻¹(√A); with probability .1 the curve spends 99.4% of the time on one side (p.219). Second law: max/min most likely at endpoints (p.220-221).
- (5.10a) **FUNDAMENTAL EQUATION: TWR = (A² − S²)^(T/2)**, with **A² = G² + S²** (Pythagorean: hypotenuse A, legs G and S). A = arithmetic mean HPR, S = population SD of HPRs (dimensionless), T = number of periods. If A ≤ 1, TWR ≤ 1 forever and → 0 as T → ∞ (p.223-225).
- Equivalence rule: cutting variance by any amount ≡ an equal increase in arithmetic mean HPR, optimal f or not (p.224). Cutting losses short helps only while S falls faster than A (p.225).
- Uniqueness of optimal f: dTWR/df continuous, exactly one peak (worked derivative 5.11 = 0 at f=.25 [garbled — verify against print]); (5.12) dTWR/dT = (A²−S²)^(T/2)·ln(A²−S²), peaks at A² − 1 = S²; optimal f is independent of horizon T (p.227-228).

### Ch.6 — growth functions, EACG, utility (pdf 230–252)
- Three growth functions: linear (flat rate), exponential (linear rate), hyperbolic (exponential rate, singularity); trading is exponential, not hyperbolic (p.230-232).
- **EACG quit schedule** (2:1 coin toss, f maximizing expected average compound growth per horizon): play 1 → f = 1.0; 2 → .5; 3 → .37868; 4 → .33626; 5 → .3148; 6 → .3019; 7 → .2932; 8 → .2871; ∞ → .25 (= "optimal f"). EACG(quit after 2) = 1.125 at f=.5; quit-after-3 f = .37868 → EACG = 1.09283 (p.233-239). f is uniform across plays but a function of the quit point; conventional optimal f is always slightly suboptimal for finite streams (EACG-optimal f sits slightly above it) (p.234-236, 239).
- Utility characteristics: nonsatiation U′(x) > 0 (6.01); absolute risk aversion A(x) = −U″(x)/U′(x) (6.02); relative risk aversion R(x) = x·A(x) (6.03); ln x has RRA = 1 (constant), ARA decreasing; computed utility U·P(best) + V·P(worst) (6.04) for CE elicitation (p.242-247). Reject fair gambles: finite bankroll, lower absorbing barrier (p.242).
- Non-ln utility: substitute utils per scenario; utility-optimal f differs from wealth-optimal (e.g., $2 win worth 1.5× a $1 loss → f = .166666); nonuniform dollar-f across periods; you still pay wealth consequences off-peak (p.249-252).

### Ch.7 — classical E–V portfolio theory (Markowitz) (pdf 254–283)
- (7.01) COV(a,b) = R(a,b)·Sa·Sb; (7.02) inverse; (7.03) COV(x,x) = Vx; correlations of RETURNS in one consistent time frame, not prices (p.261-262).
- (7.04) Σ Xi = 1, Xi ≥ 0 (cash account); (7.05) Σ Ui·Xi = E; (7.06a–d) **V = ΣΣ Xi·Xj·COVi,j** (all equivalent forms) (p.263-264).
- (7.11) Lagrangian T = V + L1·(Σ Xi·Ui − E) + L2·(Σ Xi − 1); set all first partials to zero; N+2 equations, N+2 unknowns; solve by Gauss-Jordan row reduction (p.265-275).
- **Negative-weight deletion rule**: whenever any of the first N rows' RHS answers (Xi) is ≤ 0, pull that row+2 and that column out of the augmented matrix and re-solve; negative Lagrangians are fine (p.278). Worked: E=.18 → X4 = −.0981 deleted → .1283688/.1904699/.6811613; E=.1965 → double deletion → Incubeast .169/LA Garb .831 (p.278-280).
- C⁻¹ shortcut: augment the identity matrix, row-reduce; weight_i = E·C⁻¹[i,1] + S·C⁻¹[i,2]; solve any E instantly while all weights positive (p.280-282).
- Short sales: expected return = % gain on decline − dividends; multiply by −1 every correlation involving a shorted stock (p.282-283).
- E–V caveats: risk ≠ variance ("risk is far broader"); finite-variance assumption (Fama extension footnote); utility a function of E and V only (p.258-260).

### Ch.8 — portfolio geometry (pdf 284–309)
- (8.01) Tangent portfolio = MAX{(AHPR − (1+RFR))/SD} — the max-Sharpe portfolio (dimensionless) (p.286). (8.02) P = SX/ST (fraction in tangent; >1 = leveraged borrowing); (8.03) ACML = AT·P + (1+RFR)·(1−P); (8.04) SD = P·ST; worked: 277.82% in tangent (p.287-289).
- **GHPR = √(AHPR² − V)** (V = variance coordinate = SD²) — with reinvestment the frontier must be evaluated on GHPR [radical lost — verify against print] (p.289).
- (8.05a–d) **Geometric optimal portfolio condition: AHPR − 1 = V** (E = V); line of slope 1 from origin touching the AHPR frontier (p.290-291).
- (8.08a–d) Geometric/arithmetic crossover N from GHPR^N = 1 + N·(AHPR−1) — iteration only; worked N = 83.49894 trades (p.293-294). (8.09) CMLG = √(CMLA² − VT·P) [radical lost — verify against print] (p.294).
- (8.10) Tangent = geometric optimal ONLY when RFR = GHPR_OPT − 1; tangent never has higher GHPR (p.295). (8.11) GHPR tangent = MAX{(GHPR − (1+RFR))/SD} (p.296).
- Constrained geometric optimal (4 assets): E = V = .1688965, GHPR = 1.094268; weights 18.89891/19.50386/58.58387/.03014 % (p.296).
- NIC technique for unconstrained portfolios: add a null component (AHPR 1.0, zero variance/covariances), set sum-of-weights S ≈ 3 × number of systems; NIC's weight = gap; degenerate rule: any zero-variance AHPR>1 component becomes the whole portfolio → remove it and restart (p.297-300). Unconstrained geometric optimal: E = V = .2457, GHPR = 1.142833; weights 102.5982/49.00558/40.24979/NIC 708.14643 % (>100% legitimate under leverage) (p.300).
- (8.12) Geometric optimal along the unconstrained AHPR frontier has L1 = −2 (instantaneous ΔV/ΔE, sign reversed); constrained version has L2 = 0 (p.305). (8.13) Optimal q ≈ (E − RFR)/V — multiply tangent weights by q to reproduce the unconstrained geometric optimal; worked q = 1.919529715 (p.306-307). RFR = 0 for futures (p.307). (8.14) Effective annual rate E = (1 + R/M)^M − 1 (p.308).
- Input rule: derive portfolio parameters from trading ONE unit at each component's optimal f — price-based inputs are arbitrary (p.301-302). **Adjusted f$ = f$ / weight** — trading f$ on (weight × 100%) of equity ≡ trading f$/weight on 100% (p.302-303). Correlations on daily equity changes; detrending for drift, never for AHPR/SD; detrend inflates correlation for infrequently-trading systems (p.303-304).

### Ch.9 — Leverage Space framework (pdf 310–336)
- (9.01)/(9.04) **OBJECTIVE FUNCTION: G(f1…fn) = [Π(k=1..m) HPRk^Probk]^(1/ΣProbk)** — the geometric mean HPR ("altitude") in n+1 space at coordinates f = (f1…fn). n = components (scenario spectrums), m = product of scenario counts, Probk = probability weight of combination k [exponent stack garbled in text layer — verify against print] (p.328, 331).
- (9.02) **HPRk = 1 + Σ(i=1..n) fi·(−PLk,i/BLi)**; (9.02a) **HPRk = (1+C)^x** with C = Σ fi·(−PLk,i/BLi) and x = (Π pairwise joint probabilities)^(1/(n−1)). fi dimensionless (may exceed 1.0); PLk,i, BLi currency (BLi negative worst outcome); HPR dimensionless per holding period (p.328, 332-333).
- (9.03) Probk = (Π over all i<j pairs of P(ik|jk))^(1/(n−1)) — pairwise joint probabilities to the 1/(n−1). **INVALID for ≥3 spectrums unless all pairwise correlations are 0**; derive actual joint probabilities from data (p.328-330).
- Correlation example (two 2:1 toss games, single-game optimal f = .25): ρ = +1 → exposures (.25−x, x), total ≤ .25; ρ = 0 → .23 each (total .46 > .25 — diversification increases risk when managed for growth); ρ = −1 → .5 each (p.312, 322-323).
- Correlation instability study: 8 markets, 4,682 trading days, rolling 200-day windows; CL-GC ρ = .18168 all days vs .60607 on CL>3σ days (57); F-PFE .15209 → .74669 when SPX>3σ; the correlation parameter "fails us at those very times" that matter most — big moves line markets up together (p.313-319).

### Ch.10 — dilution, insurance, margin, continuous dominance (pdf 346–386)
- (10.01) AHPR(f1…fn) = Σ(rawcoef_k·Probk)/ΣProbk; (10.02) rawcoef_k = 1 + Σ fi·(−PLk,i/BLi); (10.04) V = Σ(rawcoef_k − mean)²·Probk/ΣProbk (p.348-349).
- Dilution transforms (10.05 context): FAHPR = (AHPR−1)·FRAC + 1; FSD = SD·FRAC; FGHPR = √(FAHPR² − FSD²) [radical lost — verify against print]; worked AHPR 1.0265, SD .1211, GHPR 1.01933 (p.350).
- (10.05) **Dynamic-benefit criterion: FGHPR^T ≤ GM^T·FRAC + 1 − FRAC** — first T where RHS ≥ LHS is when dynamic (split-equity) fractional f starts beating static (p.353). Doubling times: .2f static 138.98 vs dynamic 93.59 periods; .1f 269.34 vs 125.25 (p.351-352).
- Reallocation rules: reallocate as rarely as possible (ideally once, at outset) (p.357); never reallocate before Eq 10.05's T (p.358); expect ~100% retracement of ACTIVE equity (p.358); initial active equity = half the max tolerable drawdown; **portfolio exposure = Σ fᵢ** (e.g., .5+.7+.69 = 1.89 → 189% active-equity drawdown if all worst cases coincide) (p.358).
- (10.06a/b) Hedge ratio H = Σ fi·(active$/total equity) (dynamic) or Σ fi·FRAC (static); dynamic fractional f IS portfolio insurance with a known floor = initial inactive equity (p.362). (10.07) Insurance-steering: active$/total = H/Σfi when H < Σfi, else 1; 1987 crash caveat — no liquidity at any price (p.363).
- (10.08) **Margin limit L = MAX_i(f$i) ÷ Σ_k( (MAX_i(f$i)/f$k$)·margin_k$ )** — the largest fraction of optimal f at which the portfolio incurs no initial margin call; f$k$ = optimal f$ (currency), margin_k$ = initial margin (currency). Worked: 2500/(1·11000 + 1.67·2000) = 2500/14340 = **17.43375174%** (p.364-365).
- Dimensionality trade-off: each added system buys less GM and more efficiency loss — trade ~3 spectrums at full optimal f rather than 10 at reduced levels (p.365).
- (10.09) Crossover height Y = FRAC·GM^T − FRAC; upside invariance: 5% initial active ⇒ dynamic overtakes static at exactly +13.63% account profit regardless of GM or T (p.367-368). (10.10) FRAC at the upside point = (initial active + upside target)/(1 + upside target) → .1639531814 (p.368).
- Continuous dominance — trade the highest gradient dY/dT: (10.11) constant contract Y = 1 + (AHPR−1)·FRAC·T; (10.12) static Y = FGHPR^T; (10.13) dynamic Y = GM^T·FRAC + 1 − FRAC; (10.14)–(10.16) the three gradients. Worked (2:1 toss, FRAC .2, GM 1.06066, FGHPR 1.022252415): constant contract dominates T=1–2, static from T=3, dynamic from T=17 (p.369-374).
- (10.17a) Drawdown-based f$ = |biggest loss scenario| ÷ max tolerable DD% (currency); worked: 20% DD, worst case −$1,000 → f$ = $5,000; guard: DD% must NOT exceed optimal f, or you sit right of the peak; (10.17b) portfolio version divides DD% by n components (p.376-377).
- (10.18) GRR_T = TWR_T / Σ fi — GRR peak migrates from ≈0 toward optimal f as T grows; also the left inflection point of TWR w.r.t. f migrates: T=1→0, 30→.12, 40→.13, 80→.17, 800→.23 (p.377-380). Diversification's primary gain is increased T (holding periods per unit time), not reduced risk (p.381).
- Three causes of large drawdowns: cataclysmic loss (common denominator = lack of liquidity), not knowing your position, protracted losing streak (only the third is manageable by the framework) (p.382). Drawdown is minimized at f = 0 — approachable, never achievable (p.383). (10.19) TWR = G^T — sacrifice f, raise T: f=.01 reaches TWR 10.55 at T=484 plays vs 40 plays at f=.25 (p.384-385). Drawdown-optimal recipe: few components, small f each, many holding periods; the composite f is a drawdown you WILL experience; all correlations revert to one (p.386).

### Ch.12 — risk of ruin/drawdown, the new model (pdf 400–438)
- (12.01) Feller classical ruin: RR = [((1−p)/p)^u − ((1−p)/p)^z] / [((1−p)/p)^u − 1] for p ≠ 1−p; z = initial capital (units), u = combined capital (units), RR = ruin probability (dimensionless); (12.01a) RR = 1 − z/u when p = .5 [exponent placement reconstructed — verify against print] (p.401). Feller lessons (book's own row comparison): slightly odds-against (p .5 → .45) shoots RR from .1 to .866 at the same z=90,u=100 scale; betting 10 units instead of 1 cuts RR to less than a quarter even odds-against; with constant stakes pick the stake as large as consistent with the fixed goal (p.401-402).
- (12.02) Ruin test: for each i = 1..q form (Π(t=0..i−1) HPRt·HPRi − b); any interim ≤ 0 ⇒ ruin; HPR0 = 1.0; b = barrier as multiple of initial stake (0 ≤ b ≤ 1) (p.404). (12.03) β = int(Σ(running product − b)/Σ|running product − b|) ∈ {0,1}; denominator 0 ⇒ β = 0 (p.404-405).
- ORDER MATTERS: β over ALL permutations, ∀nPq (n HPRs → n^q permutations) — unlike optimal-f determination, which is sequence-invariant (p.405).
- (12.05) **RR(b,q) = (Σ βk)/n^q** (equal probabilities); (12.07) pk = 1/n^q; worked 2:1 toss at f=.25, b=.6: q=2 → .25; q=5 → .3125; q=26 → .482092; asymptote RR(.6) = .48406 (p.406-410).
- (12.03a) RD version: clamp the running product at 1.0 — min(1.0, Π HPRt·HPRi) — barrier measured from equity HIGHS; substituting yields RD(b) (p.412). **RR(b) = fixed barrier from initial stake; RD(b) = regression from highs** — RD is the practitioner's metric (p.412).
- (12.05a) RX(b,q) = Σ(βk·pk)/Σ(pk) — probability-weighted, pk = Π(i=1..q) Probk,i (horizontal product along the q-step run) (p.420). (12.05b) full RD equation with the clamp and probability weights [book prints it tagged "(12.05a)" while prose says 12.05b — numbering glitch] (p.422).
- Only inputs: the drawdown level (20% DD ⇒ b = .8), the f values (which generate the HPRs), and the joint probabilities — everything else constant (p.422).
- **THE NEW MODEL (12.08): maximize the objective function (9.04) subject to RD(b) ≤ an acceptable probability** of hitting b; in a GA implementation each candidate allocation is screened by 12.05b before acceptance; fund-level variant treats the fund itself as one spectrum (p.423).
- (12.09) Asymptote detection: RX(b,q) is at the asymptote only when RX(b,q) − RX(b,q−j) ≤ a for j = 1…z (p.423). (12.10) Minimum sample size = (s/x)²·p·(1−p); s = sigmas, x = error level, p set to .5 conservatively; at x=.001: 2σ→1,000,000; 3σ→2,250,000; 5σ→6,250,000 samples — independent of population size (p.424-425). Mersenne Twister RNG required (p.425). Combinatorial scale: 2^26 = 67,108,864; a 10-scenario spectrum at q=10 → 10^10 permutations (p.424).
- (12.11) Asymptote extrapolation RX′(b,q) = asymptote − variableA·EXP(−variableB·q) — fit by minimizing squared differences (Powell, simplex, GA); coin-toss fit: asymptote .48406, A .37418, B .137892 (p.432). Real-world 10-scenario fit: asymptote .397758, A .371217, B .057114 (p.434). For DRAWDOWN do not fit the asymptote — ASSIGN 1.0 (12.12: lim RD(b,q) = 1.0 as q → ∞) (p.434-435).
- Horizon use: T = log_G(target) (5.07b); then require RD(b, T) below threshold over the next quarter/year — generalizes Feller to non-zero barriers, multiple scenarios/spectrums, geometric growth (p.436-437). Landscape reading: the terrain is pock-marked with holes where drawdown probability violates utility; the f1=…=fn=0 corner is never pock-marked but is a poor surrogate (p.437).
- Postscript: in the long run, hitting any given drawdown approaches certainty — "struck by lightning" framing; usually the best thing to do is nothing, and that is hardest (p.438).

## Worked numbers (reference checks)
- 3-coin 2:1 toss portfolio at f = (.21,.21,.21): **G = 1.174516** (peak for zero correlation); at f = (.1,.1,.1): G = 1.119131 (p.334-335).
- Real-world 10-scenario spectrum (outcomes −1889 … +1830, probabilities .015625 … .046875) at f = .45: **RR(.6,10) = .1906955154** exact by 10^10-permutation brute force; sampled q10 estimate .191146 (p.426-427).
- Margin limit L = **17.43375174% ≈ 17.434%** for the two-spectrum ($2,500 f$ / $11,000 margin vs $1,500 f$ / $2,000 margin) example (p.365).
- Fractional-f time-to-goal: doubling 11.76993 trades at full f vs 15.46996 at half f (p.214).
- Markowitz E=.14 minimum-variance weights: .12391/.12787/.38407/.36424, V = .0725872809 (p.275, 277).
- Runs-test broker example: Z = −1.9739 → profits $71,800→$71,890, max DD $4,194→$2,880 (p.54).
- Scenario XYZ: optimal f = .57, GM = 1.1106, one unit per $877,192.35 (p.191).
- RR(.6) asymptote for the 2:1 toss at f=.25: .48406 (p.410); fitted A/B = .37418/.137892 (p.432).

## Playbook candidates (candidate status — not yet adopted; cites = pdf pages)
1. **VP-ME-GATE**: run money management only on positive-ME systems/decisions; ME = Σ Pi·Ai > 0 required for single-system optimal f (p.30, 133); decide between alternatives by greatest geometric mean, not arithmetic ME, whenever profits are reinvested (p.194-195).
2. **VP-F-SIZING**: size positions as equity ÷ (biggest loss / −f) — f is a divisor of worst loss, never a percent-of-stake; search f 0→1 for max TWR/G (p.141, 145-148); re-derive as scenarios/outcomes/probabilities evolve (p.191).
3. **VP-DD-BUDGET**: treat f (and Σ fᵢ across the portfolio) as the minimum historical drawdown you must be able to stomach; set initial active equity ≈ half the tolerable DD; never assume a maximum expected drawdown (p.167-169, 358, 386).
4. **VP-DRAWDOWN-CONSTRAINED-ALLOC**: portfolio optimization = maximize eq 9.04 subject to RD(b) ≤ acceptable probability (eq 12.08), with RD computed by 12.05b over the intended horizon T; b = 1 − tolerable drawdown (p.422-423, 436-437).
5. **VP-SCENARIO-SPECTRUM**: build per-system scenario spectrums — probabilities sum to exactly 1, ≥1 negative outcome, no overlap/nesting, one common holding period, ~99% coverage, avoid 3-scenario laziness; update continuously (p.186-191, 196-197, 192).
6. **VP-JOINT-PROB**: never use the pairwise-correlation coefficient as the sole joint parameter; estimate ACTUAL joint probabilities (9.03 valid only at zero pairwise correlation for ≥3 spectrums); stress correlations to 1 in crisis planning (p.312-319, 330, 383).
7. **VP-COMBINED-BANK**: size all simultaneous systems off ONE combined bankroll with joint-optimal f; trade each configuration (subset in market) at the f optimal for that configuration (p.203-208).
8. **VP-ADJUSTED-F$: convert Markowitz-style weights into quantities via adjusted f$ = f$ / weight; never treat weights as quantities in leveraged portfolios (p.302-303).
9. **VP-MARGIN-CAP**: cap the fraction of optimal f at margin limit L (eq 10.08) when margin constraints bind; prefer a handful of components near full f over many at diluted f (p.364-365).
10. **VP-DILUTION-DYNAMIC**: for drawdown-averse mandates use dynamic fractional f (split equity): constant inactive dollars, full optimal f on active equity; reallocate rarely (once at outset; never before eq 10.05's T); expect ~100% active-equity retracement (p.347-358).
11. **VP-CONTINUOUS-DOMINANCE**: switch constant contract → static f → dynamic f at gradient crossovers (eqs 10.14–10.16), expressed as upside-percentage breakpoints rather than elapsed periods (p.369-374).
12. **VP-DEPENDENCY-DEFAULT-NO**: default to "no exploitable dependency"; act only on runs-test Z AND Pearson r agreement at ≥95.45% CL, validated out-of-sample and across parameter values (p.50-61).
13. **VP-TIME-TO-GOAL**: evaluate any diluted f by T = ln(goal)/ln(G) — the sacrifice is time, not eventual wealth; pick FRAC by minimizing (time-to-goal × DD) per mandate (p.213-214, 174).
14. **VP-LIQUIDITY-FIRST**: treat liquidity failure as the unquantifiable account-destroyer; favor f levels and instruments where exit is always possible; never shrink the biggest historical loss for current calm volatility (p.217, 363, 382).

## Open questions
- Scenario-spectrum construction for our systems: empirical bins vs parametric distributions; how to estimate reliable 3+ spectrum joint probabilities (eq 9.03 provably insufficient at nonzero correlation, p.330).
- Choice of horizon T for EACG/GRR/left-inflection coordinates — all depend on an a-priori quit period (p.232, 377-381); what T matches our rebalance cadence?
- RD(b) computation is n^q explosive: sampling (12.10) plus asymptote extrapolation (12.11) is an engineering project — which minimizer and RNG to standardize on (p.424-432)?
- Utility elicitation: is our sizing doctrine implicitly ln? If not, the utils substitution changes optimal f per period (p.249-252).
- How to reconcile drawdown-optimal corner (all f ≈ 0, p.383) with growth mandates — continuous dominance vs pock-marked landscape reading (p.437).

## Errata / anomalies (captured from chunk flags)
- **(2.32) typo**: text prints "Q = P − 1"; context (Bernoulli variance P·Q) requires Q = 1 − P — flagged (verify against print) (p.95).
- **Arc-sine table endpoints** (p.219): K=0/K=N cells (.14795) are not derivable from (5.08) directly (undefined at K=0) and rest on the footnote's sum-and-halve reconstruction — verify against print before reuse.
- **Java long overflow artifact**: sampled RR at q=20 printed 1.0 — a long data-type overflow, not a real value (p.427); floating-point round-off even at q=1 (.015873 vs exact .015625).
- **(12.05a/b) numbering glitch**: the full RD equation is printed tagged "(12.05a)" while prose calls it 12.05b (p.422).
- **Editorial error**: prose cites "Table 4.2" for the 12.11 fit comparison; the source table is on book p.386 (p.433).
- **(2.59) operator**: book prints "><" for ≠ in the stable Paretian characteristic function (p.119).
- **Chi-square Java snippet defects**: "nbons" typo and nbins = nmbrOfBins − 3; verify against print before reuse (p.113).
- **Worked-number inconsistencies**: p.365 prints "6.9736 and 6.9726" for the same quantity; p.205-206 prose ("45% chance of the next play's being a loss") vs formula treating .45 as P(win|loss).
- **OCR artifacts**: "1590201" → 159.0201 (p.352); eq 10.10 leading zeros dropped, printing "(0.5 + 1.363)" for (.05 + .1363) (p.368); (2.21) decimal drop "1 + 2316419" (p.83).
- **Duplicate figure notes**: Fig 6.2 (p.239/240), Fig 6.3 (p.242/243), Fig 10.1 (p.354/355) — cross-referenced on two pages each; 89 figure-kind entries vs 83 distinct figures.
- **Chunk JSON vs md skip-reason labels**: chunk_4 JSON labels index pages as "book p.287–292"; the md and the offset arithmetic give book pp.417–422 (pdf − 23) — md/offset version is correct.
- **needs_ocr pages** 227, 233, 234, 236, 237, 238, 328: uniqueness derivative (5.11) and EACG tree/schedule numbers garbled in the text layer — all numbers sourced from those pages carry (verify against print) in the chunks.

## Distilled notes location
Full per-page distilled notes (S4) + per-chunk closed-book recall audits (S8) are in docs/research/learned/_chunks/vince_portfolio_math/chunk_1..4.md. This file is the book-level summary + accounting. Playbook candidates: docs/research/learned/synthesis/vince_portfolio_math.md.

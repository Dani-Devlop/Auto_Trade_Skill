# chunk_4 pages 331-445

## Coverage
- actionable: 105 pages (331-386, 390-438)
- skipped: 10 pages (p.387 blank leaf [running header only, book p.364]; p.388 Part II "Practice" divider, no content; p.389 blank leaf [book p.366]; p.439 blank leaf [book p.416]; p.440-445 Index, book pp.417-422 — no actionable content, index pages skipped by instruction)

## Distilled notes

### p.331 (actionable)
- [formula/portfolio] Eq 9.04 — the objective function of the Leverage Space Model: G(f1…fn) = [ Π_{k=1..m} HPRk^Probk ] ^ (1/Σ_{k=1..m} Probk), where each HPRk = 1 + Σ_{i=1..n} fi·(−PLk,i/BLi) (Eq 9.02). G is the geometric mean HPR — the "altitude" in n+1 space at coordinates f; exact for any number of scenarios or spectrums. Text layer mangles the radical/exponent stack (verify against print).
- [example/portfolio] Worked setup: three market systems = three 2:1 coin-toss spectrums (win $2 heads / lose $1 tails), pairwise correlation zero; seek f1,f2,f3 maximizing G (Eq 9.01 or 9.04); optimizer assigns initial values — .1 chosen for all three.

### p.332 (actionable)
- [formula/portfolio] Eq 9.02a parametrization: HPRk = (1+C)^x, with C = Σ_{i=1..n} fi·(−PLk,i/BLi) and x = ( Π_{i=1..n−1} Π_{j=i+1..n} P(ik|jk) )^(1/(n−1)); the exponent must be tracked per k (same content as Eq 9.03).
- [definition/portfolio] P(ik|jk) = joint probability of the scenario in spectrum i pointed to by k and the scenario in spectrum j pointed to by k.
- [example/portfolio] C at k=1 (all tails): BL=−1, PL=−1, f=.1 → C = (.1·−1)+(.1·−1)+(.1·−1) = −.3; note the minus sign in front of PL flips negative outcomes positive; 1+C = .7.

### p.333 (actionable)
- [formula/portfolio] Exponent x = product of ALL pairwise joint probabilities [(1,2),(1,3),(2,3)] raised to 1/(n−1): x = (.015625)^(1/2) = .125; a joint probability of n random variables is derived from pairwise joint probabilities (4 spectrums would use 6 pairs).
- [example/portfolio] HPRk = .7^.125 = .9563949076 at k=1; Eq 9.02 requires this for every k=1..m (m=8 here).

### p.334 (actionable)
- [table/portfolio] HPRk/Probk table at f=(.1,.1,.1): k1 .956395, k2/k3/k5 1.0, k4/k6/k7 1.033339, k8 1.060511; all Probk=.125; Σ Probk=1; product^(1/1) → G(.1,.1,.1) = 1.119131.
- [table/portfolio] At the optimum f=(.21,.21,.21): k1 .883131, k2/k3/k5 1.0, k4/k6/k7 1.062976, k8 1.107296.

### p.335 (actionable)
- [example/portfolio] G(.21,.21,.21) = 1.174516 — the peak for this symmetric case (identical spectrums, zero correlation → equal f .21 each; normally each spectrum gets its own f).
- [formula/sizing] f$ conversion: f$ = largest-loss scenario ÷ (−optimal f); Coin 1: −1/−.21 = 4.761904762.
- [process/portfolio] Objective-function evaluation procedure: (1) take initial f set f1…fn supplied by the optimizer; (2) cycle scenario-set combinations k=1..m odometer-style, computing each HPRk, multiplying all together, and keeping a running sum of the exponents (probabilities); (3) at k=m raise the final product to 1/(sum of exponents) to get G; (4) pick a new f set (the optimization process) and repeat to find the peak in n+1 space.

### p.336 (actionable)
- [definition/analysis] Mathematical optimization vs root finding: optimization extremizes G(f1…fn); root finding seeks variable values making an equation 0; the first derivative of an extremized function is 0, but using optimization machinery to find roots opens a "Pandora's box"; canonical reference: Numerical Recipes (Press, Flannery, Teukolsky, Vetterling, 1986).
- [example/analysis] Brute-force cost: 2 variables at .01 precision = 101² = 10,201 objective evaluations; .001 precision = 1,002,001; 3 variables at .001 = 1,003,003,001 evaluations — the most robust technique but far too slow.

### p.337 (actionable)
- [warning/analysis] One-variable-at-a-time cycling (optimize var1, hold, optimize var2, …) generally cannot reach the multivariable optimum — earlier variables interfere, yielding chained suboptima; beyond three variables it rarely resolves.
- [definition/analysis] Global vs local extremum: a true global extremum is nearly impossible to certify without knowing the variable range; "global" claims are really local extrema over a very wide range.

### p.338 (actionable)
- [rule/system_design] Constraints in this framework: all f values ≥ 0; optional constraining functions; linear programming / simplex handles only linear (first-degree) objectives and constraints — not applicable here.
- [checklist/analysis] Optimizer-selection criteria: (1) single- vs multivariable; (2) linear vs nonlinear; (3) derivative requirement (in multivariable case the first derivative is the gradient vector); (4) computational efficiency (speed and storage); (5) robustness — want a wide-range local extremum as a global surrogate without hanging up on lesser peaks.
- [rule/system_design] Single-f search (one market system/scenario set): parabolic interpolation (as in Ch.4 Portfolio Management Formulas) is generally quickest and most efficient; only multidimensional (≥2 scenario sets) methods are treated here.

### p.339 (actionable)
- [analysis/system_design] Five families of multidimensional optimizers: (1) hill-climbing simplex — easy, no derivatives, slow, storage ~n²; (2) direction set / line minimization (Powell's methods) — faster, no derivatives, storage ~n²; (3) conjugate gradient (Fletcher-Reeves, Polak-Ribiere) — best speed/storage (~n·x) but needs partial first derivatives; (4) quasi-Newton / variable metric (DFP, BFGS) — rapid convergence, needs derivatives, storage ~n², most widespread/documented; (5) natural simulation (genetic algorithm, simulated annealing) — most robust, nearly immune to local extrema, handles gigantic complexity, not the fastest, still little understood.

### p.340 (actionable)
- [rule/system_design] Author selects the genetic algorithm: arguably the most robust technique short of brute force; scales to noisy/large nonlinear problems; needs no gradient information → works on discontinuous and empirical functions as well as analytic ones; used to find the optimal point in the n+1 landscape.
- [process/system_design] GA concept: many candidate solutions ranked by objective output; fittest survive and reproduce with inherited traits; population average fitness increases toward an optimum; main drawback = processing overhead (declining concern as hardware improves).
- [parameter/system_design] GA step 1, gene length: 12 bits per scenario spectrum; 12 bits spans 0–4095 (2^0 + 2^1 + … + 2^11 = 4095).

### p.341 (actionable)
- [parameter/system_design] Gene encoding details: gene length = 12 × n bits (3 spectrums → 36-bit string); integers only unless a uniform divisor is used (divisor 1,000 → values 0/1000…4095/1000 = 0–4.095 with precision .001); an encode/decode routine is required.
- [process/system_design] GA step 2 initialization: first-generation bit strings encoded randomly; larger populations find better solutions but cost more time. Step 3 evaluation: decode to decimal, evaluate the objective for every candidate, store values — the objective function values MUST be non-negative.
- [process/system_design] GA step 4a fitness scaling: subtract the lowest objective value from every candidate's value; divide each result by the sum of results → fitness scores in [0,1] that sum to 1.0.

### p.342 (actionable)
- [process/system_design] GA step 4b random selection by fitness: arrange scaled scores as cumulative intervals (e.g., .05 → 0–.05; .1 → .05–.15; .08 → .15–.23; … up to 1.0); two random numbers in [0,1] select the two parents of each next-generation candidate.
- [parameter/system_design] GA step 4c crossover: copying parent 1's bits into the child bit-by-bit; at each bit generate a random number and switch to the other parent if it is ≤ probability-of-crossover ÷ gene length (example .6/36 = .01667); typical crossover probabilities .6–.9 (with .9 there is a 10% chance the child is an exact replica of a parent).
- [parameter/system_design] GA step 4d mutation: second random number per copied bit; toggle the bit (0↔1) if it is ≤ the mutation probability; keep it small (≤ .001) or the search deteriorates into randomness; mutation grows in importance as the optimum is approached because crossover cannot maintain diversity in a localized region of the terrain.

### p.343 (actionable)
- [process/system_design] GA termination: loop generations until X unimproved generations (best objective value not exceeded for X generations); then quit and use the gene of the best objective value as the solution set.
- [example/analysis] GA demonstration objective: Y = 1500 − (X−15)², optimum known X=15 → Y=1500; population of three, five-bit genes; first generation X=10/0/13 → Y=1475/1275/1496 with fitness .4751/0/.5249; the zero-fitness individual dies (cannot parent).

### p.344 (actionable)
- [example/analysis] Generation 2 via crossover of parents 1&3: children 01011 (X=11), 01110 (X=14), 01010 (X=10); random mutation flips individual 1's third bit → 01111 → X=15, Y=1500, fitness .5102; second-gen table Y=1500/1499/1475 — average fitness rose after two generations.

### p.345 (actionable)
- [rule/system_design] Elitism: carry the strongest individual's code to the next generation intact — guarantees retention of good solution sets and expedites convergence; with elitism you can run probability of crossover = 2 and probability of mutation = .05 and converge faster without decaying into random search.
- [parameter/system_design] Exactness parameters: as population size → ∞ and unimproved generations → ∞ the converged answer is exact; both increases cost compute time; runtime grows geometrically with the number of scenario sets and scenarios — keep them to a manageable number.
- [rule/system_design] The GA is particularly appropriate because (per Ch.12) the leverage-space landscape is discontinuous for practical purposes.
- [formula/sizing] Post-optimization sizing: f$ for each scenario spectrum = f value ÷ largest-loss scenario of that spectrum (identical to prior chapter's contract sizing).

### p.346 (actionable)
- [principle/portfolio] Chapter 10 opening premise: everyone is at some f and therefore somewhere on the leverage-space terrain, acknowledged or not — the consequences are not excused by ignorance.
- [rule/risk] Full-optimal allocations imply tremendous portfolio equity retracements; even blue-chip portfolios at geometric-optimal levels show huge drawdowns — those levels still maximize geometric gain relative to dispersion and minimize time-to-goal, making blue chips no "safer" than pork bellies (and vice versa) at those levels.
- [definition/portfolio] Dilution = trading below the optimal allocation (e.g., f$ $5,000 where optimal f$ is $2,500), consciously or not, to smooth the equity curve and buffer drawdowns.

### p.347 (actionable)
- [process/sizing] Split-equity technique mechanics: choose an initial fractional level FRAC with 0 < FRAC < 1 (example .5); conceptually split the account into an inactive subaccount (constant dollar amount) and an active subaccount; ALWAYS trade the full optimal f's; daily: active equity = total equity (closed + open, marked to market) − constant inactive amount; size positions on active equity only.
- [example/portfolio] $100,000 account at FRAC .5 with optimal f$ $2,500 → 20 units day 1 (same as straight half-f of $5,000/unit on full equity); after +$5,000 (total $105k): half-f trades 21 units, split-equity trades 22 ($55,000/$2,500).

### p.348 (actionable)
- [example/portfolio] Downside behavior: after −$5,000 (total $95k) half-f trades 19 units but split-equity 18 ($45,000/$2,500) — the dynamic technique peels off units faster in drawdowns.
- [principle/sizing] The fraction of optimal f floats under split equity: rises toward 1 as equity → ∞, falls toward 0 as total equity → the inactive amount — "built-in portfolio insurance"; static fractional f = fixed fraction, dynamic fractional f = split equity.
- [formula/portfolio] Eq 10.01 — AHPR(f1…fn) = Σ_{k=1..m} (rawcoef_k · Probk) / Σ_{k=1..m} Probk; n = number of scenario spectrums; m = product of the scenario counts of spectrum 1 × spectrum 2 × … × spectrum n.

### p.349 (actionable)
- [definition/portfolio] Eq 10.01 variables: fi = f used for component i (must be > 0; may exceed 1.0); PLk,i = profit/loss outcome of component i for the kth combination; BLi = worst outcome of spectrum i; Probk is that of Eq 9.03 (text prints "PLk,j" — subscript inconsistency, means PLk,i).
- [formula/portfolio] Eq 10.02 rawcoef_k = 1 + Σ_{i=1..n} fi·(−PLk,i/BLi); Eq 10.03 arimeanrawcoef = (Σ_{k=1..m} rawcoef_k)/m; Eq 10.04 variance V = Σ_{k=1..m} (rawcoef_k − arimeanrawcoef)²·Probk / Σ_{k=1..m} Probk — variance of the portfolio HPRs at a given f set (Probk per Eq 9.03).

### p.350 (actionable)
- [formula/portfolio] Dilution transforms: FAHPR = (AHPR−1)·FRAC + 1; FSD = SD·FRAC; FGHPR = √(FAHPR² − FSD²) — the text layer drops the radical "(verify against print)"; numeric check with the given table confirms the square root (AHPR 1.0265, SD .1211 → 1.01933).
- [table/portfolio] Dilution worked table: full f → AHPR 1.0265, SD .1211, GHPR 1.01933; .2f → AHPR 1.0053, SD .02422, GHPR 1.005; .1f → AHPR 1.00265, SD .01211, GHPR 1.002577.
- [formula/portfolio] Eq 5.07 — expected time to a goal: T = ln(goal)/ln(geometric mean); T = number of holding periods; goal = TWR multiple on starting stake.

### p.351 (actionable)
- [example/portfolio] Doubling times: .2 static (GHPR 1.005) T = ln2/ln1.005 = 138.98 periods vs .2 dynamic T = ln6/ln1.01933 = 93.59 (goal 6 because $20k active must reach $120k with $80k inactive → account doubles); .1 static 269.34 vs .1 dynamic (goal 11) 125.25 — the lower the fraction, the faster dynamic beats static.

### p.352 (actionable)
- [example/portfolio] Tripling .2: static ln3/ln1.005 = 220.27 vs dynamic ln11/ln1.01933 = 125.25; 400% profit (goal 5): static ln5/ln1.005 = 322.69 vs dynamic ln21/ln1.01933 = 159.02 (OCR "1590201" = 159.0201); projecting forward: at T=322.6902 the dynamic account TWR = .8 + 1.01933^322.6902 × .2 = 97.21 — over 9,600% growth in the time the static made 400%.
- [formula/portfolio] Eq 5.07b (static): T = ln(goal)/ln(FGHPR); Eq 5.07c (dynamic): T = ln((goal−1)/FRAC + 1)/ln(geometric mean), where geometric mean is the RAW geomean at full optimal f (no adjustment).

### p.353 (actionable)
- [example/portfolio] Eq 5.07c worked: doubling (TWR 2) at FRAC .1 with geomean 1.01933 → T = ln((2−1)/.1 + 1)/ln(1.01933) = ln(11)/ln(1.01933) = 125.2456 periods; unit of T = the scenario holding period (days if daily, months if monthly).
- [formula/portfolio] Eq 10.05 — dynamic-benefit criterion: FGHPR^T ≤ geometricmean^T · FRAC + 1 − FRAC; iterate T to the first value where the right side exceeds the left — that T is the earliest point at which dynamic fractional f beats static; before it, trade static.

### p.354 (actionable)
- [example/portfolio] FRAC=.2, geomean 1.01933, FGHPR 1.005, quarterly check (≈63 trading days): 1.005^63 = 1.369184 ≤ 1.01933^63·.2 + 1 − .2 = 1.468133 → satisfied → quarterly reallocation is safe under these values.
- [figure/portfolio] Figure 10.1 plots static vs dynamic growth over time; the arrow marks T where Eq 10.05's two sides are equal (book p.332).
- [principle/portfolio] Dynamic overtakes static faster when the initial active-equity fraction is lower and the portfolio geometric mean is higher.

### p.355 (actionable)
- [figure/portfolio] Figure 10.1 — percent growth per period for constant contract, static f, and dynamic f (20% initial active equity; geomean 1.01933 at full f; FGHPR 1.005; AHPR 1.0265).
- [rule/portfolio] Edge cases: at FRAC = 1.0 dynamic never overtakes static (equal growth rates); at geomean = 1.0 dynamic never overtakes; asymptotically dynamic fractional f yields infinitely greater wealth; the constant-contract line crosses the static and dynamic lines BEFORE those two cross each other.
- [process/sizing] Long-run practice: use dynamic fractional f — fix the inactive dollar amount, subtract it from daily total equity, size on the active difference at full optimal f; margin actually required ≠ active equity (either side), so unused cash always exists — therefore NO scenario spectrum is needed for cash/cash equivalents: the active/inactive split already allocates to it implicitly.

### p.356 (actionable)
- [rule/risk] Reallocation necessity: under dynamic fractional f the active portion eventually dwarfs the inactive (example: $100k starting 10% active → at $1M total equity the active portion is $910k = 91%) and the portfolio becomes as aggressive as full optimal f — the very drawdowns you diluted to avoid.
- [example/portfolio] Reallocate-every-day ≡ static fractional f: to grow $100k → $110k, static .2f needs ln(1.1)/ln(1.005) = 19.11 days; dynamic needs ln(1.5)/ln(1.01933) = 21.18 days (goal 1.5 on the $20k active) — static wins at low goals.

### p.357 (actionable)
- [rule/portfolio] Reallocate as infrequently as possible — ideally exactly once, at the outset; reallocation trims after run-ups and adds after run-downs (opposite of what is wanted); it is a compromise between theoretical ideal and real-life implementation, so do it systematically and rarely.
- [principle/portfolio] Between reallocations, let trading outcomes float the f fraction via dynamic fractional f; even a 5% active allocation levers up fast because full optimal f rides on it.

### p.358 (actionable)
- [rule/risk] Reallocation rule #1: never reallocate before the T of Eq 10.05 (Figure 10.1 arrow) — doing so means the dynamic fractional f is harming you relative to static.
- [rule/risk] Reallocation rule #2: expect ~100% retracement of the ACTIVE equity — trading the active portion full out at optimal f means the active portion can be wiped out at any time.
- [rule/sizing] Practitioner rule of thumb: set initial active equity = one half of the maximum drawdown you can tolerate (20% DD tolerance → 10% active); once profitable and active equity exceeds that DD level, drawdowns beyond it become very likely.
- [warning/risk] Portfolio exposure = the SUM of all f values across components: example f = .5 + .7 + .69 = 1.89 → if every component's worst case manifests simultaneously the account sees a 189% drawdown on active equity; be ever-vigilant for this when setting initial active equity.

### p.359 (actionable)
- [figure/risk] Figure 10.2 — portfolio insurance (dynamic hedging) payoff: insured portfolio (dotted) sits below the market line at/above the initial value (floor = 100); the gap is the cost of the insurance; downside is floored at the desired level minus the insurance cost.
- [example/risk] Put-replication intuition: $100 stock + $100-strike put costing $10 → worst case $90 (exercise the put, lose the premium) regardless of how far the stock falls; upside always reduced by the premium; a long call is profile-equivalent to long underlying + long put at the same strike/expiration.

### p.360 (actionable)
- [process/risk] Dynamic hedging replication steps: choose a floor (e.g., 100) and a hypothetical expiration (e.g., quarter-end); compute the delta of the replicated call; delta .5 → hold 50 shares of 100; as the stock rises delta → 1 (fully invested, 100 shares); as it falls delta → 0 (no position).
- [process/risk] Noninvasive implementation used by stock funds: adjust the allocation with stock index futures (and sometimes puts) instead of trading the cash portfolio — short futures against the portfolio ≈ selling part of the portfolio into cash; benefits: low transaction cost, cash portfolio untouched, asset allocation separated from active management.
- [formula/risk] Hedge ratio procedure: feed current portfolio value, time to expiration, interest rates, and portfolio volatility into the option model to get the put delta (∈ [0,−1]); call delta = 1 + put delta; that call delta is the hedge ratio = fraction to be invested. Example: hedge ratio .46 on a 50-S&P-unit fund → short 27 units (54% disinvested).

### p.361 (actionable)
- [warning/risk] Implementation hazards: futures do not exactly track cash, and the portfolio may not track the underlying index — tracking errors add cost; as the replicated option nears expiration with portfolio value ≈ strike, gamma (the rate of change of delta, "the delta of the delta") explodes and hedging becomes cumbersome; simple fix — a perpetual option: keep the replicated expiration a fixed distance out (e.g., 3 months), rolling it forward daily.
- [principle/sizing] f equals the percentage of funds at risk, i.e., f equals the hedge ratio: optimal f .5, BL −1, bankroll $10,000 → bet $5,000 = f·bankroll; with BL $250 → $500 per bet unit, 20 bets, $5,000 total at risk = f% of stake.

### p.362 (actionable)
- [formula/portfolio] Eq 10.06a — hedge ratio under dynamic fractional f: H = Σ_{i=1..n} fi · (active$/total equity); Eq 10.06b — static fractional f: H = Σ_{i=1..n} fi · FRAC.
- [principle/risk] Dynamic fractional f IS portfolio insurance with a known floor = initial inactive equity (plus the cost of the insurance; usually just quoted as the initial inactive equity); the delta from 10.06a/b behaves like a deep-out-of-the-money, very-far-from-expiration call — equivalently, dynamic fractional f = owning a deep-in-the-money, far-out-in-time put on the portfolio.

### p.363 (actionable)
- [formula/portfolio] Portfolio insurance as a reallocation steering technique: set floor, expiration, volatility and other option-model inputs → get delta H; Eq 10.07 — active$/total equity = H / Σfi when H < Σfi; otherwise active$/total equity = 1 (hard upper limit: 100% of equity can be active).
- [warning/risk] "Portfolio insurance is great in theory, but poor in practice" — in the 1987 crash there was no liquidity at any price when prices plunged; the active/inactive equity mathematics remains valid regardless.
- [warning/portfolio] Insurance-as-reallocation reallocates continuously, which detracts from the asymptotic dominance of dynamic fractional f — steering performance this way is probably a bad idea; nonetheless ANY fractional f (static or dynamic) is a form of portfolio insurance.

### p.364 (actionable)
- [formula/sizing] Eq 10.08 — upside limit on the fraction of f (margin constraint): L = MAX_{i=1..n}(f$i) / Σ_{k=1..n}( MAX_{i=1..n}(f$i)/f$k$ · margin_k$ ); at fraction L the optimal portfolio is traded as aggressively as possible without incurring an initial margin call; f$k$ = optimal f in dollars for the kth market system; margin_k$ = initial margin requirement of the kth system.
- [table/sizing] Two-component setup: Spectrum A f$ $2,500, margin $11,000 → 2500/2500 = 1; Spectrum B f$ $1,500, margin $2,000 → 2500/1500 = 1.67.

### p.365 (actionable)
- [example/sizing] L = 2500/(1·11000 + 1.67·2000) = 2500/14340 = 17.43375174% — the maximum upside fraction; $100,000 account → $17,434 active → 6.9736 of Spectrum A + 11.623 of Spectrum B → total margin $99,943.93; if using static fractional f, cap the fraction at 17.434% (same margin result). (Book prints 6.9736 and 6.9726 inconsistently.)
- [rule/portfolio] Dimensionality trade-off: each added market system gives marginally less geometric-mean benefit and marginally more efficiency loss from simultaneous (vs sequential) outcomes; usually better to trade ~3 scenario spectrums at full optimal f than 10 at dramatically margin-reduced levels; the optimal number to trade, given order-flow and error risk, is a handful.

### p.366 (actionable)
- [warning/system_design] f shift: the n+1 landscape is polymorphic — the peak moves as markets and trading techniques change character; if f shifts toward zero on many axes (spectrums weaken), a constant-unit-winning method becomes a loser because the trader sits right of the migrated peak; spectrums funded in one period get zero the next and vice versa → out-of-sample performance diminishes.
- [rule/system_design] Scenario construction rule: expect markets performing well now to underperform next period and vice versa; build this into scenarios/spectrums to develop more robust portfolios and alleviate f shift.

### p.367 (actionable)
- [rule/portfolio] Money managers may choose dynamic f even when holding periods < Eq 10.05's T because it implements portfolio insurance better — but they must NOT reallocate until Eq 10.05 is satisfied.
- [formula/portfolio] Eq 10.09 — the vertical (Y) coordinate of the Eq 10.05 crossover: Y = FRAC · GeometricMean^T − FRAC (geomean = raw, unadjusted).
- [example/portfolio] Upside reallocation example: FRAC .05, geomean 1.004171, T = 316 → the dynamic starts beating the static when the account is up 13.63% (.05·1.004171^316 − .05); a minimum holding-period rule can be converted into a minimum profit objective.

### p.368 (actionable)
- [principle/portfolio] Invariance: for a given initial active equity the upside target is ALWAYS the same regardless of geomean or T — 5% initial active equity → dynamic overtakes static at exactly 13.63% profit on the account.
- [formula/portfolio] Eq 10.10 — FRAC at the upside point (optimal upside delta input): FRAC = (Initial Active Equity + Upside Target)/(1 + Upside Target); worked: (.05 + .1363)/1.1363 = .1639531814 (OCR dropped leading zeros, printing "(0.5 + 1.363)"; verify against print) → an account up 13.63% from 5% initial active equity has 16.395% active equity.

### p.369 (actionable)
- [principle/portfolio] GRADIENT TRADING AND CONTINUOUS DOMINANCE: optimal f is only asymptotically optimal; since nobody knows their finite horizon, a technique is given so that a diluted f (static or dynamic) dominates at EVERY future point, near or far — not just in the long run.
- [figure/portfolio] Figure 10.3 — points where one method overtakes another can be read against time OR against return (book p.346).
- [rule/portfolio] Core continuous-dominance rule: always trade the technique with the highest gradient (instantaneous growth rate) at the moment → the account is on the highest of the three growth curves at every point in time: start constant contract, switch to static f when its gradient dominates, then to dynamic f.

### p.370 (actionable)
- [formula/portfolio] Eq 10.11 — constant-contract growth function: Y* = 1 + (AHPR−1)·FRAC·T; the static overtakes the constant contract where Eq 10.12 = Eq 10.11, i.e., 1 + (AHPR−1)·FRAC·T = FGHPR^T; the % profit on total equity at which to switch constant→static: Y = FGHPR^T − 1 (T from solving the equality).
- [figure/portfolio] Figure 10.4 — growth rate as a percentage of stake: the gradients of the three techniques (book p.347).

### p.371 (actionable)
- [formula/portfolio] Growth functions and gradients: Eq 10.12 static Y = FGHPR^T; Eq 10.13 dynamic Y = geometricmean^T·FRAC + 1 − FRAC; gradients dY/dT — Eq 10.14 constant contract = ((AHPR−1)·FRAC)/(1 + (AHPR−1)·FRAC·T) (denominator reconstructed from garbled text, numerically confirmed: .025/1.025 = .024390 at T=1); Eq 10.15 static = FGHPR^T·ln(FGHPR); Eq 10.16 dynamic = geometricmean^T·ln(geometricmean)·FRAC; variables: T holding periods, FRAC initial active %, geomean raw at optimal f, AHPR at full f, FGHPR per Eq 5.06.
- [process/portfolio] Implementation loop: before every holding period, derive FRAC, geomean, AHPR (and the Eq 5.06 inputs for FGHPR) from the allocation exercise; plug into Eqs 10.14–10.16; whichever equation yields the greatest value is the technique to trade that period.

### p.372 (actionable)
- [example/portfolio] Worked inputs: 2:1 coin toss, FRAC .2, geomean 1.06066, AHPR 1.125, SD .375 → FGHPR = √(((1.125−1)·.2 + 1)² − (.375·.2)²) = 1.022252415 (radical lost in text layer; value verified numerically).
- [table/portfolio] Gradient table T=1..20 — constant contract .024390 → .016667 (falling); static f .022498 → .034178 (rising); dynamic f .012493 → .038248 (rising): constant contract dominates T=1–2, static dominates from T=3, dynamic from T=17.

### p.373 (actionable)
- [figure/portfolio] Figure 10.5 — continuous dominance vs dynamic f: from period 17 onward both share the same gradient, so the dynamic line never catches up; trading the highest gradient maximizes expected value at EVERY period, not just asymptotically (book p.350).
- [example/portfolio] Mechanical walkthrough: $200 stake, optimal f .25, trading .2f = .05 → $1 per $20 → $10 bet on play 1; keep betting a constant $10 through play 2; from play 3 through play 16 bet equity/20 (static); from play 17 onward dynamic.

### p.374 (actionable)
- [example/portfolio] Dynamic switch mechanics: initial active equity $40, inactive $160; entering play 17 with $292 equity: (292 − 160)/f$ $4 = 33 bets ($33); repeat before each play ad infinitum.
- [rule/portfolio] Preferred implementation = upside-percentage breakpoints instead of elapsed periods: switch constant→static at the T where Eq 10.15 > Eq 10.14, then take that T into Eq 10.12 and subtract 1 (the required % gain on starting equity); switch static→dynamic where Eq 10.16 > Eq 10.15, plug T into Eq 10.13, subtract 1.

### p.375 (actionable)
- [definition/portfolio] "To the left" = less than full optimal on each axis (each scenario spectrum), in any dimension; money managers' utility functions (imposed by clients/industry, U′(x) < 0) keep them left of the peaks; find an opportune point to the left, then apply continuous dominance to guarantee the highest expected value at any later point (it will still NOT outpace a full-optimal account).
- [principle/sizing] Constant-contract point to the left: increasing bet size after a loss maximizes the PROBABILITY of the account being profitable at any arbitrary future point; equity-proportional sizing maximizes profitability but not the probability of being profitable; constant contract nonetheless migrates toward f=0 as equity grows.

### p.376 (actionable)
- [example/portfolio] Migration example: $20 account always betting $2 → f$ $10 → f = .1; at $30 equity still betting $2 → f$ $15 → f = .067 (migrated left); losses migrate f right, possibly rounding over the peak; the peak marks where a constant-contract trader should STOP constant trading on the downside.
- [formula/sizing] Eq 10.17a — drawdown-based f$: f$ = abs(Biggest Loss Scenario) / Maximum Drawdown Percent; example: 20% max tolerable DD, worst case −$1,000 → f$ = $1,000/.2 = $5,000; this pre-defines the drawdown from the single catastrophic event but does NOT cap total drawdown at 20%.
- [warning/sizing] Guard: the maximum drawdown percent must NOT be greater than the optimal f — e.g., optimal f is .1 but you use 20% → you trade f$ $5,000 when optimal f$ is $10,000 → you are RIGHT of the peak; "trouble is certain to befall him."

### p.377 (actionable)
- [formula/sizing] Eq 10.17b — portfolio version: f$ = abs(Biggest Loss Scenario_n) / (Maximum Drawdown Percent ÷ n), n = number of components; then if every spectrum's worst case manifests simultaneously the portfolio's maximum drawdown percent is still the defined one.
- [formula/portfolio] Eq 10.18 — growth risk ratio: GRR_T = TWR_T / Σ_{i=1..n} fi — growth (expected multiple on stake after T plays) over risk (sum of the f values = % of stake lost if worst cases manifest); GRR is a function of T.
- [figure/portfolio] Figure 10.6 — GRR surface at T=1 for the 2:1 coin toss (peak near f=0) (book p.354).

### p.378 (actionable)
- [figure/portfolio] Figure 10.7 — GRR surface at T=30 for the 2:1 coin toss: the peak has migrated well right of its T=1 position (book p.355).
- [principle/portfolio] GRR migration: as T increases the GRR peak moves from ≈0 toward the optimal f on all axes; at infinite T the GRR-maximizing f equals the optimal f (2-spectrum 2:1 coin toss: from ≈(0,0) toward (.23,.23)); trade the GRR-maximizing f only if you know a priori the T you are maximizing for (like EACG).
- [rule/portfolio] Last point to the left — the point of inflection of TWR with respect to f: where the curve turns from concave up to concave down; the marginal gain per marginal unit of risk stops increasing and starts diminishing; may be the money manager's effective optimum.

### p.379 (actionable)
- [figure/portfolio] Figure 10.8 — geometric mean HPR (TWR at T=1) for the 2:1 coin toss: entirely concave down, NO inflection points (book p.356).
- [figure/portfolio] Figure 10.9 — dTWR/df for 40 plays (T=40) of the 2:1 coin toss: the left peak and right trough of the derivative are the two inflection points (book p.356).
- [principle/portfolio] For positive arithmetic expectation the geometric mean has no inflection; the TWR with T>1 has two (left and right of peak); the LEFT one concerns us; it is nonexistent at T=1 and approaches optimal f from the left as T→∞, converging at infinite T.

### p.380 (actionable)
- [figure/portfolio] Figure 10.10 — dTWR/df for T=800 of the 2:1 coin toss: the left inflection peak sits at f=.23 (book p.357).
- [table/portfolio] Left-inflection migration table (2:1 coin toss): T=1 → 0; T=30 → .12; T=40 → .13; T=80 → .17; T=800 → .23 — as T grows, missing optimal f carries a steep penalty; EACG, GRR, and the left inflection all converge on optimal f as T increases.
- [note/analysis] Footnote: maximizing EACG for a given T seeks a point to the RIGHT of the peak — the EACG-maximizing f migrates toward optimal f from the right as T→∞.

### p.381 (actionable)
- [example/portfolio] Practical calibration: a manager using daily HPRs who wants to be optimal (inflection or GRR) over the current quarter uses T=63 trading days and sits at those coordinates, re-set each quarter.
- [formula/portfolio] Multidimensional inflection: the point where the second partial derivatives of the TWR (Eq 9.04 raised to the power T) with respect to each f equal zero, each to the left of its peak; such a common point may not exist for finite T (at T=1 the TWR = geomean, an upside-down parabola with no inflections), though all approach optimal f as T→∞.
- [principle/portfolio] Footnote: the primary gain of diversification (more than one spectrum) is increased T (holding periods per unit of time), NOT reduced risk; a manager maximizing marginal gain per marginal risk may well trade only one scenario spectrum.

### p.382 (actionable)
- [warning/risk] Three causes of large drawdowns: (1) a cataclysmic loss on one trade — the common denominator in every observed account destruction is LACK OF LIQUIDITY (not quantifiable; not simply open interest/volume; even U.S. T-bond futures, the most liquid contract in 1987, went arid for days in October 1987); (2) not knowing your position until the market has moved ferociously against you — tragic, avoidable, "you must always know your position in every market"; (3) a protracted losing streak with interspersed winners — the most feared, and the type the new framework can manage and buffer.
- [principle/risk] The money-management community holds capital preservation primary and growth optimality secondary; the new framework reduces drawdown minimization to a mathematical exercise (a fortuitous consequence of the growth-optimal framework).

### p.383 (actionable)
- [warning/risk] Why mean-variance fails drawdown management: it equates risk with dispersion of returns; you can reduce dispersion without reducing drawdowns (example: two negatively correlated components alternating up/down days are BOTH down on Friday — the portfolio drawdown can be worse than either alone); ultimately all correlations reduce to one.
- [principle/portfolio] Drawdown optimality: drawdown is minimized at f = 0 (not trading) — the drawdown-optimal point, unlike the growth-optimal point, cannot be achieved, only approached; approach it by driving every component's f as small as possible ("hunker down in the corner where all f ≈ 0").

### p.384 (actionable)
- [figure/portfolio] Figure 10.11 — drawdown optimality is approached at a different point on the landscape than the growth-optimal point (book p.361).
- [principle/risk] The landscape is polymorphic: the peak moves with market conditions and the terrain is steepest nearest the peak, so being close to the peak is the most dangerous place when it moves; over a period when both systems lose, the terrain is 1.0 at (0,0) sliding off parabolically — the near-zero corner suffers minimal effect from undulation.
- [formula/portfolio] Eq 10.19 — fundamental equation: TWR = G^T; the exponential growth sacrifice from hiding at low f is countered by the exponential effect of raising T (number of plays) — trade a very low f and get off many more holding periods in the same span.

### p.385 (actionable)
- [example/portfolio] Worked equivalence: 2:1 coin toss at f=.25 → geomean 1.060660172, TWR 10.55 after 40 plays; at f=.01 → geomean 1.004888053 crosses TWR 10.55 at T=484 plays — equivalent growth with dramatically reduced drawdowns plus insulation from changing market conditions.
- [warning/portfolio] Do NOT add components just to raise T: 20 simultaneous spectrums at f=.005 each = composite f 0.1 → a 10% drawdown if worst cases coincide; better to trade ONE spectrum and get the equivalent 20 holding periods in the same time (the direction to work in, even if impractical).
- [warning/risk] Continuous dominance is extremely sensitive to landscape changes — ideal in stationary gambling games; in trading, insulate yourself from undulations; drawdown minimization under the new framework pairs naturally with continuous dominance implementation.

### p.386 (actionable)
- [rule/portfolio] Drawdown-optimal operating recipe: trade as FEW components as possible, with as SMALL an f per component as possible, while getting as MANY holding periods per span of time as possible; always assume worst-case scenarios manifest simultaneously for all components; the composite f (sum of f values) is a drawdown you WILL experience; all correlations revert to one.
- [principle/risk] The growth-optimal point is a dangerous place, but the framework legitimizes an alternate growth avenue — raising the exponent T by any means; Chapter 12 preview: the terrain is "pock-marked" with holes where a given drawdown's probability exceeds investor utility; the (0,…,0) edge point is never pock-marked out, but far more favorable areas exist.

### p.387 (actionable)
- [analysis/portfolio] Blank leaf (running header "364" only) — no content; retained here as an actionable page for completeness with a null-content note.

### p.388 (actionable)
- [analysis/portfolio] PART II divider page titled "Practice" (book p.365) — structural marker only, no distilled content.

### p.389 (actionable)
- [analysis/portfolio] Blank leaf (running header "366" only) — no content.

### p.390 (actionable)
- [analysis/portfolio] Chapter 11 "What the Professionals Have Done": examines the common denominators of portfolio/systems management among the more successful commodities funds — specifically long-term trend followers managing the most CTA money; well over half of managed-futures money has been under long-term trend following for decades; the chasm between their practice and the optimal f / Leverage Space Model framework is the chapter's motivation.

### p.391 (actionable)
- [rule/sizing] Professional commonality 1: risk a fixed x% of equity per trade per market system, typically 0–2%; sizing = risk% × equity ÷ stop distance (example: 1% of $10M = $100,000 risk; $1,000 stop-out distance → 100 contracts).
- [rule/entry] Commonality 2: stop-outs are a function of recent volatility — typically a multiplier of the previous X bars' average range (× a constant like 3) or "the lowest low in the past X bars"; a volatility metric is always in the quantity calculation → more volatile market = smaller quantity.
- [rule/portfolio] Commonality 3: trend followers show virtually no concern for correlation (stock traders do): concurrent 1% positions in dollar-yen, sterling, and dollar-euro on the same side of the dollar = 3% net dollar risk, taken knowingly because all three systems signal; this luxury exists only because they are nowhere near optimal f — a major theory/practice divergence.

### p.392 (actionable)
- [rule/system_design] Difference 1 — exposure phasing: "always in a market" two-phase (long/short) vs three-phase (long/flat/short); two-phase systems typically run stops much farther away, hence considerably smaller quantity.
- [rule/portfolio] Difference 2 — markets traded: successful large funds trade about 20 markets (give or take half a dozen), chosen for liquidity at their size; many funds fool themselves with a lucky handful of markets; some managers trade their own money in ALL markets to catch giant trends anywhere; single-sector "novelty acts" excluded from the analysis.

### p.393 (actionable)
- [rule/sizing] Position-size adjustment frequency: managers unanimously would adjust sizes continuously if costless — i.e., they are implicitly practicing portfolio insurance, replicating an option on each market system's equity curve (size = delta of what a deeply profitable equity curve would warrant); in practice, one of the most successful alters size only at contract rollover.
- [process/microstructure] Staggered entries/exits: huge orders are split into numerous smaller orders at prices near the intended price to avoid moving the market; surprisingly not a function of fund size (some funds throw enormous orders at one price); pervasive inadvertently via multiple parameter sets on one market, which also hedges the risk of selecting a future outlier parameter (an array of parameters lands near typical past performance — acceptable).
- [process/backtest] Parameter optimization practice: optimize over the entire obtainable data set and pick robust plateau values (not necessarily the peak); additionally slice long histories into thirds or fourths (28-year history → 7-year increments) with the same robustness criteria.

### p.394 (actionable)
- [rule/system_design] Parameter sets are typically NOT shared across markets (different values per market), though not universal; re-optimization frequency varies (annual to much more frequent) with little effect on performance or cross-fund correlation.
- [analysis/backtest] Emerging technique with "great promise": capture each market's price characteristics, then generate fictitious data based on those characteristics for testing.
- [rule/exit] Pyramiding (adding to winners on a schedule) is almost completely unseen among large funds — though multiple systems/parameter arrays inadvertently add to positions; profit targets are almost nonexistent — trailing stops that exit or FLIP the position dominate. Footnote: short-term profit-taking/bailout exits (used by some successful individual traders) convert losers and big winners into scratches, tightening the per-trade return SD which — via the Pythagorean relationship — is growth-equivalent to raising the arithmetic average trade.

### p.395 (actionable)
- [warning/system_design] Uncorrelated or negatively correlated trend-following systems do not seem to exist; if one appears without a causal factor, expect it to flip and perform oppositely.
- [parameter/portfolio] Institutional allocation bar: 1 to 1.5% returns per month with limited drawdowns; funds chase it with anti-trending (convergent) systems — option writing (covered/uncovered, butterfly-type spreads — anything that collects premium at establishment), convertible arbitrage, etc. — for equity-curve smoothing/buoyancy; results: limited success; aside from automation, little has changed in how successful funds operate.
- [analysis/psychology] The Turtles (1984; Richard Dennis founded them in a dispute with William Eckhardt over whether trading can be taught) publicized these commonalities; original Turtles later split between success and failure — the distinguishing characteristics are not really known.

### p.396 (actionable)
- [principle/psychology] Failure in a system that is long-run profitable is solely a result of WHERE ONE STOPS in the equity cycle — quitting inside a hair-curling drawdown; even at modest f the expected drawdowns are extreme; casino-owner analogy (quitting during a winning customer streak = by definition a failure).
- [example/analysis] As of February 2006 the long-term trend followers were in a protracted multiyear drawdown, many funds down well over 50%, with "long-term trend following is dead" commentary; such drawdowns are absolutely expected and normal for these systems and may worsen before improving (per Ch.12 analysis).
- [parameter/sizing] Bare-bones fund recipe that has produced wild success: risk 1% of capital per trade across ~20 (even not-so-disparate) markets, with no correlation modeling; footnote: correlations do not maintain consistency when swings all cut against you — worst case in that scheme ≈ a 20% loss.

### p.397 (actionable)
- [example/portfolio] Case contrast: one large, successful fund (~USD 1B) trades only about a dozen markets with a single model and three parameter sets per market; a close competitor (returns highly correlated) uses six to eight models, dozens of parameter sets, and 60+ markets — returns historically smoother but not relatively to the extent one might expect.
- [parameter/sizing] Mainstream stop-out amount: typically the LESSER of 2% of account equity or the percent allocated to trading (20% puts you in the fat part of the curve; it could be 5% or 50%), divided by the number of markets traded.
- [rule/portfolio] Mean-variance is mostly NOT employed by individual funds, but tends to be used by larger pools and funds-of-funds; large funds are looking more toward value-at-risk: get the biggest bang within "acceptable" drawdowns; two observed schemes — (a) equal risk per market, then scale the whole portfolio to the acceptable risk level; (b) pre-process each market individually (a market twice as profitable gets twice the allocation), then scale — effectively mean-variance combined with VaR.

### p.398 (actionable)
- [process/risk] VaR standard per market: with 25 years of data (300 months), find the % of equity to risk per trade such that no more than 300 × 1% = 3 months had losses > 20%; then decide whether the return over the period justifies inclusion in the portfolio.
- [formula/sizing] Step 2 portfolio scaling and contract count: contracts = portfolio value × component risk% × portfolio scaling factor ÷ risk per contract; worked example: $1,000,000 × .04 × .7 / $5,000 = 5.6 contracts; the .04 component risk% is typically constant across market systems (some funds derive it per market); portfolio value basis varies by fund (current, prior night, or month-start).
- [principle/portfolio] Scaling-factor interpretation: if all markets were perfectly correlated the factor = 1/N; negative correlation can push it above 1; higher factor = less-correlated constituents; prudent default — expect worst months to cluster and simply use 1/N.

### p.399 (actionable)
- [warning/backtest] The Ch.11 real-world techniques give an OVERLY OPTIMISTIC assessment of potential risk (they amount to a single horizontal pass through the data with n=q and one k — like judging a coin from two tosses; no asymptote can be discerned); the concepts are easy — the hard part is software: tracking equity, performing rollovers on raw futures data rather than continuous contracts.
- [analysis/portfolio] Practitioners are forcing mean-variance and VaR onto a utility preference curve that is anything but ln; Ch.8 covered mean-variance vs optimal f; Ch.12 shows how mean variance, VaR, and the Leverage Space Model interrelate.

### p.400 (actionable)
- [definition/portfolio] Chapter 12 terminology note (n.b.): henceforth "scenario spectrums" for market systems and "scenarios" for trades/plays/results — the terms are interchangeable.
- [principle/portfolio] Two real-world impediments to LSPM: (1) computational — solvable with computer power and good software; discerning scenario spectrums, scenarios, and joint probabilities is no more incalculable than a stock's beta or a correlation coefficient; (2) people's utility preference curves are not ln — they maximize returns within an acceptable level of risk.
- [principle/risk] Risk metric redefinition: not variance/semivariance but risk of ruin or risk of drawdown to a certain degree — the LSPM's risk metric is drawdown itself: maximum gain for a given probability of a given level of drawdown.

### p.401 (actionable)
- [formula/risk] Feller's Classical Gambler's Ruin — Eq 12.01: RR = [ ((1−p)/p)^u − ((1−p)/p)^z ] / [ ((1−p)/p)^u − 1 ], valid when p ≠ 1−p (else division by 0); z = gambler's initial capital, opponent holds u − z, combined capital u; RR = probability of being ruined (capital → 0 before reaching u); when p = 1−p use Eq 12.01a: RR = 1 − z/u; 1 − RR = probability of success. (Radical-free but exponent placement reconstructed; verify against print.)
- [table/risk] Feller table rows 1–5 (even game p=.5): z=9,u=10 → RR .1 (success .9); z=90,u=100 → .1; z=900,u=1000 → .1; z=950,u=1000 → .05; z=8000,u=10000 → .2 — identical z/u ratios give identical RR at any scale.

### p.402 (actionable)
- [table/risk] Feller rows 6–15: p=.45 → z=9,u=10: RR .210 (success .790); z=90,u=100: RR .866 (success .134); z=99,u=100: RR .182; p=.4 → z=90,u=100: RR .983; z=99,u=100: RR .333; p=.55 (z=9/90/99) and p=.6 (z=90/99): RR ≈ 0, success ≈ 1.
- [principle/risk] Two edge lessons: row 2 vs row 7 — slightly odds-against (p .5 → .45) shoots RR from .1 to .866; row 6 vs row 7 — betting 10 units instead of 1 (bigger stake, same goal) cuts RR to less than a quarter even in a negative-expectation game; Feller: with constant stakes, minimize ruin by selecting the stake as large as consistent with the fixed goal (the "unfair bet" objection would also end the insurance business).

### p.403 (actionable)
- [example/risk] Multiplicative ruin setup: 2:1 coin toss at f=.25 → stream +2,−1 → HPRs 1.5, .75; all four chronological permutations give TWRs 2.25, 1.125, 1.125, .5625; ruin defined as equity dipping to b=.6 (60% of initial stake) at ANY point → only .75×.75 qualifies → RR(.6) = 1/4 = .25 — a 25% chance of drawing down to ≤60% of initial equity in this simple case.

### p.404 (actionable)
- [example/risk] RR(.8) = 2/4 = 50% — the last two sequences touch ≤80% at some point.
- [formula/risk] Eq 12.02 — ruin test: for each i = 1..q form ( Π_{t=0..i−1} HPRt · HPRi − b ); if ANY interim value ≤ 0, ruin has occurred; HPR0 = 1.0; q = number of scenarios in the multiplicative sequence (= n for now); b = lower absorbing-barrier multiple on stake, 0 ≤ b ≤ 1.
- [formula/risk] Eq 12.03 — β indicator: β = int( Σ_{i=1..q} (running product − b) / Σ_{i=1..q} |running product − b| ); β ∈ {1 (no ruin), 0 (ruin)}; if the denominator = 0 set β = 0.
- [example/risk] Clarifying stream: HPRs .9, 1.05, .7, .85, 1.4 with b=.6 → ruin occurs at q=4 — the fact that the barrier is touched at ANY point ruins the whole sequence even though it recovers by q=5.

### p.405 (actionable)
- [table/risk] β worked table for that stream: TWR path 0.9, 0.945, 0.6615, 0.562275, 0.787185; TWR−.6 = 0.3, 0.345, 0.0615, −0.03773, 0.187185; Σ(+)/Σ|·| = 3/5 → β = int(.6) = 0 → sequence ruined.
- [rule/risk] ORDER MATTERS in ruin/drawdown calculations (unlike optimal-f determination, where sequence is irrelevant): β must be computed for ALL permutations; n HPRs → n^n permutations; notation ∀nPn — "for all permutations of n things taken n at a time," generally ∀nPq.

### p.406 (actionable)
- [formula/risk] Eq 12.05 — risk of ruin: RR(b,q) = (Σ_{k=1..n^q} βk) / n^q; for n things taken q at a time there are n^q permutations; usage discipline: hold b constant and find the f VALUES (which generate the HPRs) that give an acceptable RR(b) — do not lose sight of this inversion.
- [example/risk] Coin-toss digression: three consecutive tosses = 8 streams (∀2P3); ruin = two consecutive tails (HHT…TTT: 3 of 8 ruined); with multiplicative stakes, an early heads gain can avert later consecutive-tail ruin.

### p.407 (actionable)
- [example/risk] Back to f=.25, b=.6 — q=3: 8 sequences; only 2 ruin (.75×.75×1.5 = .84375 — ruined because the interim product .75×.75 = .5625 < .6 — and .75×.75×.75 = .421875) → RR(.6) = 2/8 = .25; q=4: 16 sequences, only the last 4 (those starting .75×.75) dip ≤.6 at any point → RR(.6) = 4/16 = .25.

### p.408 (actionable)
- [example/risk] q=5 enumeration: all 32 permutations of {1.5, .75} listed with TWRs from 7.59375 down to .237304688; 10 of the 32 touch the barrier.

### p.409 (actionable)
- [example/risk] RR(.6) = 10/32 = .3125 at q=5 — the probability of ruin RISES the longer you continue to play (very disconcerting, but it has an asymptote).
- [table/risk] Asymptote-tracking table (2:1 coin toss, f=.25): play# 2→.25, 3→.25, 4→.25, 5→.3125, 6→.3125, 7→.367188, 8→.367188, 9→.367188, 10→.389648, 11→.389648, 12→.413818, 13→.413818, 14→.436829, 15→.436829, 16→.436829, 17→.447441, 18→.447441, 19→.459791, 20→.459791, 21→.459791, 22→.466089, 23→.466089, 24→.47383, 25→.47383, 26→.482092.

### p.410 (actionable)
- [figure/risk] Figure 12.1 — RR(.6) for the 2:1 coin toss at f=.25: a stairstepping curve rising toward a horizontal asymptote (book p.387).
- [parameter/risk] The long-run asymptote for this case: RR(.6) = .48406 (if played indefinitely); as q→∞, RR(b) approaches a horizontal asymptote; it is acceptable (and helpful for resolving the line) to begin the analysis at q=1 rather than q=n.
- [warning/risk] Standing caveat: the analysis assumes NO statistical dependency in the sequence of scenario outcomes across time — a pure sample-with-replacement stream; past outcomes do not influence current ones.
- [analysis/risk] The professional method of Ch.11 ("mean-variance combined with value at risk") is akin to ONE horizontal pass with n=q and a single k — like judging a coin from two tosses; such a crude analysis cannot approach or discern the asymptote.

### p.411 (actionable)
- [formula/portfolio] Multiple scenario spectrums: the spectrums' HPRs cover the same time period (e.g., next month or next day); Eq 12.06: n = Π_{i=1..m} (#scenarios_i) — the product of scenario counts across all m spectrums; example: two 2-scenario spectrums → 4 simultaneous outcome combinations ((+2,+2), (+2,−1), (−1,+2), (−1,−1)) → n=4.
- [formula/portfolio] Composite HPRs are the ARITHMETIC average across spectrums (an HPR represents the effect of trading one unit at the given f on the entire account); at f=(.25,.25): per-period HPRs (1.5, 1.125, 1.125, .75) are used in the ruin/drawdown analysis.

### p.412 (actionable)
- [definition/risk] RR(b) vs RD(b): RR(b) = probability of hitting/penetrating a FIXED lower absorbing barrier at b × INITIAL stake — it does not migrate up when equity grows ($600k barrier on a $1M account stays $600k after the account doubles to $2M); RD(b) = probability of a (1−b) regression from equity HIGHS — the de facto, organically derived practitioner definition of risk ("the probability of drawdown"); far more frequently the relevant metric.
- [formula/risk] Eq 12.03a — drawdown version of β: identical to 12.03 EXCEPT the running product is clamped — wherever the running product exceeds 1.0, replace it with 1.0 (min(1.0, Π HPRt·HPRi)); substituting 12.03a into the subsequent equations yields RD(b) instead of RR(b).

### p.413 (actionable)
- [process/validation] Bare-bones Java listing "MaxTWR4VAR" (spans pp.390–395): computes Eq 12.05 for one or more scenario spectrums, for either RR(b) or RD(b); constructor parses args (input file, b value 0.0–1.0, calculateRD true/false); class fields: f[], b, plays[][], hprs[][], composite hpr[] (arithmetic average per time period), N = number of plays.

### p.414 (actionable)
- [process/validation] Code (cont.): main() constructs the calculator; getinputdata() splits the file on \r\n — line 0 = market-system names (comma-delimited), line 1 = f values, lines 2+ = plays; N = lines − 2; prints b and whether ruin or drawdown is computed.

### p.415 (actionable)
- [process/validation] Code (cont.): createHPRs() finds each spectrum's biggest loss, then hprs[j][i] = 1.0 + f[j]·(−plays[i][j]/biggestLoss[j]); arithmetic-averages the per-spectrum HPRs into hpr[] per period.

### p.416 (actionable)
- [process/validation] Code (cont.): utilities readInputFile(), getArgs() (StringTokenizer-based), convertStringArrayToDouble() (non-numeric → 0.0).

### p.417 (actionable)
- [process/validation] Code (cont.): method B(hprset, drawdown) implements Eqs 12.03/12.03a — accumulates numerator += interimHPR − b and denominator += |interimHPR − b| over the permutation, applies the drawdown clamp (use 1.0 when the previous interim product > 1.0), returns int(numerator/denominator) if ≥ 0 else 0; denominator 0 → return 0.

### p.418 (actionable)
- [process/validation] Code (cont.): nPq() materializes all permutations but "really cannot be used — OutOfMemoryError early on"; use nPq_i(q, pn), which returns the pn-th permutation by base-N digit extraction: column digit = (pn / N^column) mod N; control() loops counter = 1, 2, 3, … printing the running risk estimate.

### p.419 (actionable)
- [process/validation] Code caveats: presented as-is with no warranties; deliberately generic, non-OOP, lowest-common-denominator syntax for portability; can be made far more efficient. Input file format: ASCII; line 1 = scenario spectrum name(s) comma-delimited, line 2 = f value(s) comma-delimited, each later line = one simultaneous outcome combination (each combination of scenarios across spectrums appears); n = number of lines in the file − 2. Examples: single "Coin Toss 1 / .25 / −1 / 2"; dual "Coin Toss 1,Coin Toss 2 / .25,.25 / 2,2 / 2,−1 / −1,2 / −1,−1" (n=4).

### p.420 (actionable)
- [formula/risk] Eq 12.07 — equal-probability assumption used until now: pk = 1/n^q; legitimate when scenarios are empirical bins (footnote: e.g., a 24-month bin spectrum where each bin's outcome is that month's realized result).
- [formula/risk] Eq 12.05a — probability-weighted risk: RX(b,q) = Σ_{k=1..n^q}(βk · pk) / Σ_{k=1..n^q} pk; pk = horizontal product of the probabilities along i=1..q (Eq 12.07a: pk = Π_{i=1..q} Probk,i); coin-toss example: q=2 → pk=.25 each; q=3 → .015625 each.
- [definition/risk] Nomenclature example: one spectrum (m=1) with two scenarios (n=2) expanded to q=3 sequential outcomes → n^q = 8 possibilities; traverse i=1..q "horizontally," k=1..n^q "vertically."

### p.421 (actionable)
- [formula/risk] Multi-spectrum probabilities: Probk,i = joint probability (per Ch.9) of the scenarios manifesting at step i across all m spectrums; pk = Probk,1 · Probk,2 · … · Probk,q per horizontal run k; n.b. when dependency is present in the outcome stream the pk values are necessarily affected.
- [example/risk] Dependency idealization (q=2 coin toss): perfect negative correlation (winners beget losers) → HH: 0, HT: .5, TH: .5, TT: 0; real serial dependency is never that ideal; it "rarely exists" and small apparent amounts are usually incidental → treat as zero; if more than incidental, it MUST be accounted for; dependency rules ("don't trade after two consecutive losers") can be encoded by excising outcomes from the stream (HHTHTTHH → HHTHTTH) with the same probabilities.

### p.422 (actionable)
- [formula/risk] RX(b,q) covers either RR(b,q) or RD(b,q); the denominator = sum of the probabilities (should be 1 except for floating-point round-off, but kept explicit because shortcut methods later do not normalize). Full Eq 12.05b — RD(b,q) = Σ_{k=1..n^q} [ int( Σ_{i=1..q}(min(1.0, Π_{t=0..i−1} HPRt·HPRi) − b) / Σ_{i=1..q} |min(1.0, Π HPRt·HPRi) − b| ) · Π_{i=1..q} Probk,i ] ÷ Σ_{k=1..n^q} Π_{i=1..q} Probk,i. (Book prints this full equation with a "(12.05a)" tag while prose calls it 12.05b — numbering glitch.)
- [principle/portfolio] Importance: the ONLY inputs are the drawdown level (a 20% drawdown → b = 1 − .2 = .8), the f values of the spectrums (from which HPRs derive), and the joint probabilities; everything stays constant EXCEPT the f values → this equation enables finding the growth-optimal portfolio within an acceptable RD(b).

### p.423 (actionable)
- [formula/portfolio] THE NEW MODEL — Eq 12.08: Maximize TWR where RD(b) ≤ an acceptable probability of hitting b; equivalently: Maximize Eq 9.04 where Eq 12.05b ≤ an acceptable probability of hitting b; in a GA implementation each candidate allocation mix is measured against 12.05b (with the considered drawdown as 1−b) before being accepted as the new optimum.
- [rule/portfolio] Fund-level application: treat the fund itself as a scenario spectrum and use 12.05/12.05a/12.05b to find the single f value (equivalently, the notional funding amount) whose drawdown/ruin probabilities are palatable — as opposed to seeking the set of f values across m intra-portfolio components.
- [formula/risk] Asymptote-detection criterion — Eq 12.09: because real gradations of RX(b) rise in spurious stairsteps, the asymptote lies "just above" RX(b,q) only when, for chosen a and z (q > z): RX(b,q) − RX(b,q−1) ≤ a AND … AND RX(b,q) − RX(b,q−z) ≤ a.

### p.424 (actionable)
- [warning/validation] Combinatorial explosion: 2-scenario coin toss at q=26 → n^q = 2^26 = 67,108,864 β values; a single 10-scenario spectrum at q=n=10 → 10^10 = ten billion permutations; multiple spectrums explode it further — computer speed and raw memory are vital resources.
- [formula/validation] Shortcut 1 — random sampling: Eq 12.10 minimum sample size = (s/x)² · p · (1−p), where s = number of sigmas (standard-deviation confidence for error level x), x = error level, p = probability of the null hypothesis; β is genuinely binomial (barrier hit or not); p is "circularly annoying" — any deviation from p=.5 gives a smaller required sample, so set p=.5 for conservatism.

### p.425 (actionable)
- [table/validation] Required sample sizes at x=.001, p=.5: 2 sigma → 1,000,000; 3 sigma → 2,250,000; 5 sigma → 6,250,000; sample size is INDEPENDENT of population size (same for a population of 1,000 or 10,000,000).
- [rule/validation] Sampling does not replace increasing q: use 12.10 to get the minimum sample size AT EACH q; keep increasing q because the binomial distribution differs at each q and the answer keeps rising toward the asymptote.
- [warning/validation] RNG requirement: the minimum random samples are large, so the generator must not cycle soon (distortion) and must be isotropically distributed; the author is "partial to the Mersenne Twister" (Matsumoto & Nishimura, ACM TOMS 8:1, 1998); results are accurate only to the extent of the randomness provided.

### p.426 (actionable)
- [process/validation] Sampling activation rule: invoke the shortcut only when n^q at a given q exceeds the required sample size — run ALL permutations while cheap (q=1: 10; q=2: 100); for the 10-scenario case, begin sampling when 10^7 = 10,000,000 > 6,250,000, i.e., at q=7.
- [table/portfolio] Real-world worked case — single 10-scenario spectrum (outcome;probability): −1889;0.015625, −1430.42;0.046875, −1295;0.015625, −750;0.0625, −450;0.125, 0;0.203125, 390;0.078125, 800;0.328125, 1150;0.0625, 1830;0.046875; f = .45; ruin defined as 60% of initial equity left (b=.6); q=n pass = 10^10 permutations.
- [example/risk] Exact brute-force result: RR(.6, 10) = .1906955154 at f=.45.

### p.427 (actionable)
- [table/risk] Sampled iteration (s=5, x=.001 → 6,250,000 samples per q, a tiny fraction of full enumeration): q1 .015873, q2 .047367, q3 .07433, q4 .097756, q5 .118505, q6 .136475, q7 .150909, q8 .16485, q9 .178581, q10 .191146, q11 .202753, q12 .209487, q13 .21666, q14 .220812, q15 .244053, q16 .241152, q17 .257894, q18 .269569, q19 .276066, q20 → 1.
- [warning/validation] Two artifacts to expect: q=20's RR=1.0 is merely a long-data-type OVERFLOW in Java, not a real value (still far from the asymptote); floating-point round-off even at q=1 (.015873 vs exact .015625). Sampling was run by extending the earlier Java class — listing "MaxTWR4VARWithProbs" begins (spans pp.404–408).

### p.428 (actionable)
- [process/validation] Code (cont.): MaxTWR4VARWithProbs extends MaxTWR4VAR; overridden getinputdata() also builds probs[][]; overridden convertStringArrayToDouble parses each cell as semicolon-delimited "outcome;probability" pairs.

### p.429 (actionable)
- [process/validation] Code (cont.): overridden B() adds probability accumulation — probThisB = Π probsarray[i] along each permutation; passed += β·probThisB when β > 0; sumOfProbs += probThisB.

### p.430 (actionable)
- [process/validation] Code (cont.): overridden nPq_i() also fills probsarray (single market system: probs[x][0]); control() sets sigmas = 5.0, errorsize = .001, samplesize = (sigmas/errorsize)² × .25; runs ALL permutations when the count < samplesize, else samples randomly.

### p.431 (actionable)
- [process/validation] Code (cont.): sampling loop re-seeds a MersenneTwisterFast from java.util.Random.nextLong(), draws pn = nextDouble() × nopermutations, and prints result = 1 − passed/sumOfProbs; this class works only with ONE market system; input file format: f on line 2, then one "outcome;probability" per line — the real-world example file is shown with .45 and the 10 outcome;probability rows.
- [principle/validation] The random-sample technique gets the early RX-vs-q values up and running with very good estimates in short order.

### p.432 (actionable)
- [formula/risk] Shortcut 2 — asymptote extrapolation: RX lines from Eqs 12.05/12.05a/12.05b possess a horizontal asymptote of the form Eq 12.11: RX′(b,q) = asymptote − variableA · EXP(−variableB · q); use as a surrogate when q becomes computationally expensive; find the three parameters (asymptote, variableA, variableB) by ANY mathematical minimization of the squared differences between observed RX(b,q) points and 12.11 values (Powell's method, Downhill Simplex, even the GA — though inefficient for this); ref: Numerical Recipes.
- [example/risk] Two-to-one coin-toss fit (Microsoft Excel Solver): asymptote 0.48406, variableA 0.37418, variableB 0.137892.

### p.433 (actionable)
- [table/risk] Observed (12.05) vs calculated (12.11) for plays 2–26: e.g., play 2 .25/.200066, play 5 .3125/.296278, play 10 .389648/.389822, play 19 .459791/.456817, play 26 .482092/.473683 — the fitted line superimposed on Figure 12.1 becomes Figure 12.2. (Prose cites "Table 4.2" — apparent editorial error; the source table is on book p.386.)
- [example/risk] With fitted parameters: q=300 → RR(.6) = .484059843; q=4000 → nearly identical — the horizontal asymptote is confirmed in this vicinity; because the 12.11 line is smooth, Eq 12.09 reliably determines the asymptote.

### p.434 (actionable)
- [figure/risk] Figure 12.2 — RR(.6) observed and calculated for the 2:1 coin toss at f=.25 (book p.411).
- [example/risk] Real-world 10-scenario fit from 10 data points (q=1…19, 6,250,000 samples per q beyond q=6): asymptote = 0.397758, exponent (= variableB) = 0.057114, coefficient (= variableA) = 0.371217; the data points plus fitted Eq 12.11 appear as Figures 12.3/12.4.
- [rule/risk] Fitting rule for DRAWDOWN: do NOT fit the asymptote — ASSIGN it the value 1.0 and fit only variableA and variableB (in the long run the probability of touching any drawdown is 1).

### p.435 (actionable)
- [figure/risk] Figure 12.3 — RR(.6) for the real-world 10-scenario example at f=.45 (book p.412).
- [figure/risk] Figure 12.4 — Figure 12.3 redrawn with a larger field of view, compressing the graphic to reveal the horizontal asymptote (book p.412).
- [formula/risk] Eq 12.12: lim_{q→∞} RD(b,q) = 1.0 — in the long-run sense the probability of hitting a drawdown of ANY given magnitude b approaches certainty as you continue to trade.

### p.436 (actionable)
- [principle/risk] Why 12.12 is not damning: since RR(.6) ≈ .398 but RD(99%) → 1, so many periods must transpire that the account has GROWN so much that a 99% drawdown still leaves 60% of initial capital; usable knowledge: 12.05b gives the drawdown probability for a given q — e.g., over the next quarter.
- [formula/portfolio] Horizon calculation: T = log_G(target) (Eq 5.07b reused; G = geometric mean HPR of the allocation set used in 12.05b); example: target TWR 1.5 (50% return), geomean 1.1 → T = 4.254164 periods → require RD(b, 4.254164) below the threshold probability; using 12.05 with T from 5.07b generalizes Feller's classical ruin to: (1) a lower barrier not simply zero; (2) multiple scenarios beyond the binomial gambling case; (3) multiple spectrums with simultaneous outcomes and complicated joint probabilities; (4) geometric growth rather than constant-unit wins/losses.

### p.437 (actionable)
- [process/portfolio] Allocation procedure: determine T either as a real horizon (next quarter/year) or back it out as the expected number of plays to reach a target TWR; then find the allocation growth-optimal within an acceptable RD(b) over that period.
- [principle/portfolio] Landscape interpretation of the new model: the leverage-space terrain is pock-marked with holes — regions where the probability of an unacceptable drawdown violates the utility preference — and cannot be resided in; seek the highest point whose surface has not been removed by this analysis; footnote: the f1=0…fn=0 corner is never pock-marked out and its safety is assured without analysis, but it is a POOR surrogate for this analysis (you pay the far-left growth consequences).

### p.438 (actionable)
- [principle/risk] Postscript (Ralph Vince): in the long run the probability of hitting a drawdown of any given magnitude approaches certainty as q increases — "If you can only die by being struck by lightning, eventually, you will die by being struck by lightning"; trading flirts with disaster, so usually the best thing to do in life is nothing at all — also the hardest; risk awareness is enlightenment, not a curse, enabling deliberate selection of the risks worth taking.

### p.439 (actionable)
- [analysis/portfolio] Blank leaf (running header "416" only) after the Postscript — no content.

### p.440 (actionable)
- [analysis/portfolio] Index page (book p.417), A–C entries only (Active equity, Anti-trending, Arc sine laws, Bernoulli/Binomial, BFGS, Capital market lines, Chi-square, Constant contract trading, Continuous dominance, DFP, Dilution, Dispersion measures, Distributions) — no actionable content beyond cross-reference confirmations of this chunk's topics.

### p.441 (actionable)
- [analysis/portfolio] Index page (book p.418), D–G entries (Drawdown management 359–363 / optimality 361 / risk of 389–414, Dynamic fractional f 325, Dynamic hedging 335–340, E–V theory, Efficient frontier, EACG, f shift 342–343, Genetic algorithm 317–321, GRR 354–355) — cross-references only.

### p.442 (actionable)
- [analysis/portfolio] Index page (book p.419), G–M entries (Gradient trading 345–351, Inflection 355–358, Kelly, Leverage Space Model 287–322/376, Margin constraint 341–342, Markowitz, Mersenne Twister 402, Monte Carlo simulation 380) — cross-references only.

### p.443 (actionable)
- [analysis/portfolio] Index page (book p.420), M–O entries (Mean variance portfolios geometry 261–286, Mersenne Twister 402, Optimal f characteristics, Pyramiding 371, Portfolio insurance 335–340, Reallocation 333–335, Risk of ruin 378–414 with Java code 392–395) — cross-references only.

### p.444 (actionable)
- [analysis/portfolio] Index page (book p.421), P–R entries (Powell's minimization 409, Probability distributions, Pythagorean Theorem, Random walks, Reallocation, Risk of ruin 378–414, Runs test) — cross-references only.

### p.445 (actionable)
- [analysis/portfolio] Index page (book p.422), S–Z entries (Skewness, Stable Paretian, Student's t, Threshold to geometric 177–180, Turtles 372, Utility preference curve 222–226, Variance, Ziemba) — cross-references only; end of the paginated range.

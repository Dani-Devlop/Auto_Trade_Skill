# chunk_2 pages 197-393

## Coverage
- actionable: 162 pages (197-219, 222-236, 238-245, 248-271, 276-288, 290-304, 308-325, 330-344, 346-354, 356-377)
- skipped: 35 pages (220 exercises+refs; 221 no text layer; 237 exercises+refs; 246-247 exercises then refs; 272-273 refs/no-text; 274 part divider; 275 no text layer; 289 refs; 305-306 exercises+refs/refs; 307 no text layer; 326-327 exercises+refs/refs; 328 part divider; 329 no text layer; 345 no text layer; 355 exercises+refs; 378-379 refs; 380-393 book index)

## Distilled notes

### p.197 (actionable)
- [principle/analysis] Calibrating profit-taking/stop-loss exit parameters by historical simulation breeds backtest overfitting — the rule clings to specific in-sample observations; the chapter instead derives optimal trading-rule parameters from the fitted stochastic process over the whole sample, not one path.
- [definition/exit] Scope is the exit-corridor problem: the position already exists and must be exited optimally (execution-trader dilemma), distinct from choosing entry/exit thresholds for initiating bets (Bertram 2009).
- [definition/entry] MtM PnL of opportunity i after t transactions: pi_i,t = mi(P_i,t − P_i,0); exit fires when pi >= pibar (profit-taking) or pi <= pi_ (stop-loss) — the horizontal barriers of meta-labeling; only one can trigger since pibar > pi_.

### p.198 (actionable)
- [definition/entry] Trading rule R := {pi_, pibar}; brute-force calibration = mesh Omega of rules, backtest each, pick R* = argmax SRR where SRR = E[pi_i,Ti|R]/sigma[pi_i,Ti|R] (Sharpe over I bets).
- [definition/validation] Overfit trading rule (Def 2): the IS-optimal R* is overfit if its OOS Sharpe over bets j is below the median OOS Sharpe across alternative rules in Omega — same construction as PBO (ch 11).
- [exception/risk] Overfitting is hardest to avoid when free variables target specific observations or Omega is large; with serially dependent delta-pi, overfit rules go negative OOS.

### p.199 (actionable)
- [setup/analysis] Discrete O-U price process: P_i,t = (1−phi)E0[P_i,Ti] + phi*P_i,t−1 + sigma*eps_i,t, eps IID N(0,1); phi sets convergence speed from seed P_i,0 toward forecast E0[P_i,Ti]; per-unit PnL follows eq (13.3).
- [condition/validation] PnL process is Gaussian (eq 13.4) and stationary iff phi ∈ (−1,1); the chapter's goal: compute optimal (pi_, pibar) directly from {sigma, phi, P_i,0, E0[P_i,Ti]} so no backtest — hence no overfitting — is needed.

### p.200 (actionable)
- [process/operations] OTR algorithm Step 1: linearize to P_i,t = E0[P] + phi(P_i,t−1 − E0[P]) + xi_t; stack opportunities into X, Y, Z and estimate phi_hat = cov[Y,X]/cov[X,X], xi_hat = Y − Z − phi_hat*X, sigma_hat = sqrt(cov[xi_hat,xi_hat]).
- [parameter/entry] Step 2: build a Cartesian mesh of (pi_, pibar) pairs, e.g. SL in {0.5σ..10σ} x PT in {0.5σ..10σ} → 20x20 alternative trading rules.

### p.201 (actionable)
- [process/operations] Steps 3-5: simulate 100k O-U paths from (sigma_hat, phi_hat) with observed seeds and a max holding period (100) acting as vertical bar; run every mesh node, record per-node Sharpe; use for 5a) optimal (pi_,pibar), 5b) optimal stop-loss given a profit target, 5c) optimal profit-taking given an imposed stop-loss.
- [formula/analysis] O-U half-life tau = log[2]/(−log[phi]) for phi ∈ (0,1); invert to phi = 2^(−1/tau).
- [figure/operations] Snippets 13.1-13.2 (p.202-203): main/batch — phi = 2^(−1/hl); loop over (PT, SL) pairs runs 1E5 Gaussian paths, exits at PT/SL/maxHP, stores mean, std, mean/std per node; Pi,0 fixed at 0 because only distance (P_t−1 − E0[P]) drives convergence; parallelizable like the triple-barrier method.

### p.202 (actionable)
- [rule/operations] batch() mechanics: exit price captured at first of three barriers touched; after all iterations the node's Sharpe is reported back to main; results form a 20x20 Sharpe mesh per (forecast, half-life) pair.

### p.203 (actionable)
- [table/analysis] Table 13.1 (p.203): simulation grid — forecast {−10,−5,0,5,10} x half-life {5,10,25,50,100}, sigma=1, maxHP=100 (25 heat-maps, book mislabels them 16.x); non-annualized Sharpe plotted as grayscale heat-map over (PT, SL), mi=1 so sizing just rescales, transaction costs omitted to keep symmetry visible.

### p.204 (actionable)
- [analysis/entry] Zero long-run equilibrium = market-maker business (price deviations self-correct): small tau → small phi, most (SL,PT) pairs give ~zero performance.
- [figure/analysis] Fig 13.1 (p.204): {0,5,1} heat-map — optimum confined to small profit-taking with large stop-losses.

### p.205 (actionable)
- [figure/analysis] Fig 13.2 (p.205): {0,10,1} — raising tau spreads best/worst regions while Sharpe falls (phi=2^(−1/tau) grows toward random walk).
- [rule/exit] Market-maker optimal rule: hold inventory until a small profit emerges even against 5-7x unrealized losses; worst rule = short stop-loss + large profit-taking (asymmetric payoff dilemma, Easley 2011); symmetric diagonal pairs ≈ neutral — keep in mind when triple-barrier labeling; Sharpe reaches ~3.2.

### p.206 (actionable)
- [figure/analysis] Figs 13.3-13.5 (p.206-207): forecast 0 at HL 25/50/100 — high/low performance regions keep spreading and Sharpe shrinks (≈0.4 → 0.1 scales); as phi→1 no recognizable optimum remains.
- [principle/risk] Calibrating a rule on a random walk via historical simulation always "finds" a fluke winner = backtest overfitting; synthetic-data backtesting exposes the absence of any real pattern.

### p.207 (actionable)
- [figure/analysis] Fig 13.5 (p.207): {0,100,1} — near-flat mesh, Sharpe scale ±0.1; OTR unidentifiable.
- [analysis/exit] Positive long-run equilibrium = position-taker business (hedge fund/asset manager): money is expected, so optimal profit-taking is higher.

### p.208 (actionable)
- [figure/analysis] Figs 13.6-13.7 (p.208): {5,5,1} optimum ≈ PT 6 with SL 4-10 (rectangular region, Sharpe ≈ 12, best of all runs); {5,10,1} shifts to PT ≈ 5 with SL 7-10, Sharpe ≈ 9.
- [analysis/exit] Larger half-life narrows optimal PT range toward a square then semi-circle — the rectangle of best performance morphs as phi grows.

### p.209 (actionable)
- [figure/analysis] Fig 13.8 (p.209): {5,25,1} — optimal PT ≈ 3 with SL 9-10, semi-circle shape, Sharpe ≈ 2.7.
- [analysis/risk] HL 50 → Sharpe 0.8; HL 100 → 0.32: with positive forecast there is no mirrored worst-region; same decay pattern repeats for forecast 10 (Figs 13.11-13.15).

### p.210 (actionable)
- [figure/analysis] Figs 13.9-13.10 (p.210): {5,50,1} Sharpe ≈ 0.8 and {5,100,1} ≈ 0.35 — flattening toward random walk.
- [figure/analysis] Fig 13.11 (p.211): {10,5,1} — larger forecast lifts attainable Sharpe to ~20 in the small-PT/large-SL corner.

### p.211 (actionable)
- [figure/analysis] Figs 13.11-13.12 (p.211): forecast 10 at HL 5 → Sharpe ≈ 20; HL 10 → ≈ 18; region still tight around small PT.

### p.212 (actionable)
- [figure/analysis] Figs 13.13-13.14 (p.212): {10,25,1} Sharpe ≈ 8; {10,50,1} ≈ 1.8 — monotone decay with half-life.

### p.213 (actionable)
- [figure/analysis] Figs 13.15-13.16 (p.213): {10,100,1} Sharpe ≈ 0.6; {−5,5,1} opens the negative long-run equilibrium case.
- [analysis/exit] Negative equilibrium: no rational trader bets expecting loss, but a legacy losing position still needs a stop-out rule that minimizes losses.

### p.214 (actionable)
- [figure/analysis] Fig 13.17 (p.214): {−5,10,1} — worst region spreads, Sharpe ≈ −9; proximity to random walk now works in the holder's favor.
- [analysis/exit] Fig 13.16 {−5,5,1} is the rotated photographic negative of Fig 13.6: profits become losses; worst region (Sharpe ≈ −12) sits at PT 4-10 with SL ≈ 6 — gambler's loss is the house's gain.

### p.215 (actionable)
- [figure/analysis] Figs 13.18-13.19 (p.215): {−5,25,1} and {−5,50,1} — negative-Sharpe pockets shrink toward 0 (−2.5 → −0.8 scales); optimizing becomes less dangerous but also less meaningful.

### p.216 (actionable)
- [figure/analysis] Figs 13.20-13.21 (p.216): {−5,100,1} near-zero mesh; {−10,5,1} Sharpe down to −20 zone — forecast magnitude scales the extreme region.

### p.217 (actionable)
- [figure/analysis] Figs 13.22-13.23 (p.217): {−10,10,1} and {−10,25,1} — worst-region intensity decays (−18 → −8 color scales) as half-life lengthens.

### p.218 (actionable)
- [figure/analysis] Figs 13.24-13.25 (p.218): {−10,50,1} and {−10,100,1} — nearly flat meshes; OTR again unidentifiable near the random walk.

### p.219 (actionable)
- [principle/analysis] Conclusion: the OTR is derived from the characteristics of the O-U process, not from a historical simulation, so it cannot overfit to one path; approach generalizes to other processes.
- [quote/analysis] OTR conjecture: "unique optimal trading rule — a profit-taking/stop-loss combination maximizing the rule's Sharpe ratio"; derivable numerically in seconds, so assume it true: worst case the rule is suboptimal but almost surely beats an overfit one.
- [checklist/operations] Exercises 13.1-13.2: sanity-check client exit levels against O-U parameters; fit E-mini dollar bars to O-U, produce PT/SL Sharpe heat-map, extract the OTR.

### p.220 (skipped: exercises 13.3-13.6 + chapter references)
### p.221 (skipped: no text layer)

### p.222 (actionable)
- [definition/analysis] Ch 14 Backtest Statistics: three paradigms recap — historical simulations (walk-forward, ch 11-12), scenario simulations (CV/CPCV, ch 12), synthetic data (ch 13); results must be reported in statistics investors can compare (some in GIPS), plus ML-specific metrics.

### p.223 (actionable)
- [checklist/analysis] General characteristics: time range (long enough to span many regimes), average AUM, capacity (highest AUM still delivering target risk-adjusted performance; needs a minimum AUM for sizing and diversification; performance decays beyond via costs/turnover), leverage (avg dollar position / avg AUM), max dollar position size (prefer near average AUM — no outlier reliance), ratio of longs (≈0.5 for market-neutral, else bias or short unrepresentative sample), frequency of bets.
- [definition/entry] A bet = uninterrupted same-side position sequence; ends at flatten or flip; #bets < #trades, so trade counts overestimate independent opportunities.

### p.224 (actionable)
- [definition/analysis] Average holding period (short holding caps capacity) and annualized turnover (dollar traded per year / avg AUM — can be high with few bets via constant tuning or max-long/max-short flips); correlation to underlying: significantly ± correlated returns mean the strategy is just (short-)holding the universe, adding little value.
- [figure/operations] Snippet 14.1 (p.224): derive bet timestamps from target-position series — flatten events plus sign flips, last bet appended.
- [figure/operations] Snippet 14.2 (p.224): getHoldingPeriod — avg entry-time pairing algorithm, weighted by position size, returns average holding period in days.

### p.225 (actionable)
- [checklist/analysis] Performance stats: PnL (incl. terminal liquidation costs), PnL from long positions (bias check for market-neutral), annualized rate of return, hit ratio, average return from hits, average return from misses.
- [formula/analysis] GIPS TWRR: r_i,t = pi_i,t/K_i,t where pi_i,t is MtM PnL incl. accrued interest/dividends; K_i,t funds ramp-up via max{0,·} term; inflows booked at day start, outflows at day end; external cash flows exclude dividend/interest income.

### p.226 (actionable)
- [formula/analysis] Sub-period returns link geometrically: phi_i,T = prod_t(1 + r_i,t) = value of one dollar over the portfolio's life; annualized return R_i = phi_i,T^(1/y_i) − 1 over y_i elapsed years; notation covers clean/dirty prices, holdings theta, average transacted prices.

### p.227 (actionable)
- [formula/risk] Returns concentration (HHI-inspired): split bet returns into r+ (≥0) and r− (<0) with weights w±_t = r_t/Σr_t; h± = Σw²_t normalized to [0,1] — h=0 uniform returns, h=1 one bet carries everything; Jensen bounds E[r+]² ≤ E[(r+)²] ≤ E[r+]²·||r+||; same construct for bets-per-month h[t].
- [checklist/analysis] Ideal strategy profile: high Sharpe, many bets/year, high hit ratio (low ||r−||), low h+ (no right fat tail), low h− (no left fat tail), low h[t] (bets not concentrated in time).

### p.228 (actionable)
- [figure/operations] Snippet 14.3 (p.228): getHHI on positive bet returns, negative bet returns, and bets/month (TimeGrouper counts); NaN for ≤2 observations.
- [definition/risk] Drawdown = max loss between consecutive high-watermarks; time under water = time elapsed until PnL exceeds the previous max; Snippet 14.4 computes both series from returns or dollar PnL.

### p.229 (actionable)
- [figure/risk] Fig 14.1 (p.229): example drawdown and time-under-water trajectories.
- [checklist/risk] Runs statistics to report: HHI on positive returns, HHI on negative returns, HHI on time between bets, 95th-percentile DD, 95th-percentile TuW.
- [checklist/money] Implementation-shortfall stats: broker fees per turnover (incl. exchange fees), average slippage per turnover (fill vs mid at order dispatch), dollar performance per turnover (how much costlier execution can get before break-even).

### p.230 (actionable)
- [definition/money] Return on execution costs = dollar performance / total execution costs; must be a large multiple so the strategy survives worse-than-expected execution.
- [formula/analysis] Sharpe ratio SR = mu/sigma on IID Gaussian excess returns; since mu, sigma are estimated, true SR is unknowable — SR calculations carry substantial estimation error.

### p.231 (actionable)
- [formula/validation] PSR[SR_hat, SR*] = Z[(SR_hat − SR*)·sqrt(T−1) / sqrt(1 − gamma3·SR_hat + ((gamma4−1)/4)·SR_hat²)] — probability the true SR exceeds benchmark SR*; rises with non-annualized SR_hat, longer track T, positive skew gamma3; falls with kurtosis gamma4 (=3 Gaussian).
- [figure/analysis] Fig 14.2 (p.231): PSR vs skew and sample length for SR_hat=1.5, SR*=1.0, gamma4=3 — skew/length inflation visible; default benchmark SR*=0 (no skill).

### p.232 (actionable)
- [formula/validation] DSR = PSR with SR* = sqrt(V[{SR_hat_n}])·((1−gamma)·Z⁻¹[1−1/N] + gamma·Z⁻¹[1−e⁻¹]), gamma = Euler-Mascheroni, N independent trials: the expected maximum SR under H0: SR=0; SR* climbs quickly with N and cross-trial variance.
- [quote/analysis] Third law of backtesting (Snippet 14.5): "Every backtest result must be reported in conjunction with all the trials involved" — absent trial counts, false-discovery probability is unassessable; most finance discoveries are false because this is violated.

### p.233 (actionable)
- [figure/analysis] Fig 14.3 (p.232): SR* surface as a function of trials' SR variance and N.
- [checklist/analysis] Efficiency statistics: annualized SR = SR·sqrt(a) assuming IID returns; information ratio = annualized avg excess return / tracking error; PSR and DSR should exceed 0.95 at the 5% significance level, on absolute or relative returns.

### p.234 (actionable)
- [definition/validation] Meta-labeling classification scores: accuracy = (TP+TN)/(TP+TN+FP+FN), precision = TP/(TP+FP), recall = TP/(TP+FN); F1 = 2·precision·recall/(precision+recall) — needed because an all-negative classifier scores high accuracy with recall 0 when label 0 dominates.
- [exception/validation] Degenerate all-positive case: predicting every case 1 gives TN=FN=0, accuracy=precision, recall=1, F1 ≥ accuracy — still non-discriminative; fix by flipping class definitions so negatives dominate, then score with F1.
- [definition/validation] Negative log-loss differs from accuracy by scoring the probability attached to predictions, not just correctness (ch 9).

### p.235 (actionable)
- [table/validation] Table 14.1 (p.235): four degenerate binary cases — observed all 1s (precision=1, accuracy=recall), observed all 0s (precision=0, recall/F1 NaN), predicted all 1s (recall=1, accuracy=precision), predicted all 0s (recall=0, precision/F1 NaN); sklearn sets F1=0 with UndefinedMetricWarning.
- [formula/validation] Closed forms: all-observed-1s → F1 = 2·recall/(1+recall) ≥ recall; all-predicted-1s → F1 = 2·precision/(1+precision) ≥ precision.
- [process/analysis] PnL attribution decomposes performance across non-orthogonal risk classes (duration, credit, liquidity, sector, currency, sovereign, issuer) — attributed PnLs won't sum to total, but Sharpe/IR per class is computable (Barra-style multi-factor).

### p.236 (actionable)
- [process/analysis] Attribution recipe: partition the universe into disjoint categories per risk class; build one index per category with re-scaled portfolio weights (step 2) and again with re-scaled universe weights (step 3); category excess return = portfolio-weighted return − universe-weighted return; then compute the chapter's statistics per index.
- [checklist/analysis] Exercises flag: high turnover + high leverage + many bets + short holding + low return-on-execution-costs + high Sharpe ⇒ likely tiny capacity (HFT-like); DSR exercise assumes 100 trials with trials' SR variance 0.5.

### p.237 (skipped: exercises 14.4-14.7 + references/bibliography)

### p.238 (actionable)
- [setup/analysis] Ch 15 models strategies as binomial bets: profit pi with probability p, loss −pi with 1−p; p is the precision of a binary classifier (TP rewarded, FP punished, passes pay nothing); every strategy has at least an implicit stop-loss (margin call or pain threshold).

### p.239 (actionable)
- [formula/sizing] Symmetric payouts: E[Xi] = pi(2p−1), V[Xi] = 4pi²p(1−p); annualized Sharpe theta[p,n] = (2p−1)/sqrt(p(1−p)) · sqrt(n) = sqrt(n) × t-value of p under H0: p=1/2; payout pi cancels.
- [principle/sizing] Even p barely above 0.5 gives high Sharpe for large n — the economic basis of HFT; Sharpe is a function of precision, not accuracy, since passes are neither rewarded nor punished; p=.55 → coefficient 0.1005, needs 396 bets/year for Sharpe 2.
- [figure/analysis] Fig 15.1 (p.239): Sharpe vs precision for n = 0,25,50,75,100.

### p.240 (actionable)
- [figure/operations] Snippet 15.1 (p.240): Monte Carlo check of p=.55 symmetric betting — empirical mean/std ratio.
- [formula/sizing] Invert for required precision: p = ½(1 + sqrt(1 − n/(theta²+n))); explicit precision-vs-frequency trade-off: weekly n=52 needs p=0.6336 for Sharpe 2.

### p.241 (actionable)
- [formula/sizing] Asymmetric payouts: theta[p,n,pi−,pi+] = ((pi+−pi−)p + pi−)·sqrt(n) / ((pi+−pi−)·sqrt(p(1−p))); collapses to the symmetric case at pi−=−pi+; example n=260, pi−=−.01, pi+=.005, p=.7 → theta=1.173.
- [formula/sizing] Implied precision solves the quadratic p = (−b + sqrt(b²−4ac))/(2a) with a=(n+theta²)(pi+−pi−)², b=[2n·pi− − theta²(pi+−pi−)](pi+−pi−), c=n·pi−².
- [figure/operations] Snippet 15.2 (p.241): SymPy symbolic verification of the moments algebra.

### p.242 (actionable)
- [figure/analysis] Fig 15.2 (p.242): implied precision heat-map vs n and pi− (pi+=0.1, theta*=1.5) — more negative stop-loss or fewer bets demand higher precision.
- [figure/operations] Snippet 15.3 (p.241-242): binHR(sl, pt, freq, tSR) returns the minimum precision to hit a target Sharpe.
- [principle/risk] A tiny precision gain (p .70→.72) lifts Sharpe 1.173→2 at n=260 — and conversely a tiny slippage destroys it: the strategy is intrinsically fragile even if holdings are not.

### p.243 (actionable)
- [figure/operations] Snippet 15.4 (p.242-243): binFreq(sl, pt, p, tSR) — implied bets/year; the radical equation can yield extraneous solutions, so verify by recomputing binSR; Fig 15.3 plots implied frequency vs p and pi−.
- [formula/sizing] Implied frequency: freq = (tSR·(pt−sl))²·p(1−p) / ((pt−sl)·p + sl)².

### p.244 (actionable)
- [definition/risk] Strategy risk ≠ portfolio risk: it is P[p < p_theta*], the probability the strategy fails to reach target Sharpe theta* (CIO question), whereas portfolio risk (CRO reports) says nothing about it; with the running example p_theta*=2/3, so p slipping 0.70→0.67 wipes all profits.
- [process/risk] Failure-probability algorithm: estimate pi− = E[pi|pi≤0], pi+ = E[pi|pi>0] (or EF3M two-Gaussian mixture), n = T/y; bootstrap ⌊n·k⌋-sized resamples (k = investor assessment horizon, e.g. 2y), fit KDE f[p] on bootstrap precisions, then P[p<p_theta*] = ∫_{−∞}^{p_theta*} f[p]dp; for large k, f[p] ≈ N[pbar, pbar(1−pbar)].

### p.245 (actionable)
- [figure/operations] Snippet 15.5 (p.245): mixGaussians + probFailure — rPos/rNeg means, observed p, binHR threshold, risk = normal CDF (bootstrap approximation).
- [rule/risk] Discard strategies with P[p<p_theta*] > 0.05 as too risky even on low-volatility instruments; the developer must lower p_theta* to deploy.
- [analysis/validation] Versus PSR: strategy-risk analysis separates PM-controlled parameters {pi−, pi+, n} from market-determined p and investor-set theta*, so viability can be engineered rather than merely measured.

### p.246 (skipped: exercises 15.1-15.6)
### p.247 (skipped: chapter references)

### p.248 (actionable)
- [principle/sizing] Ch 16 HRP: fixes quadratic optimizers' (CLA's) three failures — instability, concentration, underperformance; needs no covariance inversion or positive-definiteness, works on ill-conditioned or even singular matrices; Monte Carlo shows lower OOS variance than CLA and traditional risk parity.
- [rule/money] Practical use: allocate capital across multiple ML strategies.

### p.249 (actionable)
- [analysis/money] Markowitz's efficient frontier (1952) + CLA: quadratic, inequality-constrained, exact solution in a known number of iterations, sidesteps KKT conditions; most practitioners still use generic QP solvers without those guarantees.
- [principle/risk] CLA instability: tiny forecast errors produce very different portfolios (Michaud); dropping return forecasts (risk parity) helps, but covariance inversion stays error-prone at high condition number.

### p.250 (actionable)
- [definition/risk] Markowitz's curse: condition number = |max/min eigenvalue| of the (diagonalizable) covariance; the more correlated the investments, the greater the need to diversify and the more unstable the inverse — diversification benefits get offset by estimation errors.
- [parameter/risk] Need ≥ ½N(N+1) IID observations for a non-singular NxN covariance — N=50 requires ≥5y of daily IID data, longer than correlation structures stay invariant; even naive 1/N beats mean-variance and risk-based optimization OOS (De Miguel 2009).
- [figure/risk] Fig 16.1 (p.250): sorted eigenvalue spectra (identity/correlated/ill-conditioned/singular) — visualization of Markowitz's curse.

### p.251 (actionable)
- [principle/money] A correlation matrix is a complete graph (50 nodes → 1225 edges) where every asset substitutes every other — no hierarchy, so weights rebalance in unintended ways (root cause of CLA instability); a tree has only N−1 edges and distributes weights top-down, matching how managers think (asset class → sector → security).
- [process/sizing] HRP's three stages: (1) tree clustering, (2) quasi-diagonalization, (3) recursive bisection — uses covariance information without inverting it.

### p.252 (actionable)
- [figure/money] Fig 16.2 (p.252): complete-graph vs tree-graph topology for the same 50 investments.
- [formula/sizing] Stage 1 distance: d_i,j = sqrt(½(1−rho_i,j)) ∈ [0,1] on return columns; builds the NxN distance matrix D.

### p.253 (actionable)
- [formula/sizing] d is a proper metric (non-negativity, coincidence, symmetry, sub-additivity — App 16.A.1); second metric d-tilde_i,j = Euclidean distance between columns of D (a distance of distances), a function of the whole correlation matrix; first cluster u[1] = argmin pair of d-tilde.
- [definition/analysis] Examples 16.1-16.3: rho {0.7, 0.2, −0.2} → distances {0.3873, 0.6325, 0.7746} → d-tilde {0.5659, 0.9747, 1.1225} → u[1]=(1,2).

### p.254 (actionable)
- [process/sizing] Linkage criterion joins an item to a cluster via the minimum distance (nearest point); update d-tilde by appending the item-cluster distances and dropping clustered rows/columns; recurse until one cluster holds all N items.
- [definition/analysis] Examples 16.4-16.6 (p.254): numeric update of {d-tilde} and final cluster u[2]=(3,4).

### p.255 (actionable)
- [figure/analysis] Fig 16.3 (p.255): dendrogram of the worked example — y-axis = merge distance.
- [figure/operations] Snippet 16.1 (p.255): scipy linkage on dist=((1−corr)/2)**.5 with 'single' linkage; linkage matrix is (N−1)x4: two constituents, their merge distance, and original-item count.

### p.256 (actionable)
- [process/sizing] Stage 2 quasi-diagonalization: recursively expand the clusters in the final linkage row preserving order → sorted item list that places similar assets together and dissimilar far apart, no change of basis (Snippet 16.2 getQuasiDiag).
- [process/sizing] Stage 3 recursive bisection init: item list L0={1..N}, unit weights w_n=1; stop when every subset is a singleton; inverse-variance allocation is optimal for a diagonal covariance.

### p.257 (actionable)
- [formula/sizing] Bisection step: split L_i with |L_i^(1)| = int[½|L_i|]; cluster variance V-tilde_i^(j) = w-tilde'·V·w-tilde with inverse-variance weights w-tilde = diag[V]⁻¹ / tr[diag[V]⁻¹]; split factor alpha = 1 − V-tilde^(1)/(V-tilde^(1)+V-tilde^(2)) ∈ [0,1]; rescale w by alpha (subset 1) and 1−alpha (subset 2).
- [rule/sizing] Guarantees 0 ≤ w_i ≤ 1 and Σw_i = 1 because weights only split top-down; user constraints can replace steps 3c-3e; step 3b uses quasi-diagonality bottom-up, 3c top-down.

### p.258 (actionable)
- [figure/operations] Snippet 16.3 (p.257): getRecBipart — iterative bisection loop, getClusterVar per half, alpha split of weights.
- [parameter/operations] Complexity: best case T(n) = O(log2 n), worst case O(n), both deterministic.

### p.259 (actionable)
- [figure/money] Figs 16.4-16.5 (p.258-259): heatmap of the synthetic 10-series correlation (5 uncorrelated + 5 partially correlated) and dendrogram — clustering correctly groups perturbations (9,2,10), (1,7), (3,6), (5,8); series 4 unmatched.
- [analysis/sizing] Numerical example (10000x10): CLA concentrates 92.66% on top-5 and zeroes 3 assets; HRP caps top-5 at 62.57%; similar volatility (sigma_HRP=0.4640 vs sigma_CLA=0.4486) — CLA discards half the universe for trivial risk reduction; condition number is only 150.9324, so the setting even favors CLA.

### p.260 (actionable)
- [figure/money] Fig 16.6 (p.260): clustered (quasi-diagonalized) covariance — largest values along diagonal, no PCA-style basis change.
- [table/money] Table 16.1 (p.260): CLA vs HRP vs IVP weights — CLA is exposed to idiosyncratic shocks (concentration), IVP ignores correlation structure (systemic shocks), HRP diversifies across and within clusters, resilient to both.

### p.261 (actionable)
- [analysis/operations] Monte Carlo OOS design: 10 Gaussian series, 520 obs (2y daily), look-back 260, re-estimated/rebalanced every 22 obs, 10,000 runs, random common and idiosyncratic shocks.
- [parameter/money] Results: OOS variances sigma²_CLA=0.1157, sigma²_IVP=0.0928, sigma²_HRP=0.0671 — CLA's variance is 72.47% greater than HRP's despite min-variance being its objective (≈31.3% Sharpe improvement from HRP); IVP 38.24% greater; variance reduction matters most for leveraged risk-parity funds.

### p.262 (actionable)
- [figure/money] Fig 16.7 (a,b) (p.262): allocation time series — IVP responds to an idiosyncratic shock by spreading exposure to all other assets; HRP shifts it to a correlated, unaffected asset, and under common shocks rotates into uncorrelated lower-variance assets.

### p.263 (actionable)
- [figure/money] Fig 16.7(c) (p.263): CLA allocations react erratically to shocks — including rebalancing costs, CLA's performance would be very negative.
- [analysis/money] HRP's OOS edge grows with universe size, more shocks, stronger correlation, and rebalancing costs; at its core HRP is a robust way to avoid matrix inversions — extendable to return views, Ledoit-Wolf shrinkage, Black-Litterman views, and to replacing unstable econometrics (VAR, VECM).

### p.264 (actionable)
- [figure/analysis] Fig 16.8 (p.264): 2.1M-entry fixed-income correlation matrix before/after clustering — small-data techniques (factor models, regression, econometrics) miss the hierarchical structure of financial big data; PCA on such universes suffers CLA's drawbacks.

### p.265 (actionable)
- [quote/money] Kolanovic et al. (JPM 2017): "HRP delivers superior risk-adjusted returns", matches volatility targets better than MV portfolios, more uncorrelated exposures, less extreme weights; Raffinot (2017): hierarchical-clustering portfolios are "robust, truly diversified" with statistically better risk-adjusted performance.
- [principle/money] Conclusion: exact analytical solutions can underperform approximate ML solutions; HRP recovers weight stability, fully uses covariance information, is intuitive by construction, and converges in logarithmic (best) or linear (worst) time.

### p.266 (actionable)
- [rule/money] Beyond portfolio construction: capital allocation across PMs, allocation across algorithmic strategies, bagging/boosting of ML signals, combining random-forest forecasts, replacing unstable VAR/VECM — any decision under near-singular covariance; leveraged risk-parity funds ($500B+ AUM industry) benefit most from stability.

### p.267 (actionable)
- [formula/sizing] Appendix 16.A.1: d[x,y] = sqrt(½(1−rho[x,y])) is a true metric — it is a linear multiple of the Euclidean distance between z-standardized vectors; sqrt(1−|rho|) descends to a metric on the Z/2Z quotient.
- [formula/sizing] Appendix 16.A.2: for diagonal V the min-variance solution is omega_n = (1/V_n,n)/Σ_i(1/V_i,i) — justifying stage 3's inverse-variance split; N=2 case gives omega_1 = V_2,2/(V_1,1+V_2,2).

### p.268 (actionable)
- [figure/operations] Snippet 16.4 (p.267-268): full HRP implementation — getIVP, getClusterVar, getQuasiDiag, getRecBipart, correlDist, plotCorrMatrix; generateData builds size0 uncorrelated plus size1 correlated series.

### p.269 (actionable)
- [figure/operations] Snippet 16.4 main (p.269): generate (nObs=10000, size0=5, size1=5, sigma1=.25) → cov/corr → correlDist → linkage('single') → getQuasiDiag → getRecBipart HRP weights, with correlation heat-maps saved.

### p.270 (actionable)
- [figure/operations] Snippet 16.5 (p.270-271): hrpMC — Monte Carlo of getIVP vs getHRP vs getCLA with two common and two idiosyncratic shocks injected into generateData; 260-day look-back, monthly rebalance, callbacks per method.

### p.271 (actionable)
- [figure/operations] Snippet 16.5 (cont.): per-iteration OOS cumulative returns stored, then std/var reported with ratios vs getHRP.
- [checklist/money] Exercises: cluster N strategies' PnLs, then HRP/CLA/IVP on the clustered covariance; spectral re-scaling V-tilde = W·Lambda-tilde·W⁻¹ reveals which method suffers most; modify HRP for Σw=0 with |w|≤1; incorporate expected returns.

### p.272 (skipped: chapter references)
### p.273 (skipped: no text layer)
### p.274 (skipped: part divider, chapter TOC only)
### p.275 (skipped: no text layer)

### p.276 (actionable)
- [principle/entry] Ch 17 Structural breaks = regime transitions (e.g. mean-reversion → momentum); the losing side acts irrationally — holds, hopes, averages down, then stops out — so breaks offer some of the best risk/reward; build features measuring break likelihood.
- [definition/analysis] Two families of break tests: CUSUM tests (cumulative forecasting errors deviate significantly from white noise) and explosiveness tests (exponential growth/collapse inconsistent with random walk or stationarity, unsustainable long-run).

### p.277 (actionable)
- [formula/analysis] Brown-Durbin-Evans CUSUM: recursive least squares beta_t over expanding subsamples; standardized 1-step recursive residuals omega_hat_t = (y_t − beta_hat_{t−1}'x_t)/sqrt(f_t) with f_t = sigma_eps²(1 + x_t'(X_t'X_t)⁻¹x_t); statistic S_t = Σ_{j≤t} omega_hat_j / sigma_omega.
- [condition/validation] BDE null H0: beta_t = beta constant ⇒ S_t ~ N[0, t−k−1]; caveat: arbitrary starting point can make results inconsistent.

### p.278 (actionable)
- [formula/analysis] Chu-Stinchcombe-White on levels: drop regressors, H0: beta_t = 0 (no change); S_n,t = (y_t − y_n)·(sigma_hat_t·sqrt(t−n))⁻¹ ~ N[0,1] with sigma_hat_t² = (t−1)⁻¹Σ(Δy_i)²; time-dependent one-sided critical value c_alpha[n,t] = sqrt(b_alpha + log[t−n]) with b_0.05 = 4.6 (Monte Carlo).
- [rule/analysis] Reference level y_n is arbitrary — fix by computing S_n,t over backward-shifting windows and taking S_t = sup_{n∈[1,t]} S_n,t.

### p.279 (actionable)
- [definition/analysis] Explosiveness tests split single-bubble vs multiple-bubble; bubbles include sell-offs; bubble-burst-bubble cycles look stationary to single-bubble tests (Maddala-Kim, Breitung overviews).
- [formula/analysis] Chow-type DF: y_t = rho·y_{t−1} + eps; fit Δy_t = delta·y_{t−1}·D_t[tau*] + eps_t with post-break dummy; H0: delta=0 vs one-sided H1: delta>1; statistic DFC_tau* = delta_hat/sigma_hat_delta.

### p.280 (actionable)
- [formula/analysis] Unknown break date: Andrews' SDFC = sup_{tau*∈[tau0,1−tau0]} DFC_tau*; trim tau0 at both ends so both regimes are fitted with enough observations; flaw: assumes one break and that the bubble runs to sample end.
- [quote/analysis] SADF motivation (Phillips-Wu-Yu 2011): "standard unit root and cointegration tests are inappropriate tools for detecting bubble behavior" — periodically collapsing bubbles masquerade as stationary/autoregressive data; ADF spec Δy_t = alpha + beta·y_{t−1} + Σ_l gamma_l·Δy_{t−l} + eps, H0: beta ≤ 0 vs H1: beta > 0.

### p.281 (actionable)
- [figure/analysis] Fig 17.1 (p.280-281): ETF-trick-adjusted E-mini prices vs SADF — SADF spikes in bubble-like behavior and collapses at burst.
- [formula/analysis] SADF_t = sup_{t0∈[1,t−tau]} ADF_{t0,t} = sup of beta_hat/sigma_hat over backwards-expanding start points with right edge fixed at t; standard ADF is the special case tau = t−1; unlike SDFC it assumes no fixed number of regime switches or break dates.
- [principle/analysis] Run break tests on log prices: raw-price ADF implies returns variance must shrink as prices rise (heteroscedastic by construction); log spec Δlog[y_t] ∝ log[y_{t−1}] conditions returns' mean, not volatility — critical across decades where scale k ≠ 1.

### p.282 (actionable)
- [parameter/operations] SADF is O(n²): number of ADF regressions Σ(t−tau+1) = (T−tau+2)(T−tau+1)/2; per-ADF cost f(N,T) = N³ + N²(2T+3) + N(4T−1) + 2T + 2 FLOPs.
- [parameter/operations] E-mini dollar bars (T,N)=(356631,3): one ADF ≈ 11.4M FLOPs, one SADF update ≈ 2.035 TFLOPs, full SADF series ≈ 242 PFLOPs — needs HPC-grade parallelization (ch 20), excluding I/O and preprocessing.

### p.283 (actionable)
- [table/operations] Table 17.1 (p.283): FLOPs per ADF estimate by operation (X'y, X'X, inverse, betas, residuals, variance, t-stat).
- [formula/analysis] Zero-lag log dynamics log[y-tilde_t] = (1+beta)·log[y-tilde_{t−1}] + eps with y-tilde = log[y] + alpha/beta; three states: steady beta<0 (half-life −log[2]/log[1+beta]), unit-root beta=0 (martingale), explosive beta>0 (diverges by sign of log[y0] − alpha/beta).
- [formula/analysis] Quantile ADF: replace the fragile sup with Q_t,q = Q[{ADF_{t0,t}}, q] (centrality of high ADF values) and dispersion Q-dot_t,q,v = Q_t,q+v − Q_t,q−v, e.g. q=0.95, v=0.025; SADF is the q=1 special case.

### p.284 (actionable)
- [formula/analysis] Conditional ADF: C_t,q = K⁻¹∫_{Q_t,q}^∞ x·f[x]dx with dispersion C-dot_t,q over the tail (K = tail mass); C_t,q ≤ SADF_t always; scatter shows an ascending unit-slope lower boundary and outliers biasing SADF upward.
- [figure/analysis] Figs 17.2-17.3 (p.283-284): SADF vs CADF scatter; (SADF−C)/C-dot over time — horizontal trajectories appear when SADF grows beyond ≈ −1.5, i.e. sudden widening of the right fat tail of ADF values.

### p.285 (actionable)
- [figure/operations] Snippet 17.1 (p.285): get_bsadf — inner loop over backwards-expanding start points, getBetas per window, keeps sup of t-values; args logP, minSL (tau), constant ('nc', 'ct' linear trend, 'ctt' quadratic), lags.

### p.286 (actionable)
- [figure/operations] Snippets 17.2-17.3 (p.285-286): getYX builds y = diff(series), x = lagged differences with the lagged level in column 0, appends constant/trend columns per constant argument; lagDF shifts a dataframe by each requested lag.

### p.287 (actionable)
- [figure/operations] Snippet 17.4 (p.286): getBetas — normal-equation OLS with bVar = err'err/(rows−cols)·(x'x)⁻¹.
- [formula/analysis] Sub/super-martingale tests (H0: beta=0 vs H1: beta≠0) under four specs: SM-Poly1 y = alpha + gamma·t + beta·t², SM-Poly2 on log y, SM-Exp y = alpha·e^(beta·t) → log-linear, SM-Power y = alpha·t^beta → log-log; SMT_t = sup_{t0} |beta_hat|/sigma_hat_beta — absolute value catches explosive growth AND collapse.

### p.288 (actionable)
- [formula/analysis] sigma_beta² = sigma_eps²/(sigma_xx²(t−t0)) shrinks with window length, so weak long-run bubbles outrank strong short-run ones; penalize length: SMT_t = sup |beta_hat|/(sigma_hat_beta·(t−t0)^phi), phi ∈ [0,1].
- [parameter/entry] phi=0.5 compensates the simple-regression length bias; phi→0 selects longer trends (masks short bubbles), phi→1 gets noisier (short bubbles dominate); feed ML features from SMT across a range of phi to target specific holding periods.

### p.289 (skipped: chapter references)

### p.290 (actionable)
- [principle/entry] Ch 18: estimate the informational content of price series as features — e.g. momentum pays when prices carry little information, mean-reversion pays when they carry much; imperfect markets leak exploitable asymmetries.
- [formula/analysis] Shannon entropy H[X] = −Σ_x p[x]·log2 p[x], bounds 0 ≤ H ≤ log2||A||; information content per outcome = log2(1/p[x]) — rare outcomes reveal more; uniform distribution maximizes entropy; H=0 iff some p[x]=1.

### p.291 (actionable)
- [formula/analysis] Redundancy R[X] = 1 − H[X]/log2||A|| ∈ [0,1]; mutual information MI[X,Y] = E_f[log(f[x,y]/(f[x]f[y]))] = H[X]+H[Y]−H[X,Y] — KL divergence from joint to product of marginals; non-negative, symmetric, zero iff independent; Gaussian case MI = −½log(1−rho²) ties MI to Pearson correlation for linear and nonlinear association.
- [parameter/operations] Estimator libraries: R 'entropy' package; Python pyentropy.

### p.292 (actionable)
- [formula/analysis] Plug-in (maximum likelihood) entropy estimator: dictionary of w-length words from sequence x_1..n; H_hat_n,w = −(1/w)·Σ p_hat[word]·log2 p_hat[word]; needs stationary ergodic source, w large enough and n >> w; Snippet 18.1 plugIn/pmf1.
- [principle/analysis] Entropy = complexity: complex (unpredictable) sequences need large LZ dictionaries relative to message length; compression rate proxies entropy.

### p.293 (actionable)
- [figure/operations] Snippet 18.2 (p.293): lempelZiv_lib — parses the message into non-redundant substrings.
- [formula/analysis] Kontoyiannis: L_n,i = 1 + longest match of the substring at i within the n prior bits (overlap allowed); Snippet 18.3 matchLength; index i must sit at the window center so both matched strings have equal length, else the max match is underestimated.

### p.294 (actionable)
- [formula/analysis] Ornstein-Weiss limit: L_n/log2[n] → 1/H; Kontoyiannis therefore estimates H as the reciprocal of the average log2(n)/L_i — high-entropy messages yield shorter non-redundant substrings as history grows.

### p.295 (actionable)
- [formula/analysis] Sliding-window estimator H_hat_n,k = [(1/k)·Σ L_n,i/log2[n]]⁻¹ (window n constant); expanding-window H_hat_n = [(1/n)·Σ L_i,i/log2[i]]⁻¹ with n = N/2 and N even so every bit is parsed (i is the center).
- [condition/validation] Derivation assumes stationarity, ergodicity, finite alphabet, Doeblin condition; modified estimators (averaging log2[n]/L_n,i) avoid Doeblin entirely; bias/variance balance at k ≈ O[(log2 n)²] → for N=2^8 choose n≈198, k≈58; convergence to Shannon entropy with probability 1.

### p.296 (actionable)
- [figure/operations] Snippet 18.4 (p.295-296): konto() — centered-window LZ entropy estimate; redundancy r = 1 − h/log2(len(msg)); expanding window requires even length; analyze msg[::-1] when the end of the message matters.
- [exception/analysis] Caveats: entropy is defined only in the limit (repeat short messages to stabilize); symmetric window drops the final bit on odd lengths (drop the first bit instead); unmatchable tails make final bits irrelevant — "10000111" and "10000110" score identically, while reversed "11100001" scores 0.96 vs 0.84.

### p.297 (actionable)
- [definition/operations] Encoding schemes for returns (encode fractionally-differentiated series so memory survives): binary (sign of r_t; natural for price bars where |r_t|≈const; intraday time bars' heteroscedasticity inflates the needed alphabet), quantile (in-sample quantile boundaries; near-uniform letter frequencies raise average entropy readings), sigma (fixed step sigma across [min r, max r], ceil((max−min)/sigma) codes; each code spans equal return range → lower readings but rare-code spikes).
- [rule/operations] Subordinated sampling (trade/volume/dollar bars) regularizes the |r_t| distribution and shrinks the needed alphabet.

### p.298 (actionable)
- [formula/analysis] Entropy of an IID Gaussian process: H = ½·log[2πe·sigma²]; standard normal H ≈ 1.42 — benchmark estimator+encoding+length combos against it; entropy-implied volatility sigma_H = e^(H−½)/sqrt(2π) when returns are Normal.
- [figure/analysis] Fig 18.1 (p.299-300): bootstrapped entropy estimates on length-100 messages with 10/7/5/2-letter encodings — alphabets ≥10 letters recover the true 1.42; small alphabets discard information and underestimate (2-letter mean ≈ 0.46).

### p.299 (actionable)
- [figure/analysis] Fig 18.1(a,b) (p.299): 10-letter and 7-letter encodings — means 1.43 and 1.21 vs true 1.42.

### p.300 (actionable)
- [figure/analysis] Fig 18.1(c,d) (p.300): 5-letter and 2-letter encodings — means 1.01 and 0.46, monotone underestimation as the alphabet shrinks.

### p.301 (actionable)
- [formula/analysis] Generalized weighted mean M_q[x,p] = (Σ p_i·x_i^q)^(1/q); special cases: minimum (q→−∞), harmonic (q=−1), geometric (q→0), arithmetic (q=1, uniform weights), weighted (q=1), quadratic (q=2), maximum (q→∞) — one family unifying all means.

### p.302 (actionable)
- [formula/analysis] Effective number N_q[p] = M_q[p,p]^(1/(q−1)): if p spreads evenly over k items, N_q[p] = k for q>1 — the diversity/effective number of items; dN_q/dq ≤ 0 (Jensen), smaller q weights rare elements more, q→0 counts nonzero p_i.
- [formula/analysis] Shannon entropy H[p] = −Σ p·log p = −log[lim_{q→0} M_q[p]] = log[lim_{q→1} N_q[p]] — entropy is the log effective number of states, a diversity measure, which explains its link with volatility.
- [figure/analysis] Fig 18.2 (p.302): log effective numbers of random p arrays converge to Shannon entropy as q→1 and stabilize for large q.

### p.303 (actionable)
- [rule/analysis] Market efficiency via entropy: a "decompressed" (high-entropy, non-redundant) market is efficient; a "compressed" (low-entropy, redundant) market is inefficient — bubbles form in compressed markets; entropy rate of the price string measures efficiency at a point in time.
- [analysis/entry] Maximum-entropy generation (Fiedor): the entropy-maximizing future path is the least predictable by frequentist models — the black-swan scenario most likely to trigger stop-losses and reinforce the move (runs in return signs).
- [formula/money] Portfolio concentration (Meucci): eigen-decompose V = W·Lambda·W', factor loadings f_omega = W'·omega, risk portions theta_i = f_omega,i²·Lambda_i,i / Σ_n f_omega,n²·Lambda_n,n (Σtheta = 1); concentration H = 1 − e^(1−Σ theta_i·log theta_i)/N — entropy applies even though theta is not a probability, via the generalized mean.

### p.304 (actionable)
- [formula/microstructure] PIN = alpha·mu/(alpha·mu + 2·eps) — informed fraction of order flow (alpha = info-event probability, mu = informed arrival rate, eps = uninformed rate); under a volume clock E[V_B+V_S] = V is set exogenously, so PIN ≈ E|2vB_tau − 1| = E|OI_tau|: a formal link between PIN and order-flow-imbalance persistence (VPIN theory, OI ∈ [−1,1]).
- [process/microstructure] Adverse-selection probability = unpredictability of order-flow imbalance: quantize vB_tau into q quantile buckets, map each bar to a symbol, estimate H[X] with Kontoyiannis LZ, then use the CDF series F[H[X_tau]] as a predictive feature.
- [rule/risk] Persistent |OI| is necessary but not sufficient for adverse selection — market makers survive imbalance they can predict; entropy of imbalance measures the unpredictability that kills them.

### p.305 (skipped: exercises 18.1-18.5 + references)
### p.306 (skipped: references/bibliography)
### p.307 (skipped: no text layer)

### p.308 (actionable)
- [definition/microstructure] Ch 19: microstructure = "process and outcomes of exchanging assets under explicit trading rules" (O'Hara); FIX messages carry primary auction detail (cancellations, book, queues, partial fills, aggressor side) — one of the most important ingredients for predictive ML features.
- [analysis/microstructure] Three model generations: (1) price-only (tick rule, Roll 1984), (2) volume/strategic (Kyle 1985, Amihud 2002), (3) sequential informed trading (PIN, Easley-O'Hara 1996; VPIN 2012) — spread = premium MMs charge for selling the adverse-selection option.

### p.309 (actionable)
- [formula/microstructure] Tick rule: b_t = 1 if Δp_t>0, −1 if Δp_t<0, b_{t−1} if Δp_t=0 (b_0 = 1 arbitrarily); high classification accuracy despite simplicity (Aitken-Frino); competitors: Lee-Ready 1991, Easley 2016.
- [checklist/microstructure] Feature transformations of {b_t}: Kalman filter of E_t[b_{t+1}], structural breaks on those predictions, entropy of the sequence, Wald-Wolfowitz runs t-values, fractional differentiation of the cumulative Σb_i.

### p.310 (actionable)
- [formula/microstructure] Roll model: observed p_t = m_t + b_t·c (c = half spread, b = aggressor ±1) around a driftless random-walk mid; c = sqrt(max{0, −cov[Δp_t, Δp_{t−1}]}) and sigma_u² = var[Δp_t] + 2·cov[Δp_t, Δp_{t−1}] — effective spread is a function of the serial covariance of price changes.
- [rule/microstructure] Roll survives despite full-book data because it prices effective spread for rarely-traded or unrepresentative-quote securities (corporate, municipal, agency bonds) — a liquidity-condition feature.

### p.311 (actionable)
- [formula/microstructure] Becker-Parkinson high-low volatility: E[(1/T)Σ log(H_t/L_t)²] = k1·sigma_HL² with k1 = 4/log[2]; also E[(1/T)Σ log(H_t/L_t)] = k2·sigma_HL with k2 = sqrt(8/pi); high-low estimators beat close-to-close (Beckers 1983).

### p.312 (actionable)
- [formula/microstructure] Corwin-Schultz spread: S_t = 2(e^{alpha_t}−1)/(1+e^{alpha_t}); alpha_t = (sqrt(2·beta_t) − sqrt(beta_t))/sqrt(3−2·sqrt(2)) − sqrt(gamma_t)/sqrt(3−2·sqrt(2)); beta_t = E[Σ_{j=0..1} log(H_{t−j}/L_{t−j})²], gamma_t = log(H_{t−1,t}/L_{t−1,t})² on 2-bar highs/lows; negative alphas set to 0.
- [principle/microstructure] Principles: highs almost always match offers, lows match bids; the volatility share of the high/low ratio scales with elapsed time — the 2-bar construction separates spread from volatility.
- [figure/operations] Snippet 19.1 (p.312): getBeta/getGamma/getAlpha/corwinSchultz rolling implementation with Start_Time column.

### p.313 (actionable)
- [figure/operations] Snippet 19.2 (p.313): getSigma — Becker-Parkinson volatility as a Corwin-Schultz byproduct (volatility replaced by its high/low estimator in the spread equation).
- [rule/microstructure] Estimate S recursively over rolling windows and smooth with a Kalman filter; particularly helpful in corporate bonds (no centralized book, BWIC trading).

### p.314 (actionable)
- [formula/microstructure] Kyle's lambda: MM sets p = lambda·y + mu on total order flow y = x + u; informed demand x = (v−mu)/(2·lambda); equilibrium mu = p0, alpha = p0·sqrt(sigma_u²/Sigma_0), lambda = ½·sqrt(Sigma_0/sigma_u²), beta = sqrt(sigma_u²/Sigma_0) — lambda inversely measures liquidity.
- [principle/microstructure] Informed trader profit E[pi] = (1/(4·lambda))·(v−p0)²: three profit sources — mispricing, noise-trade variance (concealment), and low volatility of v.
- [rule/microstructure] Estimate lambda by regressing Δp_t on signed volume b_t·V_t; t-values of microstructural estimates are more informative features than the means — they rescale by estimation-error std, an extra information dimension.

### p.315 (actionable)
- [figure/microstructure] Fig 19.1 (p.315): histogram of Kyle's lambdas on E-mini futures.
- [formula/microstructure] Amihud's lambda: |Δlog p-tilde_tau| = lambda·Σ_{t∈B_tau}(p_t·V_t) + eps — price response per dollar of volume; daily Amihud ranks correlate highly with intraday effective spreads (Hasbrouck 2009).

### p.316 (actionable)
- [figure/microstructure] Fig 19.2 (p.316): Amihud lambda histogram on E-mini futures.
- [formula/microstructure] Hasbrouck's lambda: Gibbs-sampler Bayesian estimate of Δlog p-tilde_{i,tau} = lambda_i·Σ_{t∈B}(b_t·p_t·V_t) + eps on TAQ; use lambda_i as an effective trading-cost feature; literature recommends 5-minute time-bars but activity-synchronized sampling works better (ch 2).

### p.317 (actionable)
- [figure/microstructure] Fig 19.3 (p.317): Hasbrouck lambda histogram on E-mini futures.
- [definition/microstructure] Sequential trade models: traders arrive randomly and independently; MMs face four uncertainties — info-event probability alpha, bad-news probability delta, noise arrival eps, informed arrival mu — and must update quotes and manage inventory dynamically.

### p.318 (actionable)
- [formula/microstructure] PIN dynamics: E[S_t] = (1−alpha_t)·S0 + alpha_t·delta_t·S_B + alpha_t·(1−delta_t)·S_G; breakeven bid/ask embed adverse-selection compensation; at delta = 1/2 spread = (alpha_t·mu/(alpha_t·mu + 2·eps))·(S_G−S_B), so PIN_t = alpha_t·mu/(alpha_t·mu + 2·eps) is the price-range determinant; Bayesian updating after each trade.
- [formula/microstructure] MLE fits a mixture of three Poissons (no-news, good-news, bad-news) on buy/sell volumes V^B, V^S to recover {alpha, delta, mu, eps}.

### p.319 (actionable)
- [formula/microstructure] Volume-synchronized PIN: E[V^B−V^S] = alpha·mu(1−2·delta), and E|V^B−V^S| ≈ alpha·mu for large mu; volume clock fixes bar size V, so VPIN_tau = Σ_tau|V^B_tau − V^S_tau| / (n·V).
- [analysis/microstructure] Andersen-Bondarenko (2013, linear regressions) find VPIN is not a good volatility predictor; many studies find predictive power — linear regression, an 18th-century technique, should not be expected to catch 21st-century non-linear patterns.

### p.320 (actionable)
- [analysis/microstructure] Order-size distribution: round sizes {5,10,20,25,50,100,200,...} are abnormally frequent (E-mini: size 100 is 16.8x more frequent than 99, size 500 57.1x vs 499) — the signature of GUI/"mouse" traders with conviction; silicon traders randomize to hide.
- [rule/microstructure] Feature: deviation of round-size trade frequency from its norm — higher-than-usual round share → trends (human conviction); lower-than-usual → sideways (algorithmic, no long-term view).

### p.321 (actionable)
- [rule/microstructure] Cancellation/limit/market-order rates inform bid-ask-spread dynamics; large quote-cancellation rates signal low liquidity (quotes published without fill intent).
- [checklist/risk] Four predatory algorithms with distinct FIX signatures: quote stuffers (latency-arbitrage message floods), quote danglers (force squeezed traders to chase), liquidity squeezers (trade with forced unwinds so prices overshoot), pack hunters (spontaneously coordinate to cascade stop-outs — hard to prove collusion).

### p.322 (actionable)
- [analysis/microstructure] TWAP detection (Easley 2012): aggregate volume-per-second by hour — volume concentrates in the first seconds of each minute, especially 00-01 GMT (Asia open), 05-09 (UK/EU open), 13-15 (US open), 20-21 (US close).
- [rule/entry] Feature: persistent order imbalance in the first seconds of every minute identifies TWAP execution — front-run institutional investors while most of the slice is pending.

### p.323 (actionable)
- [analysis/microstructure] Options markets: quote disagreements (put-call-parity implied vs actual stock range) resolve in favor of stock quotes, but option trades carry information the quotes lack (Muravyev 2013); Cremers-Weinbaum: expensive-call stocks outperform expensive-put stocks by 50bp/week, stronger when option liquidity is high and stock liquidity low.
- [rule/entry] Feature: put-call implied stock price and patterns across Greeks at strikes/expiries — futures price only the expected future value; option prices reveal the entire priced outcome distribution.

### p.324 (actionable)
- [formula/microstructure] Signed order flow autocorrelates positively for days (Toth 2011, LSE); sub-few-hour persistence is overwhelmingly order splitting, not herding; feature: serial correlation of signed volumes, complementary to PIN/VPIN features.

### p.325 (actionable)
- [definition/microstructure] Microstructural information defined operationally: label each MM decision point 1 if market-making profited, 0 otherwise; fit a classifier on (X,y) of MM features (VPIN, Kyle lambda, cancellation rates...); then phi_tau = F[−L_tau] where F is the CDF of a KDE over negative cross-entropy losses — phi ∈ (0,1) measures information relative to MM predictive power.
- [analysis/risk] Flash crash 2010 = accumulation of thousands of MM prediction errors, not one bad call; monitoring rising cross-entropy loss would have exposed informed traders in time to widen spreads and halt the flow — {phi_tau} belongs in the ML toolkit.

### p.326 (skipped: exercises 19.9-19.12 + references)
### p.327 (skipped: chapter references)
### p.328 (skipped: part divider, chapter TOC only)
### p.329 (skipped: no text layer)

### p.330 (actionable)
- [principle/operations] Ch 20: multiprocessing is essential to ML finance — all book functions were built for asynchronous multiprocessing (mpPandasObj); structure is hardware-agnostic (cores of one server or a cluster).
- [rule/operations] Vectorization (array programming): replace explicit iterators with matrix algebra/compiled iterators/generators — fast, dimension-agnostic (100 dims without code change), and runs in C/C++ under the hood.

### p.331 (actionable)
- [figure/operations] Snippets 20.1-20.2 (p.331): un-vectorized nested-loop vs vectorized Cartesian product of a dict of lists via itertools.product/izip.
- [definition/operations] GIL: Python multithreading allows only one thread per core/process — parallelism comes from multiprocessing (separate memory spaces); no concurrent-write hazard, but harder to share objects across processes.

### p.332 (actionable)
- [figure/operations] Snippet 20.3 (p.332): single-thread one-touch double-barrier search — 10,000 Gaussian paths of length 1,000, scanning columns sequentially for a symmetric barrier of width 50 sigma.

### p.333 (actionable)
- [figure/operations] Snippet 20.4 (p.332-333): same task split into 24 column-partition jobs run via mp.Pool.imap_unordered — on a 5000-CPU cluster elapsed time ≈ 1/5000 of single-thread.
- [principle/operations] Stack parallelization levels: multiprocess vectorized pandas functions (two levels), then HPC nodes (third level).

### p.334 (actionable)
- [definition/operations] Atoms = indivisible tasks; molecules = atom subsets executed sequentially by one callback thread — parallelization happens at the molecular level.
- [formula/operations] Linear partitions: N+1 boundary indices from linspace(0, numAtoms, min(numThreads, numAtoms)+1) (Snippet 20.5 linParts); inefficient for nested loops (heaviest molecule gates runtime) — front-load the job queue with heavy molecules or use nested partitions.

### p.335 (actionable)
- [figure/operations] Fig 20.1 (p.334): linear partition of 20 equal tasks into 6 molecules.
- [formula/operations] Two-nested-loops (lower-triangular) partition: total ½N(N+1) tasks; molecule boundaries r_m solve ½(r_m + r_{m−1} + 1)(r_m − r_{m−1}) = N(N+1)/(2M), giving r_m = (−1 + sqrt(1 + 4(r_{m−1}² + r_{m−1} + N(N+1)/M)))/2, rounded to integers.

### p.336 (actionable)
- [figure/operations] Fig 20.2 (p.336): balanced molecules even though some atoms are 20x harder; upper-triangular loop order passes upperTriang=True to nestedParts — a special case of bin packing.

### p.337 (actionable)
- [figure/operations] Snippets 20.6-20.7 (p.335-338): nestedParts implementation (cumsum of reversed diffs for upper triangular); mpPandasObj signature — func callback, pdObj=(molecule-arg name, atoms list), numThreads, mpBatches (jobs per core), linMols (linear vs nested), kargs.
- [rule/operations] mpBatches > 1: more molecules than cores equalizes load — 100 molecules on 10 cores halves runtime vs 10 molecules when molecule 1 takes twice as long.

### p.338 (actionable)
- [rule/operations] Run numThreads=1 (processJobs_) sequentially for debugging — multiprocessing bugs are Heisenbugs that change behavior under scrutiny; parallelize only after the code is debugged.

### p.339 (actionable)
- [figure/operations] Snippet 20.7 (cont.): mpPandasObj body — partition atoms, build job dicts (callback + args + molecule), dispatch, stitch outputs, sort index.
- [figure/operations] Snippet 20.8 (p.339): processJobs_ — sequential execution for debugging.

### p.340 (actionable)
- [figure/operations] Snippet 20.9 (p.339): processJobs — mp.Pool(processes=numThreads) with imap_unordered(expandCall, jobs); reportProgress prints % complete, elapsed minutes, ETA; pool.close()+join() prevents memory leaks.

### p.341 (actionable)
- [figure/operations] Snippet 20.10 (p.339): expandCall — pops 'func' from the job dict and calls func(**kargs); the trick that turns dictionaries into tasks, the core of any custom engine.

### p.342 (actionable)
- [figure/operations] Snippet 20.11 (p.340): bound methods are not picklable — register copy_reg.pickle(types.MethodType, _pickle_method, _unpickle_method) at the top of the engine library.
- [figure/operations] Snippet 20.13 (p.342): mpJobList — mpPandasObj variant that forwards output-reduction arguments, eliminating post-processing of output lists (saves memory and time).
- [definition/operations] Output reduction: combine molecular outputs on the fly as they return, instead of storing all results until the last molecule, to avoid RAM errors on large outputs.

### p.343 (actionable)
- [figure/operations] Snippet 20.12 (p.341): processJobsRedux(redux, reduxArgs, reduxInPlace) — e.g. redux=pd.DataFrame.add, or dict.update/list.append with reduxInPlace=True; first output deep-copied when not in-place.

### p.344 (actionable)
- [figure/operations] Snippet 20.14 (p.343-344): getPCs — load one dataframe (file) per molecule, dot with the matching eigenvector slice, aggregate with redux=pd.DataFrame.add; for B large the RAM is not exhausted, and molecules run in parallel.
- [formula/operations] Memory example: PCs P = Z·W-tilde = Σ_b Z_b·W-tilde_b over column partitions — sparse Z_b holds only T x N_b entries; parallelization is not just speed: billion-datapoint problems are unsolvable serially for memory reasons regardless of patience.
- [checklist/operations] Exercises: timeit vectorized vs looped Cartesian products; convert Snippet 20.4 to nested molecules; compare linear vs nested partition runtimes; simplify with mpPandasObj.

### p.345 (skipped: no text layer)

### p.346 (actionable)
- [definition/operations] Ch 21 Brute Force and Quantum Computers: discrete problems (hierarchical clustering, grid searches, threshold decisions, integer optimization) may have no closed form or heuristic — brute force is the only hope; reformulate intractable financial ML problems as integer optimization amenable to quantum search (getPCs snippet closes ch 20 on p.343-344).

### p.347 (actionable)
- [definition/operations] Combinatorial optimization: finite feasible solutions from discrete variables; sequential evaluation/storage makes exhaustive search impractical; quantum computers evaluate and store all feasible solutions at once via qubit linear superposition — ideal for NP-hard problems.
- [principle/entry] Worked example: dynamic portfolio optimization with generic transaction-cost functions (not Garleanu-Pedersen's IID Gaussian assumption) — relevant to large managers whose turnover costs and implementation shortfall erode strategy profits.

### p.348 (actionable)
- [formula/sizing] Objective: expected returns r = diag[mu'·omega] − tau[omega] with per-horizon means mu_h, covariances V_h, and transaction costs tau_h = Σ_n c_n,h·sqrt|omega_n,h − omega_n,h−1| (square-root turnover, asset-specific C_h); SR[r] = (Σ_h mu_h'·omega_h − tau_h)/sqrt(Σ_h omega_h'·V_h·omega_h).
- [rule/sizing] Problem max_omega SR[r] s.t. Σ|omega_i,h| = 1 is non-convex for three reasons: returns not identically distributed across h, non-continuous h-varying costs, non-convex SR objective — no analytical properties to exploit, hence brute force.

### p.349 (actionable)
- [formula/sizing] Pigeonhole partitions: ways to allocate K units of capital across N assets = C(K+N−1, N−1) non-negative integer solutions of x1+…+xN = K; order matters — (1,2,3) ≠ (3,2,1) — so all distinct permutations of each partition must be evaluated.
- [figure/analysis] Fig 21.1 (p.349): partitions (1,2,3) and (3,2,1) are distinct trajectories.
- [figure/operations] Snippet 21.1 (p.349): pigeonHole — generates all partitions via combinations_with_replacement.

### p.350 (actionable)
- [figure/operations] Snippet 21.2 (p.350): getAllWeights — |omega_i| = p_i/K per partition, then multiply by the 2^N sign vectors from the Cartesian product {−1,1}^N (full investment without leverage) → set Omega of all signed weight vectors.

### p.351 (actionable)
- [figure/operations] Snippet 21.3 (p.351): evalTCosts (square-root turnover cost per horizon), evalSR (accumulate mean/cov across horizons), dynOptPort — trajectories are the Cartesian product Omega^H; keep the best-SR trajectory; finds the global optimum without convexity assumptions, even with ill-conditioned covariances and non-continuous costs.

### p.352 (actionable)
- [principle/operations] Price of generality: evaluating all trajectories is traveling-salesman-like; digital computers evaluate sequentially, quantum annealers evaluate many at once — this framework underlies Rosenberg et al. 2016 (quantum-annealer solution of the optimal trading trajectory problem); any path-dependent intractable ML problem can be discretized into quantum brute force.
- [figure/operations] Snippet 21.4 (p.352): rndMatWithRank — SVD-based random matrix of exact rank with optional homo/heteroscedastic noise; useful for multivariate Monte Carlo and scenario analysis.

### p.353 (actionable)
- [figure/operations] Snippets 21.5-21.6 (p.353): genMean + params list (mean, cov, cost vector per horizon); statOptPortf computes the unconstrained static optimum omega = cov⁻¹a, normalized — the sequence-of-local-optima baseline.

### p.354 (actionable)
- [figure/operations] Snippet 21.7 (p.354): dynamic solution w_dyn = dynOptPort(params), its t-costs and SR — compare dynamic SR against the static baseline.
- [checklist/operations] Exercises: prove Σ C(N,n) = 2^N−1 by pigeonhole; eigenvalue patterns of rank-constrained random matrices connect to Markowitz's curse; time the size=3 vs size=4 blowups; count vectorizable/parallelizable snippets.

### p.355 (skipped: exercises 21.4-21.5 + references)

### p.356 (actionable)
- [definition/operations] Ch 22 (K. Wu & H. Simon, LBNL): CIFT applies HPC to streaming-data analysis; born when SEC/CFTC blamed ~20 TB of data for the 5-month delay of the 2010 flash-crash report.
- [principle/operations] Real-time decisions on complex streams (grid instability, market illiquidity) need fast turnaround — HPC tools handle the complex data dependencies better than cloud tools.

### p.357 (actionable)
- [analysis/operations] NERSC routinely processes hundreds of TB in minutes, so market-data volume is no excuse; financial big data is mostly time series — CIFT's target workload.
- [analysis/operations] HPC = large-scale simulation heritage; cloud = data-parallel independent objects; streaming analysis (only a fixed recent window available, one object split across cores) is neither's sweet spot, but HPC offers more tools for it.

### p.358 (actionable)
- [parameter/operations] CIFT's dedicated dirac1 cluster: 24-core 2.2 GHz Intel nodes (no GPUs); highlighted results: 21-fold data-handling speedup and 720-fold early-warning-indicator speedup.

### p.359 (actionable)
- [figure/operations] Fig 22.1 (p.359): Magellan cluster schematic — compute/GPU/big-memory/active-storage servers, InfiniBand fabric, concentrated file servers vs cloud-style distributed storage.
- [definition/operations] HPC hardware is commodity like cloud; the difference is concentrated global-file-system storage over InfiniBand vs cloud's distributed per-node storage layered with distributed file systems (e.g. Google FS).

### p.360 (actionable)
- [figure/analysis] Fig 22.2 (p.360): cloud instances ran NERSC scientific packages 2-10x slower than HPC; PARATEC took 53x longer on the commercial cloud.
- [analysis/operations] The virtualization layer (CPU/storage/network) is the main cloud performance differentiator — it adds runtime overhead that is critical for time-sensitive applications.

### p.361 (actionable)
- [figure/analysis] Fig 22.3 (p.361): virtualization overhead grows with core count — virtualized networking (TCP-over-Ethernet VM) barely scales in TFLOP/s.
- [parameter/operations] Economics: DOE centers 3-7x cheaper than commercial cloud (Magellan 2011); physicist CMS study: cloud ≈50% costlier for comparable tasks (with ingress/egress limits); NAS 2016: long-term Amazon lease 2-3x more expensive than HPC.

### p.362 (actionable)
- [definition/operations] MPI: communication protocol for parallel computing — point-to-point and collective operations; language-independent spec plus bindings (ANSI C, Fortran-77 first), open-source MPICH seed; all HPC systems support it.

### p.363 (actionable)
- [definition/operations] HDF5: fifth-generation hierarchical data format — datasets (array + attributes/dimensions/type) grouped hierarchically; specializations (HDF5-EOS, BioHDF); efficient compression/decompression minimizes network traffic and I/O — stock-data tests show significant analysis speedups.

### p.364 (actionable)
- [definition/operations] In-situ/in-transit processing: CPU performance doubles ~every 18 months while disk grows <5%/yr; ADIOS taps the I/O stream with transport engines (ICEE for real-time distributed streaming), discarding irrelevant data in-flight and accelerating writes.

### p.365 (actionable)
- [figure/analysis] Fig 22.4 (p.365): SN 2011fe — discovered 11 hours after first explosion evidence thanks to automated classification of PTF survey images.
- [analysis/operations] Supernova use case: telescopes image every 45 min; automated ML workflow classifies transients with 3.8% overall mislabeling error — speed of identification enables follow-up science.

### p.366 (actionable)
- [figure/analysis] Fig 22.5 (p.366): distributed ICEE workflow for fusion plasma — KSTAR runs 10-30 min apart; collect ECEI + XGC data, detect/track blobs across wide-area networks, advise next-run configuration in near real-time.

### p.367 (actionable)
- [analysis/operations] Electricity use case: AMI streams; gradient tree boosting baselines need lagged features (day/week before) — feeding predictions forward accumulates errors, producing unrealistic forecasts within a month.
- [rule/operations] LTAP white-box baseline: daily usage is piecewise-linear in average daily temperature, hourly profile scaled from the daily aggregate; self-consistent (exactly reproduces year T−1) and predicts control groups accurately.

### p.368 (actionable)
- [analysis/operations] LTAP vs GTB treatment effects: control-group baseline credits the active group 0.277 kWh (yr 1) / 0.198 kWh (yr 2) peak reduction vs LTAP's 0.164 kWh both years — the gap partly reflects opt-in self-selection bias, which LTAP helps correct.

### p.369 (actionable)
- [figure/analysis] Fig 22.6(a,b) (p.369): GTB follows recent usage too closely; LTAP's temperature-based baseline predicts the control group more accurately.

### p.370 (actionable)
- [figure/analysis] Fig 22.6(c,d) (p.370): passive group — same GTB overshoot vs LTAP stability.

### p.371 (actionable)
- [figure/analysis] Fig 22.6(e,f) (p.371): active group.
- [analysis/operations] Flash-crash forensics: HDF5-organized S&P 500 trading data; extremes on 2010-05-06 include penny trades and AAPL prints at $100,000/share (exchange max) — events that undermined investor confidence.

### p.372 (actionable)
- [figure/analysis] Fig 22.7 (p.372): AAPL price on flash-crash day with 5-minute HHI and VPIN.
- [parameter/operations] Early-warning indicators VPIN + HHI fragmentation implemented in C++/MPI; HDF5 vs ASCII: 603.98 s vs ~3.5 h serial on 10y of S&P 500 records; 512 cores → 2.58 s, a 234x speedup.

### p.373 (actionable)
- [figure/analysis] Fig 22.8 (p.373): HDF5 processing time scaling — 10x data only ~2.3x longer (below-linear); HDF5 indexing cuts 512-core runtime 16.95 → 4.59 s (3.7x).
- [parameter/operations] VPIN calibration at scale: 67 months of the 100 most-traded futures, ~1.5 s per contract vs 18 min before — 720x speedup from algorithmic improvements alone (HDF5 I/O plus streamlined bar/bucket structures).

### p.374 (actionable)
- [figure/analysis] Fig 22.9 (p.374): average VPIN false-positive rates by futures class — rates/index futures lowest, energy/metal commodities highest.
- [parameter/operations] VPIN false-positive tuning 20% → 7% across 100 contracts: median-priced volume bars (not closing price), 200 buckets/day, 30 bars/bucket, 1-day support window, 0.1-day event duration, bulk volume classification via Student-t (nu=0.1), VPIN CDF threshold 0.99; sweeping the threshold 0.9→0.99 barely changes event counts — events are intrinsic, not random.

### p.375 (actionable)
- [figure/analysis] Fig 22.10 (p.375): non-uniform FFT spectrum of natural-gas futures 2012 — once-per-day (366, leap year), twice-a-day (732), weekly (52), and once-per-minute (527040) components.
- [analysis/microstructure] Once-per-minute activity is >10x stronger than neighboring frequencies and precisely defined — strong evidence of TWAP algorithms; high-frequency components grow more prominent in recent years, beyond market structure expectations.

### p.376 (actionable)
- [analysis/operations] Summary: HDF5 accelerated data access 21x, HPC techniques accelerated VPIN 720x, and new baselines predict daily peak electricity usage years ahead; HPC cost advantage (50% to 7x over cloud) persists for data-ingesting workloads.

### p.377 (actionable)
- [rule/operations] CIFT transfers HPC tech to industry (dedicated dirac1 test cluster, crd.lbl.gov/cift); early-warning signals for voltage/market events need HPC's response-time guarantees, confidence, and consequence anticipation.

### p.378-379 (skipped: chapter 22 references)
### p.380-393 (skipped: book index)

## Recall audit
Closed-book summaries drafted from memory, then diffed against the digest; fixes applied to the notes above.

1. [p.231] PSR[SR_hat,SR*] = Z[(SR_hat−SR*)·sqrt(T−1)/sqrt(1−gamma3·SR_hat+((gamma4−1)/4)SR_hat²)]; rises with T and positive skew, falls with kurtosis. — diff: matches source exactly.
2. [p.232] DSR benchmark SR* = sqrt(V[{SR_hat_n}])·((1−gamma)Z⁻¹[1−1/N]+gamma·Z⁻¹[1−e⁻¹]), gamma Euler-Mascheroni; expected max SR under H0: SR=0. — diff: matches.
3. [p.239-240] Symmetric binomial Sharpe theta = (2p−1)/sqrt(p(1−p))·sqrt(n); p=.55 needs 396 bets/year for Sharpe 2; weekly n=52 needs p=0.6336. — diff: matches (396, 0.6336 confirmed).
4. [p.241] Implied-precision quadratic: a=(n+theta²)(pi+−pi−)², b=[2n·pi−−theta²(pi+−pi−)](pi+−pi−), c=n·pi−². — diff: matches.
5. [p.199,201] O-U half-life tau = log[2]/(−log[phi]), inverse phi=2^(−1/tau); stationarity iff phi∈(−1,1). — diff: matches.
6. [p.257] HRP split factor alpha = 1 − V-tilde^(1)/(V-tilde^(1)+V-tilde^(2)); 0≤w≤1, Σw=1. — diff: matches.
7. [p.261] Monte Carlo OOS variances: CLA 0.1157, IVP 0.0928, HRP 0.0671; CLA 72.47% above HRP; ≈31.3% Sharpe improvement; IVP 38.24% above. — diff: matches (all three percentages confirmed).
8. [p.278] Chu-Stinchcombe-White: b_0.05=4.6; critical value c_alpha[n,t] = sqrt(b_alpha + log[t−n]). — diff: memory initially recalled the radical scope wrongly (b_alpha + log[t−n] without the outer sqrt); source shows the sqrt covers the whole expression — corrected (1 fix).
9. [p.318-319] PIN = alpha·mu/(alpha·mu+2·eps); under volume clock VPIN_tau = Σ|V^B−V^S|/(n·V) with bar size V. — diff: matches.
10. [p.372-373] CIFT: 10y S&P 500 records, HDF5 603.98 s vs ~3.5 h ASCII serial; 512 cores → 2.58 s (234x); VPIN ~1.5 s vs ~18 min per contract (720x, algorithmic gains alone). — diff: matches.

drift=0 after 1 correction over 10 summaries.

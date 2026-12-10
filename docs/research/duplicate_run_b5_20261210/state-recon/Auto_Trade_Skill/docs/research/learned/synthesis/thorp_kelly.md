# Synthesis: The Kelly Criterion in Blackjack, Sports Betting, and the Stock Market (Thorp)

Source: committed distillation (chunk 1, pdf p.1-44 = 100% accounting, 42 actionable, 139 entries). Native frame: position-sizing/money-management theory (stage 2 of the two-stage pipeline), not signal discovery. Cites are [pdf-page] = pdf page (book page = pdf + 384); this is the PARAMETRIZED-KELLY source for the doctrine.

## Book thesis (own words)
Every positive-edge bet or portfolio has a unique growth-maximizing fraction f*, and the growth function g(f) is a concave arch: zero at f = 0, peak at f*, zero again at f_c, then −infinity — so overbetting, not underbetting, is the only fatal error (g > 0 compounds almost surely, g < 0 ruins almost surely, p.5-6). Growth and drawdown are two sides of one dial: at full Kelly the probability of EVER losing half your capital is 1/2 (the exponent-1 drawdown law), while Kelly's edge over neighboring fractions emerges only as √n — invisible on any human timescale (p.11, p.14-15). Thorp's operational answer is two lessons: shade the estimated edge (m_t < m_e, for reasons from regression-to-mean to data-mining to crowding) and bet the band 0.5f*_e <= f < f*_e — keeps at least 3/4 of the growth, cuts ever-losing-half to 1/8, and cuts time-to-significance to about one third (p.27-28, p.31, p.24). In the continuous market model the whole apparatus collapses to a parabola: f* = (m − r)/s², effective utility m − s²/2, max growth = Sharpe²/2 + r — sizing inputs, not signals, set the compounding rate (p.22-24).

## Doctrine mapping (S5)
### Sizing
- [5, 7] Discrete Kelly family: f* = p − q (even money); f* = (bp − q)/b (odds b); f* = m/(ab) (win b / lose a, m = bp − aq) (formula)
- [22-23] Continuous core (7.3): f* = (m − r)/s²; g∞(f*) = (m−r)²/(2s²) + r; Var(G∞) = s²f²; t_k = k²s²f²/[g∞(f*)]² (formula)
- [16-17] Waiting/linked bets: f* unchanged on favorable spots with fixed f0; linked a·f dilutes f* continuously .02 → 0; spread cap f_i <= min(f_i*, k·f0) (rule)
- [19-20] Simultaneous bets (6.1)/(6.2): f1+f2 = c, f1−f2 = d; identical coins f* = m/(1+m²) per bet vs m sequential; correlated coins f* = m/[2(2c+m)] (formula)
- [28] Lesson 2 operational band: .5f*_e <= f < f*_e (rule)

### Risk
- [5-6] g > 0 → a.s. ∞; g < 0 → a.s. 0; f > f_c → ruin a.s.; f = f_c → 0↔∞ oscillation (principle)
- [10-11] Ever-drawdown law (3.2): Prob(ever <= x) = x^(2m/s²); exponent = 1 at full Kelly (formula)
- [29-31] Levered laws (7.8)/(7.9)/(7.13): exponent 2g∞/Var(G∞) = 2/c − 1 at c·f*; ever-losing-half 1/2 (full) vs 1/8 (half Kelly) (formula)
- [23-24] Significance times: t·g∞(cf*) = k²c/(1−c/2), independent of m and s; 98% needs t·g∞ = 8 → 80 years at 10%/yr full Kelly (warning)
- [27] Penalty asymmetry: overbetting + overestimated edge compounds to g < 0; g = 0 already fatal in practice (warning)

### Portfolio
- [21-22] Securities Kelly: maximize E ln(1 + f·X) under 1 + f·x > 0, Σf = 1, position/leverage caps; concave → solvable (condition)
- [34] Multi-asset (8.2): F* = C^{−1}[M − R], g∞ = r + F*^T C F*/2; diagonal case f_i* = (m_i − r)/s_ii (formula)
- [35] Constraints: margin Σ|f_i| <= 1/q; singular-covariance trap (drop redundant instruments); differential borrowing/short rates (8.4) (condition)
- [31-33] XYZ case: Table 7 inputs, Table 8 allocations under three borrowing regimes; outputs move violently with inputs; never deploy unrestricted-borrowing rows (table/warning)

### Analysis
- [12] Expected trials to goal n = ln C/g(f), uniquely minimized at f* (formula)
- [13-15] Dominance speeds: same-game Var (pq/n)(a−b)² vs independent (pq/n)(a²+b²); √R ≈ sqrt(f1²+f2²)/|f1−f2|; 1.0% vs 1.1% edge needs n = 2×10^6 for 84% confidence (analysis)
- [14] Small-n exceptions: at n = 1, 2 other fractions beat Kelly half the time (threshold p vs 1/√2) (analysis)

### Validation
- [27] Why edge estimates skew high: regression to mean, nonstationarity, data-mined systems, rule changes, capital crowding (rule)
- [32-33] Bull-window means regress (1982-97 greatest bull market); re-run under conservative price-relative inputs before sizing (warning)
- [11] Criterion-dependence: "optimal" fraction flips between reach-goal and end-of-horizon criteria (condition)

### Psychology
- [11, 31] Practitioners underbet because substantial reductions feel too frequent; most people prefer half Kelly's comfort, giving up ~1/4 growth (principle)
- [33] Execution is a lever: board delay + skipped rebalance cost $475,935-$1,359,826 on the XYZ case (example)

### System design
- [15] Blackjack method: bin payoff frequencies by ex-ante expectation, solve Kelly equations numerically (analysis)
- [28] Sports rule-change risks (expansion teams, three-point rule, equipment) shift m_t — same caveats as securities (condition)

### Backtest
- [4] Divisibility/min-bet caveat: literal ruin impossible at 0 < f < 1; standard-sense ruin negligible when min bet << capital (condition)
- [18-19] Field test vs model: $123k realized vs ~$89k expected over 101 days, ~$10k max invasion, ~$2M action at ~6% typical edge (example)

## Playbook candidates (parametrized gates; candidate status)
- **TK-half-kelly-band** [28, 31, 24]: deploy at 0.5f*_e <= f < f*_e; gate = growth loss <= ~25% (c(2−c) >= .75) AND ever-losing-half prob <= 1/8; default c = 1/2 absent a mandate budget.
- **TK-dd-exponent-check** [11, 29-31]: pre-deployment gate — Prob(ever <= tolerable x) = x^(2/c−1) must sit inside the mandate drawdown budget; anchors c = 1 → x, c = 1/2 → x³.
- **TK-edge-shade** [18, 27]: size against m_t < m_e; gate = g > 0 survives a 2× edge overestimate (f = .5f*_e loses <= .25 growth units across m_t ∈ {.5,1,1.5}m_e per Figure 5).
- **TK-overbet-ban** [5-6, 23]: hard rule f < f_c; f >= f*_e requires explicit justification; beyond f+ > 2f* more leverage only slows targets.
- **TK-goal-time-min** [11-12, 42-43]: expected trials = ln λ/g(f), minimized only at f*; deadline/goal-probability problems are routed to Browne-type variable-fraction solutions, never fixed f.
- **TK-joint-dist-req** [20-21]: concurrent positions sized from the full joint outcome distribution; correlation-only sizing rejected; hedged books may raise per-bet f* (sure-thing limit).
- **TK-waiting-bet-dilution** [16-17]: linked unfavorable exposure dilutes edge by (1−a)/(1+a); spread cap f_i <= min(f_i*, k·f0); anchor a = 1/3 → f* ≈ .0120 at e = .02.
- **TK-significance-time** [14-15, 23-24]: live evaluation windows pre-committed from t_k = k²s²f²/[g∞(f*)]²; half Kelly cuts t to ~1/3; neighbor-dominance grows as √n.
- **TK-input-sensitivity** [26, 33]: re-run sizing under conservative inputs (price relatives vs logs, alt windows, borrowing haircut rb = r + 2%: S&P f* 2.22 → 1.33) before any deployment.
- **TK-no-deploy-extreme** [25, 29, 32-33]: unrestricted-borrowing outputs (f* = 2.22 S&P; 6.22 BRK; XYZ 6.26/1.18/12.61/−19.04) never deployed; caps = jumps, Reg-T, taxes; use unlevered or conservative-f variants.

## Cross-links
- **Vince optimal-f (same family)** — see docs/research/learned/synthesis/vince_portfolio_math.md: Vince's HPR/TWR optimal-f explicitly derives from Kelly 1956 and shows the Thorp/Kelly closed forms as uniform win/loss special cases; Thorp is the math source beneath VP-F-SIZING. Division of labor: Vince generalizes to mixed-size trade streams and leverage-space portfolios; Thorp supplies what Vince's framework lacks — closed-form drawdown pricing (x^(2/c−1)) and the fractional band. VP's fractional f ≈ this chapter's c·f*: Vince prices dilution in time-to-goal (1/[c(2−c)]), Thorp adds the drawdown exponent and the 1/(2−c) spread floor. Cross-gate: any VP-* fraction proposal should pass TK-dd-exponent-check.
- **Tharp's critique** — see docs/research/learned/synthesis/tharp_position_sizing.md: TPS-AVOID-LIST blocks Kelly/optimal-f as size-up-when-behind methods. Thorp's math is both rebuttal and concession: yes, full Kelly carries ever-losing-half = 1/2 and needs t·g∞ = 8 for 98% confidence — but the fix Thorp documents is fractional Kelly (c ≈ 1/2), not abandonment. Tharp's 0-2% percent-risk models are far-left fractional Kelly (fixed small c with worst-case denominators); Thorp's 1/(2−c) >= 1/2 spread floor prices exactly what that habit gives up in growth consistency, while x^(2/c−1) prices what it buys in tail safety. Reconciliation: percent-risk = fractional Kelly without edge estimation; run TK-half-kelly-band only on systems that already clear TPS-SQN-GATE, and treat Tharp's ruin-line objectives as the budget that TK-dd-exponent-check consumes.
- **Pipeline position**: this chapter's two-stage framing (stage 1 = find edges = our validation doctrine, cf. bailey_dsr; stage 2 = size them = this file) makes thorp_kelly the sizing parametrization layer under the gate layer.

## Open questions
- Mapping m/s² inputs to our strategy R-distributions: which estimator/window; log vs simple returns; trial unit (trade vs day) for per-trial log variance s² = pq{ln[(1+f)/(1−f)]}²?
- Choosing c: fixed 1/2 (behavioral anchor) vs solving x^(2/c−1) = mandate drawdown probability — do they agree for our budgets?
- Capacity limits (p.22 says rare in large securities markets) — verify for our instruments and sizes.
- Joint distributions for concurrent positions: windowing/binning; error size of correlation-only approximations (p.21).
- Deadline objectives: which of our goals are Browne-type variable-fraction problems rather than growth problems (p.12)?

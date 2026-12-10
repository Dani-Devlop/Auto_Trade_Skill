# Synthesis: The Handbook of Portfolio Mathematics (Ralph Vince)

Source: committed distillation (chunks 1–4, pdf pp.1–445 = 100% accounting, 414 actionable, 1036 entries). Native frame: position sizing and portfolio allocation under reinvestment — not signal generation. Cites are [chunk-page] = chunk number · PDF page (book page ≈ pdf − 23).

## Book thesis (own words)
Reinvention changes everything: once profits are reinvested, the arithmetic expectation stops being the decision variable — the geometric mean of HPRs is (Ch.3), and for any positive-expectation game there is a single optimal f, the divisor of your worst loss, that maximizes terminal growth (Ch.4-5). The same logic scales up: a portfolio is a set of simultaneous scenario spectrums whose joint allocations form an n+1-dimensional leverage space with one peak (Ch.9), and the honest objective is not return-vs-variance but maximum growth at an acceptable probability of drawdown — the old mean-variance paradigm conflates dispersion with risk, while risk is the probability of ruin or of a given drawdown (Ch.7, 12). The new model maximizes the leverage-space objective function subject to RD(b) ≤ acceptable probability (12.08), which pock-marks the landscape into a habitable region (Ch.12).

## Doctrine mapping (S5)
### Risk (risk = probability of ruin/drawdown, not variance)
- [1-15] Risk redefined: "Risk is the probability of being ruined" — variance/semivariance rejected except in rare situations; goal = maximize return for a given level of drawdown (definition)
- [2-167] Worst-case DD property: fixed-fractional historical DD ≥ f as % equity retracement; better system → higher f → higher DD (rule)
- [4-382] Account destruction common denominator = lack of liquidity; three causes of large drawdowns, only streaks are manageable (warning)
- [4-412] RR(b) = fixed barrier from initial stake; RD(b) = regression from equity highs — the practitioner risk metric (definition)
- [4-436] lim RD(b,q) = 1 as q→∞ (12.12) — not damning: growth outruns the barrier; use RD(b, T) over real horizons (principle)

### Sizing (optimal f)
- [2-140/145] Optimal-f axiom + core machinery: HPR = 1 + f·(−trade/biggest loss), TWR = ∏HPR, G = TWR^(1/N) (4.06-4.08) (formula)
- [2-149/175] f$ = biggest loss ÷ −f per unit; equalized version f$ = Biggest % Loss × price × $/point ÷ (−f) (formula)
- [2-194/195] Decide by geometric mean, not arithmetic ME, whenever outcomes affect future stake (rule)
- [3-225] Fundamental equation TWR = (A²−S²)^(T/2), A² = G² + S² — dispersion reduction ≡ equal AHPR increase (formula)
- [3-239] EACG quit schedule: f = 1.0/.5/.37868/.33626/… → .25 at ∞; conventional optimal f is slightly suboptimal for finite streams (table)
- [4-376/377] DD-based f$ = |worst loss| ÷ max DD% (10.17a/b); guard: DD% must not exceed optimal f (formula)

### Portfolio (leverage space)
- [3-302] Weights ≠ quantities; adjusted f$ = f$ / weight converts weightings to quantities (rule)
- [3-313/319] Correlation instability: pairwise ρ amplifies in big-move periods (.18168→.60607 CL-GC) and "fails us at those very times" that matter most; use joint probabilities instead (rule)
- [4-331] Objective function (9.04): G(f1…fn) = [Π HPRk^Probk]^(1/ΣProbk), HPRk = (1+C)^x (formula)
- [4-364] Margin limit L (10.08) = max f$i ÷ Σ(max f$i/f$k$·margin_k$) = 17.434% worked — the hard cap on aggressive fractions (formula)
- [4-423] THE NEW MODEL (12.08): maximize 9.04 subject to RD(b) ≤ acceptable probability — allocation as constrained optimization in leverage space (rule)
- [4-386] Drawdown-optimal recipe: few components, small f each, many holding periods; composite f = Σfᵢ is a DD you WILL experience; correlations revert to one (rule)

### Validation (distribution + dependency tests)
- [1-53] Runs test Z = [N(R−.5)−X]/√[X(X−N)/(N−1)], min 30 trades, ≥95.45% CL, sequence only — then size-dependency via r (process)
- [1-98/101] Binomial lower boundary L (2.38) and trials-to-confidence solve: 22,492 trials for 99.865% certainty of a 51% win rate (formula)
- [4-404/406] Ruin machinery: per-permutation β test (12.02-12.03), RR(b,q) = Σβk/n^q (12.05); order matters, unlike optimal-f search (rule)
- [4-424/425] Combinatorial explosion vs sampling: (s/x)²·p(1−p) minimum samples (12.10) + Mersenne Twister; asymptote extrapolation (12.11) (parameter)

### Psychology (utility)
- [3-240/244] Utility theory: only ln-utility agents coincide with wealth maximizers; five characteristics (ARA/RRA); reject fair gambles with finite bankrolls (definition)
- [3-250/251] Non-ln users: substitute utils → nonuniform dollar-f per period, but still pay wealth consequences off-peak (rule)
- [4-391] Professional practice: fixed 0–2% risk per trade, volatility stops, no correlation concern — viable only because far left of optimal f (rule)

### System design (optimizers + practice)
- [4-339/345] Optimizer families; GA chosen for the n+1 landscape: robust, derivative-free, works on discontinuous terrain (process)
- [4-369/374] Continuous dominance: trade the highest gradient among constant contract / static f / dynamic f (10.14-10.16) (rule)

## Playbook candidates (gates parametrized; candidate status)
- **VP-ME-GATE**: enable f-based sizing only when ME = Σ Pi·Ai > 0 (single system); choose between decision sets by geometric mean at each set's optimal f [2-133, 2-194]
- **VP-F-SIZING**: contracts = equity ÷ (biggest loss / −f); recompute f$ each period from current scenario set; f ∈ (0, f_optimal], never above the peak [2-141/149, 3-191]
- **VP-DD-BUDGET**: mandate-level gate — required capital ≥ f$ per unit AND initial active equity ≤ ½ tolerable DD; expect DD% ≥ f at full f, DD ≥ Σfᵢ if worst cases coincide [2-167, 4-358, 4-386]
- **VP-DC-ALLOC (drawdown-constrained allocation)**: maximize eq 9.04 s.t. RD(b) ≤ P_acceptable over horizon T; b = 1 − tolerable DD; screen every GA candidate with 12.05b before acceptance [4-423, 4-436]
- **VP-SCENARIO-GATE**: a spectrum enters the optimizer only if: probabilities sum to exactly 1.00; ≥1 negative outcome; no overlap/nesting; single common holding period; joint probabilities empirically derived (9.03 only at ρ=0, <3 spectrums) [2-187/197, 3-330]
- **VP-CORR-GUARD**: never size off a single pairwise ρ; measure joint probabilities; stress-test allocations assuming all correlations → 1 and worst cases simultaneous [3-313/319, 4-383]
- **VP-WEIGHT→QTY**: portfolio weights are converted to quantities via adjusted f$ = f$/weight; quantities, not weights, are the tradable output [3-302/303]
- **VP-MARGIN-CAP**: fraction of optimal f capped at L (10.08) when initial margin binds; prefer ~3 components near full f over many diluted ones [4-364/365]
- **VP-SPLIT-EQUITY**: drawdown-averse capital uses dynamic fractional f — constant inactive dollars, full optimal f on active equity; reallocate once at outset; never before eq 10.05's T; expect ~100% active-equity retracement [4-347/358]
- **VP-GRADIENT-SWITCH**: constant contract → static f → dynamic f at gradient crossovers (10.14>10.15 order fixed by worked table: constant T=1–2, static from T=3, dynamic from T=17 in the 2:1 example); express switches as upside-% breakpoints [4-369/374]
- **VP-DEPENDENCY-DEFAULT**: no P&L-stream-derived rule without runs-test Z AND r agreement at ≥95.45% CL, OOS-confirmed, stable across parameter values; default = independence [1-50/61]
- **VP-HORIZON-T**: pick T a priori (rebalance cadence or target-TWR via 5.07b) before reading EACG/GRR/inflection coordinates; all three converge on optimal f only as T→∞ [3-232/239, 4-377/381]
- **VP-LIQUIDITY-DEFAULT**: position limits set so exit is always executable; never shrink the historical worst loss to reflect calm volatility; options/known-max-loss trades may size f$ off the exact risk [2-217, 4-382]

## Relation to the sizing doctrine (Kelly/Thorp; Tharp's critique)
- Kelly lineage: the book explicitly derives from Kelly's 1956 information-rate result (footnote, [2-142]) and shows the Kelly formulas (4.02–4.05) are special cases valid only for uniform win/loss sizes; the HPR/TWR machinery (4.06–4.08) is the generalization for real, mixed-size trade streams — applying Kelly with averaged win/loss stats is quantified as a 37.5%-of-optimal-growth error over 900 bets ([2-144, 2-154]). Thorp's securities-market Kelly extensions are the standard next step beyond this book but are not itself chunk-sourced (flag: outside-source link for the doctrine map).
- Tharp-style critique (percent-risk sizing) is documented from inside the book: Ch.5 concedes optimal f means trading with "enough rope to hang yourself" — high-f systems show 80–95% equity erasures ([2-168/169]); Ch.11 records that successful funds risk a fixed 0–2% per trade with volatility stops and no correlation modeling, a luxury that exists "only because they are nowhere near optimal f" ([4-391]); the 1%-per-trade/20-market recipe's worst case ≈ 20% loss ([4-396]). Vince's answer to the critique is not to reject optimal f but to dilute it formally: fractional f judged on time-to-goal ([2-213/214]), split-equity/dynamic f ([4-347/358]), margin caps (10.08), and finally the drawdown-constrained model 12.08, which makes the risk-percent intuition endogenous ([4-423]). For our sizing doctrine: the percent-risk practitioners and the leverage-space model are two points on the same dilution axis; the new model's value is that it prices the axis in drawdown probability instead of habit.

## Open questions
- Joint-probability estimation for ≥3 simultaneous spectrums at nonzero correlation — 9.03 is provably insufficient; what empirical window and binning give stable P(ik|jk)?
- Horizon T for the allocation: EACG, GRR, and the left inflection all need an a-priori quit period; which T matches our quarterly rebalance?
- RD(b) compute budget: 10^10 permutations at q=10; sampling (12.10) + 12.11 extrapolation needs a standardized minimizer/RNG choice.
- Are we (and our mandate) ln-utility? If not, utils substitution makes optimal f nonuniform across periods — operational cost vs wealth cost (p.249-252).
- Mapping scenario spectrums onto our signal/backtest pipeline: bins of trade P&L (empirical), parametric distributions, or per-holding-period outcome sets (author's preference, p.191)?

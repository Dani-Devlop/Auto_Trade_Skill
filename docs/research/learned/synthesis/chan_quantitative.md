# Synthesis: Quantitative Trading (Chan)

Source: committed distillation only (chunks 1-2, PDF p.1-256 = 100% accounting, 202 actionable). Page ids are PDF pages. Native frame: daily/intraday stat-arb research pipeline for a small independent shop.

## Book thesis (own words)
A retail quant's edge is process, not secret signals: ideas are cheap (blogs, papers, forums), so the scarce skills are pre-backtest screening, look-ahead-proof backtesting, data-snooping caps, and honest costing. Chan operationalizes this - lag every input, truncate the position file to prove no future leakage, cap parameters (<=5) and average across them, demand min-backtest-length before believing a Sharpe, always re-price at real costs, and quote performance as annualized Sharpe + maxDD + MAR with survivorship-corrected data. Capital allocation follows Kelly with a worst-historical-loss leverage cap and rebalance-down-after-losses; strategies are chosen for economic rationale, low capacity tolerance, and personal fit (semi-automated vs fully automated), executed at retail/prop scale.

## Doctrine mapping (S5)
### Entry
- [87-95] GLD/GDX cointegrated pair: OLS hedge ratio (1.64), enter |z|>=2, exit |z|<1 (setup)
- [96-101] Khandani-Lo 1-day reversal at the open, long losers/short winners (setup)
- [50] ES 5-min Bollinger fade +/-2 sigma, exit 1 sigma - cost-viability testbed (setup)
- [163-170] Conditional Parameter Optimization: model picks best parameter set daily (setup)
- [207-210] Fixed-date commodity seasonality with economic rationale (setup)
### Exit
- [87-95] Pair exit at z=0 band; stop at z band break (rule)
- [50] Exit at 1-sigma band touch (rule)
### Sizing
- [133-156] Kelly: f=m/s^2, g=r+S^2/2; cap leverage at half-Kelly AND tolerable-DD / worst 1-period loss; rebalance down after losses (checklist)
- [211-213] Prefer levered low-beta over unlevered high-beta (g proportional to Sharpe^2) (parameter)
### Risk
- [84-85] Min-backtest-length: SR_bt 1.5 at SR 1 needs 2,739 points (parameter)
- [133-156] Worst-historical-loss leverage cap as hard governor (rule)
- [23-104] MaxDD + MAR reported beside Sharpe for every strategy (checklist)
### Validation
- [9-53] Look-ahead tests: lag inputs; position-file truncation test (checklist)
- [9-53] Data-snooping: <=5 params, average across sets, train/test split, sensitivity scan (checklist)
- [104-115] Survivorship correction in data acquisition (process)
### Operations
- [1-56] Cost model per venue: spreads, commissions, slippage, borrow; 1% ADV cap, 4th-root cap weighting (checklist)
- [218-228] Business: semi-automated (human executes) vs automated; incorporate, account, record-keeping (process)

## Playbook candidates
- CQ-PAIR-GLDGDX [87-95]: CADF-tested cointegrated pair, z=+/-2 entry, z=0 exit, half-life-based holding
- CQ-REV-1D-OPEN [96-101]: 1-day reversal at open with open-price execution; cost-capped universe
- CQ-BOUL-ES-5M [50]: 5-min Bollinger fade with cost gate (SR flips negative at 1bp - capacity honest)
- CQ-CPO-REGIME [163-170]: ML daily parameter-set selection on top of a base strategy
- CQ-KELLY-HALF [133-156]: half-Kelly x worst-loss cap position sizing policy
- CQ-SEASON-RB-NG [207-210]: calendar seasonality trades only where a physical rationale exists

## Open questions
- 2nd-edition page ids vs 1st-edition mapping for the min-backtest-length table.
- Truncation test formalization for our own engine (adapt to our event-driven backtester).
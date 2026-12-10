# Synthesis: Market Intraday Momentum (Gao, Han, Li & Zhou)

Source: committed distillation (chunk 1, pdf p.1-57 = 100% accounting, 51 actionable, 149 entries). Native frame: intraday empirical asset pricing — the first half-hour return predicts the last; cites are pdf pages (1:1 journal mapping). This is the doctrine's INTRADAY-TIMING source: a same-day timing rule with conditioning gates and cost arithmetic.

## Book thesis (own words)
The market's opening half hour contains information that only gets fully priced into the closing half hour: SPY's r1 (prior close → 10am) predicts r13 (3:30-4pm) with slope 6.94 (t 4.08), joint R² 2.6% with r12, out-of-sample ROS 1.4-2.0% (p.9-11). Trading the sign of r1 into the close earns 6.67%/yr at Sharpe 1.08 — 23× the buy-and-hold's 0.29 — and the agreement filter (only trade when r1 and r12 share the sign) lifts the success rate to 77% (p.18-19). Predictability concentrates where information and flow are heavy: high first-half-hour volatility (R² 3.3% vs 0.6%), volume terciles (1.1→3.1%), recessions (6.6% vs 1.0%), macro-release days (FOMC minutes R² 11.0%, timing 20.04%/yr), and up mornings (4.5% vs 0.9%) (p.13, 23-25). Costs matter but don't kill it: 3:30pm spreads plus $2-10/side commissions leave a post-2005 break-even shortfall of 0.80-1.64%/yr against gross returns several times larger (p.26-28). Mechanisms: infrequent portfolio rebalancing near the liquid close plus late-informed trading; the overnight close→open leg carries the signal, while the prior day's r13 reverses — do not chase the close (p.31-32, 55).

## Doctrine mapping (S5)
### Momentum (signal)
- [8] 13 half-hour grid; r1 = prior close→10am; r12/r13 = last hour (definition)
- [9-11] Regression β 6.94/11.8 (t 4.08), R² 2.6% joint; OS β 3.34/5.74, ROS 1.4/2.0% (formula)
- [32, 56] Overnight leg carries the signal (SPY 7.78***); open→10am insignificant (rule)
- [55] Prior-day r13 negatively predicts today's (−9.12** SPY) (warning)

### Execution (rule)
- [18] Sign timing: +r13 if r1 > 0 else −r13; 6.67%/yr, Sharpe 1.08 (rule)
- [19] Agreement filter: same-sign r1, r12 only; 77.05% success, 8.85%/yr traded days (rule)
- [26-28] Costs: 3:30pm ask/bid + $2-10/side; break-even IS 0.80-1.64%/yr post-2005 (analysis)

### Portfolio (sizing)
- [21-22] Mean-variance weights w = (1/γ)·r̂13/σ̂²13, γ = 5, w ∈ [−0.5, 1.5]; CER 6.02/6.18% (formula)
- [28-29, 53-54] 11-ETF replication; CER to 17.71% (FXI) / 20.52% (IYR joint) (table)

### Backtest (conditioning)
- [13] Vol tercile gate (R² 3.3% vs 0.6%); volume tercile weighting (1.1→3.1%) (table)
- [23] Recession tilt (R² 6.6% vs 1.0%) (table)
- [24] FOMC-minutes days: R² 11.0%, 20.04%/yr, Sharpe 3.43; MCSI/CPI/GPD upsizing (table)
- [25] Down-morning caution: R² 0.9% vs 4.5% up mornings (condition)
- [20] Success-rate metric; [11] ROS out-of-sample protocol (parameter)

### Analysis (mechanism)
- [17-18] Late-informed investors execute early information near the close (principle)
- [15] Ancerno order imbalance evidence (≈10% coverage) (analysis)
- [31] Autocovariance decomposition θTS = θXS/(2Nσ²m) + cross term; negative term explains prior-close reversal (formula)

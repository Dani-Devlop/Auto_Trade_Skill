# Promotion Ladder

No configuration, verdict, or metric can move the skill from paper to live without climbing every rung of this ladder. Each step is gated; a failed gate sends the system back one rung, not forward.

## Stages

```
research/backtest → paper → live at reduced risk → gradual scale-up
```

### Stage 0 — Research / backtest

- **Entry:** a strategy or rule candidate exists (learned or hand-written).
- **Requirements:** passes the backtest-engine battery with the full cost model — event-driven replay, walk-forward splits, Monte Carlo perturbation, anti-overfit checks; minimum 200 occurrences per rule.
- **Exit:** report card meets the paper-stage entry metrics below on out-of-sample data.

### Stage 1 — Paper

- **Entry criteria:** strategy cleared Stage 0; `runtime_mode = paper`.
- **Requirements:** trade on the paper broker across live market conditions, full gating and journaling active, costs included in every fill.
- **Exit criteria (all must hold):**
  - **≥ 150 trades** completed,
  - across **≥ 2 distinct market regimes** (e.g., trend and range),
  - **win rate ≥ 55%**,
  - **profit factor (PF) ≥ 1.5**,
  - **max drawdown ≤ 15%**,
  - all metrics computed **with costs included**.

### Stage 2 — Live at reduced risk

- **Entry criteria:** Stage 1 exit metrics hold; explicit user approval; credentials via local `.env` only; `per_order_approval` remains ON.
- **Requirements:** run live with **25% of normal risk** (e.g., 0.25% if the configured risk is 1%) for **2 weeks**.
- **Exit:** metrics continue to hold at the reduced size for the full 2-week window.

### Stage 3 — Gradual scale-up

- **Requirements:** scale risk up gradually toward the user's configured level **only if metrics hold** at each increment; any metric breach freezes or rolls back the scale-up.
- **Never** skips steps; the effective leverage cap and hard blocks remain active at all stages.

## Metrics formulas

| Metric | Formula |
| --- | --- |
| Win rate | `wins / total_closed_trades` |
| Profit factor (PF) | `gross_profit / gross_loss` (costs included on both sides) |
| Max drawdown (max DD) | largest peak-to-trough decline of equity: `max(1 - equity / peak_equity)` over the window, expressed in % |
| Cost-adjusted expectancy | per trade: `win_rate * avg_win - (1 - win_rate) * avg_loss - avg_cost_per_trade`; per $ risked: divide by `avg_risk_per_trade` |

All metrics are computed by the journal from recorded trades (including MFE/MAE context) so paper, backtest, and live numbers are directly comparable.

## Thresholds summary

| Stage | Trades | Regimes | Win rate | PF | Max DD | Risk level |
| --- | --- | --- | --- | --- | --- | --- |
| Paper exit | ≥ 150 | ≥ 2 | ≥ 55% | ≥ 1.5 | ≤ 15% | 100% of configured (paper) |
| Live entry | — | — | hold paper metrics | — | — | **25% of normal risk for 2 weeks** |
| Scale-up | rolling hold | — | hold | hold | hold | gradual increments |

## Scale-up rules

- Increase risk in small steps (never more than doubling per step) and only when the rolling window still satisfies win rate ≥ 55%, PF ≥ 1.5, DD ≤ 15%.
- The drawdown de-risk ladder (see docs/money.md) stays active at every stage and overrides scale-up when triggered.
- Hard blocks (daily/weekly limits, cooldowns, news windows, R:R floor, cost-infeasibility, risk-cap breach, balance floors) remain non-overridable in live mode.

## Rollback criteria

The ladder rolls back one stage (or pauses live trading entirely) when any of the following occurs:

- rolling win rate falls below 55%,
- rolling PF falls below 1.5,
- drawdown exceeds 15%,
- any hard-block condition fires repeatedly (pattern of limit breaches),
- journal drift detection flags sustained degradation vs the backtest baseline.

Rollback is automatic and conservative: return to the previous stage, re-run the exit criteria from scratch (including the full trade count), and require the same evidence before re-promotion. There is no fast path back.

# Backtest card — RY-INSIDEBAR-BREAK

run_id: `32a2514a3af3` · decision: **RETIRED**
source: tradingwithrayner.com/price-action-trading (fetched 2026-12-06)
hypothesis: Inside bar within trend; enter on break of mother bar extreme; stop opposite side of mother bar; 2R target. Wick-dependent.
params (center): `{"trend_ma": 50, "target_r": 2.0}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 1499 |
| win rate | 35.62% |
| profit factor | 0.825 |
| expectancy/trade | -6.73 (at 1% risk, $10k start) |
| max drawdown | 93.67% |
| Sharpe-like (per-trade) | -0.092 |
| avg bars held | 12.9 |

## 2x cost stress

PF at doubled costs: **0.640** (n=1499, WR=34.96%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| BTCUSDT | 1h | 578 | 33.6% | 0.689 | 80.8 |
| ETHUSDT | 1h | 619 | 35.2% | 0.806 | 66.2 |
| BTCUSDT | 1d | 129 | 38.8% | 1.143 | 21.7 |
| ETHUSDT | 1d | 129 | 38.8% | 1.181 | 13.8 |
| PAXGUSDT | 1d | 44 | 50.0% | 1.645 | 6.3 |

## Walk-forward (params chosen on train folds only)

Single-parameter rule (no grid) — full-sample evaluation only.

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 482 | 0.974 |
| 1 | 485 | 0.795 |
| 2 | 531 | 0.735 |

## ±20%% perturbation battery

variants: 5 · mean PF: 0.811 · std: 0.030 · stable: **False**
PF list: `[0.8253, 0.7978, 0.8029, 0.7761, 0.8538]`

## Decision

Failed bars: PF 0.83 < 1.3; WR 0.36 < 0.50; DD 93.7% > 20% @1% risk; perturbation unstable (mean 0.81 std 0.03); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/RY-INSIDEBAR-BREAK.json` (sha256 `21527985ce973b04fd4e9104d308ef95651498fe144b3a698d64b7931b7c3cb6`, n=1499)

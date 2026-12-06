# Backtest card — SMB-RANGEBREAK

run_id: `95fd5cc8efa9` · decision: **RETIRED**
source: smbtraining.com Range Break Trading cheat-sheet PDF (fetched 2026-12-06)
hypothesis: Range from first H bars of UTC day; enter on close beyond range with momentum; stop opposite range side; 2:1 target; flat by day end.
params (center): `{"range_hours": 4, "target_r": 1.5}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 1715 |
| win rate | 41.63% |
| profit factor | 0.808 |
| expectancy/trade | -6.27 (at 1% risk, $10k start) |
| max drawdown | 81.44% |
| Sharpe-like (per-trade) | -0.092 |
| avg bars held | 8.3 |

## 2x cost stress

PF at doubled costs: **0.642** (n=1715, WR=38.54%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| BTCUSDT | 1h | 857 | 41.8% | 0.762 | 66.5 |
| ETHUSDT | 1h | 858 | 41.5% | 0.859 | 49.7 |

## Walk-forward (params chosen on train folds only)

| fold | best params | train PF | test PF | test n |
|---|---|---|---|---|
| 0 | `{"range_hours": 4, "target_r": 1.5}` | 0.850 | 0.797 | 438 |
| 1 | `{"range_hours": 6, "target_r": 2.0}` | 0.822 | 0.860 | 375 |
| 2 | `{"range_hours": 6, "target_r": 2.0}` | 0.864 | 0.000 | 0 |

OOS folds with PF >= 1.0: **0**/2 scoring folds

Pooled WF-OOS estimate (params chosen per fold on train only): n=813 · WR=40.7% · PF=0.824 · DD=52.6%

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 558 | 0.853 |
| 1 | 562 | 0.817 |
| 2 | 595 | 0.759 |

## ±20%% perturbation battery

variants: 5 · mean PF: 0.799 · std: 0.015 · stable: **False**
PF list: `[0.808, 0.7968, 0.8088, 0.773, 0.808]`

## Decision

Failed bars: PF 0.81 < 1.3; WR 0.42 < 0.50; DD 81.4% > 20% @1% risk; WF OOS folds 0 < 2; perturbation unstable (mean 0.80 std 0.02); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/SMB-RANGEBREAK.json` (sha256 `5d842f328665f692e7c9b6f9a5d50626bc595ac47b9a549cec88aff653828a70`, n=1715)

# Backtest card — RY-MA-CROSS-50-200-STAGE

run_id: `b51482c74f8b` · decision: **RETIRED**
source: tradingwithrayner.com/price-action-trading stage doctrine applied to the MA-cross system (pre-registered variant; fetched 2026-12-06)
hypothesis: RY-MA-CROSS-50-200 entries gated by Rayner's own 4-stage filter: only take crosses whose direction matches the 200MA slope (advancing/declining stages); same 3xATR trail, 1% risk.
params (center): `{"fast_ma": 50, "slow_ma": 200, "atr_period": 20, "atr_mult": 2.5, "slope_lookback": 10}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 16 |
| win rate | 50.00% |
| profit factor | 3.299 |
| expectancy/trade | 85.35 (at 1% risk, $10k start) |
| max drawdown | 2.24% |
| Sharpe-like (per-trade) | 0.236 |
| avg bars held | 18.1 |

## 2x cost stress

PF at doubled costs: **3.193** (n=16, WR=50.00%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| BTCUSDT | 1d | 7 | 42.9% | 0.869 | 2.0 |
| ETHUSDT | 1d | 9 | 55.6% | 5.900 | 1.0 |
| PAXGUSDT | 1d | 0 | 0.0% | 0.000 | 0.0 |

## Walk-forward (params chosen on train folds only)

| fold | best params | train PF | test PF | test n |
|---|---|---|---|---|
| 0 | `{"fast_ma": 50, "slow_ma": 200, "atr_period": 20, "atr_mult": 3.0, "slope_lookback": 10}` | 2.498 | 3.523 | 4 |
| 1 | `{"fast_ma": 50, "slow_ma": 200, "atr_period": 20, "atr_mult": 2.5, "slope_lookback": 10}` | 8.606 | 0.874 | 5 |
| 2 | `{"fast_ma": 50, "slow_ma": 200, "atr_period": 20, "atr_mult": 2.5, "slope_lookback": 10}` | 4.580 | 0.000 | 0 |

OOS folds with PF >= 1.0: **1**/2 scoring folds

Pooled WF-OOS estimate (params chosen per fold on train only): n=9 · WR=55.6% · PF=2.089 · DD=1.5%

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 6 | 0.400 |
| 1 | 3 | 0.519 |
| 2 | 5 | 0.874 |

## ±20%% perturbation battery

variants: 11 · mean PF: 3.168 · std: 2.680 · stable: **False**
PF list: `[3.299, 1.0102, 0.8566, 2.266, 1.8659, 5.8969, 9.9389, 0.9372, 2.1777, 3.299, 3.299]`

## Decision

Failed bars: n_trades 16 < 200; WF OOS folds 1 < 2; perturbation unstable (mean 3.17 std 2.68); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/RY-MA-CROSS-50-200-STAGE.json` (sha256 `288d44e7f2fa6f13e904a78d2d4c2508ad3ddacc6e03a207e1002402d13b9d2b`, n=16)

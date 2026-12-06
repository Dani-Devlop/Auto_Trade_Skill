# Backtest card — RY-MA-CROSS-50-200

run_id: `a8ae6bf9ed39` · decision: **RETIRED**
source: tradingwithrayner.com/moving-average-crossover (fetched 2026-12-06)
hypothesis: Long when 50MA crosses above 200MA, short opposite; exit via 3xATR(20) trailing band flip; 1% risk. Rayner publishes 43.26% WR on 3 markets 2000-2018 (claim, not evidence).
params (center): `{"fast_ma": 50, "slow_ma": 200, "atr_period": 20, "atr_mult": 2.5}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 317 |
| win rate | 21.14% |
| profit factor | 0.507 |
| expectancy/trade | -47.66 (at 1% risk, $10k start) |
| max drawdown | 85.02% |
| Sharpe-like (per-trade) | -0.143 |
| avg bars held | 6.6 |

## 2x cost stress

PF at doubled costs: **0.368** (n=317, WR=18.61%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| AUDUSD | 1d | 34 | 23.5% | 0.219 | 35.2 |
| EURJPY | 1d | 36 | 22.2% | 0.472 | 23.1 |
| EURUSD | 1d | 34 | 11.8% | 0.839 | 22.5 |
| GBPUSD | 1d | 34 | 8.8% | 0.179 | 19.7 |
| NZDUSD | 1d | 41 | 14.6% | 0.252 | 39.4 |
| USDCAD | 1d | 35 | 22.9% | 0.423 | 16.2 |
| USDCHF | 1d | 33 | 18.2% | 0.426 | 26.4 |
| USDJPY | 1d | 35 | 22.9% | 0.806 | 16.8 |
| BTCUSDT | 1d | 17 | 41.2% | 1.195 | 3.1 |
| ETHUSDT | 1d | 17 | 47.1% | 2.433 | 3.5 |
| PAXGUSDT | 1d | 1 | 100.0% | 1000000.000 | 0.0 |

## Walk-forward (params chosen on train folds only)

| fold | best params | train PF | test PF | test n |
|---|---|---|---|---|
| 0 | `{"fast_ma": 50, "slow_ma": 200, "atr_period": 20, "atr_mult": 3.5}` | 1.217 | 0.383 | 78 |
| 1 | `{"fast_ma": 50, "slow_ma": 200, "atr_period": 20, "atr_mult": 3.0}` | 1.049 | 0.475 | 100 |
| 2 | `{"fast_ma": 50, "slow_ma": 200, "atr_period": 20, "atr_mult": 3.0}` | 0.487 | 0.000 | 0 |

OOS folds with PF >= 1.0: **0**/2 scoring folds

Pooled WF-OOS estimate (params chosen per fold on train only): n=178 · WR=18.5% · PF=0.435 · DD=54.9%

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 78 | 0.430 |
| 1 | 115 | 0.759 |
| 2 | 121 | 0.206 |

## ±20%% perturbation battery

variants: 9 · mean PF: 0.667 · std: 0.155 · stable: **False**
PF list: `[0.5069, 0.3997, 0.5526, 0.7202, 0.6339, 0.8247, 0.7351, 0.8685, 0.7594]`

## Decision

Failed bars: PF 0.51 < 1.3; WR 0.21 < 0.50; DD 85.0% > 20% @1% risk; WF OOS folds 0 < 2; perturbation unstable (mean 0.67 std 0.16); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/RY-MA-CROSS-50-200.json` (sha256 `b3ae920a1b611c7eb28ae8062ab27aa6224eac8b80b2567fa2579d6d95f50143`, n=317)

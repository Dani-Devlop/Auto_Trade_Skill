# Backtest card — BP-MA-CROSS-10-20

run_id: `637aeec9299a` · decision: **RETIRED**
source: babypips.com/learn/forex/moving-averages (fetched 2026-12-06)
hypothesis: 10/20 MA crossover timing per BabyPips short-term guideline; exit on opposite cross or 2R target.
params (center): `{"fast_ma": 10, "slow_ma": 20, "stop_frac_atr": 1.0, "target_r": 2.0}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 1994 |
| win rate | 31.39% |
| profit factor | 0.319 |
| expectancy/trade | -34.60 (at 1% risk, $10k start) |
| max drawdown | 100.00% |
| Sharpe-like (per-trade) | -0.297 |
| avg bars held | 5.4 |

## 2x cost stress

PF at doubled costs: **0.189** (n=1985, WR=28.97%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| AUDUSD | 1d | 213 | 36.1% | 0.417 | 83.2 |
| EURJPY | 1d | 228 | 28.5% | 0.286 | 93.1 |
| EURUSD | 1d | 212 | 26.4% | 0.246 | 92.9 |
| GBPUSD | 1d | 219 | 31.1% | 0.262 | 94.9 |
| NZDUSD | 1d | 227 | 31.7% | 0.354 | 89.2 |
| USDCAD | 1d | 221 | 29.4% | 0.237 | 96.4 |
| USDCHF | 1d | 229 | 30.1% | 0.283 | 93.1 |
| USDJPY | 1d | 219 | 26.9% | 0.167 | 99.8 |
| BTCUSDT | 1d | 105 | 46.7% | 1.622 | 6.3 |
| ETHUSDT | 1d | 90 | 41.1% | 1.319 | 10.3 |
| PAXGUSDT | 1d | 31 | 29.0% | 0.664 | 13.3 |

## Walk-forward (params chosen on train folds only)

| fold | best params | train PF | test PF | test n |
|---|---|---|---|---|
| 0 | `{"fast_ma": 10, "slow_ma": 20, "stop_frac_atr": 1.5, "target_r": 2.0}` | 0.399 | 0.366 | 469 |
| 1 | `{"fast_ma": 10, "slow_ma": 20, "stop_frac_atr": 1.5, "target_r": 2.0}` | 0.385 | 0.409 | 425 |
| 2 | `{"fast_ma": 10, "slow_ma": 20, "stop_frac_atr": 1.5, "target_r": 2.0}` | 0.385 | 0.000 | 0 |

OOS folds with PF >= 1.0: **0**/2 scoring folds

Pooled WF-OOS estimate (params chosen per fold on train only): n=894 · WR=33.9% · PF=0.387 · DD=100.0%

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 645 | 0.378 |
| 1 | 714 | 0.308 |
| 2 | 627 | 0.283 |

## ±20%% perturbation battery

variants: 9 · mean PF: 0.326 · std: 0.032 · stable: **False**
PF list: `[0.3186, 0.3338, 0.3381, 0.3524, 0.3304, 0.2837, 0.3668, 0.2669, 0.3444]`

## Decision

Failed bars: PF 0.32 < 1.3; WR 0.31 < 0.50; DD 100.0% > 20% @1% risk; WF OOS folds 0 < 2; perturbation unstable (mean 0.33 std 0.03); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/BP-MA-CROSS-10-20.json` (sha256 `479d80545697f4d01ffe0a82b667b1e8561249709b6fc589921d6d91c21c7c2b`, n=1994)

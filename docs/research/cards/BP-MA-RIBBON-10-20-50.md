# Backtest card — BP-MA-RIBBON-10-20-50

run_id: `d4b6fcb9a8a5` · decision: **RETIRED**
source: babypips.com/learn/forex/moving-averages (fetched 2026-12-06)
hypothesis: Ordered ribbon (10>20>50 up) defines regime; enter on pullback close toward 20MA band while ribbon ordered; stop 1.5xATR; 2R target.
params (center): `{"ma1": 10, "ma2": 20, "ma3": 50, "atr_stop": 1.2, "target_r": 2.0}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 2044 |
| win rate | 31.12% |
| profit factor | 0.374 |
| expectancy/trade | -34.17 (at 1% risk, $10k start) |
| max drawdown | 100.00% |
| Sharpe-like (per-trade) | -0.360 |
| avg bars held | 6.9 |

## 2x cost stress

PF at doubled costs: **0.227** (n=2044, WR=28.91%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| AUDUSD | 1d | 220 | 27.7% | 0.259 | 93.8 |
| EURJPY | 1d | 220 | 32.7% | 0.375 | 85.9 |
| EURUSD | 1d | 224 | 33.9% | 0.406 | 84.3 |
| GBPUSD | 1d | 232 | 28.0% | 0.307 | 90.5 |
| NZDUSD | 1d | 235 | 28.9% | 0.316 | 91.5 |
| USDCAD | 1d | 230 | 33.5% | 0.344 | 89.5 |
| USDCHF | 1d | 214 | 27.1% | 0.295 | 89.1 |
| USDJPY | 1d | 195 | 30.3% | 0.299 | 88.1 |
| BTCUSDT | 1d | 119 | 34.4% | 0.989 | 11.6 |
| ETHUSDT | 1d | 118 | 36.4% | 1.095 | 12.8 |
| PAXGUSDT | 1d | 37 | 43.2% | 1.318 | 4.4 |

## Walk-forward (params chosen on train folds only)

| fold | best params | train PF | test PF | test n |
|---|---|---|---|---|
| 0 | `{"ma1": 10, "ma2": 20, "ma3": 50, "atr_stop": 1.5, "target_r": 2.0}` | 0.443 | 0.394 | 475 |
| 1 | `{"ma1": 10, "ma2": 20, "ma3": 50, "atr_stop": 1.5, "target_r": 2.0}` | 0.407 | 0.403 | 493 |
| 2 | `{"ma1": 10, "ma2": 20, "ma3": 50, "atr_stop": 1.5, "target_r": 2.0}` | 0.400 | 0.000 | 0 |

OOS folds with PF >= 1.0: **0**/2 scoring folds

Pooled WF-OOS estimate (params chosen per fold on train only): n=968 · WR=33.0% · PF=0.399 · DD=100.0%

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 638 | 0.434 |
| 1 | 696 | 0.357 |
| 2 | 709 | 0.329 |

## ±20%% perturbation battery

variants: 11 · mean PF: 0.374 · std: 0.027 · stable: **False**
PF list: `[0.3736, 0.367, 0.3817, 0.3714, 0.3886, 0.386, 0.3746, 0.3267, 0.4043, 0.3288, 0.4132]`

## Decision

Failed bars: PF 0.37 < 1.3; WR 0.31 < 0.50; DD 100.0% > 20% @1% risk; WF OOS folds 0 < 2; perturbation unstable (mean 0.37 std 0.03); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/BP-MA-RIBBON-10-20-50.json` (sha256 `5c5bf189c107a9f09dc6bd3963925140036b84df99ad30da4c9c745b905bb5b1`, n=2044)

# Backtest card — ICT-FVG-RETRACE

run_id: `eaf619003fb6` · decision: **RETIRED**
source: ICT published concepts (concepts+citations)
hypothesis: Displacement (body >= 1.5xATR) creates 3-candle FVG; limit entry at FVG 50% (consequent encroachment); stop beyond far edge; 2R target.
params (center): `{"displacement_atr": 1.5, "atr_period": 14, "target_r": 1.5, "max_wait_bars": 40}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 158 |
| win rate | 33.54% |
| profit factor | 0.441 |
| expectancy/trade | -42.87 (at 1% risk, $10k start) |
| max drawdown | 55.78% |
| Sharpe-like (per-trade) | -0.398 |
| avg bars held | 6.4 |

## 2x cost stress

PF at doubled costs: **0.271** (n=158, WR=29.75%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| BTCUSDT | 1h | 81 | 38.3% | 0.459 | 33.5 |
| ETHUSDT | 1h | 53 | 26.4% | 0.335 | 30.9 |
| BTCUSDT | 1d | 11 | 27.3% | 0.525 | 4.3 |
| ETHUSDT | 1d | 10 | 30.0% | 0.580 | 4.9 |
| PAXGUSDT | 1d | 3 | 66.7% | 1.936 | 1.4 |

## Walk-forward (params chosen on train folds only)

| fold | best params | train PF | test PF | test n |
|---|---|---|---|---|
| 0 | `{"displacement_atr": 1.5, "atr_period": 14, "target_r": 2.0, "max_wait_bars": 40}` | 0.519 | 0.540 | 46 |
| 1 | `{"displacement_atr": 1.5, "atr_period": 14, "target_r": 2.0, "max_wait_bars": 40}` | 0.623 | 0.571 | 36 |
| 2 | `{"displacement_atr": 1.5, "atr_period": 14, "target_r": 2.0, "max_wait_bars": 40}` | 0.553 | 0.000 | 0 |

OOS folds with PF >= 1.0: **0**/2 scoring folds

Pooled WF-OOS estimate (params chosen per fold on train only): n=82 · WR=31.7% · PF=0.553 · DD=33.8%

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 51 | 0.337 |
| 1 | 62 | 0.574 |
| 2 | 44 | 0.370 |

## ±20%% perturbation battery

variants: 9 · mean PF: 0.420 · std: 0.040 · stable: **False**
PF list: `[0.4411, 0.408, 0.3721, 0.4005, 0.3617, 0.4129, 0.471, 0.435, 0.4775]`

## Decision

Failed bars: n_trades 158 < 200; PF 0.44 < 1.3; WR 0.34 < 0.50; DD 55.8% > 20% @1% risk; WF OOS folds 0 < 2; perturbation unstable (mean 0.42 std 0.04); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/ICT-FVG-RETRACE.json` (sha256 `a9ad85a341930a605e20b97c553579fc4d8a9d7b1dec2307d67c2348775eb09a`, n=158)

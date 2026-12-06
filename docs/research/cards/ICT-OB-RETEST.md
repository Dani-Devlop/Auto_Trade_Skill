# Backtest card — ICT-OB-RETEST

run_id: `bbca83081807` · decision: **RETIRED**
source: ICT published concepts (concepts+citations)
hypothesis: Last opposite candle before displacement = order block; enter on first retest; stop beyond block extreme; 2R target.
params (center): `{"displacement_atr": 1.5, "atr_period": 14, "target_r": 2.0}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 585 |
| win rate | 34.19% |
| profit factor | 0.794 |
| expectancy/trade | -13.27 (at 1% risk, $10k start) |
| max drawdown | 70.00% |
| Sharpe-like (per-trade) | -0.112 |
| avg bars held | 11.8 |

## 2x cost stress

PF at doubled costs: **0.625** (n=585, WR=34.02%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| BTCUSDT | 1h | 243 | 34.2% | 0.709 | 50.8 |
| ETHUSDT | 1h | 235 | 33.6% | 0.792 | 41.4 |
| BTCUSDT | 1d | 42 | 38.1% | 1.173 | 7.1 |
| ETHUSDT | 1d | 52 | 34.6% | 1.018 | 10.7 |
| PAXGUSDT | 1d | 13 | 30.8% | 0.765 | 5.5 |

## Walk-forward (params chosen on train folds only)

| fold | best params | train PF | test PF | test n |
|---|---|---|---|---|
| 0 | `{"displacement_atr": 2.0, "atr_period": 14, "target_r": 2.0}` | 1.245 | 0.288 | 37 |
| 1 | `{"displacement_atr": 1.5, "atr_period": 14, "target_r": 2.0}` | 0.747 | 0.701 | 143 |
| 2 | `{"displacement_atr": 1.5, "atr_period": 14, "target_r": 2.0}` | 0.752 | 0.000 | 0 |

OOS folds with PF >= 1.0: **0**/2 scoring folds

Pooled WF-OOS estimate (params chosen per fold on train only): n=180 · WR=29.4% · PF=0.607 · DD=47.5%

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 199 | 0.958 |
| 1 | 195 | 0.751 |
| 2 | 189 | 0.697 |

## ±20%% perturbation battery

variants: 7 · mean PF: 0.797 · std: 0.039 · stable: **False**
PF list: `[0.7937, 0.8064, 0.7639, 0.7926, 0.8381, 0.7361, 0.8452]`

## Decision

Failed bars: PF 0.79 < 1.3; WR 0.34 < 0.50; DD 70.0% > 20% @1% risk; WF OOS folds 0 < 2; perturbation unstable (mean 0.80 std 0.04); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/ICT-OB-RETEST.json` (sha256 `f3e719626b34ecdeaeceba72f67e68d831219027ad7d53d7a968765f565b2714`, n=585)

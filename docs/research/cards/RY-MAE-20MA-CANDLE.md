# Backtest card — RY-MAE-20MA-CANDLE

run_id: `69cbe70a1059` · decision: **RETIRED**
source: tradingwithrayner.com/price-action-trading (fetched 2026-12-06)
hypothesis: Trend (close>200EMA, EMA rising) + pullback to 20EMA + hammer/engulfing trigger; stop 1 ATR below trigger low; 2R target. Wick-dependent trigger requires OHLC universes for hammer leg (close-only uses engulfing-on-close variant).
params (center): `{"trend_ema": 200, "value_ma": 20, "atr_period": 14, "target_r": 2.0}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 1601 |
| win rate | 31.17% |
| profit factor | 0.338 |
| expectancy/trade | -42.49 (at 1% risk, $10k start) |
| max drawdown | 100.00% |
| Sharpe-like (per-trade) | -0.335 |
| avg bars held | 5.8 |

## 2x cost stress

PF at doubled costs: **0.200** (n=1601, WR=29.11%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| AUDUSD | 1d | 158 | 31.0% | 0.365 | 74.6 |
| EURJPY | 1d | 154 | 34.4% | 0.444 | 68.7 |
| EURUSD | 1d | 174 | 34.5% | 0.313 | 88.1 |
| GBPUSD | 1d | 180 | 31.7% | 0.296 | 86.4 |
| NZDUSD | 1d | 153 | 30.1% | 0.243 | 91.8 |
| USDCAD | 1d | 176 | 19.9% | 0.154 | 94.8 |
| USDCHF | 1d | 174 | 35.1% | 0.306 | 89.5 |
| USDJPY | 1d | 175 | 28.6% | 0.278 | 88.4 |
| BTCUSDT | 1d | 117 | 33.3% | 0.933 | 11.5 |
| ETHUSDT | 1d | 106 | 26.4% | 0.680 | 27.2 |
| PAXGUSDT | 1d | 34 | 61.8% | 2.759 | 4.9 |

## Walk-forward (params chosen on train folds only)

| fold | best params | train PF | test PF | test n |
|---|---|---|---|---|
| 0 | `{"trend_ema": 200, "value_ma": 20, "atr_period": 14, "target_r": 3.0}` | 0.446 | 0.348 | 398 |
| 1 | `{"trend_ema": 200, "value_ma": 20, "atr_period": 14, "target_r": 3.0}` | 0.398 | 0.374 | 416 |
| 2 | `{"trend_ema": 200, "value_ma": 20, "atr_period": 14, "target_r": 3.0}` | 0.363 | 0.000 | 0 |

OOS folds with PF >= 1.0: **0**/2 scoring folds

Pooled WF-OOS estimate (params chosen per fold on train only): n=814 · WR=24.3% · PF=0.361 · DD=100.0%

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 446 | 0.403 |
| 1 | 561 | 0.288 |
| 2 | 588 | 0.335 |

## ±20%% perturbation battery

variants: 9 · mean PF: 0.335 · std: 0.018 · stable: **False**
PF list: `[0.3383, 0.35, 0.3283, 0.3381, 0.3256, 0.3439, 0.3299, 0.2984, 0.3641]`

## Decision

Failed bars: PF 0.34 < 1.3; WR 0.31 < 0.50; DD 100.0% > 20% @1% risk; WF OOS folds 0 < 2; perturbation unstable (mean 0.34 std 0.02); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/RY-MAE-20MA-CANDLE.json` (sha256 `341aa0569c873ccbde5ab6552f0746ad0f1129c933b1b8b22bc77d118241c50b`, n=1601)

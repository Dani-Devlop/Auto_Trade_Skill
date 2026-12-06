# Backtest card — ELDER-TRIPLE-SCREEN

run_id: `808f8fd51330` · decision: **RETIRED**
source: Alexander Elder, The New Trading for a Living (published concepts, citation per R1.3; simplification documented in card)
hypothesis: Weekly trend screen (weekly close > weekly EMA(26), mechanically resampled from daily) + daily trigger (close crossing above EMA(13) in weekly uptrend); stop 1xATR(22); 2R target; Elder 2%/6% risk caps live in risk-manager.
params (center): `{"weekly_ema": 26, "daily_ema": 13, "atr_period": 22, "target_r": 2.0}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 2845 |
| win rate | 29.60% |
| profit factor | 0.301 |
| expectancy/trade | -27.27 (at 1% risk, $10k start) |
| max drawdown | 100.00% |
| Sharpe-like (per-trade) | -0.344 |
| avg bars held | 5.6 |

## 2x cost stress

PF at doubled costs: **0.182** (n=2845, WR=27.42%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| AUDUSD | 1d | 315 | 29.8% | 0.305 | 97.4 |
| EURJPY | 1d | 327 | 29.7% | 0.278 | 98.7 |
| EURUSD | 1d | 311 | 34.7% | 0.366 | 94.5 |
| GBPUSD | 1d | 296 | 26.7% | 0.225 | 98.7 |
| NZDUSD | 1d | 321 | 27.7% | 0.255 | 98.9 |
| USDCAD | 1d | 333 | 25.5% | 0.226 | 98.8 |
| USDCHF | 1d | 305 | 25.9% | 0.194 | 99.4 |
| USDJPY | 1d | 284 | 29.6% | 0.258 | 98.5 |
| BTCUSDT | 1d | 148 | 31.8% | 0.866 | 25.6 |
| ETHUSDT | 1d | 160 | 35.6% | 1.048 | 13.2 |
| PAXGUSDT | 1d | 45 | 51.1% | 1.749 | 3.6 |

## Walk-forward (params chosen on train folds only)

Single-parameter rule (no grid) — full-sample evaluation only.

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 882 | 0.335 |
| 1 | 973 | 0.272 |
| 2 | 986 | 0.300 |

## ±20%% perturbation battery

variants: 9 · mean PF: 0.301 · std: 0.020 · stable: **False**
PF list: `[0.3009, 0.293, 0.2965, 0.3064, 0.3081, 0.3061, 0.3026, 0.2573, 0.3362]`

## Decision

Failed bars: PF 0.30 < 1.3; WR 0.30 < 0.50; DD 100.0% > 20% @1% risk; perturbation unstable (mean 0.30 std 0.02); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/ELDER-TRIPLE-SCREEN.json` (sha256 `06dee73dada7769d38cf223cc51f981e62efb6a37d2ebcb7c106468f896da735`, n=2845)

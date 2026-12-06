# Backtest card — MURPHY-ADX25

run_id: `829e6853fb89` · decision: **RETIRED**
source: John J. Murphy, Technical Analysis of the Financial Markets (published concepts, citation per R1.3)
hypothesis: ADX(14) >= 25 gates trend participation with DI direction; enter with DI on close-of-signal; stop 1.5xATR; 2R target; ADX<20 no trade.
params (center): `{"adx_period": 14, "adx_min": 25.0, "atr_stop": 1.5, "target_r": 2.0}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 2348 |
| win rate | 34.28% |
| profit factor | 0.891 |
| expectancy/trade | -4.03 (at 1% risk, $10k start) |
| max drawdown | 94.13% |
| Sharpe-like (per-trade) | -0.056 |
| avg bars held | 13.6 |

## 2x cost stress

PF at doubled costs: **0.775** (n=2348, WR=34.28%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| BTCUSDT | 1h | 955 | 33.4% | 0.804 | 81.6 |
| ETHUSDT | 1h | 960 | 33.5% | 0.870 | 70.0 |
| BTCUSDT | 1d | 180 | 37.2% | 1.149 | 21.4 |
| ETHUSDT | 1d | 181 | 35.9% | 1.094 | 17.0 |
| PAXGUSDT | 1d | 72 | 44.4% | 1.474 | 7.2 |

## Walk-forward (params chosen on train folds only)

Single-parameter rule (no grid) — full-sample evaluation only.

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 784 | 0.868 |
| 1 | 770 | 0.995 |
| 2 | 794 | 0.819 |

## ±20%% perturbation battery

variants: 9 · mean PF: 0.877 · std: 0.029 · stable: **False**
PF list: `[0.8907, 0.8639, 0.8847, 0.8619, 0.888, 0.8207, 0.9178, 0.8576, 0.9055]`

## Decision

Failed bars: PF 0.89 < 1.3; WR 0.34 < 0.50; DD 94.1% > 20% @1% risk; perturbation unstable (mean 0.88 std 0.03); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/MURPHY-ADX25.json` (sha256 `91408201739eb2d496622d1a68e99508055df6b0114eee5d7b283fb479db0678`, n=2348)

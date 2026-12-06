# Backtest card — TV-SUPERTREND-10-3

run_id: `22e4cbc430d2` · decision: **RETIRED**
source: tradingview.com/scripts/supertrend/ (fetched 2026-12-06)
hypothesis: ATR(10)x3 band flip = entry, band = trailing exit; 2R target variant vs pure trail variant.
params (center): `{"atr_period": 10, "atr_mult": 3.0, "exit_mode": "trail"}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 2712 |
| win rate | 30.57% |
| profit factor | 0.658 |
| expectancy/trade | -17.20 (at 1% risk, $10k start) |
| max drawdown | 99.95% |
| Sharpe-like (per-trade) | -0.131 |
| avg bars held | 15.8 |

## 2x cost stress

PF at doubled costs: **0.512** (n=2712, WR=27.99%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| AUDUSD | 1d | 244 | 29.1% | 0.512 | 65.3 |
| EURJPY | 1d | 250 | 34.0% | 0.638 | 50.4 |
| EURUSD | 1d | 240 | 28.3% | 0.682 | 60.2 |
| GBPUSD | 1d | 251 | 33.1% | 0.440 | 82.6 |
| NZDUSD | 1d | 242 | 33.9% | 0.659 | 51.9 |
| USDCAD | 1d | 260 | 26.9% | 0.563 | 67.8 |
| USDCHF | 1d | 248 | 29.4% | 0.623 | 57.9 |
| USDJPY | 1d | 239 | 30.5% | 0.687 | 55.4 |
| BTCUSDT | 1h | 307 | 28.0% | 0.752 | 44.1 |
| ETHUSDT | 1h | 311 | 28.0% | 0.811 | 35.6 |
| BTCUSDT | 1d | 57 | 40.4% | 2.996 | 5.4 |
| ETHUSDT | 1d | 42 | 47.6% | 2.042 | 3.6 |
| PAXGUSDT | 1d | 21 | 38.1% | 1.360 | 5.2 |

## Walk-forward (params chosen on train folds only)

| fold | best params | train PF | test PF | test n |
|---|---|---|---|---|
| 0 | `{"atr_period": 14, "atr_mult": 3.0, "exit_mode": "trail"}` | 0.829 | 0.649 | 677 |
| 1 | `{"atr_period": 10, "atr_mult": 3.0, "exit_mode": "target2r"}` | 0.738 | 0.549 | 468 |
| 2 | `{"atr_period": 14, "atr_mult": 3.0, "exit_mode": "trail"}` | 0.637 | 0.000 | 0 |

OOS folds with PF >= 1.0: **0**/2 scoring folds

Pooled WF-OOS estimate (params chosen per fold on train only): n=1145 · WR=31.8% · PF=0.597 · DD=99.0%

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 898 | 0.718 |
| 1 | 906 | 0.748 |
| 2 | 897 | 0.576 |

## ±20%% perturbation battery

variants: 5 · mean PF: 0.692 · std: 0.078 · stable: **False**
PF list: `[0.6582, 0.666, 0.6098, 0.7112, 0.8164]`

## Decision

Failed bars: PF 0.66 < 1.3; WR 0.31 < 0.50; DD 100.0% > 20% @1% risk; WF OOS folds 0 < 2; perturbation unstable (mean 0.69 std 0.08); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/TV-SUPERTREND-10-3.json` (sha256 `3df4d5519c10884cb519438202625b13ff2746f6b16ec201249a4e77f91d19bf`, n=2712)

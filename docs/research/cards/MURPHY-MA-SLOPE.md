# Backtest card — MURPHY-MA-SLOPE

run_id: `3eb48ae9e6f0` · decision: **RETIRED**
source: John J. Murphy, Technical Analysis of the Financial Markets (published concepts, citation per R1.3)
hypothesis: SMA(50) with slope confirmation defines trend; enter on 3-bar pullback toward SMA in confirmed trend; stop 1.5xATR(22, close-to-close proxy on close-only data); 2R target.
params (center): `{"sma": 50, "slope_lookback": 5, "atr_period": 22, "stop_frac_atr": 1.2, "target_r": 2.0}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 1929 |
| win rate | 30.53% |
| profit factor | 0.328 |
| expectancy/trade | -37.36 (at 1% risk, $10k start) |
| max drawdown | 100.00% |
| Sharpe-like (per-trade) | -0.362 |
| avg bars held | 6.5 |

## 2x cost stress

PF at doubled costs: **0.197** (n=1929, WR=28.25%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| AUDUSD | 1d | 200 | 31.0% | 0.402 | 79.9 |
| EURJPY | 1d | 210 | 33.3% | 0.331 | 89.3 |
| EURUSD | 1d | 241 | 30.3% | 0.292 | 93.9 |
| GBPUSD | 1d | 216 | 21.8% | 0.209 | 94.9 |
| NZDUSD | 1d | 218 | 31.6% | 0.313 | 92.0 |
| USDCAD | 1d | 201 | 27.4% | 0.214 | 95.2 |
| USDCHF | 1d | 219 | 29.7% | 0.315 | 89.7 |
| USDJPY | 1d | 213 | 33.8% | 0.294 | 94.1 |
| BTCUSDT | 1d | 91 | 38.5% | 1.175 | 13.3 |
| ETHUSDT | 1d | 87 | 32.2% | 0.908 | 20.2 |
| PAXGUSDT | 1d | 33 | 39.4% | 1.107 | 5.4 |

## Walk-forward (params chosen on train folds only)

| fold | best params | train PF | test PF | test n |
|---|---|---|---|---|
| 0 | `{"sma": 50, "slope_lookback": 5, "atr_period": 22, "stop_frac_atr": 1.5, "target_r": 2.0}` | 0.412 | 0.337 | 459 |
| 1 | `{"sma": 50, "slope_lookback": 5, "atr_period": 22, "stop_frac_atr": 1.5, "target_r": 2.0}` | 0.371 | 0.377 | 478 |
| 2 | `{"sma": 50, "slope_lookback": 5, "atr_period": 22, "stop_frac_atr": 1.5, "target_r": 2.0}` | 0.357 | 0.000 | 0 |

OOS folds with PF >= 1.0: **0**/2 scoring folds

Pooled WF-OOS estimate (params chosen per fold on train only): n=937 · WR=31.9% · PF=0.356 · DD=100.0%

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 593 | 0.358 |
| 1 | 655 | 0.326 |
| 2 | 675 | 0.304 |

## ±20%% perturbation battery

variants: 11 · mean PF: 0.330 · std: 0.029 · stable: **False**
PF list: `[0.3284, 0.2989, 0.3232, 0.3295, 0.3286, 0.3385, 0.3424, 0.3013, 0.3952, 0.288, 0.3518]`

## Decision

Failed bars: PF 0.33 < 1.3; WR 0.31 < 0.50; DD 100.0% > 20% @1% risk; WF OOS folds 0 < 2; perturbation unstable (mean 0.33 std 0.03); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/MURPHY-MA-SLOPE.json` (sha256 `ebb37544213738ea276d5fe34b51f7e32d4739cdc2599c808b4d87adc4e14373`, n=1929)

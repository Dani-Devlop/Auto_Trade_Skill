# Backtest card — ICT-SWEEP-RECLAIM

run_id: `3066077b3064` · decision: **RETIRED**
source: ICT published concepts (charter/lecture material, concepts+citations per R1.3); TradingView SMC descriptions blocked (404/403 recorded)
hypothesis: Wick sweep of 20-bar swing extreme then close back inside => reversal entry, stop beyond sweep extreme, 2R target.
params (center): `{"swing_len": 20, "target_r": 1.5}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 2415 |
| win rate | 38.26% |
| profit factor | 0.655 |
| expectancy/trade | -11.48 (at 1% risk, $10k start) |
| max drawdown | 99.85% |
| Sharpe-like (per-trade) | -0.210 |
| avg bars held | 5.5 |

## 2x cost stress

PF at doubled costs: **0.467** (n=2415, WR=37.43%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| BTCUSDT | 1h | 1005 | 39.5% | 0.597 | 96.8 |
| ETHUSDT | 1h | 920 | 39.8% | 0.715 | 86.9 |
| BTCUSDT | 1d | 212 | 33.0% | 0.690 | 39.2 |
| ETHUSDT | 1d | 203 | 32.0% | 0.670 | 39.3 |
| PAXGUSDT | 1d | 75 | 34.7% | 0.640 | 23.4 |

## Walk-forward (params chosen on train folds only)

| fold | best params | train PF | test PF | test n |
|---|---|---|---|---|
| 0 | `{"swing_len": 20, "target_r": 2.0}` | 0.735 | 0.707 | 552 |
| 1 | `{"swing_len": 20, "target_r": 2.0}` | 0.676 | 0.693 | 587 |
| 2 | `{"swing_len": 20, "target_r": 2.0}` | 0.703 | 0.000 | 0 |

OOS folds with PF >= 1.0: **0**/2 scoring folds

Pooled WF-OOS estimate (params chosen per fold on train only): n=1139 · WR=32.7% · PF=0.699 · DD=96.0%

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 789 | 0.691 |
| 1 | 776 | 0.671 |
| 2 | 848 | 0.605 |

## ±20%% perturbation battery

variants: 5 · mean PF: 0.655 · std: 0.032 · stable: **False**
PF list: `[0.6548, 0.6499, 0.6574, 0.6113, 0.7013]`

## Decision

Failed bars: PF 0.65 < 1.3; WR 0.38 < 0.50; DD 99.8% > 20% @1% risk; WF OOS folds 0 < 2; perturbation unstable (mean 0.65 std 0.03); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/ICT-SWEEP-RECLAIM.json` (sha256 `bfb56d55b30ea1ce7d412b20452133880818661ecdb845c6f9437f37fb4ecb7d`, n=2415)

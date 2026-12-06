# Backtest card — SMB-FAILED-BREAK

run_id: `37f60ec119f2` · decision: **RETIRED**
source: smbtraining.com Range Break Trading cheat-sheet PDF (fetched 2026-12-06)
hypothesis: Break then close back inside = failed break; enter reversal on first close back into range; stop beyond failed extreme; target other range end.
params (center): `{"range_hours": 4, "max_wait_bars": 6}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 1811 |
| win rate | 36.66% |
| profit factor | 0.533 |
| expectancy/trade | -9.73 (at 1% risk, $10k start) |
| max drawdown | 98.68% |
| Sharpe-like (per-trade) | -0.255 |
| avg bars held | 2.8 |

## 2x cost stress

PF at doubled costs: **0.357** (n=1811, WR=32.03%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| BTCUSDT | 1h | 926 | 35.3% | 0.507 | 90.7 |
| ETHUSDT | 1h | 885 | 38.1% | 0.561 | 86.2 |

## Walk-forward (params chosen on train folds only)

| fold | best params | train PF | test PF | test n |
|---|---|---|---|---|
| 0 | `{"range_hours": 6, "max_wait_bars": 6}` | 0.651 | 0.551 | 398 |
| 1 | `{"range_hours": 6, "max_wait_bars": 6}` | 0.646 | 0.490 | 344 |
| 2 | `{"range_hours": 6, "max_wait_bars": 6}` | 0.520 | 0.000 | 0 |

OOS folds with PF >= 1.0: **0**/2 scoring folds

Pooled WF-OOS estimate (params chosen per fold on train only): n=742 · WR=36.7% · PF=0.520 · DD=83.4%

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 612 | 0.534 |
| 1 | 603 | 0.520 |
| 2 | 595 | 0.549 |

## ±20%% perturbation battery

variants: 5 · mean PF: 0.534 · std: 0.037 · stable: **False**
PF list: `[0.5335, 0.4865, 0.5839, 0.5534, 0.5153]`

## Decision

Failed bars: PF 0.53 < 1.3; WR 0.37 < 0.50; DD 98.7% > 20% @1% risk; WF OOS folds 0 < 2; perturbation unstable (mean 0.53 std 0.04); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/SMB-FAILED-BREAK.json` (sha256 `5289b047eec6c36901210232e928aab1aba87e9e7400bf11770fb3c5135d1519`, n=1811)

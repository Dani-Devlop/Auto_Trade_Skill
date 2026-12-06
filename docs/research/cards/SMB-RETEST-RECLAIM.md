# Backtest card — SMB-RETEST-RECLAIM

run_id: `54c198c262fc` · decision: **RETIRED**
source: smbtraining.com Range Break Trading cheat-sheet PDF (fetched 2026-12-06)
hypothesis: After range break, retest of breakout level + TURN candle (close in break direction) => entry; stop below turn candle; 2R target.
params (center): `{"range_hours": 4, "max_retest_bars": 4, "target_r": 2.0}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 1257 |
| win rate | 33.65% |
| profit factor | 0.639 |
| expectancy/trade | -12.88 (at 1% risk, $10k start) |
| max drawdown | 96.57% |
| Sharpe-like (per-trade) | -0.207 |
| avg bars held | 3.6 |

## 2x cost stress

PF at doubled costs: **0.444** (n=1257, WR=31.58%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| BTCUSDT | 1h | 622 | 33.9% | 0.598 | 85.2 |
| ETHUSDT | 1h | 635 | 33.4% | 0.681 | 80.9 |

## Walk-forward (params chosen on train folds only)

| fold | best params | train PF | test PF | test n |
|---|---|---|---|---|
| 0 | `{"range_hours": 4, "max_retest_bars": 6, "target_r": 2.0}` | 0.638 | 0.612 | 351 |
| 1 | `{"range_hours": 4, "max_retest_bars": 6, "target_r": 2.0}` | 0.554 | 0.720 | 372 |
| 2 | `{"range_hours": 4, "max_retest_bars": 6, "target_r": 2.0}` | 0.666 | 0.000 | 0 |

OOS folds with PF >= 1.0: **0**/2 scoring folds

Pooled WF-OOS estimate (params chosen per fold on train only): n=723 · WR=33.5% · PF=0.666 · DD=83.0%

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 434 | 0.746 |
| 1 | 408 | 0.549 |
| 2 | 415 | 0.624 |

## ±20%% perturbation battery

variants: 7 · mean PF: 0.621 · std: 0.028 · stable: **False**
PF list: `[0.6389, 0.5847, 0.5967, 0.6442, 0.6363, 0.595, 0.6514]`

## Decision

Failed bars: PF 0.64 < 1.3; WR 0.34 < 0.50; DD 96.6% > 20% @1% risk; WF OOS folds 0 < 2; perturbation unstable (mean 0.62 std 0.03); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/SMB-RETEST-RECLAIM.json` (sha256 `7b6297e3bb39ea794dc61aa76f7e084148f62768491b74cc82af76804df6c00a`, n=1257)

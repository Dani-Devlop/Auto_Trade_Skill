# Backtest card — ORB-S-30M

run_id: `f043d4251268` · decision: **RETIRED**
source: chartinglens.com/blog/opening-range-breakout-strategy (supplementary via search, fetched 2026-12-06)
hypothesis: Opening range (first 4x1h bars of UTC day for 24/7 crypto; 30m where data allows); enter on close beyond range; stop opposite side; 2R; source states 40-60% WR expectation (claim).
params (center): `{"range_bars": 4, "range_hours": 4, "target_r": 2.0, "volume_filter": true}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 1703 |
| win rate | 39.75% |
| profit factor | 0.818 |
| expectancy/trade | -6.19 (at 1% risk, $10k start) |
| max drawdown | 80.55% |
| Sharpe-like (per-trade) | -0.084 |
| avg bars held | 9.0 |

## 2x cost stress

PF at doubled costs: **0.658** (n=1703, WR=36.58%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| BTCUSDT | 1h | 853 | 39.6% | 0.769 | 65.6 |
| ETHUSDT | 1h | 850 | 39.9% | 0.874 | 46.8 |

## Walk-forward (params chosen on train folds only)

Single-parameter rule (no grid) — full-sample evaluation only.

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 555 | 0.842 |
| 1 | 558 | 0.807 |
| 2 | 590 | 0.802 |

## ±20%% perturbation battery

variants: 7 · mean PF: 0.816 · std: 0.006 · stable: **False**
PF list: `[0.8182, 0.8182, 0.8182, 0.8068, 0.8266, 0.8119, 0.8124]`

## Decision

Failed bars: PF 0.82 < 1.3; WR 0.40 < 0.50; DD 80.5% > 20% @1% risk; perturbation unstable (mean 0.82 std 0.01); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/ORB-S-30M.json` (sha256 `639f62612f4dda28ec73f06e243621a7375201818f0dbe678ee042795ba965df`, n=1703)

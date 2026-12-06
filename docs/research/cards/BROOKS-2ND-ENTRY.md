# Backtest card — BROOKS-2ND-ENTRY

run_id: `df09cb138ea8` · decision: **RETIRED**
source: Al Brooks, Trading Price Action series (published concepts, citation per R1.3; mechanical simplification documented in card)
hypothesis: Trend = 20EMA slope + closes on trend side; second pullback (second entry) with close back in trend direction => entry; stop below second-entry extreme; 2R target.
params (center): `{"ema": 20, "max_pullback_bars": 8, "target_r": 2.0}`

## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)

| metric | value |
|---|---|
| trades | 473 |
| win rate | 32.98% |
| profit factor | 0.516 |
| expectancy/trade | -47.05 (at 1% risk, $10k start) |
| max drawdown | 93.00% |
| Sharpe-like (per-trade) | -0.273 |
| avg bars held | 18.9 |

## 2x cost stress

PF at doubled costs: **0.374** (n=473, WR=32.56%) — bar: >= 1.0

## Per-symbol breakdown

| symbol | TF | n | WR | PF | DD%% |
|---|---|---|---|---|---|
| AUDUSD | 1d | 56 | 26.8% | 0.379 | 36.4 |
| EURJPY | 1d | 54 | 33.3% | 0.489 | 28.0 |
| EURUSD | 1d | 58 | 34.5% | 0.450 | 35.8 |
| GBPUSD | 1d | 32 | 25.0% | 0.397 | 19.4 |
| NZDUSD | 1d | 58 | 37.9% | 0.698 | 18.9 |
| USDCAD | 1d | 57 | 40.4% | 0.653 | 22.8 |
| USDCHF | 1d | 41 | 39.0% | 0.553 | 23.6 |
| USDJPY | 1d | 52 | 26.9% | 0.332 | 40.6 |
| BTCUSDT | 1d | 26 | 26.9% | 0.698 | 9.1 |
| ETHUSDT | 1d | 25 | 36.0% | 1.083 | 5.1 |
| PAXGUSDT | 1d | 14 | 28.6% | 0.701 | 5.2 |

## Walk-forward (params chosen on train folds only)

Single-parameter rule (no grid) — full-sample evaluation only.

## Sub-period stability (chronological thirds)

| third | n | PF |
|---|---|---|
| 0 | 155 | 0.460 |
| 1 | 158 | 0.624 |
| 2 | 177 | 0.503 |

## ±20%% perturbation battery

variants: 7 · mean PF: 0.524 · std: 0.042 · stable: **False**
PF list: `[0.5165, 0.5164, 0.6089, 0.4825, 0.5384, 0.4867, 0.5176]`

## Decision

Failed bars: PF 0.52 < 1.3; WR 0.33 < 0.50; DD 93.0% > 20% @1% risk; perturbation unstable (mean 0.52 std 0.04); sub-period OK thirds 0 < 2.

Trades evidence: `docs/research/trades/BROOKS-2ND-ENTRY.json` (sha256 `a90f91cd5e8bba8bbc20834b0859085e26dab8ba8fb134657d943e9177f651b1`, n=473)

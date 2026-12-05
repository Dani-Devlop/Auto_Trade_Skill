---
name: chart-surgery
description: W1→M1 top-down zone/trigger/invalidation pipeline
---

# chart-surgery

Top-down price-action pipeline over lists of `Candle` (pure functions,
stdlib only, deterministic). Reads W1 -> M1 candles, marks zones (fair
value gaps, order blocks, demand/supply, S/R, liquidity pools), detects
lowest-timeframe entry triggers, and emits the surgery dict consumed by
strategy-library and the gate engine.

## Pipeline (run_surgery)

1. Bias per timeframe via `market_regime.bias_map`.
2. Zones from H4/H1, refined with M15 (`find_zones`: FVG + order blocks +
   demand/supply, prob heuristics 0.55..0.75, confluence bump +0.05).
3. Trigger scan lowest-first (M1 -> M5 -> M15 -> H1 -> H4): bullish/bearish
   engulfing or pin bar whose low/high touches a demand/supply-type zone.
4. Displacement check on M15/M5: max body/range ratio, present at >= 0.6.
5. Invalidation = triggering zone boundary +/- 0.2*ATR(M5).

## Output shape (run_surgery)

```json
{
  "symbol": "EURUSD",
  "bias": {"W1": "up", "D1": "up", "H4": "up", "H1": "up", "M15": "range", "M5": "range"},
  "direction_hint": "long",
  "zones": [
    {"kind": "demand", "tf": "M15", "top": 98.2, "bottom": 97.5,
     "prob": 0.7, "note": "fractal low at index 4 precedes up-move"}
  ],
  "displacement": {"ratio": 0.71, "present": true, "tf": "M15"},
  "trigger": {"type": "engulfing_bull", "tf": "M15", "price": 99.7,
              "direction": "long", "confirmed": true, "zone_kind": "demand",
              "zone_top": 98.2, "zone_bottom": 97.5, "pattern_tf": "M15"},
  "invalidation": 97.48,
  "notes": ["..."]
}
```

- `bias`, `zones[]`, `trigger`, `invalidation` are the fields downstream
  code relies on; `trigger` is null when nothing qualified and
  `invalidation` is then null too.
- Zone `kind` values: `demand | supply | OB_bull | OB_bear | FVG_bull |
  FVG_bear | SR | liquidity`.
- `trigger.tf` is the zone's timeframe; `trigger.pattern_tf` names the
  timeframe where the candlestick pattern printed.
- Entries may go as low as M1 when the lower timeframes are provided, but
  they must NEVER be cost-negative: every candidate is re-checked against
  the full `Costs` model (spread, commission, swap, slippage, funding) by
  the gate engine before anything is tradable.

## Helper detectors

- `find_fractals(candles, left=2, right=2)` -> `(index, "high"|"low", price)`
- `find_fvg(candles)` -> 3-candle gap dicts (`FVG_bull` when
  `candles[i-2].high < candles[i].low`; mirrored bearish)
- `find_order_blocks(candles, body_ratio=0.6)` -> last opposite-colour
  candle before a displacement move
- `find_sr_levels(candles, tolerance_frac=0.001)` -> clustered S/R,
  `prob = touches/5` clamped 0.3..0.9
- `find_liquidity_pools(candles, tolerance_frac=0.0005)` -> equal highs
  (note `buy-side`) / equal lows (note `sell-side`)
- `detect_trigger(candles, zones)` -> trigger dict or None

## Visual review contract

`load_chart_image(path)` marks a screenshot from any free chart site as
SUPPORTING evidence only (status `supporting-evidence-only`). The
multimodal review happens agent-side outside this module and must never
be the sole reason for an entry.

## Example call

```python
import bootstrap  # once, before any plain module import
import chart_surgery

surgery = chart_surgery.run_surgery(candles_by_tf, "EURUSD")
zones = surgery["zones"]
trigger = surgery["trigger"]
invalidation = surgery["invalidation"]
```

---
name: market-regime
description: trend/bias/range classification per timeframe; feeds gate G1
---

# market-regime

Deterministic, stdlib-only regime module. Classifies each timeframe's
candles into `up` / `down` / `range`, scores trend strength, and provides
the conservative multi-timeframe alignment check consumed by gate G1.
Pure functions of the candle lists: no network, no randomness, no
third-party imports.

## Inputs

- `candles: list[Candle]` (`common.models.Candle`), oldest first, one list
  per timeframe.
- `bias_map` / `aligns` take a dict `{tf: list[Candle]}` or
  `{tf: trend}` respectively; timeframes are `W1 D1 H4 H1 M15 M5 M1`.

## Outputs

- `classify(candles)` -> dict:
  - `trend`: `"up" | "down" | "range"` (up when `ema20 > ema50 > ema200`
    and the ema20 slope over its last 5 values is positive; down mirrored;
    otherwise range)
  - `strength`: 0..1 (`|ema20-ema50|/atr`, clamped; 0.0 when atr is 0)
  - `atr`: Wilder ATR(14)
  - `ema20`, `ema50`, `ema200`: last EMA values (EMA seeded with SMA)
  - `ema200_partial`: True when fewer than 200 candles (ema200 then
    computed over the available data)
  - `bars`: candle count
- `bias_map(candles_by_tf)` -> `{tf: trend}`
- `aligns(bias_by_tf, direction)` -> bool. Gate G1 contract: W1 and D1
  must match the direction (`long` -> `up`, `short` -> `down`);
  `range` never matches; missing W1/D1 fails; H4 must not be opposite
  (`range` allowed).

## Example call

```python
import bootstrap  # once, before any plain module import
import market_regime

regime = market_regime.classify(d1_candles)
bias = market_regime.bias_map({"W1": w1_candles, "D1": d1_candles,
                               "H4": h4_candles, "H1": h1_candles})
if market_regime.aligns(bias, "long"):
    ...  # G1 multi-timeframe alignment satisfied for long setups
```

## Agent rules

- Treat `range` as no directional opinion; do not force trades through it.
- Compute the regime from the same candle data handed to chart-surgery so
  bias and zones stay consistent.
- `strength` is a confidence input for strategy votes, never a license to
  skip the gate engine.

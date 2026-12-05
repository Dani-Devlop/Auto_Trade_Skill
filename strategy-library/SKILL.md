---
name: strategy-library
description: independent strategy votes + consensus; PA core with ICT/SMC evidence
---

# strategy-library

Independent price-action strategies vote on the chart-surgery output;
consensus helpers aggregate the votes and `synthesize_candidate`
assembles the candidate dict consumed by the gate engine. Stdlib only,
deterministic, no external signals, no secrets.

## Strategies (independent; exactly one vote each)

- `zone-retest` (`ZoneRetestStrategy`): surgery `direction_hint` plus the
  lowest-TF close inside/near (within 0.3*ATR) an unmitigated demand zone
  -> long; supply zone -> short. Confidence = zone prob. Reasons cite the
  zone kind/tf.
- `break-retest` (`BreakRetestStrategy`): lowest-TF close beyond the most
  recent fractal high/low, then a later close back within 0.2*ATR of that
  level -> vote in the break direction, confidence 0.6.
- `liquidity-sweep` (`LiquiditySweepStrategy`): equal highs swept (high
  exceeds the pool top, close rejected back below within tolerance) ->
  short; equal lows swept -> long. Confidence 0.55 + 0.2 when surgery
  reports displacement.
- `trend-pullback` (`TrendPullbackStrategy`): regime trend up and close
  within 0.5*ATR of ema20 -> long (mirrored short). Confidence = regime
  strength.

`direction` None means no opinion; every strategy abstains rather than
guessing.

## Consensus

- `consensus_count(votes, direction)` -> int, counted once per strategy
  name (strategies are independent; duplicate names dedupe).
- `agree_directions(votes)` -> `{direction: [strategy names]}`.
- `synthesize_candidate(symbol, surgery, votes, entry, stop, target,
  hit_prob, costs=None)` -> candidate dict for the gate engine:
  `{symbol, direction, entry, stop, target, hit_prob, rr, zone_tf,
  trigger_tf, confluence_evidence, strategy_votes, bias_by_tf,
  external: False, source: None, costs}` with
  `rr = |target-entry| / |entry-stop|` (0.0 when stop == entry).

## Example

```python
import bootstrap  # once, before any plain module import
import strategies

votes = strategies.evaluate_all(surgery, candles_by_tf, regime)
n_long = strategies.consensus_count(votes, "long")
candidate = strategies.synthesize_candidate(
    "EURUSD", surgery, votes, entry=100.0, stop=98.0, target=110.0,
    hit_prob=0.6)
```

## Rules

- Strategies never move stops/targets or size positions; they only vote.
- The PA core here is self-derived: external signal sources never enter
  this module. `synthesize_candidate` always emits `external: False` and
  `source: None`; anything external must pass gate G12 (own-backtest
  validation) elsewhere before it can influence a decision.
- Candidates must never be cost-negative; the gate engine re-checks every
  candidate against the full `Costs` model.

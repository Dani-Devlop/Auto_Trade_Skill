---
name: signal-ingest
description: external signal parsers; candidates only, never trust
---

# Signal Ingest

Turns raw external messages (telegram, youtube, instagram, x, web) into
structured signal candidates. A candidate is a PROPOSAL ONLY. It is never
trusted, never sized and never traded directly: every candidate must pass the
full gate engine, including gate G12 (own-backtest validation of the source).
Never trust claimed performance (doctrine section 1.2).

## 1. Register 20-100 sources

```python
import signal_ingest

reg = signal_ingest.SourceRegistry(max_sources=100)   # cap between 20 and 100
reg.add_source("tg-alpha", "telegram", "Alpha FX Channel")
reg.add_source("yt-beta", "youtube", "Beta Trader Videos")
# unknown types raise ValueError; source #101 raises ValueError (registry full)
```

Persist and reload:

```python
reg.save("state/sources.json")
reg = signal_ingest.SourceRegistry.from_file("state/sources.json")
```

Only known types are accepted: telegram, youtube, instagram, x, web.

## 2. Ingest messages into candidates

```python
seen = set()  # keep across runs to suppress duplicates
cand = signal_ingest.ingest_message(reg, "tg-alpha", text, ts, seen)
```

- Returns `None` for unparsable text (no symbol or no direction keyword).
- Returns `None` for a duplicate already seen for the same
  source/symbol/direction/entry/day (sha1 dedupe key); duplicates never
  overwrite earlier entries.
- Otherwise returns a candidate dict:
  `{source, symbol, direction, entry, sl, tp, ts, dedupe_key, external: True}`.
- The source id must be registered (KeyError otherwise).

## 3. Score sources with OUR OWN backtest (G12 input)

```python
score = signal_ingest.backtest_source_score(signals, candles, cost_frac=0.0004)
reg.mark_score("tg-alpha", score, len(signals))
```

- Fixed RR-3 bracket simulation over the symbol's own candles, per-trade
  costs applied; fewer than 20 evaluated trades halves the score
  (insufficient history penalty).
- Store the score on the SourceRecord; the gate engine blocks sources whose
  score is below the configured G12 minimum.

## Rules

1. Register between 20 and 100 sources before relying on the pipeline.
2. Log every candidate to the journal, including WAIT and BLOCK outcomes.
3. A candidate only becomes a trade idea after the full gate engine passes
   it, including G12 own-backtest validation of the source.

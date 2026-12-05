---
name: learning
description: rule extraction -> own backtest -> promote/retire; never copy signals
---

# Learning

Learns RULES from educational material (the books, youtube channels, sites
and free data sources listed in `seed_sources.json`). It never copies signals
and never copies claimed backtest results: every extracted rule is
re-verified with our own deterministic backtester before it may influence any
decision (doctrine section 1.2).

## Pipeline

```python
import learning

items = learning.run_pipeline(text, candles, source="book")
# each item: {id, text, source, metrics, decision, decision_reason}
# decisions: "promote" | "keep_testing" | "retire"; promote items come first
```

1. `extract_rule_candidates(text, source)` — sentence split (. ! ? newline),
   marker filter (when / if / enter / exit / buy / sell / stop / target /
   break above / break below / reject / confirm / retest / sweep / engulf),
   15..240 chars, stable sha1-based ids ("rule-<sha1[0:8]>"), deduped by
   normalized text.
2. `evaluate_candidate(candidate, candles, backtest_fn=None)` — default
   evaluator is a deterministic momentum rule (close vs close[5] and
   mean(close[-20:])) with a 1.5xATR(14) stop and an RR-2 bracket; returns
   trades / wins / win_rate / profit_factor / expectancy / max_dd_pct.
3. `promote_or_retire(metrics, min_trades=200, min_pf=1.3, min_win_rate=0.5)`
   — below min trades: "keep_testing"; meets both thresholds: "promote";
   otherwise "retire".

## Seed sources

`learning.load_seed_sources()` returns the curated `seed_sources.json`
(books / youtube / sites / free_data). Learn rules from these; never copy
their signals or claimed performance.

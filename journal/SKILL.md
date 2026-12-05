---
name: journal
description: log everything - candidates, trades, MFE/MAE, weekly reviews, drift, retirement
---

# Journal

Append-only operational memory. If it happened, it is logged.

## Files (created lazily under the base dir)

- `candidates.jsonl` — EVERY candidate, including WAIT and BLOCK outcomes,
  with gate scores and reasons.
- `trades.jsonl` — every trade with pnl, MFE/MAE, `followed_plan` flag and
  `opened_ts` / `closed_ts` timestamps.
- `events.jsonl` — lifecycle events via `append_event(kind, payload)`.
- `retired_rules.json` — JSON list of `{"rule", "reason", "ts"}`.

## Usage

```python
from journal import Journal

j = Journal("state/journal")            # dirs created automatically
j.append_candidate(decision_dict)       # PASS / WAIT / BLOCK, all of them
j.append_trade(trade_dict)
j.append_event("gate_block", {"symbol": "USDJPY"})

j.weekly_review(now=None)               # week_start, trades, wins, losses,
                                        # win_rate, total_pnl, mfe_sum, mae_sum
j.drift_check(baseline_win_rate=0.55, window=30)
j.monthly_adherence(2024, 1)            # followed_plan adherence; missing key
                                        # counts as "unknown" and not followed
j.retire_rule("momentum_v1", "degraded")
j.is_retired("momentum_v1")
```

File I/O is robust: parent directories are created automatically and
empty/corrupt lines are skipped when reading. Reviews assign a trade to a
period via `closed_ts`, falling back to `opened_ts`. Retirement state
persists across Journal instances because it lives in `retired_rules.json`.

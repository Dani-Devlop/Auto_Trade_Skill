# 04 — Daily reconciliation (BUILD-ONLY)

## Purpose

Every independent ledger in the campaign is cross-checked daily. A mismatch
between ANY two ledgers is a first-class incident (Telegram alert + exit 1),
because the project's honesty contract depends on counters that reconcile
exactly.

## Ledger graph

| Ledger | Source | Cross-checked against |
| --- | --- | --- |
| Shadow journal | data/forward/shadow/shadow_journal.jsonl (sha256 chain) | shadow_track_record.json n + sum_r |
| Forward counters | data/forward/counters.json forward_paper_trades / research_trades | last-row n sum of cells_v14.jsonl per track group |
| Broker demo account | broker_spread_snapshots.jsonl ACCOUNT snapshots (balance/equity) | informational baseline (3000.0 expected on demo) |
| Journal integrity | -- | sha256 chain recompute (R52) |

`scripts/v45_reconcile.py` performs all four checks read-only and writes
data/forward/reports/v45_reconcile.json each run (regenerated, single file).

## Cadence + wiring

Daily child in pipeline_loop.sh (GB2 wiring: reconcile every 6h; the daily
§T report carries the latest reconcile status line). Alert on any mismatch:
scrubbed Telegram, non-blocking, exit code 1.

## Known-benign mismatches (disclosed in advance)

- cells_v14.jsonl appends rows each executor cycle; the LAST row per scenario
  is authoritative. Reconcile uses last-row semantics — an in-flight cycle
  (mid-write) can produce a transient off-by-one cycle difference; the next
  run clears it. A mismatch persisting across two consecutive runs is real.
- The broker ACCOUNT snapshot errors ("error": {...balance...}) are parsed
  from the bridge's error payloads verbatim — a missing snapshot is reported
  as null, never invented.

## What reconcile never does

- Never repairs data. A mismatch is reported; fixing requires a root-cause
  patch committed through GitHub (source=GitHub), never an in-place edit
  (R2: state never rewritten; recompute-only).

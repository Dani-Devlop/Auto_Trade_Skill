# v44 FA7 — INTEGRITY + DASHBOARD (checkpoint, 2026-12-19 cycle)

## Test suites

| suite | result | note |
| --- | --- | --- |
| pytest (`tests/`, excl. 2 standalone checkers) | **335 / 0** | 323 carried (v43) + 12 NEW v44 gate-action tests (R50 never-pre-apply, executor fail-open, prefix-match regression, bar-constant import) |
| `tests/test_paths_v39.py` (standalone) | **7 / 7 PASS** | paths contract (v37 AC6/v38 AD6 carries) |
| `tests/test_merge_integrity_v39.py` (standalone) | **16 / 17 PASS** | the 1 fail is the device-fetch check — SSH sandbox-blocked this cycle, SAME skip-with-reason disclosed since v39 (not a regression; rides the first reachable window) |

## Secret scan

- Real-credential patterns (GH token `ghp_*`, TG bot token, MT5 password,
  MT5 investor password, bot id): **0 matches** across the repo.
- One DEMO login id (MetaQuotes-Demo account number) appears in PRE-EXISTING
  device journal excerpts / checkpoint notes (M1-M5 era, committed long ago):
  disclosed as documentation, not a live secret; no action beyond this note
  (ROTATE NOW remains an owner word, not a code default).

## Counters + books

- `historical_replays_total_all_phases = 8,125,655` EXACT (never rewritten,
  never summed) + `forward_and_historical_never_summed: true` flag verbatim.
- Forward counters monotonic vs the last device push (2026-12-18T10:37Z
  mirror); no new device data arrived this cycle (SSH blocked) — nothing
  invented.
- Prereg sha16 for Track T2 (`7d31c8d9144bb1ea`) re-verified in code (v44
  verify script + gate-action tests reference it; v43 binding unchanged).

## Dashboard

- `scripts/v28_d9_dashboard.py` regenerated `docs/dashboard/index.html`
  (17,735 bytes) from the refreshed autofire artifact (2026-12-18T17:04Z
  last-known run): 23 counted / 0 at n>=30 / 0 candidates; boundary dates
  (A ~12-29, H34 ~12-30); pre-staged engines noted.

## Repo hygiene

- New untracked device-mirror runtime files (alerts state, heartbeats,
  autofire artifact, closed-loop ledger) — the pusher owns their commit
  cadence; this cycle commits the intentional v44 artifacts only, plus the
  refreshed `data/forward/v38_autofire_latest.json` and dashboard.
- pass-set = 0 everywhere: no order code path can run (R1); demo-activation
  switch state LOCKED (rc=7 invariant, v43 EA5 carried).

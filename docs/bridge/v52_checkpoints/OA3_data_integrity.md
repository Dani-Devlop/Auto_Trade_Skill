# PHASE 5A (v52) OA3 — DATA INTEGRITY: NO-LOOKAHEAD + QUARANTINE + PROVENANCE

## Enforcement artifacts
- `scripts/v52_onchain_features.py` — the ONLY sanctioned join path for on-chain
  features; strict `feature_ts < signal_ts` (equal-ts row NEVER returned),
  `max_age_s` staleness quarantine returns None (never carry-forward), missing
  feature returns None (never zero-fill), ts parse fails closed on non-UTC-Z.
- `tests/test_v52_oa3_no_lookahead.py` — 9 tests, ALL PASS (sandbox pytest):
  equal-ts pin; latest-usable pick; quarantine boundary (age==max_age usable,
  age>max_age None); missing-feature None; pre-history None; fail-closed ts
  (""/None/no-Z/unparseable → ValueError); malformed-row skip+count; staleness
  report; provenance aggregation.

## Provenance audit
`provenance_log.jsonl` (append-only, one row per HTTP call): ts_utc, source,
host, status, latency_ms, bytes, note. `provenance_summary()` aggregates
calls/ok/bytes/max-latency per source for OH4 audit. First runs: 49–84 calls,
all logged, zero unlogged synthetic values.

## Quarantine policy (declared)
- stale (> 5400s default) → consumers see None (feature MISSING that hour);
- source down → no rows from it (gap visible in CSV, no interpolation);
- loader skips malformed rows with counter meta["skipped"] (never repairs);
- timezone: UTC-Z only; any other tz string is a loader error, never silently
  reinterpreted.

## Incidents found+fixed during OA build (verbatim, lessons)
1. v52-1 OOM: full `json.loads` of the 40MB leaderboard OOM-killed a run
   (rc=137, 2026-12-26T10:17Z). FIX: byte-regex stream parse + partial-state
   checkpoint before HL fetch (eth/btc deltas survive HL crash). Lesson:
   never parse multi-MB JSON wholesale on a ~1GB cgroup device.
2. v52-2 regex quantifier: address pattern demanded 42 hex chars (`0x` + 42)
   instead of 40 → 0 whale rows in one run. Caught by output inspection
   (whales=0 while prov showed 200 OK 40,217,749 bytes).
3. v52-3 mempool 400 on `34xp4vRo...` (BitMEX label guess) → replaced with the
   legacy widely-reported cold wallet `3D2oetdNuZ...`; fail-open held.
4. v52-4 ledgerboard top-by-AV = vault-like zero-margin entities → scan depth
   60 + `vault_like` flag (verified with clearinghouseState cross-check).

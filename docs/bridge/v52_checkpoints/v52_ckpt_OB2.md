# PHASE 5A (v52) OB2 — WALK-FORWARD ON-CHAIN FEATURES (R199): SERIES-PENDING

## Honest status: INSUFFICIENT HISTORY (disclosed verbatim)
- Feature history ≈ hours (started 2026-12-26T10:13Z); ANY predict ts<T →
  evaluate ts>=T split today would have an empty/meaningless train window.
- NO fabricated backfill was created (archive RPC 403 disclosed in OB0).

## Machinery committed + pinned (runs when history suffices)
- `v52_onchain_features.walk_forward_split(ts, split_epoch, embargo_s, purge_s)`:
  train = ts < split-purge; eval = ts >= split+embargo; equal-to-split rows
  belong to EVAL never train (test-pinned).
- Held-out table will be produced by the OB0 mining runner at that time under
  the same frozen gates; results feed dossier v8 (OG4) verbatim.

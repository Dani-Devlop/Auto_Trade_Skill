# data/forward/broker/ — ISOLATED NAMESPACE (AD-017 STRICT)

Created: 2026-12-16 (v23 W6). Status: **PREREGISTERED-NOT-ACTIVE**.

## Contract
- This directory is RESERVED for broker-sourced forward series (MetaQuotes-Demo via ejtraderMT
  EA v3.04 ZMQ, read-only actions).
- The executor globs `data/forward/bars/` + `data/forward/context/` ONLY. Files placed here are
  INVISIBLE to candidate evaluation until a future activation revision (committed BEFORE any
  scoring use) explicitly changes the contract.
- Governing pre-registration: `data/preregistration/prereg_v22_broker_source.json` +
  `docs/bridge/prereg_v22_broker_source.md`.
- forward_start unchanged: 2026-12-12T16:53:54Z. No backfill permitted from this source
  (no RATES action in EA v3.04; HISTORY params never archived, never guessed).

## Contents at creation
- `NAMESPACE.md` (this file) — nothing else. No fabricated series, no placeholder rows.

## Evidence available for cost calibration (already committed)
- `docs/bridge/v23_checkpoints/b4_result_local.json` — first SYMBOLINFO snapshot:
  EURUSD bid=1.07186 ask=1.07189 spread=3 points (5 digits), 2026-12-16T12:22:54Z terminal time;
  ACCOUNT demo/balance 3000; LISTSYMBOLS 13,135 symbols.
- Cost calibration rule: real spread replaces assumed FX spread for broker-namespace series;
  commission/swap UNAVAILABLE (not exposed by v3.04 safe actions) — never guessed; 1x/2x re-price.

## Start conditions (honest blockers)
1. EA v3.04 lacks RATES → M1 bars not pullable; needs EA upgrade (owner decision; R6/R7 bound).
2. Public ZMQ route tramway:15557 resets ZMTP data (Railway proxy) → sandbox-side collection
   blocked; needs owner mapping fix or approved on-device collector.
Until both are resolved, this namespace receives only occasional SYMBOLINFO snapshot evidence
committed as bridge checkpoints, never as a scored series.

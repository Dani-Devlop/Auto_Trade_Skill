# PHASE 5A (v52) OB1 — ON-CHAIN CONFLUENCE GATE (R201, STRICTER-ONLY) LIVE

## Implementation: journaler OUTSIDE the counters namespace (zero executor risk)
- `scripts/v52_confluence_journaler.py` — supervisor child `v52_confluence`
  (5-min loop); reads executor signal inbox, joins on-chain features via the
  ONLY sanctioned path `v52_onchain_features.last_feature_before`, appends
  `data/forward/onchain_confluence.jsonl` verdicts.
- Executor NOT modified (no counter mutation, no signal suppression — accrual
  continues for ALL signals; confluence is a PROMOTION-ELIGIBILITY layer only).
- STRICTER-ONLY verified structurally (test pin): no relaxation path exists;
  missing/stale/unknown-side → confirmed=false (fail-closed).

## Frozen predicate
LONG crypto signal: CONFIRMED iff hl_whale_net(coin) > 0 at last feature row
with feature_ts < signal_ts (max_age 5400s). SHORT: hl_whale_net < 0.
Crypto-only (FX/metals rows get NO confluence record).

## First run (verbatim): processed=660 appended=373 — ALL 373 MISSING_OR_STALE
HONEST: features started 10:13:57Z today; inbox rows are the 2026-12-20/22
sandbox-arm MOCK signals (labels carried verbatim) — features did not exist at
those signal instants. Confluence-TRUE accrual begins with live signals from
now. confirmed-TRUE count today: 0 (honest zero, not a failure result).

## Promotion-gate integration (declared)
Demo/live promotion for a crypto cell requires: existing frozen gates AND
verdict sample = confluence-TRUE subset meeting the same bars. Enforced at
gate-monitor/first-confirm/dossier level (OB1 doc + OC1/OC2 consumers).

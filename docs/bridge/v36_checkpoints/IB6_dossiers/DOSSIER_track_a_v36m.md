# DOSSIER — Track A (pullback_ma__p1__be1r_t__long @ 0.10%) — v36m IB6

generated_utc: 2026-12-19T12:00:00Z. Status: **FORWARD ACCRUAL — auto-REJECT pre-declared.**
Complements the v44 FA4 / v36k HB4 distance reports. Scrubbed; no secrets; UNTESTED-labeled
where applicable.

## Identity

- Family: pullback_ma__p1__be1r_t__long (v10 registry; volman_upa B4 anchor lineage).
- Forward bind: entry-size 0.10% (owner-authorized bind constants; bind PIN lesson-26).
- forward_start: 2026-12-12T16:53:54Z (campaign start; per-track counters in
  data/forward/counters.json — EXACT, never summed with historical).

## Current accrual state (frozen device snapshot 2026-12-18T10:29:30Z — device DOWN)

- A-017853: **11/30 occurrences** (auto-REJECT window). Distance to n=30: 19.
- ETA at committed accrual cadence: ~2026-12-28/29; **slips day-for-day while the device
  is down** (IA1-IA5 a681fdb).

## Pre-declared verdict machinery (R50 — fires ONLY on live cross, never pre-applied)

- Auto-REJECT was pre-declared (v39.1): when n=30 is reached, the committed executor
  applies the pre-registered rule mechanically. No human decides at that moment; nothing
  is applied today (n=11 < 30).
- No promotion path exists from REJECT (R25). Revival would require a NEW pre-registered
  family with a structurally different grid — NOT a bar change (R10).

## Activation requirements (dossier completeness; REJECT is pre-declared — no confirm path)

1. Owner word CONNECT MT5 (pass-set>0 gate; demo only, R11).
2. Demo activation via v43 activation (LOCKED until then, R49).
3. Kill-switch + journal + reconciliation hooks: proven MOCK (v36k HB5 / v36m IB5,
   rc=7 LOCKED; DD kill 15%; journal sha256 chain verified).
4. Runbooks: docs/live_readiness/08_owner_runbooks.md (RB1-RB7), reconcile v6, demo ops.

## Risks / honest caveats

- The 0.10% track binds make expectancy sensitive to spread regimes; conservative fill
  model is used, not optimistic.
- Historical replay evidence for this family FAILED the battery promotion bar
  (honest zero, 8,125,655 replays — never summed). The forward record is the only live
  evidence and it is currently pointing at REJECT.
- No REAL orders have ever been placed (R1). fwd_demo=0.

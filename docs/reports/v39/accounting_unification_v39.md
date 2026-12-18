# v39.1 AF6 — ACCOUNTING UNIFICATION (research vs counted vs frozen)

Owner word: AUTHORIZE SYSTEMATIC FIXES. Definitions now PRECISE and enforced by the counters
schema (executor emits every namespace below verbatim). Historical 8,125,655 NEVER summed with
any forward counter (marker `forward_and_historical_never_summed=true`).

| Namespace | Members | Counts toward? | Counter keys |
| --- | --- | --- | --- |
| **COUNTED** | track_a (3), track_e (5), track_f (5), track_g (2), track_k (2), track_h34 (1), track_l2 (1), track_m (1), track_n (1), track_p (1), track_r (1) = 23 cells | Forward CONFIRM/REJECT verdicts (P1 SPRT + FULL B6 + C3 PBO + R14 + ruin) | `track_<t>_trades_forward`, `track_<t>_cells_forward`, `track_<t>_bound_utc` |
| **RESEARCH** | track_c (18 cells) | NEVER counts (canary/research; target 10,000) | `research_trades`, `track_c_metrics` |
| **FROZEN** | track_b (RETIRED v38, 14 cells removed) | FROZEN at n=35; no accrual; disclosed | `track_b_frozen_trades_forward`, `track_b_status`, `track_b_retired_utc` |
| **HISTORICAL** | phase-2A/2B replays | separate ledger, never summed | `historical_replays_total_all_phases` |
| **DEMO** | none (pass-set=0) | orders IMPOSSIBLE (rc=7 guard) | `forward_demo_trades` (=0) |

## Reconciliation (measured 2026-12-18)

- Counted forward sum (cells_v14.jsonl latest rows, all counted cells): A 11 + E 5 + F 4 +
  H34 2 + K 1 + G 0 + L2 0 + M 0 + N 0 + P 0 + R 0 = **23** (was 12 before Track A got its own
  namespace — A was previously invisible in counters.json: AF6 debt closed; A's 11 verified
  ledger-identical by the AF4 backfill).
- research_trades = 95 (C only; identity `research == C-pool` disclosed since v38).
- track_b_frozen = 35 (v38 correction 34->35 carried).
- forward_demo_trades = 0 (PASS SET=0).

## Changes shipped with AF6

- executor now emits `track_a_cells_forward` / `track_a_trades_forward` / `track_a_note`
  (same namespace convention as every counted track; deploys with the end-of-phase refresh).
- This document is the single accounting reference (R37-adjacent); the integrity suite
  (v39_integrity.py) reconciles the namespaces on every run.

## Prior-period disclosure (carried)

- v38 B-count correction 34->35 (one final pre-bind trade) — carried in counters note verbatim.
- Pre-AF4 cells (A-017853, E-024378) now carry engine-exact per-trade npz (AF4 backfill);
  F003/F005/H34/K1 (n<=2) backfill-pending, disclosed; R36 blocks only their own ruin gate.

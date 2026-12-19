# HB5 — DEMO PIPELINE END-TO-END, MOCK REHEARSAL (PHASE 3K v36k)

- Status: REHEARSAL PASSED (rc=0) — pipeline mechanics proven end-to-end in MOCK; **demo activation remains LOCKED (R49); rc=7 structural locks verified by live refusal test**
- Components integrated: `scripts/v36k_order_module.py` (NEW, MOCK-only) + `scripts/v36k_demo_rehearsal.py` (NEW orchestrator) + `scripts/v45_shadow_engine.py` journal chain + risk limits (RISK_FRAC 0.25%, MAX_CONCURRENT 3, MAX_ENTRIES/DAY 7, KILL_DD 15%) + reconciliation invariants
- Artifacts: `data/forward/demo_rehearsal_v36k/rehearsal_journal.jsonl` (37 events, sha256-chained) + `rehearsal_summary.json`
- Tests: `tests/test_v36k_rehearsal.py` — 5/5 OK

## Rehearsal trace (verbatim summary)

| stage | result |
|---|---|
| SIGNAL | 10 MOCK signals emitted (dedup keys, 2 UTC days) |
| RISK | gates applied per entry: risk_frac 0.25%, max_concurrent 3, max_entries/day 7 |
| ORDER (MOCK) | 8 fills placed via order module — structural MOCK, no transport exists |
| JOURNAL | sha256 chain intact — `journal_verify: ok, 37 lines, chain verified`; every record `mode=MOCK` |
| KILL-SWITCH | FIRED at session DD **18.9561% ≥ 15%**; open position flattened (ORDER_CLOSE ×1); **1 entry blocked after halt**; invariant `no ORDER_PLACE after HALT` holds |
| RECONCILE | chain verified; every ORDER_PLACE preceded by RISK_APPROVED (same key); n_orders=8, n_exits=8, n_halt=1, n_order_close=1; forward_counters_touched=false |

Equity path (pre-declared arithmetic, not market data): 10000 → 10050.06 peak → 8144.96 (DD 18.96%) — oversized losers (lots_mult 20 at 0.25% risk = -5% each) drive DD across the kill threshold deterministically.

## rc=7 refusal paths (executed live, verbatim)

- `ATS_ALLOW_REAL_ORDERS=1 /usr/bin/python3 scripts/v36k_demo_rehearsal.py` → `FATAL rc=7: ATS_ALLOW_REAL_ORDERS set (R59 rehearsal is MOCK-ONLY)` **exit 7**
- `ATS_ALLOW_REAL_ORDERS=1` + order-module import → `FATAL rc=7: ATS_ALLOW_REAL_ORDERS set; order module is MOCK-ONLY (R59/R52)` **exit 7**
- `om._guard("LIVE")` → raises `RefusalError: rc=7: order module is MOCK-ONLY; non-MOCK request refused structurally (no transport exists)` (test-asserted)

## Honesty

- R59 satisfied in MOCK only; R49 unchanged (demo switch stays LOCKED; this rehearsal enables nothing); R52 (no real fills; counters untouched; never_summed); R25 (no promotion implied).
- The rehearsal is deterministic and re-runnable: `/usr/bin/python3 scripts/v36k_demo_rehearsal.py` (rc=0 expected; parity with committed summary asserted by tests).
- Bridge v1 (mt5_bridge_v1) remains data-only; the order module contains no broker client import — grep-verifiable.

## Cycle-1 final pass re-run (2026-12-19, this checkpoint's commit)

Re-executed verbatim at HEAD with three live proofs:

1. **Rehearsal re-run**: rc=0, PASSED — identical trace (10 signals → 8 fills,
   kill-switch FIRED at DD 18.9561% ≥ 15%, ORDER_CLOSE ×1, 1 entry blocked
   post-halt, invariants hold, chain verified 37 lines, all `mode=MOCK`,
   `forward_counters_touched=false`). `rehearsal_summary.json` regenerated.
2. **rc=7 refusal re-proven live**: `ATS_ALLOW_REAL_ORDERS=1` →
   `FATAL rc=7: ATS_ALLOW_REAL_ORDERS set (R59 rehearsal is MOCK-ONLY)`
   exit 7.
3. **Tamper-evidence negative control (NEW)**: copy of the rehearsal journal
   with a +0.01 pnl mutation on line 6 → `journal_verify` FAILS
   (`sha mismatch at line 5`) — the chain detects a single-value tamper on a
   COPY; the committed artifact itself untouched. This completes the
   reconcile leg's tamper-evidence proof alongside the invariants above.

Pipeline chain proven: SIGNAL → RISK → ORDER(mock) → JOURNAL(sha256) →
KILL-SWITCH HALT + flatten → RECONCILE(invariants + chain + tamper-detect).
rc=7 LOCKED throughout; demo activation STILL LOCKED (R49).

# PHASE 3K (v36) MASSIVE — IB5 DEMO PIPELINE END-TO-END (cycle-1, re-run at HEAD)

generated_utc: 2026-12-19T11:56:00Z
Script: scripts/v36k_demo_rehearsal.py (UNCHANGED engine — v36k HB5 da7b137 lineage).
Artifacts: data/forward/demo_rehearsal_v36k/{rehearsal_journal.jsonl,
rehearsal_summary.json} — re-run artifacts committed alongside this checkpoint
(v36k precedent 80ea199/f8f28a4: utc/now fields differ only; structure +
invariants identical; deterministic plan; original record remains in history).

## Result: PASSED (rc=0), chain verified

- 10 MOCK signals -> 8 fills -> 8 exits -> kill-switch FIRED at DD 18.9561% >= 15% ->
  ORDER_CLOSE flatten x1 -> 1 entry blocked post-halt.
- Equity 10000.0 -> 8144.9607 (final DD 18.9561%); limits: risk_frac 0.0025 /
  max_concurrent_symbols 3 / max_entries_per_day 7 / kill_dd 15%.
- Invariants ALL TRUE: no ORDER_PLACE after HALT; every order has RISK_APPROVAL;
  mode=MOCK on all 37 journal lines; sha256 chain verified; forward counters untouched.
- Full chain proven: SIGNAL -> RISK -> ORDER(mock) -> JOURNAL -> HALT+flatten ->
  RECONCILE.

## rc=7 refusal re-proven LIVE at HEAD

- `ATS_ALLOW_REAL_ORDERS=1 scripts/v36k_demo_rehearsal.py` -> `FATAL rc=7:
  ATS_ALLOW_REAL_ORDERS set (R59 rehearsal is MOCK-ONLY)` — exit code verified = 7
  (direct run, no pipe). Demo activation STILL LOCKED (R49); this rehearsal enables
  nothing.

## Honesty block

- Outcomes are deterministic pre-declared arithmetic (OUTCOMES dict in script header),
  not market data — labeled in the summary. No REAL orders (R1); no broker transport
  exists in the order module; counters untouched (EXACT 8,125,655 / fwd_demo=0, never
  summed). REAL-DEMO record remains PENDING_DEVICE_RUN (device down; IA1-IA5).

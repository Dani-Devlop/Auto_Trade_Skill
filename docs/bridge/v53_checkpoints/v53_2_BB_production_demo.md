# v53.2 BB1-BB4 — PRODUCTION/DEMO READINESS + OWNER BRIEF

## BB1 PRODUCTION-PROOF refresh (R153) — RE-RUN this cycle

- v33_production_check_ic2.py re-run: **31/31 PASS** (device-gated pending: 1 — shadow:rc7-locked, honest).
  One mechanical pin was stale (composition:244 vs executor 338 — missed by the AG1 test-file pin sweep);
  fixed THIS cycle per R163/R159 discipline: backup scripts/v33_production_check_ic2.py.pre_v53_2pin_<ts>,
  verbatim evidence comment (binds AA..AQ + AS/AT/AU 11:05:24Z + CS 14:01:14Z R162), expectation now
  W37+V46+X2+AG3+Y59+AA10+AB1+AC25+AD2+AJ9+AK29+AO19+AQ1+AS18+AT2+AU1+CS18 = 338, then re-run → 31/31.
  NOT a gate change; executor remains composition source of truth.
- v313l_production_check.py re-run: production-ready **21/21 PASS** (device-gated pending unchanged).

## BB2 ACTIVATION PACKAGE locked + MOCK REHEARSAL re-proved on CURRENT code

- MOCK rehearsal RE-RUN on current code 2026-12-24T15:52:24Z: `passed: true, rc: 0` — kill-switch FIRED at
  dd 18.9561% >= 15%; entries_blocked_after_halt: 1; flatten via ORDER_CLOSE in journal; journal 37 lines
  sha256 chain verified; mode_all_mock: true; forward_counters_touched: false; invariants true.
  Fresh summary written: data/forward/demo_rehearsal_v36k/rehearsal_summary.json (generated_utc 15:52:24Z).
- rc=7 adversarial re-proofs (two independent paths): (a) forward_execution.py with ATS_ALLOW_ORDERS=1 →
  exit_code=7, "V8 REFUSAL: order-enabling env present (ATS_ALLOW_ORDERS) — this service is PAPER-ONLY...
  Refusing to start (rc=7). Nothing was faked."; (b) rehearsal variant guard (ATS_ALLOW_REAL_ORDERS →
  FATAL rc=7). Under-lock=0 (no real-order path exists in the process tree).
- PROBE-SIDE-INCIDENT disclosed verbatim: a first rc7 attempt used the NON-banned env name
  ATS_ALLOW_REAL_ORDERS against forward_execution.py (exit 0, ran 2 cycles against the REPO MIRROR tree
  /root/ats/data/forward — NOT the live state /root/forward_state; live counters never touched — fwd stayed
  22 monotonic; mirror counters.json was briefly recomputed (fwd=8 res=5) and was auto-healed by the pusher's
  live→repo sync at the next push). Lesson recorded in FAILURE ATLAS (probe must use the banned-env names
  verbatim + always --root /root/forward_state).

## BB3 DEMO RUNBOOK + OWNER BRIEF — GATED (delivered as LOCKED-UNRELEASED)

- Runbook unchanged from v52.1 ZD3 (activation package locked); the owner brief is this cycle's TG summaries
  + the fork table + the PRE-DEMO GATE verdict (BG13): **BLOCKED** (first-confirm ABSENT + pass-set orders 0 +
  BG6 demo-fills cost calibration impossible at demo=0) — NO demo path enabled (R49; V8 lock; rc=7 LOCKED).
- The runbook ships marked GATED-UNRELEASED: it becomes actionable ONLY on the BG13 READY verdict + owner
  word AUTONOMOUS DEMO (conjunctive R165).

## BB4 LIVE CHECKLIST + COMPLIANCE + LATENCY/SLIPPAGE — locked; TRUST LADDER; CAPITAL SAFETY

- docs/live_readiness/ 00_README..08_owner_runbooks verified complete (capital allocation, limits,
  kill-switch, reconciliation, compliance/audit, DR, monitoring, owner runbooks).
- TRUST LADDER rung1 conditions unchanged; CAPITAL SAFETY tiny-size remains owner-gated (TINY-SIZE-ACK
  word required AFTER demo); cost-calibration inputs refreshed by AA1 real-data availability (AD5/BC5).

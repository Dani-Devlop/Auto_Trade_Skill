# 3N_IG1-IG7 + IH1-IH6 — PRODUCTION-READY END-TO-END + RUBRIC PUSH + FIRST-CONFIRM (cycle-1)

- Owner words: PRODUCTION-READY END-TO-END / DEMO ACTIVATION READINESS / RUBRIC PUSH
  85-90% / FIRST-CONFIRM DELIVERY.

## PROVENANCE INCIDENT (disclosed verbatim, resolved)

- During this cycle the canonical pytest suite's v14-service tests executed a
  collector cycle IN-SANDBOX, mutating device-domain tracked files
  (collector_heartbeat.json / cells_v14.jsonl / checkpoints.json / manifest.json /
  backfill_log.jsonl / cot_forward.json / fetch_coverage.json / shadow/validation/*)
  with sandbox-local data (heartbeat stamped 2026-12-20T12:06:47Z, t3_admitted
  PEPEUSDT). The gate monitor briefly read the polluted heartbeat as "device
  active 0.46h ago".
- **Action**: ALL device-domain files reverted to HEAD (device's last true push,
  36fc278-era data); gate monitor RE-RUN on the clean state (silence 49.88h,
  last device data 2026-12-18T10:42:25Z — the honest numbers); stray untracked
  emitted.json removed. R51 holds: sandbox never presents itself as the device.
  Cycle artifacts (reports/rehearsal/dashboard/playbook) are legitimate and kept.
- Guard note for future cycles: run pytest, then REVERT device-domain files
  before any device-provenance consumer (monitor/probe) runs.

## IG1 — production-ready end-to-end

- **production check v2: 31/31 PASS (device-gated pending: 1 — honest NOT counted)**
  with composition:244 (W37+V46+X2+AG3+Y59+AA10+AB1+AC25+AD2+Z2 counted-family set);
  artifact `data/forward/reports/v33_ic2_production_check.json`.
- End-to-end chain verified sandbox-side: mining -> staging -> executor wiring
  (parity tests) -> MOCK rehearsal -> risk/portfolio -> monitoring pins. The only
  device-side chain element is accrual (PENDING_DEVICE_RUN, R52/R51).

## IG2 — demo activation readiness (locked)

- Canonical MOCK rehearsal re-run **PASS** (rc=0, passed=true,
  `data/forward/demo_rehearsal_v36k/rehearsal_summary.json`): kill-switch FIRED at
  DD 18.9561% > 15% limit; entries blocked after halt; flatten executed via
  ORDER_CLOSE; journal chain verified (37 lines); **mode_all_mock=true**;
  forward_counters_touched=false; invariants: no-order-after-halt=true,
  every-order-has-risk-approval=true.
- rc=7 structural lock re-proven adversarially (IA3): ATS_ALLOW_REAL_ORDERS=1 +
  owner_connect_mt5=True + demo_stage=1 + pass_set=0 => OrderGate rc=7 refusal.
- Activation package (order module + risk manager + kill-switch + journal) LOCKED
  unchanged. Sandbox mock-validation helper shortfall disclosed verbatim (45/50
  validation rows assertion failed — helper-specific seed/tooling note; the
  canonical rehearsal PASSED; no production-readiness regression claimed or hidden).

## IG3 — live readiness package

- 9 live-readiness docs verified present and LOCKED unchanged until CONNECT LIVE
  (docs/live_readiness/*; capital allocation, risk limits, monitoring alerts,
  kill-switch procedures, daily reconciliation, compliance notes).

## IG4 — rubric push (R54; recompute after milestones)

- **post 77.0 UNCHANGED** (canonical v321_rubric_2w; 3N lineage evidence recorded;
  `data/forward/reports/v321_rubric.json`).
- Owner band (3N words) **85-90 NOT reached — honest ladder**: OWNER
  ROTATE/redeploy => infra +6.0 => 83.0 (still below); + device soak+accrual
  +auto-fire +3.0 => 86.0 IN BAND; + REAL-DEMO shadow sustained +4.95 => 90.95;
  fire-drill +3.0 + wiring +1.0 => 94.95 ceiling.
- Missing+plan: (1) owner ROTATE NOW + REBUILD deploy (+6.0, highest leverage);
  (2) device shadow child sustained >=24h/>=100 signals on REAL demo quotes
  (+4.95); (3) device accrual soak + gate-wiring verification (+3.0). No
  sandbox-side unlock exists; nothing inflated.

## IG5/IG6/IG7

- Dashboard rebuilt (`docs/bridge/dashboard_v2/index.html`) from committed JSONs
  (composition 244, AC/AD staging lines, shadow soak, rubric).
- Playbook v13 -> **v14** (section 9: full 3N cycle-1 addendum).
- Monitoring/alerts: counted-set extended with track_ac/track_ad; tg_daily AC/AD
  lines added; registry-sync pins updated (EXPECTED_TOTAL 228). Registry-sync
  drift report vs the STALE device state recorded
  (`data/forward/reports/v39n_registry_sync.json` — composition drifts EXPECTED
  until device redeploy + sync; drift is reported, never assumed away).

## IH1-IH6 — first-confirm + decision support

- **IH1 gate-fire monitoring: NO FIRE** (0 counted cells at live n>=30; 16 counted
  cells watched; Track Y/AA/AC/AD/AB UNBOUND n=0 — lesson-26). No CONFIRM =>
  **no PROPOSE promotion (R50/R25)**; dossier machinery armed (v45_dossier_build;
  prebuilt T-001/H34-001 carried).
- **IH3** A pre-staged auto-REJECT armed STATE-SIDE (v44_gate_actions; fires ONLY
  at the live n>=30 checkpoint with DD@rung > 15%; never pre-applied).
- **IH4 distances (refreshed 2026-12-20T12:36Z; DEVICE-ACTIVE-day ETAs,
  day-for-day slip while dark)**: A V10-017853 n=11 dist=19 (~13.5 active d ->
  eta 2027-01-02 if resume today); A V10-017850/017900 n=0 rate 0; E V10-024378
  n=5 dist=25 (~39 d -> 2027-01-28); F n=2 x2 (~43.5 d -> 2027-02-01); H34-001
  n=2 dist=28 (~37 d -> 2027-01-26); K-001 n=1 dist=29 (~77 d -> 2027-03-07);
  K-002 n=0. Honest: ETAs are LOWER BOUNDS assuming immediate device resume.
- **IH5 day-30 contingency (2027-01-11)**: honest-zero ladder carried verbatim
  (4 rungs: continue accrual / RAISE FORWARD N / ACCEPT_HONEST_ZERO pivot brief /
  RETIRE+archive; decision belongs to owner).
- **IH6 decision forks**: 7 forks restated (REBUILD/ROTATE, gate verdicts,
  portfolio unlock, micro retirement, relaxed bars, sizing, autonomous scope);
  defaults in force; **no decision beyond ruin default taken by the agent**.

Counters EXACT 8,125,655 fwd_demo=0 never_summed untouched; pass-set=0; no orders.

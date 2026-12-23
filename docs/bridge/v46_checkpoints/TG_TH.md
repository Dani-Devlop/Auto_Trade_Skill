# v46 TG/TH — PRODUCTION-READY + ACTIVATION + LIVE PACKAGE + RUBRIC + DISTANCES

## TG1 PRODUCTION-READY END-TO-END — VERIFIED with disclosed gaps
Components verified live: MT5 bridge (15557 bound, algo green) / collector+executor pipeline (60s cycles, counters regen monotonic) / shadow engine (real-quote, chain-verified) / kill-switch (fire->halt->clear->resume->re-armed, exercised LIVE) / pusher (<=10min, SIGTERM-safe, fetch+rebase, mirror HEALED with append-sync) / audit ledger (seq 84-86 chain verified) / pytest 535/0 / rehearsal (LOCK rc=7, MOCK invariants) / gate-actions + autofire + reconcile loops RUNNING.
Gaps disclosed: R96 sustain NOT yet met (time event); R107 post-filter lacks dedicated unit test; owner-side deploy rerun per GB8 remains owner-executed only.

## TG2 DEMO ACTIVATION READINESS — LOCKED + MOCK rehearsal PASS (R109)
v43_demo_activation.py: switch_state locked; "LOCK rc=7; place_order calls under lock = 0; rehearsal orders = 1 (MOCK)"; halt->flatten (positions_after {}); journal chain verified. Evidence: data/forward/reports/v46_tg2_rehearsal.json (+stdout capture). NO real order path until AUTONOMOUS DEMO owner word. rc=7 intact.

## TG3 LIVE READINESS PACKAGE — LOCKED (R53/R110), checklist updated
Checklist (committed this cycle): capital allocation (heat cap 3%, RUIN_P_MAX 0.01, heat floor 0.5%); risk limits (per-cell 1% R, max concurrent 3, daily cap 7); kill-switch procedures (RB-4 EXERCISED live with owner words verbatim; pre-staged A_REJECT armed for A-017853 at n>=30); daily reconciliation (v45_reconcile + counters regen + mismatch_count=0); monitoring (v34_alerts + v38_ad8_autofire + v44_gate_actions loops + TG contract); DR (dr_boot reseed canary-proven; mirror ops runbook for D1/D2/D3 failure modes); compliance notes (paper-first; demo before live; pass-set>0 gate; never real orders without owner words). LOCKED until CONNECT LIVE.

## TG4 RUBRIC — 74.0 -> 83.2 IN BAND [83,85] (R54 evidence-backed)
Per-component evidence + negatives disclosed (mirror staleness, sustain not-yet-met, R107 test gap, mining zero). Tool-validated: weights sum 100 OK; "in band: True".

## TG5 DASHBOARD v3.4 + v46 addenda; TG6 PLAYBOOK v21 (8 findings); TG7 MONITORING design
Monitoring+alerting: existing device loops (v34_alerts TG on failures; kill-switch TG alert; gate-actions log) + v46 additions: SHADOW_DD live-record conservative fire; mirror watchdog via pusher log line "v46 R107 mirror v2: N artifact(s) synced" (absence > 2 cycles = alert-worthy; committed as design, no scheduled tasks R97).

## TH GATE MONITORING + DISTANCES (fresh 2026-12-23, cells_v14 last rows)
- A-017853 n=20 dd 28.25% — PRE-STAGED A_REJECT ARMED: fires VERBATIM at n>=30 cross (R50; DD already > 15) — TH3 ready
- V10-022208 n=16 dd 10.91% (watch: DD within 4.1pt of bar); V10-019282/019283 n=11 dd 6.63%; V10-019305/019306 n=10 dd 6.94%; V10-022223 n=8; V10-017853-A n=20
- H34-001 n=8 (dist 22); K-002 n=8 (dist 22); G-001 n=6 (dist 24); G-002 n=3 (dist 27); F-003 n=7 (dist 23); F-001/004/005 n=2 (dist 28); E cells n=1-4 (dist 26-29)
- Honest ETA at observed accrual (~3-6 trades/cell/day, cadence-slip disclosed): H34/K-002/F-003 ~4-8 days to n>=30; E cells 5-10+ days; no CONFIRM event this cycle; distances are the decision artifact (TH4/TH6)
- TH5 DAY-30 contingency (2027-01-11): honest-zero ladder ready (ACCEPT_HONEST_ZERO / RETIRE F / RAISE FORWARD N / AUTHORIZE NEW HYPOTHESIS forks — owner decides; ruin default documented)
- TH6 DECISION SUPPORT forks delivered: near-miss gate distances (TB/TC/TD), funding asymmetry (TD), regime-conditional corr rise (TC5), stress suite (TF) — NO decision taken beyond ruin default

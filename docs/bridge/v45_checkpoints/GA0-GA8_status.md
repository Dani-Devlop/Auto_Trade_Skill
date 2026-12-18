# v45.1 GA0-GA8 — MISSION GA STATUS (carry from v45, checkpoint dir v45_checkpoints/)

Owner words in force: DEPLOY REBUILD (owner) ; KEEP BAR ; CONTINUE ACCRUAL ;
GATE EVENTS AUTO ; DEMO READINESS ; TARGET 60-74%.
Status key: DONE (delivered this chain) | CARRIED (delivered in v44 FA chain,
commit 0af1a1f) | PENDING_OWNER (needs GB8 deploy) | CONTINUOUS (device cycle).

- **GA0 post-rebuild verify (GitHub-as-transport)**: PENDING_OWNER — checklist
  committed as GB8 (10 verbatim assertions: supervisord units, sshd hardening,
  GitHub-at-boot, py3.8.15+numpy1.19.5 selfcheck, 53 scenarios + T2 binds,
  gate-actions, new v45.1 children, bridge 15557 + broker M1 wires, pusher
  shadow artifacts, §T). No device verification claimed (R54).
- **GA1 soak**: CONTINUOUS — device-side; the pipeline children run after
  deploy; pusher commits device reports every 5 min (agent verifies from
  GitHub artifacts; sandbox cannot run device daemons).
- **GA2 accrual-max**: CARRIED (v44 FA2: no invented device numbers; posture
  + backfill semantics) + v45.1 extends accrual surface (T/T2 enqueued, 41
  cells) and adds the shadow namespace (uncounted) — accrual itself unchanged.
- **GA3 sequential + auto-fire daily**: CARRIED (v44 FA5: daily report, 23
  counted, 0 at n>=30) + hourly gate-actions R50 + v45.1 dashboard ESTIMATE
  ETAs. Distances carried VERBATIM from the device-computed v44 FA5 table:
  A-017853 11/30 eta ~2026-12-29 (auto-REJECT-in-waiting, DD 28.25% last-known);
  H34 2/30 eta ~2026-12-30 (closest CONFIRM candidate); F-003/005 2/30 eta
  ~2027-01-06; K-001 1/30 eta ~2027-01-12. Note (honest): the H34/F/K windows
  are the v44 cadence estimates; with the committed snapshot cadence they may
  slip — the authoritative recompute is the device daily (GA3), never a
  sandbox re-derivation.
- **GA4 H34 confirm -> dossier + proposal + brief**: PRE-STAGED (v44 FA4
  rehearsal-tested; R50 live-cross only) + GB5 dossier prebuild + GB6 brief 3.
  Auto-deliver + PROPOSE on cross; never auto-promote (R25).
- **GA5 A reject -> retirement**: PRE-STAGED (v44 FA3; v39.1 verbatim
  declaration; retirements.json switch; counters frozen) + GB6 brief 2.
- **GA6 integrity + dashboard + TG**: DONE this chain — full suite run at
  FINAL (see below), dashboard v2 + playbook v5 + briefs (GB6), rubric (GB7);
  §T reports per event (GB1-GB8 + final) with scrubbing.
- **GA7 day-30 contingency (2027-01-11)**: CARRIED (v44 FA8) + GB6 brief 4
  (menu, no default beyond ruin-default).
- **GA8 decision support**: CARRIED (v44 FA8 A/G forks) + GB6 briefs 1-5
  (CONNECT MT5 step-by-step + risks; A fork; H34 fork; day-30; portfolio gate
  demonstration).

## Integrity run at FINAL (this cycle)

- pytest full suite: see FINAL_v45_cycle1.md (sandbox run: v44 baseline 335 +
  v45 additions 38 = 373 expected; device rerun post-deploy).
- secret scan: repo-wide token-pattern scan (S8 shapes) clean at FINAL.
- paths test (7/7) + merge-integrity + prereg SHA assertions unchanged.

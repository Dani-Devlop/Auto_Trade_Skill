# 99 — PHASE SUMMARY — PHASE 3P (v42) cycle-1: NEW-RAILWAY SSH TAKEOVER

Cycle window: 2026-12-22T14:3x..15:1xZ (sandbox UTC). Base HEAD 309edc5
(3H redelivery). Audit: seq 81 phase3p_v42_takeover_pending_owner appended,
chain verified. Playbook v16. Dashboard rebuilt. STOP honored.

## Mission disposition (PA0-PA10, honest marks)

| Item | Mark | Evidence |
| --- | --- | --- |
| PA0 SSH PROBE | **PARTIAL — AUTH_FAIL_PENDING_OWNER**: DNS OK, TCP 59322 open, SSH transport healthy (sshd serving), auth REJECTED with standing credential; rotated password never delivered to session; R87/R94 (no guessing/fabrication) | v52_pa0_probe.json, 01_adjudication_and_pa0.md |
| PA1 MT5 REPAIR | **PREPARED (blocked)** — repair batch committed; requires SSH | v52_pa1_mt5_repair.sh |
| PA2 CODE DEPLOY | **PREPARED (blocked)** — deploy tool committed (archive->/root/ats, apk deps, pusher askpass) | v52_pa2_deploy.py |
| PA3 SUPERVISION | **PREPARED (blocked)** — stanzas committed (pipeline_loop 9 children + pusher R90) | v52_pa3_supervise.sh |
| PA4 STATE RESEED | **PREPARED (blocked)** — reseed tool committed (sha-manifest, refuse-overwrite-newer, outage-gap log verbatim) | v52_pa4_reseed.py |
| PA5 OWNER SECRETS | **PENDING_OWNER** (VNC; agent polls health only, R87) | 01 |
| PA6 FIRST LIVE CYCLE | **PENDING_DEVICE** (blocked by PA0 credential) | 01 |
| PA7 GATES RESUME | **DONE (repo-side)** — NO FIRE, distances carried; device-side resume at PA6 | v313l_gate_distances.json, 03 |
| PA8 RUBRIC + INTEGRITY | **DONE** — pytest 488/0, production 31/31 + 21/21, secret scan at close, rubric 77.0 with R89 zero-device-credit discipline VERBATIM, dashboard rebuilt, playbook v16 | v321_rubric.json, 04 |
| PA9 DR RUNBOOK | **DONE** — docs/bridge/v42_checkpoints/DR_RUNBOOK_newrailway.md (no passwords) | DR_RUNBOOK_newrailway.md |
| PA10 PUSH GATE PROOF | **PARTIAL** — every repo-side checkpoint/artifact on origin/main with fresh timestamps proven at close; first DEVICE pusher mirror PENDING_DEVICE (disclosed, not claimable while credential-blocked) | push-gate proof in FINAL + audit |

## Root cause (verbatim, not speculated beyond evidence)

The message states "Password rotated in-session (owner-provided; store in
sandbox .env 600)". No rotated password exists anywhere reachable in this
session: message text (absent), /home/z/my-project/upload/ (empty),
/home/z/my-project/.env (DATABASE_URL only), .sshpw (old 4-byte placeholder,
rejected by server), .secrets/ (gh/tg only). Agent stopped at the server's
rejection — guessing or bypassing would violate R87/R94.

## Invariants (end-of-cycle)

- counters EXACT 8,125,655 historical; fwd_demo=0; never_summed; forward
  counters untouched; outage window 2026-12-18T10:42:25Z -> reseed stays OPEN
  and will be logged verbatim at PA4 (never backfilled).
- pass-set=0; rc=7 LOCKED; no orders; no fabricated signals/bars/trades.
- Audit chain verified; secret scan CLEAN; TG sent: PA0 milestone + FINAL.
- STOP honored — awaiting owner words (SSH password delivery / CONNECT MT5 /
  AUTONOMOUS DEMO / CONNECT LIVE / KEEP BAR / ACCEPT_HONEST_ZERO /
  STOP CAMPAIGN / RETIRE F / TINY-SIZE-ACK / AUTHORIZE NEW HYPOTHESIS).

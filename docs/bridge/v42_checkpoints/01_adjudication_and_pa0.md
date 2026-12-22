# 01 — ADJUDICATION + PA0 SSH PROBE + PENDING-OWNER REGISTER

Cycle timestamp: 2026-12-22T14:3x..15:0xZ (sandbox UTC). Base HEAD at open:
309edc5 (3H redelivery cycle-1, pushed 2026-12-22T14:1xZ).

## Adjudication

- Message self-labels "PHASE 3P (v42) — Supersedes v41"; owner words EFFECTIVE
  listed in-message (SSH TAKEOVER ; MT5 REPAIR ; CODE DEPLOY ; STATE RESEED ;
  FULL-STACK SUPERVISED START ; PUSHER MIRROR ; GATES RESUME ; RUBRIC HONEST ;
  DR RUNBOOK ; PUSH GATE).
- Content is NEW: it describes an owner-side infrastructure rebuild (new
  Railway service, new endpoints, fresh container) that postdates every prior
  cycle — newest instruction, no stale-tag conflict (v40..v48 tree names ruling
  carried; docs/bridge/v42_checkpoints/ did not exist => created fresh, no
  collision).
- One verbatim anomaly in the source: the PA7 line appears TWICE in the inbox
  (duplicated line; preserved faithfully in 00_prompt_verbatim.md, counted
  ONCE as a mission item).
- No state rollback; no research re-runs (R10/R13); repo mirrors authoritative.

## PA0 — SSH PROBE (mission item; verdict AUTH_FAIL_PENDING_OWNER)

Tool: scripts/v52_pa0_probe.py (secrets never printed; output scrubbed).
Evidence: data/forward/reports/v52_pa0_probe.json.

| Probe | Result |
| --- | --- |
| DNS reseau.proxy.rlwy.net | resolves |
| TCP 59322 | OPEN |
| SSH banner / transport | HEALTHY (handshake reaches AUTH — the new container IS serving sshd, unlike the dark old device) |
| Auth with standing stored credential | REJECTED by server (AuthenticationException; secret never printed) |
| Password hunt in sandbox | .env (DATABASE_URL only), .sshpw (old 4-byte placeholder), .secrets/, upload/ — NO rotated password found anywhere |

Root cause of AUTH_FAIL: the message says "Password rotated in-session
(owner-provided)" but the rotated password was NEVER DELIVERED into this
session (not in the message text, not in upload/, not in any sandbox store).
Per R87/R94 (secrets by owner only; never guess/fabricate/transfer) the agent
stopped at the rejection and did NOT attempt any guessing.

## PENDING-OWNER REGISTER (blocks PA1-PA6)

Blocked item: the rotated SSH password for root@reseau.proxy.rlwy.net:59322.
Owner delivery options (any one):
1. Send it in a message here (it will be stored to sandbox .env chmod 600,
   NEVER printed, NEVER committed — R94);
2. Place it in the sandbox upload/ directory;
3. Perform the PA1-PA6 device steps owner-side via raw VNC (ballast:25873)
   following docs/bridge/v42_checkpoints/DR_RUNBOOK_newrailway.md.

Prepared tooling (written this cycle, ready to run the moment credentials
land): v52_pa1_mt5_repair.sh, v52_pa2_deploy.sh, v52_pa3_supervise.sh,
v52_pa4_reseed.py — see 02_takeover_tooling_prepared.md.

## What WAS completed this cycle (no device needed)

- PA7 gates resume: monitor re-run (distances from repo counters — device
  counters unchanged since 2026-12-18T10:42:25Z; reseeded-counter recompute
  will be identical until the device re-accrues) -> 03_gates_resume.md.
- PA8 integrity: production 31/31 + 21/21, pytest 488/0, secret scan, honest
  rubric recompute (R89: NO device credit — device not activated, no accrual)
  -> 04_rubric_integrity.md.
- PA9 DR runbook: docs/bridge/v42_checkpoints/DR_RUNBOOK_newrailway.md
  (endpoint table WITHOUT password).
- Playbook v15 -> v16 addendum; dashboard rebuilt.
- PA10 push gate proof (repo-side artifacts; first device pusher mirror
  PENDING_DEVICE — disclosed) -> 99 summary.

PA1/PA2/PA3/PA4/PA5/PA6 device-side: **PENDING_OWNER** (single blocker: SSH
password delivery). Nothing faked; outage window 2026-12-18T10:42:25Z ->
reseed-time stays open and will be logged verbatim at PA4.

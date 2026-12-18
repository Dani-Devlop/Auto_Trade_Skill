# REBUILD RUNBOOK — v44 FA1 (owner word `REBUILD NOW`, 2026-12-19)

Carries: deploy/rebuild_proposal_v32.md (O2) + v39 addendum. This runbook is
the EXECUTION of the switch those documents kept warm. State volume /root is
KEEP throughout; nothing in any stage writes counters.json (R2).

## What the rebuild ends (FA1 objective)

| Fragility (v41-v44 observed) | Fix in this image |
| --- | --- |
| sshd unsupervised — a crash stranded the box until owner VNC | supervisord unit `sshd`, autorestart, startretries=999 |
| sshd default MaxStartups 10:30:100 drops proxied-client bursts | drop-in `/etc/ssh/sshd_config.d/99-ats-hardening.conf`: MaxStartups 100:30:200, LoginGraceTime 60, ClientAlive keepalives, UseDNS no |
| Manual apply tax — every code push needed a device-side boot_restore | firstboot refreshes /root/ats from GitHub at EVERY container start: push => apply |
| wine-edge manual extraction drift | WineHQ 11 stable from apt, pinned in image |
| Interpreter divergence (VNC-console PATH trap, v31 T3) | py3.8.15 built INTO the image at /usr/bin/python3; pipeline hard-codes it anyway |
| Verify-apply needed an interactive shell | `scripts/v44_fa0_verify.py` runs in firstboot; report lands in state and is committed back by v14_pusher — no shell needed |

Note on the sandbox-side banner reset: the egress filter terminates raw SSH
protocol (TCP OK ~0.21s, banner never arrives) while HTTP noVNC passes. Server
hardening cannot force that middlebox; supervised sshd + noVNC fallback +
GitHub-as-transport make the project indifferent to it.

## Owner steps (Railway dashboard, ~10 minutes)

1. Service `ATS bridge` -> Settings -> Build -> Build Image: **Dockerfile**,
   Dockerfile path: `deploy/Dockerfile` -> Save.
2. Deploy. Watch build logs; the container CMD is `firstboot.sh`.
3. KEEP the existing volume attached (/root: state + secrets + ats code).
4. First boot log must end with:
   `[firstboot] firstboot complete - exec supervisord`
5. Verify (any of): noVNC URL opens the desktop; SSH banner now shows the
   rebuilt host; `supervisorctl status` shows sshd RUNNING.
6. Pusher/selfcheck commit `data/forward/reports/v44_fa0_verify.json` back to
   GitHub within one push cycle — the agent-side verification of record.

## Post-cutover verification (auto, committed to GitHub)

`v44_fa0_verify.py` checks: code HEAD == origin/main; executor composition
`53 scenarios` with T2; T2 7 cells + prereg sha16 7d31c8d9144bb1ea; counters
historical total == 8,125,655 with monotonic forward counters; 15557 LISTEN +
pipeline children ALIVE (incl. new gate_actions child); gate pre-stage wired
with retirements.json ABSENT (R50 never-pre-apply).

## Rollback (any time, target < 10 min; carried from deploy/rollback.md)

1. Railway: switch source back to the previous deployment (Redeploy of the
   prior service version) — the old container image is untouched until the
   new one passes step-5 verification.
2. Run `sh /root/boot_restore.sh` (idempotent; exact known-good recovery path
   the owner already used twice).
3. The state volume is NEVER reformatted in any stage; rollback is
   process-level only. `mv /root/ats /root/ats_prev_<ver>` before any manual
   tree swap; the prev tree is the rollback anchor.
4. If the new container fails before attach: no state was touched (volume
   mounts bind only when the container reaches firstboot step 3).

## What is NEVER acceptable (carried verbatim)

- Two collectors polling simultaneously (guarded: executor --no-collector).
- Any rebuild step that writes counters.json (recompute-only design stays).
- Baking secrets into any image layer (R3; /root/.env is volume-only).
- Pre-applying a gate verdict (R50; retirements.json must not exist until the
  live A gate crosses).

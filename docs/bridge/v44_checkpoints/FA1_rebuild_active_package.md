# v44 FA1 — REBUILD NOW (checkpoint)

Owner word `REBUILD NOW` (recommended) received 2026-12-19 — the v32/v39
switch gate is OPEN. The proposal became an ACTIVE package this cycle.

## Delivered (committed this cycle)

| file | state | content |
| --- | --- | --- |
| `deploy/Dockerfile` | ACTIVE (replaces Dockerfile.proposal) | Debian bookworm + WineHQ 11 (apt) + supervised stack; py3.8.15 + numpy 1.19.5 built in image with wheel assertion (resolves the v32 3.8.10 fallback note); code NOT baked — GitHub refresh at every boot; secrets/state NEVER baked (R3/R2) |
| `deploy/supervisord.conf` | ACTIVE | units: sshd (autorestart, the core fragility fix) + xvfb/openbox/x11vnc/novnc + wine-mt5-1/3 (instance-3 autorestart, R9 M1 source) + pipeline + selfcheck; healthcheck = sshd RUNNING + heartbeat fresh |
| `deploy/firstboot.sh` | NEW | boot order: GitHub refresh (/root/ats fetch+reset) -> sshd keys + v44 hardening -> volume sanity (state + .env present, chmod 600) -> `v44_fa0_verify.py` report -> exec supervisord |
| `deploy/REBUILD_RUNBOOK_v44.md` | NEW | owner 6-step Railway runbook + auto-verification + rollback (<10 min, process-level only) |
| `deploy/rebuild_proposal_v39_addendum.md` | updated | §4 records the switch (word + date + active package) |

## What it ends

- **SSH fragility**: sshd supervised (autorestart) + MaxStartups 100:30:200 +
  keepalives; noVNC fallback stays warm; egress-side banner reset documented
  (FA0) and made operationally irrelevant by GitHub-as-transport.
- **Manual-apply tax**: firstboot refreshes /root/ats from origin/main at
  EVERY container start — a push to GitHub IS an apply, on boot or restart.
- **Interpreter drift**: py3.8.15 + numpy 1.19.5 baked + asserted in image;
  pipeline keeps its own hard pin (v31 T3 lesson).

## Honest boundaries

- The Railway source switch (dashboard action) is the owner's — the package,
  runbook and rollback are committed; nothing was deployed from the sandbox
  (no Railway credentials here; device SSH blocked).
- OFFLINE soak (rollback.md S1: >= 24h with rehearsal on a COPY of the state
  volume) remains REQUIRED before cutover per the carried plan; the runbook
  keeps it explicit.
- State volume is never reformatted in any stage; counters recompute-only.

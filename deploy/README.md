# deploy/ — DURABLE REBUILD PROPOSAL (v32.1 O2)

**STATUS: PROPOSAL ONLY — NOT DEPLOYED. DO NOT switch live unless the owner word
`REBUILD NOW` is given.** (O2 explicitly: "commit; DO NOT switch live unless REBUILD NOW".)

## Why

The live device is a hand-mutated container: BusyBox userland, wine-edge extracted by
script, 3 manually-installed MT5 terminals, sshd/x11vnc/openbox started by
`boot_restore.sh` after every redeploy. It works, but every container redeploy loses
process state and needs the owner to paste one VNC line (`sh /root/boot_restore.sh`).
That is the single point of fragility observed twice (2026-12-16 and 2026-12-17 outages).

## Contents

| File | Purpose |
| --- | --- |
| `rebuild_proposal_v32.md` | Full spec: image layers, supervision units, MT5 install, persistence, health, bootstrap, risks |
| `Dockerfile.proposal` | Reference Dockerfile (NOT built, NOT pushed anywhere) |
| `supervisord.conf.example` | Reference unit definitions (sshd, Xvfb+noVNC, wine/MT5, pipeline_loop, selfcheck) |
| `rollback.md` | Rollback + coexistence plan (proposal builds and soaks OFFLINE before any switch) |

## Hard invariants carried into any rebuild

- R1 no orders rc=7; pass-set=0 nothing executes; kill-switch armed before any demo work.
- R2 no image rebuild/switch without the owner word `REBUILD NOW`.
- R3 secrets only in `/root/.env` chmod 600, never printed, never baked into the image.
- R9 broker source ISOLATED (instance-3 AgentBridge file-IPC, counted=exchange).
- R19 ONE persistent SSH channel; PID-file/exact-PID kills only.
- State `/root/forward_state` is a persistent volume; a rebuild must never touch it
  (counters monotonic; historical 8,125,655 never summed; Track E/F/G/H/I/J bounds intact).
- Canonical interpreter pinned `/usr/bin/python3` (3.8.15 + numpy 1.19.5) everywhere.

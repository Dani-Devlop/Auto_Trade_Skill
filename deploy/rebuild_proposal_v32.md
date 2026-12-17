# DURABLE REBUILD PROPOSAL v32 (O2) — PROPOSAL ONLY, switch gated on `REBUILD NOW`

## 1. Goals

1. A container redeploy restores ALL services automatically (no VNC one-liner).
2. Reproducible: image built from this spec is byte-describable; `/root` state is data, not config.
3. Same hardening as live: canonical interpreter pinned, PID files, single-SSH discipline,
   secrets only in `/root/.env` (600), no order paths (rc=7 guard).

## 2. Base image (layered)

```
L0 debian:bookworm-slim                     # glibc userland replaces BusyBox (bash, coreutils, procps)
L1 + winehq-stable 11.x (WineHQ apt repo)   # package-managed wine, no manual tarball extraction
L2 + python3.11 (deadslots dead) python3.8 NOT in bookworm — see interpreter note below
L3 + openssh-server, x11vnc, xdotool, openbox, xvfb, novnc, websockify, supervisord
L4 + MT5 terminal64.exe installed ONCE into /opt/mt5/terminals/{1,2,3} (wineprefix baked if legal;
    otherwise first-boot installer via noVNC, then snapshot volume)
L5 + /root/ats code (codeload tarball at pinned commit, same as live refresh mechanism)
```

**Interpreter note (R6/R23 conflict resolution):** live canonical is `/usr/bin/python3` 3.8.15 +
numpy 1.19.5 because repo code is tested on 3.8. A Debian rebuild SHOULD either
(a) install python3.8 from a pinned source build into /usr/local/py38 and symlink /usr/bin/python3
(keeps code compatibility, wheels-only R6), or (b) port the 4 device scripts to 3.11 first
(separate pre-reg'd change, NOT bundled into the rebuild). Proposal adopts (a). Numpy 1.19.5 has
no 3.11 wheels — another reason for (a).

## 3. Supervision (supervisord as PID 1 — same as live)

Units (see `supervisord.conf.example`):
- `sshd` (autorestart, port from env) — replaces boot_restore step 1.
- `xvfb` + `x11vnc` + `novnc` (websockify :6080) — replaces manual VNC bring-up.
- `wine-mt5` — `wine64 /opt/mt5/terminals/1/terminal64.exe /portable` (+2,3) with
  `/portable` profiles pre-seeded; AgentBridge EA on instance-3 (ISOLATED broker M1, R9).
- `pipeline` — `/root/ats/scripts/pipeline_loop.sh` (unchanged; it already hard-codes
  PY=/usr/bin/python3 and writes child PID files, v31 T3 / v32.1 O1).
- `selfcheck` — `/root/ats/scripts/v27_selfcheck.py --interval 900` (now with interpreter
  asserts + PID file, v32.1 O1).
- `resub` — `/root/src/v25_resub_loop.sh` (market-watch re-subscription).
- NO unit runs anything that can place orders. Any ATS_* order env -> executor refuses rc=7.

## 4. Persistence contract

| Path | Volume? | Notes |
| --- | --- | --- |
| `/root/forward_state` | YES (existing volume) | counters/cells/bars/manifest — NEVER recreated |
| `/root/.env` | YES | secrets 600, mounted, never baked |
| `/root/wine-edge` or L1 wine | image | package-managed after rebuild |
| `/opt/mt5/terminals` | YES (or baked) | terminal64.exe + portable profiles + AgentBridge.ex5 |
| `/root/ats` | ephemeral, refreshed from GitHub repo HEAD | same as live mechanism |

## 5. Health/bootstrap

- Image HEALTHCHECK: `heartbeat age < 120s` + `15557 LISTEN` + sshd answer.
- First-boot idempotent script replaces `boot_restore.sh` but KEEPS the same
  interpreter pin (v32.1 O1) and the same PID-file discipline (R19).
- Selfcheck TG alerts unchanged (anomalies -> owner chat).

## 6. Switch criteria (all required before live swap)

1. Owner word `REBUILD NOW`.
2. Proposal image built and soaked OFFLINE >= 24h: collector+executor cycle rc0,
   selfcheck anomalies=0, SSH+noVNC reachable, MT5 instances log in.
3. Dry-run data integrity: counters byte-identical before/after cutover rehearsal
   (monotonic, hist 8,125,655 constant, E/F/G/H/I/J bounds intact).
4. Cutover window chosen by owner; state volume mounted read-only rehearsal first.

## 7. Risks (honest)

- WineHQ 11 vs current wine-edge: MT5 behavior must be re-verified (M1 bridge freshness,
  sub-window behavior) — soak requirement exists for this reason.
- python3.8-on-bookworm needs a pinned source build (R6 wheels-only does not apply to the
  interpreter itself; all OTHER deps stay wheels-only).
- noVNC on Railway needs the proxy TCP map (same as current :53142 SSH map).
- If MT5 install cannot be baked legally/portably, first-boot auto-install adds ~10 min
  to cutover with owner VNC fallback retained.

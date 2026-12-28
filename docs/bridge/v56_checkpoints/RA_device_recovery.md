# PHASE 6C-FULL (v56.1) — MISSION RA CHECKPOINT: RA0 DEVICE RECOVERY PROBE (cycle-1)

Generated: 2026-12-28T07:5xZ. Supersedes v54.3 pending device chain. Owner words
effective: RECOVERY (+ full v56.1 mission set). Additive-only; NO bar lowering;
no fabrication; rc=7 LOCKED; no orders; no scheduled tasks (R97).

## RA0 — verify SSH banner+auth post-Restart; health: PENDING_OWNER_SSH_DARK (honest)

- Endpoints (owner-delivered, stored .newendpoint/.sshpw 600; never
  committed/printed): SSH yamabiko.proxy.rlwy.net:57900,
  VNC turntable.proxy.rlwy.net:31442.
- Verbatim timeline (evidence data/forward/reports/v561_ra0_endpoint_probe.json):
  - TCP connect to 57900 OK; SSH banner EMPTY (proxy accepts, backend dark)
    — 7 attempts 07:33-07:40Z incl. 6 retries x30s.
  - VNC banner "RFB 003.008" on every probe -> X stack alive (1920x1080).
  - VNC capture: slim login greeter -> keyboard login root OK -> X session shows
    winecfg first-run dialog (metatrader/wine first-run), NO terminal, NO WM.
  - Ctrl+Alt+F2: no VT switch (no getty text console).
  - Enter key cannot reach dialog: no focused window; pointer rejected by
    x11vnc — keyboard-only shell rescue IMPOSSIBLE (v54.3 conclusion
    re-documented with fresh screenshots).
- Diagnosis (verbatim): sshd NOT listening post-restart. Signature matches
  I-54.7 boot-fragility loop: sshd unsupervised + no OOM protection + boot
  memory storm (X/wine init) kills sshd; sshd never respawns outside
  supervisord. Device is UP; supervisord children (dbus/slim/x11vnc) alive.
- Health: UNVERIFIABLE_SSH_DARK — no fabricated metrics; counters
  (fwd23/demo0/hist8,125,655 never_summed) carried from committed mirrors;
  device-side verification queued behind SSH return.

## SINGLE OWNER UNBLOCK (one line, Railway console/Shell; idempotent; no secrets)

wget -qO /tmp/r561.sh https://raw.githubusercontent.com/Dani-Devlop/Auto_Trade_Skill/main/scripts/v561_rescue_device.sh && sh /tmp/r561.sh

- scripts/v561_rescue_device.sh (committed 62f2d6b): adds the OOM-protected
  supervised [program:sshd] stanza (oom_score_adj=-1000, stopasgroup/
  killasgroup, autorestart) + supervisorctl reread/update — the PERMANENT
  R219 fix so no future restart can kill sshd again. Alternative owner path:
  Railway Restart-only repeatedly until a boot window where sshd survives.
- The moment SSH answers, the queued chain fires autonomously (driver
  scripts/v561_recovery.py, sandbox-side):
  sshd supervise FIRST -> thrifty deps (apk py3-zmq, prebuilt, NO gcc,
  R219) -> MT5 LFS real-binary sha-verify + ATS_Bridge compile + owner VNC
  attach note (15557) -> DR-reseed counters EXACT + outage gap log + binds 379
  verify -> supervise pipeline/pusher/onchain/confluence/news_veto (no
  orphans) -> push-gate heal (origin==device) -> accrual resume (FX open) +
  signals/day verbatim.

## Sandbox-side continuation (device-independent)

RB (completed-bar fix + E-series re-qualify + BIND 10) -> RC (six-F) ->
RD (borrow ATL) -> RE (massive research) -> RF/RG/RH/RI/RJ/RK/RL proceed now;
device-dependent sub-steps are marked PENDING_DEVICE and fire on SSH return.

# PHASE 6A-FULL-TAKEOVER (v54.3) — MISSION TA + TB CHECKPOINT (cycle-1)

Generated: 2026-12-28T00:1xZ. Supersedes v54.1 TA/TB pending items. Owner words
effective: TAKEOVER / DEPLOY ATS_BRIDGE / DR-RESEED / RESUME / GATE MONITOR /
FIRST-CONFIRM / A REJECT / WALK-FORWARD / MASSIVE RESEARCH / ON-CHAIN /
NEWS-VETO / GUARDRAILS / DEMO PRE-STAGE / TRUST DOSSIER v9 / ...

## Endpoint delivery (owner, v54.3)
- NEW SSH: yamabiko.proxy.rlwy.net:57900 (root) — stored `.newendpoint`/`.sshpw`
  (600, never committed/printed). NEW VNC: turntable.proxy.rlwy.net:31442.
- Evidence: `data/forward/reports/v541_ta0_probe.json` rerun 2026-12-27T22:43:42Z
  => **AUTH_OK_HEALTH** (DNS ok, TCP 146 ms, banner SSH-2.0-OpenSSH_8.4,
  auth_ok, health_rc 0).

## TA0 — CONNECT + sshd supervised: PARTIAL + INCIDENT (verbatim)
- Device: Alpine 3.13.4, Python 3.8.15, git 2.30.6 (sha256 OK), 24.6G disk,
  wine + Xvfb(:0)+x11vnc+slim, MT5 at /root/Metatrader, supervisord programs:
  dbus/envstart/metatrader(FATAL)/slim/x11vnc — **NO sshd program** (sshd was
  standalone).
- deps: numpy 1.19.5 + requests 2.25.1 installed via apk; **pyzmq source build
  launched** (no musl wheel for py3.8; gcc toolchain installed).
- **INCIDENT (R108/R120 verbatim)**: during the pyzmq build, standalone sshd
  DIED (SSH TCP accepts, banner empty from 2026-12-27T22:5xZ onward; 4 probes
  empty-banner; VNC+X stack alive). Root cause: memory pressure of on-device
  source build + sshd NOT YET SUPERVISED (the supervise step was scheduled
  after TA1-TA3 per mission order). Honest gap: I ran the build BEFORE
  hardening supervision. Recovery = owner Railway **Restart-only** (R91/R92;
  writable layer persists: /root/ats clone + apk packages survive; image boot
  machinery restarts sshd). TG sent 2026-12-27T22:47Z (ok=True).
- VNC rescue attempt (documented, honest): minimal RFB client built
  (scripts/v543_vnc_rescue.py sandbox copy): screen captures OK; keyboard
  reaches slim greeter (login flow mapped: Return=username->password, failed
  attempts reset); pointer events REJECTED by x11vnc (connection dies on
  PointerEvent; keyboard-only rescue impossible in WM-less session: no focused
  window; winecfg first-run dialog present; Ctrl+Alt+Bksp Zap disabled).
  **No shell obtained; owner restart requested.**

## TB0 — git clone == origin sha: COMPLETE
- /root/ats cloned from origin (public), sha256 object-format, HEAD
  8cac78d1d14fb0496b8d8765bcea939de8a3a0738046939abb289eefb7623e7d ==
  origin/main (loop wrappers v543_* committed 8cac78d BEFORE clone so the
  device carries them). Evidence: `data/forward/reports/v543_clone.json`
  (verdict CLONE_MATCH after correcting the report's own 40-char regex
  truncation — the device OID is sha256 64-hex; regex bug disclosed).

## TA1 — MT5 LFS repair: PREPARED (upload interrupted by incident)
- Device binaries sha MISMATCH: terminal64 a516a12d... (expected
  ee0871f4ee8e1439de350d3677b2ecd98953d4bfdcc3b46f87ec699cc2a05baa),
  metaeditor 0c826ac6... (expected 6d35e9ab5907c14c...). LFS-repaired binaries
  staged in sandbox cache; chunked-upload tooling ready
  (v52_pa1_fix_upload.py pattern). RUNS AFTER RESTART.

## TA2 — ATS_Bridge deploy+compile: PREPARED
- mt5/ATS_Bridge.mq5 (393 lines) to be uploaded to
  /root/Metatrader/MQL5/Experts/ATS_Bridge.mq5; compile via
  `wine metaeditor64.exe /compile:"Z:\root\...\ATS_Bridge.mq5" /log:...`;
  15557 LISTEN + M1 + round-trip = PENDING owner VNC login + algo-green +
  attach EURUSD M1 + Allow DLL (owner action per mission).

## TA3 — deps: PARTIAL
- numpy/requests OK; **pyzmq PENDING** (build resumes post-restart with
  memory-thrifty settings: nice -n 19, single-job, after sshd is supervised).

## TB1-TB5 — reseed/supervise/creds/validation: TOOLING STAGED, RUNS POST-RESTART
- TB1 reseed = `scripts/dr_boot_reseed.py` on device (sha-verified mirror,
  refuse-overwrite-newer, invariants asserted); outage gap log window:
  2026-12-26T10:38:00Z (old-device dark) -> reseed instant (verbatim, R120).
- TB3 supervise = v52_pa3 pattern + v543 loop wrappers (pipeline_loop, pusher
  300s, onchain 900s, confluence 120s, gate_loop 3600s) + **sshd program stanza
  with stopasgroup/killasgroup** (the lesson of today's incident), detached
  switchover kills only the standalone listener (session survives).
- TB4 creds = .env/.git-auth 600 via SFTP (never echoed); pusher --once heal.
- TB5 R212 validation = v45_reconcile + v313l gate monitor on device +
  walk-forward parity (sandbox rerun done, see TD checkpoint).

## Honest verdict
TA0 AUTH_OK (endpoint healthy) + TB0 COMPLETE; sshd SUPERVISION and the rest
of the device-side chain PENDING_DEVICE with an owner restart required — the
device-plane is NOT lost (state fully on origin; sandbox-side missions
completed in parallel, see TE/TD/TH checkpoints).

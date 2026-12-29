# v64 RA1 — BOOT-DURABLE (R231) + EA RECOVERY (cycle-1, 2026-12-29T16:4x..18:15Z)

## RA1.1 repo-owned boot bundle applied on device (16:48:15Z)

`sh /root/ats/scripts/device_boot/apply_boot_bundle.sh` (deployed via origin `b88472c`):
- wrappers installed to /root/: slim-safe.sh, x11vnc-session.sh, start_envstart.sh,
  **mt5-run.sh (v64 RA1: archived verbatim from device into repo — device-ephemeral no more)**,
  v62_watchdog.py, restart_drill.sh.
- `supervisord_boot_patch.py` (backup-first, additive-only) applied to /etc/supervisord.conf:
  - slim: +startretries=10 +startsecs=5
  - x11vnc: command -> /bin/sh /root/x11vnc-session.sh; +startretries=10 +startsecs=5
  - envstart: command -> /bin/sh /root/start_envstart.sh; autorestart -> false (oneshot)
  - **metatrader (v64 RA1, R229): command=/bin/sh /root/mt5-run.sh; autorestart=true;
    startsecs=120; startretries=10; stopasgroup=true** (auto-restart with backoff;
    startsecs exceeds the wrapper 85s chart-race window)
  - **created [program:v62_watchdog]** (supervised watchdog)
  - `supervisorctl reread` + `update` done 16:48:15Z (verbatim apply log in
    /root/forward_state/data/forward/reports/v62_boot_apply.log)
- patcher hardening this cycle: single-pass IDEMPOTENCE fix (fresh section parse per
  target; v62 stale-index bug required a second pass) — verified: pass1 applies all
  managed keys, pass2/pass3 "already compliant — no changes"; configparser 13 program
  sections OK; dry-run on live conf copy verified before device apply.
- boot-durability wiring (R231 letter): `deploy/firstboot.sh` step 4.5 now runs
  `apply_boot_bundle.sh` at EVERY container start BEFORE `exec supervisord`
  (commit `b88472c`).

## RA1.2 restart drill — FAIL-to-honest-rewrite-to-PASS

- v62 drill verdict at 18:09:04Z was `FAIL` with instant-return: its wait loop was
  satisfied by STALE pre-restart state; `auth_up` was never set; `ea_init` matched the
  cumulative daily log (false positive); port checked before anything restarted.
  Root defect disclosed; supervisor stop alone is escaped by wine re-parenting
  (terminal64 pid survived a plain `supervisorctl restart metatrader` — verbatim).
- Honest rewrite (commit `45d7c9e` + timing fix): REAL dirty kill
  (`wineserver -k` + `pkill terminal64`), NEW-pid requirement, auth socket+file checks,
  15557 re-listen wait, EA INIT line timestamp-gated vs drill start (with 60s flush
  re-check; verbatim 18:13Z run: port=1 but log line visible 4s later).
- **PASS verdict (18:14:23Z, /root/forward_state/data/forward/reports/v64_restart_drill.json):**
  `{"utc":"2026-12-29T18:14:23Z","verdict":"PASS","x_socket":1,"slim_auth":1,
  "terminal64_new_pid_differs":1,"port_15557":1,"experts_init_after_start":1,
  "pre_pid":"17191","drill":"wineserver -k + restart slim+x11vnc+metatrader; NEVER Redeploy",
  "orders_sent":0}` + supervisorctl 13/13 RUNNING (12 core + v62_watchdog), no FATAL.

## RA1.3 EA auto-attach recovery proven twice (root cause fixed where fixable)

- Root cause of 15557-dark after restarts: MT5 start config `[Charts]
  Template_1=bridge` opens a DEFAULT chart (evidence: MACD(12,26,9) on screen vs
  chart01.chr params 8/17/9); bridge.tpl lacked `allowdll=1`; and NO boot ever loaded
  the profile EA — the only successful attach in the whole log history is the owner's
  manual VNC attach at `14:18:24Z expert ATS_Bridge (EURUSD,M1) loaded successfully`.
  (Template path retried 3 ways — patched tpl, tpl:=chr copy, [Charts] removed —
  no template expert attach ever succeeded on this box; disclosed verbatim.)
- Headless UI attach (sandbox-driven, reproducible, screenshots at every step):
  Insert → Experts → ATS_Bridge → dialog "ATS_Bridge 1.00 (EURUSD,M1)" →
  Dependencies: **Allow DLL imports** ticked → Common: **Allow Algo Trading** ticked → OK
  (~18:03Z). Coordinates correction disclosed: real screen 1920x1080 vs 1568x876
  screenshots (scale x1.2245/y1.2329); earlier mis-clicks attached-then-canceled
  ExpertMAPSAR (no residue — verified).
- Clean-exit chain (18:06Z): File→Exit → `18:06:08 deinit reason=9` →
  `18:06:10 Terminal shutdown with 0` (profile saved) → wrapper autorestart
  (startsecs=120 honored) → `18:06:17 started` → **`18:06:27.955 ATS_Bridge: bound
  15557 + INIT OK` EA AUTO-ATTACHED**.
- Dirty-kill chain (18:14Z drill): wineserver -k → restart → **PASS** (above).
- Watchdog fix: `ss` missing on device (busybox) made every port check report both
  ports dark (verbatim 16:53:22Z event `ports.error=FileNotFoundError`) —
  ss→netstat fallback committed (`5c7f481`), watchdog restarted, RUNNING pid 17682.

## RA1.4 disclosures

- `start_bridge.ini` contains the demo-account password in plaintext (device-local,
  P7 TD4 authored; observed during diagnosis; NEVER committed or echoed into
  reports — scrubbed; recommend owner rotation at leisure).
- Tool-output display layer ate `[m` sequences in sandbox transcripts (byte-level
  verified cosmetic-only; device files unaffected).
- MQL5 build 6416 on Wine 11.09 (device image updated since the v57 wine 4.0.3
  notes; MT5 self-updated 10:04Z via LiveUpdate then shut down cleanly).

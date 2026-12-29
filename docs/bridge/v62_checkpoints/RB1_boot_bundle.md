# v62 RB1 — BOOT-STABILITY BUNDLE (DURABLE, REPO-OWNED) — committed this cycle

Per R227 the FA fixes are promoted from device-only state to **repo-owned, idempotent, auto-applied** artifacts. All files are NEW (additive-only; no existing script/config modified in the repo; the supervisord edits happen device-side at apply time, backup-first):

| file | purpose | R227 clause covered |
|---|---|---|
| scripts/device_boot/slim-safe.sh | clears stale /tmp/.X0-lock + /tmp/.X11-unix/X0 + /var/lock/slim.lock ONLY when pgrep proves no live Xorg/slim; exec slim | "slim wrapper clears stale locks at boot" |
| scripts/device_boot/x11vnc-session.sh | bounded wait <=120 s for /tmp/.X11-unix/X0 AND /var/run/slim.auth, then exec x11vnc (v58 flags unchanged) | "x11vnc wrapper waits for X" |
| scripts/device_boot/start_envstart.sh | exports WINEPREFIX/WINEARCH/DISPLAY; bounded wait <=60 s; winecfg at most once (only when prefix missing); exec sleep infinity | "envstart oneshot" |
| scripts/device_boot/supervisord_boot_patch.py | additive, idempotent, backup-first patcher: [slim]/[x11vnc] command->wrappers + startretries=10/startsecs=5; [envstart] command->oneshot wrapper + autorestart=false; [v62_watchdog] created with autorestart=true; foreign sections byte-preserved; refuses --no-create when a section is missing | "supervisord startretries raised; envstart oneshot" |
| scripts/device_boot/v62_watchdog.py | RB3 watchdog (see RB2_RB3 doc) | watchdog |
| scripts/device_boot/restart_drill.sh | RB2 drill (restart-only, NEVER Redeploy R92) | "restart drill proves recovery" |
| scripts/device_boot/apply_boot_bundle.sh | installs wrappers to /root/, runs patcher, `supervisorctl reread && update`; NEVER restarts sshd (session-safety); idempotent | apply path |

**PINS (tests/test_boot_bundle_v62.py, 12 tests, ALL PASS sandbox-side):**
- slim-safe: pgrep-gated rm only; zero kill/pkill; exec slim.
- x11vnc: bounded 120 s wait; slim.auth flag; display :0.
- envstart: bounded 60 s wait; winecfg executes at most once; sleep infinity.
- patch: R227 values pinned (envstart autorestart=false, watchdog autorestart=true, retries 10); backup-before-write verified; foreign sections byte-identical after patch; watchdog section created; second run "already compliant" with NO new backup (idempotency proof).
- watchdog: zero order keywords (ORDER_FORBIDDEN scan); restart cap 1/episode; realert >=600 s; dark-episode => single TG alert + single REATTACH_ATTEMPT log record; supervisor-dead => ZERO restart attempts + "Owner action required" alert (fail-closed).
- apply: never touches sshd; no redeploy; reread+update wired.
- drill: restart-only trio (slim, x11vnc, metatrader); verdict JSON with orders_sent:0.

**Suite impact: 873 -> 885/0 (12 new pins), full-run evidence in RE0.**

Device-side application: `bash /root/ats/scripts/device_boot/apply_boot_bundle.sh` on the next device cycle (SSH recovery), or via owner-run VNC console. Until applied, the running device keeps the v58 FA state (which is what it has now); the bundle makes that state DURABLE across re-images instead of device-ephemeral.

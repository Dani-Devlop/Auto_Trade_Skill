# v62 RB2+RB3 — RESTART DRILL (PENDING_DEVICE) + WATCHDOG (COMMITTED) — 2026-12-29 cycle

## RB2 — Restart drill

- Drill script committed: scripts/device_boot/restart_drill.sh (restart-only trio `supervisorctl restart slim x11vnc metatrader`; bounded waits; checks X socket + slim.auth + terminal64 + 15557 LISTEN + Experts "initialized"; verdict JSON -> data/forward/reports/v62_restart_drill.json, pusher-whitelisted => reaches origin; orders_sent:0 hardcoded invariant).
- **Drill EXECUTION: PENDING_DEVICE (DEVICE_SSH_DARK)** — an unattended restart drill cannot be run from the sandbox; no drill verdict is claimed (R51/R52: no synthetic substitutes). The drill runs automatically on the next device cycle (or owner-side via VNC console: `bash /root/ats/scripts/device_boot/restart_drill.sh`).
- Prior drill evidence carried (v58 FB0, committed): sshd permanence drill PASSED (pid 3 -> 9767 autostart/autorestart). The v58 FA wrappers are live on device since ~11:05Z today (12/12 RUNNING at 12:47Z v60 probe). The RB1 bundle's job is to make exactly that state survive re-images — drill then proves X+MT5+EA+15557 recover unattended under the REPO-OWNED path.

## RB3 — Watchdog (committed, device-gated activation)

- scripts/device_boot/v62_watchdog.py: 60 s cadence; `ss -ltn` parse for :15557/:15558; supervisorctl health probe; **15557 dark >300 s => TG alert + max ONE `supervisorctl restart metatrader` per episode** (wrapper re-adopts/retries chart+template per v58 FA3); supervisord unreachable => TG "Owner action required", ZERO restart attempts (fail-closed); re-alert rate-limit 1800 s; verdicts appended to data/forward/reports/v62_watchdog_log.jsonl (whitelisted => origin-visible); reads /root/.env Telegram creds ONLY, never printed; **no order code** (pin-tested).
- Wiring: the RB1 supervisord patch creates [program:v62_watchdog] (autorestart=true) at apply time — so alerting + bounded recovery survive restarts unattended (R227: "watchdog alerts TG if 15557 down >5min").
- Sandbox-side functional proof: 12 pins pass, including dark-episode => alert+attempt and supervisor-dead => no-attempt (tests/test_boot_bundle_v62.py).
- **Live activation: PENDING_DEVICE** (bundle apply). Until then, the sandbox-side SSH recovery watcher (120 s cadence, v62_ssh_probe.log) covers the current DEVICE_SSH_DARK episode's alerting duty; a TG alert was already issued at cycle start.

**RB2 verdict: script committed, execution PENDING_DEVICE. RB3 verdict: watchdog committed+pin-proven, live activation at bundle apply.**

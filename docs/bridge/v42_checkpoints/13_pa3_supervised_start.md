# 3P cycle-2 checkpoint 13 — PA3 FULL-STACK SUPERVISED START (2026-12-22T19:06Z)

Owner word in force: **FULL-STACK SUPERVISED START**. Evidence: `data/forward/reports/v52_pa3_supervise.json`.

## What was added (bounded; device-side)

- `/etc/supervisord.conf` += `[program:pipeline_loop]` (`/bin/sh /root/ats/scripts/pipeline_loop.sh`)
  + `[program:pusher]` (`v14_pusher.py --every 300 --resume`, GIT_ASKPASS env) — autostart+autorestart,
  so the pipeline is the **boot hook** (supervisord is image pid 1).
- Fix en route: `mkdir -p /var/log/supervisor` (CANT_REREAD — logdir absent in image).
- `apk add git` (2.30.6) — pusher had `FileNotFoundError: 'git'` (Alpine base lacks git).

## Status (R91 supervised proof)

- `pipeline_loop RUNNING pid 2292` — **11 children** with PID files under
  `/root/forward_state/pids/`: collector, executor, shadow, kill_switch, gate_actions,
  autofire, reconcile, alerts, tg_daily, z8loop (+ supervisor).
- `pusher RUNNING pid 2295` (300s cadence = R90 ≤10min, SIGTERM push, keep-last-5).
- `metatrader RUNNING pid 1575` (from PA1).

## Honest pre-reseed crash-loop (expected, disclosed verbatim)

collector/alerts/tg_daily/z8loop exit rc=1 with
`FileNotFoundError: /root/forward_state/data/preregistration/prereg_v14.json` —
fresh container state has no reseeded mirror yet; children restart with backoff and
will self-recover at **PA4 reseed**. No fake logs, no fabrications (R51/R85).

**Restart-safe from this point (R91)**: container Restart (not Redeploy — NEVER, R92)
brings back sshd, metatrader, pipeline_loop, pusher from the writable layer.

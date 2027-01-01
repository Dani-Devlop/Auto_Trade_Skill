# v81 IA1 — DEVICE PUSHER PAUSED / ORIGIN SILENCE CONFIRMED

- Phase: 11A (v81) — GIT IDENTITY PURGE, mission IA1
- Executed (UTC): 2027-01-01 ~15:20Z
- Device: reseau.proxy.rlwy.net:36034 (sshd UP, uptime 8h43m; container rep-02cb819b)

## Pusher state (verbatim evidence)

- `supervisorctl status`: dbus FATAL, envstart RUNNING, metatrader RUNNING (pid 40987, uptime 20:10:55), slim RUNNING, sshd RUNNING (pid 52998), x11vnc RUNNING (pid 43124). **NO pusher program defined in /etc/supervisord.conf** ([program:...] set: slim, x11vnc, dbus, envstart, metatrader, sshd).
- Full `ps aux`: **no pusher process, no pipeline loop, no push loop running.** Only watchers:
  - pid 53480: `python3 /root/ats/scripts/v701_forward_engine.py --loop --cycle-seconds 60 --hours 24` (engine loop, heartbeat /root/forward_state/v70_dispatch/engine_state.json fresh 2027-01-01 15:17 device time)
  - pid 53493: `python3 /root/ats/scripts/v70_watch.py --hours 24`
- `/etc/periodic/15min/` and `/etc/periodic/hourly/`: EMPTY. `crontab -l`: maintenance run-parts only (no push entries).
- Pusher script exists at `/root/ats/scripts/v14_pusher.py` (mtime Dec 30 21:15) but **no process runs it**.

## Verdict

- PUSHER: ALREADY-DOWN (found not running; no loop to kill). PAUSED = CONFIRMED by absence-of-evidence sweep (ps full list + supervisord programs + periodic dirs + crontab). Nothing was killed; nothing to start-stop during the rewrite window.
- Watchers: running and UNTOUCHED (per phase order "device watchers may keep running; ONLY pusher paused"). Verified watchers contain ZERO `git` invocations (grep over both scripts: no git usage) — they only write `/root/forward_state` state files (untracked), so they cannot race the rewrite.

## Origin silence (R298 precondition)

- `git ls-remote origin main` => `ae7908f5413a4f75ed6f68900fc0a9c270823ec39c52ad2d4214358fec92ac1e` == local IA0 tip. No new commits; push-gate silence confirmed.

## Device repo observation (for ID0 planning, no action taken now)

- `/root/ats` HEAD: `0e469483` (2026-12-31 13:03Z, TRUE identity) — behind origin.
- Device-local identity already TRUE (`Dani-Devlop <214831379+...>`).
- Device has MODIFIED TRACKED files (runtime data ledgers: `data/forward/audit/v36k_ledger.jsonl`, `data/universe/*.jsonl`, 2 `device_run/` files). Plain `reset --hard` would overwrite these — ID0 will back them up and diff-merge (union-append device-only ledger rows) BEFORE reset, then disclose verbatim. `/root/forward_state` (untracked) is reset-safe.

## Window discipline

- Owner confirmed running NO other agent session during the window; pusher down; origin silent. Rewrite window conditions MET.

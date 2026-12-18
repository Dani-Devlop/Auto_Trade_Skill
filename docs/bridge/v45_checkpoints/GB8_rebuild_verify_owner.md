# v45.1 GB8 — REBUILD VERIFY (owner checklist)

Owner word (verbatim, message 2026-12-19): "DEPLOY REBUILD (owner)".
Status: RUNBOOK COMMITTED — execution PENDING_OWNER (sandbox SSH egress-blocked
R51; GitHub-as-transport primary; owner noVNC :6080 console).

## Deploy (RB-1, exact commands — owner console)

```bash
cd /root/ats && git pull origin main        # or fresh clone
cd /root/ats/deploy && docker build -t ats:v451 .
docker stop ats || true && docker rm ats || true
docker run -d --name ats -v /root:/root -p 22:22 -p 6080:6080 -p 15557:15557 ats:v451
```

KEEP /root volume: state, .env (600), ats survive; firstboot refreshes
/root/ats from origin/main at EVERY container start (push => refresh).
Rollback (<10 min): deploy/rollback.md; state NEVER rewritten (R2).

## Verification assertions (each must be observed verbatim)

1. `docker exec ats supervisorctl status` -> ALL RUNNING (sshd, xvfb, openbox,
   x11vnc, novnc, wine/MT5, pipeline_loop).
2. sshd answers from outside + hardening drop-in applied:
   `grep MaxStartups /etc/ssh/sshd_config.d/99-ats-hardening.conf` ->
   `MaxStartups 100:30:200`.
3. firstboot log shows origin/main refresh at boot (GitHub-at-boot): the
   container start pulled commit >= 0bca43d (v45.1 GB chain).
4. Selfcheck asserts the canonical interpreter:
   `/usr/bin/python3 --version` -> Python 3.8.15;
   `python3 -c "import numpy; print(numpy.__version__)"` -> 1.19.5.
5. Executor log 53 scenarios line (A/E/F/G/K/H34/L2/M/N/P/R/T/T2/C composition)
   + T2 feature paths bound (prereg sha16 7d31c8d9144bb1ea asserted in log).
6. Gate-actions child hourly; no crossing -> honest no-op exit 0 (R50).
7. NEW v45.1 children running:
   - `shadow` log: "shadow run: n=... journal=chain verified" lines every 5 min
   - `kill_switch` log: "no trigger; state clean" (or trigger lines if KILL)
   - `reconcile` log: "reconcile OK: ..." (6h cadence)
8. MT5 demo bridge answers on 127.0.0.1:15557 inside the container;
   `data/forward/broker/bridge_alive_evidence.json` fresh;
   `data/forward/broker/wire/M1_*.csv` growing (REAL demo M1).
9. Pusher commits shadow artifacts to GitHub every 5 min (check the repo for
   data/forward/shadow/shadow_summary.json updates).
10. Telegram: next §2/daily report arrives; scrubbed (S8).

## After verification (owner reports back, agent verifies from GitHub)

- The GB1 REAL-DEMO sustained record starts accruing automatically
  (>=24h or >=50 FORWARD_SIGNAL fills -> track record + §T report).
- The device fire-drill (GB2 03_kill_switch.md) can then be executed.
- The dashboard v2 regenerates with live numbers
  (`python3 scripts/v45_dashboard_build.py`).

## Honest status

Every assertion above is UNVERIFIED until the owner runs it — no claim of
device verification is made anywhere in the v45.1 chain (R54; PENDING_OWNER
labeled in GA0 and GB1/GB2 checkpoints).

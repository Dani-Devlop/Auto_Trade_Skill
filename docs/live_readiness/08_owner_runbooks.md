# 08 — Owner runbooks (BUILD-ONLY)

All commands are run on the device (owner VNC console at noVNC :6080, or SSH
after the GB8 rebuild). PY = /usr/bin/python3. State root = /root/forward_state.
Secrets are never printed or echoed.

## RB-1 — Deploy the rebuild (GB8, owner word DEPLOY REBUILD given)

1. Pull: `cd /root/ats && git pull origin main` (or fresh clone).
2. Build: `cd /root/ats/deploy && docker build -t ats:v451 .`
3. Run (KEEP volume):
   `docker run -d --name ats -v /root:/root -p 22:22 -p 6080:6080 -p 15557:15557 ats:v451`
4. Verify (exact assertions in deploy/REBUILD_RUNBOOK_v44.md):
   supervisord units RUNNING; sshd answers; `sh /root/boot_restore.sh` or
   firstboot refreshed /root/ats from origin/main; 53 scenarios line in
   executor log; gate-actions hourly child alive; port 15557 answered by the
   MT5 demo bridge; broker M1 wires fresh in data/forward/broker/wire/.
5. Rollback if anything fails: deploy/rollback.md (<10 min, state untouched).

## RB-2 — Enable demo execution (owner word CONNECT MT5; gate pass-set>0)

Precondition: promotion bar passed for at least one track (pass-set>0 —
currently 0, so this runbook is INERT until then; R11/R25/R53).
1. Verify kill-switch clean: `cat /root/forward_state/data/forward/kill_switch_state.json`
   (absent or active:false).
2. Verify reconcile OK: `python3 /root/ats/scripts/v45_reconcile.py --root /root/forward_state`
3. MT5 demo creds live in /root/.env (never printed). Bridge brings the demo
   terminal up under Wine (supervised).
4. Flip the demo execution switch ONLY after the owner repeats the word in a
   message (the switch is LOCKED, rc=7 until then — v44 FA6 T1-T7 contract).
5. First session: shadow engine keeps running (R52) alongside; demo orders
   go through the order module only; kill-switch file must be pre-created
   EMPTY-armed (`--status` shows active:false).

## RB-3 — Kill everything now (any time, no tooling required)

`echo "owner reason" > /root/forward_state/KILL`
Then next cycle: kill-switch fires, executor halts before compute, Telegram
alert sent. To also stop the daemons: `supervisorctl stop all` (or
`docker stop ats`).

## RB-4 — Clear the kill switch (owner words)

1. Delete the KILL file if present: `rm /root/forward_state/KILL`
2. `python3 /root/ats/scripts/v45_kill_switch.py --root /root/forward_state \
   --clear --reason "<owner words verbatim>"`
3. Confirm: `--status` shows active:false.

## RB-5 — Daily operator check (5 minutes)

1. `python3 /root/ats/scripts/v45_reconcile.py --root /root/forward_state`
   -> expect exit 0.
2. `python3 /root/ats/scripts/v45_shadow_engine.py --verify-journal`
   -> expect {"ok": true}.
3. Read data/forward/reports/v45_reconcile.json (broker balance 3000.0 on
   demo; shadow summary; counters).
4. Check Telegram for the daily §T report.

## RB-6 — Rotate credentials (owner word ROTATE NOW)

1. Generate new GH PAT / Telegram bot token / MT5 password out-of-band.
2. Via VNC console edit /root/.env (chmod 600 preserved). NEVER commit .env.
3. Restart pusher/pipeline (`supervisorctl restart pipeline_loop` or docker
   restart) so the new tokens load.
4. Verify: pusher's next cycle pushes (new commit appears on GitHub).

## RB-7 — Stop the campaign (owner word STOP CAMPAIGN)

1. KILL file (RB-3) + `supervisorctl stop all`.
2. Final §T report is sent by the service on graceful stop.
3. State volume retained; restart later resumes from committed artifacts.

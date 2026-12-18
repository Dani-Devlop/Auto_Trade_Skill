# 06 — Disaster recovery (BUILD-ONLY)

## Failure classes and responses

| Class | Example | Detection | Recovery |
| --- | --- | --- | --- |
| Daemon crash | collector/executor/shadow child dies | supervisord autorestart + pipeline supervisor restart loop (two layers) + heartbeat staleness | automatic restart with capped backoff; no operator action |
| SSH unreachable | sandbox egress-blocked / banner EOF (v41-v44 saga) | agent probe fails; owner VNC works | GitHub-as-transport continues (pusher commits device reports); rebuild deploy (GB8) ends the fragility: supervised sshd + GitHub-at-boot |
| Container loss | Railway rebuild / host reboot | heartbeat missing | docker run with the KEEP /root volume: state, secrets and ats survive; firstboot refreshes code from origin/main at every start |
| Corrupt state file | counters.json / journal partial write | reconcile mismatch (GB2) persisting 2 runs | NEVER in-place edit; root-cause patch via GitHub; recompute-only semantics make a full recomputation the fix |
| Secrets compromise | token leak suspected | owner decision | owner word ROTATE NOW (rotate GH token, bot token, MT5 password); .env rewritten via VNC console, never committed |
| MT5 bridge dead | Wine/MT5 hang | bridge_alive_evidence.json stale; collector keeps exchange data | data-only mode continues (documented WAITING_FOR_EA); shadow falls back to EXCHANGE_M1 source with per-record label; broker-spread model default labeled |

## The two recovery primitives

1. **KEEP volume + GitHub-at-boot** (v44 rebuild): `/root` (state, .env, ats)
   is a volume; code is refreshed from origin/main at every container start;
   state is NEVER baked or rewritten by a build (R2).
2. **Recompute-only executor**: any run recomputes the whole forward window
   deterministically from bar stores; checkpoints track ingestion, not trade
   state — a lost process cannot drift the counted evidence.

## Rollback (<10 min, documented)

deploy/rollback.md + deploy/REBUILD_RUNBOOK_v44.md: rebuild with the previous
image tag / revert the last push (git revert commit) -> container restart ->
firstboot pulls the reverted code. State volume untouched throughout.

## Backup posture

- Git remote (GitHub) holds every whitelisted artifact (5-min pusher cadence).
- The ONLY state not in git: raw bar stores (re-fetchable from Binance/Yahoo;
  manifests with sha256 committed) and .env (secrets — never leaves the box).
- Recovery point objective: <= 5 minutes of whitelisted artifacts; recovery
  time objective: <= 10 minutes (documented rollback path).

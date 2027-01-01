# v81 ID0 — DEVICE RESYNC + PUSHER RESUME (R299)

- Phase: 11A (v81) — GIT IDENTITY PURGE, mission ID0
- Executed (UTC): 2027-01-01 15:24–15:37Z

## Pre-reset data preservation (no unique row lost)

- Device `/root/ats` was at `0e469483` (2026-12-31 13:03Z, TRUE identity) with **8 modified tracked files** + many untracked files.
- Backup BEFORE reset: `/root/v81_id0_backup/modified_tracked_backup.tar.gz` (198,784 bytes) + per-file device-only row extracts.
- Device-only ledger rows extracted order-preserving (deduped) and RE-APPENDED after reset (union merge):
  - `data/forward/audit/v36k_ledger.jsonl`: origin 173 lines, device 174, **+1 device-only row** — the `seq 173 FINAL_v79_2_cycle1` audit-chain entry (verbatim preserved; restored total = 174 lines). CRITICAL audit row saved.
  - `data/universe/universe_ledger_v75.jsonl`: origin 2401, device 5811 physical (1009 device-only UNIQUE rows; device file contained duplicate physical lines) — restored total = **3410 = 2401 + 1009** unique rows; ZERO unique device rows lost, duplicate physical lines deduped (disclosed).
  - `data/universe/v75_md_enqueue.jsonl`: origin 30, device 39, **+9** device-only rows; restored total = 39.
- `data/universe/v75_md_harvest.json`: runtime harvest snapshot (regenerable) — origin version adopted; device copy preserved in backup; 36 diff lines disclosed.
- Code files: `scripts/v70_dispatcher.py` DEVICE==ORIGIN (no loss). `scripts/v73_wf_new.py` (13 diff lines), `device_run/v73_watch_done.sh` (38), `device_run/v75_mf_harvest.py` (20) had device-local deltas — **backed up, NOT auto-restored** (origin canonical per v79.2 close); owner can re-apply from backup if desired.
- Untracked `/root/forward_state` (engine state, counters, dispatch, logs) + `data/` stores: PRESERVED (reset --hard never touches untracked).

## Resync + identity (R299)

- `git fetch origin` + `git reset --hard origin/main` => device HEAD `bc0dbaca` (rewritten origin tip) → later `73459904`.
- Device repo-local identity verified: `Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>`.
- Device-only ledger restoration committed device-side: **`a69b94ba`** — pushed, and API-verified: author.name/email = Dani-Devlop / TRUE email, author.login = **Dani-Devlop**, committer.login = **Dani-Devlop** (server-side proof of the resumed device push path).

## Device credential repair (root-cause disclosure)

- Device push was credential-broken: `/root/.git-credentials` EMPTY (0 bytes) and device `.env` `GH_TOKEN` returns **401 Unauthorized** (old token dead — explains 26h of no device pushes; origin freshness since 2026-12-31 13:03Z was maintained by sandbox-side pushes).
- Fix: NEW token installed device-side: `/root/.git-credentials` (chmod 600) + `.env` `GH_TOKEN` updated to NEW + `GH_TOKEN_NEW` appended (both 600). Token value NEVER echoed/printed anywhere. **Owner must ROTATE this token after the cycle (R301) and re-issue a fresh token to the device `.env`.**

## Pusher resume

- Pusher relaunched (`nohup python3 scripts/v14_pusher.py --every 300`, PID 413): first cycle immediate — `v46 R107 mirror: 1 state artifact(s) synced`, `§2 report sent: ok=True`, `PUSH-GATE FRESH: origin==device a69b94ba`.
- After ID1 deploy (below), pusher restarted with guard code (PID 1701): log line `R300 identity-guard: identity OK: Dani-Devlop <214831379+...>` then `PUSH-GATE FRESH: origin==device 73459904`.
- Next pusher-originated checkpoint commit: whitelisted artifacts unchanged so far (engine writes on transitions; watchers running untouched) — pusher identity is belt-and-braces guaranteed by R300 guard + explicit `-c user.name/user.email` TRUE constants in `stage_and_commit`; device push identity already API-proven via `a69b94ba` (above).
- Watchers `v701_forward_engine.py --loop` + `v70_watch.py --hours 24`: UNTOUCHED throughout.

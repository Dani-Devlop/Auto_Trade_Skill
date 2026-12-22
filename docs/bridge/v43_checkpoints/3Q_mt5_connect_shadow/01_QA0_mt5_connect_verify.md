# 3Q cycle-1 checkpoint 01 — QA0 MT5 CONNECT VERIFY (2026-12-22T20:0x–20:3xZ)

Verdict: **MT5 NOT CONNECTED — OWNER-PENDING (R87) + NEW BLOCKER: CGROUP MEMORY SATURATION (owner decision required)**. Poll results (secrets-safe probes v43_qa0_probe1..5.sh + v43_fix1/2.sh, device time UTC):

| QA0 poll item | Result |
| --- | --- |
| 15557 LISTEN | **ABSENT** (ss -tln: only :22, :5900) — owner VNC login pending, expected per R87; without login there is no EA socket and no broker M1 flow |
| broker M1 flow | **NONE** — bridge not supervised, MT5 terminal never writes a terminal log (`/root/Metatrader/logs/` newest = image-build 20250518.log), no broker quotes |
| TG 200 | **PASS** — device-side `getMe` HTTP 200 (python urllib via /root/.env token, code printed only) |
| x11vnc :5900 | LISTEN (raw VNC edge `ballast.proxy.rlwy.net:25873` TCP_OK 0.04s from sandbox) — ready for owner |
| algo trading / EA / market watch | NOT VERIFIABLE — requires terminal up + owner login (R87); agent does not touch MT5 credentials |

## Incident A (found during QA0): MT5 is NOT "RUNNING" — it is a ~60s OOM crash-loop

- supervisorctl: `metatrader RUNNING pid 11227 uptime 0:00:07` (20:06:25Z) → `RUNNING pid 11347 uptime 0:00:06` (20:07:31Z) → `RUNNING pid 11679` (20:12) → restarts every ~60–70s. PA1's "RUNNING pid 1575" was a single-probe snapshot; flap was real and ongoing.
- No new terminal log ever written (terminal never reaches logging init).
- Root cause (evidence, verbatim): `/sys/fs/cgroup/memory.max=999997440` (~1 GB Railway plan), `memory.current=999636992` — **AT the limit**; `memory.events: max 4604+, oom_kill 73→81`; `pipeline_loop_sup.err` contains six bare `Killed` lines; pipeline_loop.log shows `child collector exited rc=137` (SIGKILL) repeatedly (19:56, 20:00, 20:22, 20:27). The 11-children python stack + wine + MT5 cannot coexist in ~1 GB; the OOM killer reaps the largest allocation (terminal64 during init).
- Bounded action taken (reversible, NOT a Redeploy, R92 held): `supervisorctl stop metatrader` at 20:23Z → **MT5_HALTED_OOM**; stale `winecfg.exe` (pid 1337, hung since boot) killed by exact pid. Restart is one command (`supervisorctl start metatrader`) once memory headroom exists (owner decision) — after which the owner performs the VNC login (R87) within a stable session.

## Incident B (found during QA0): device pusher mirror STALE — non-fast-forward, R90/R93 breach — FIXED

- Evidence: pusher.log tail showed git non-fast-forward hints; device `main...origin/main [ahead 5]` (12bc0af, a49af0a, d3e8cc8, 7dee612, 8f2ff32 stacked, unpushable); last device commit on origin was 77283ca 19:36:46Z → >30 min stale at 20:07Z. Cause: `v14_pusher.py push()` did a bare `git push` with no fetch/rebase — origin/main moved when the sandbox closed v42 cycle-2 (a74cd96) between device pushes.
- Fix (commit cd11a6b): `sync_and_push()` = fetch origin/main → stash-safe rebase (plain, fallback `-X theirs` favoring the device-replayed commit — device commits touch data/forward/* only) → push, every cycle even with no new device commit. Deployed via git (no file surgery): device `supervisorctl stop pusher` → manual fetch+stash+rebase (**REBASE_OK**) → `supervisorctl start pusher` (runs patched code from origin).
- Healed proof: device pusher pushed `cd11a6b..a479e86` at 20:23Z then `a479e86..11db02c` at 20:28Z; device `## main...origin/main` (in sync, ahead 0). Mirror cadence restored ≈5 min.

## Incident C (found during QA0): five orphan child loops (R19 violation) — FIXED

- `ps` scan found a dead-generation parallel loop set (pids 6310 autofire, 6313 reconcile, 6314 gate_actions, 6316 kill_switch, 6323 shadow) not tracked by any pid file — duplicate engines racing shared journals. Killed by EXACT pid after confirming no engine python was mid-run (torn-line safety); post-fix scan shows exactly the pid-file set (9105/9108/9109/9115/9116), one per child.

## Stack state after fixes (20:29:42Z)

- supervisorctl: dbus/envstart/metatrader(STOPPED, deliberate)/pipeline_loop/pusher/slim/sshd/x11vnc — pipeline RUNNING (pid 9073), pusher RUNNING (pid 12408, patched).
- Memory freed: memory.current 999,636,992 → 841,494,528 (≈158 MB headroom) at 20:23Z; back at 932 MB by 20:29Z under collector catch-up bursts; oom_kill 81. Collector still dies rc=137 every ~5 min mid-backfill burst (catch-up walking the outage window day-by-day; backfills DO land and progress per cycle — DEGRADED-BUT-PROGRESSING, disclosed verbatim).
- Counters EXACT (device `counters.json`): `fwd_paper=8 fwd_demo=0 hist=8,125,655 never_summed=True forward_start=2026-12-12T16:53:54Z B=RETIRED frozen=35`.

## Owner connect brief (VNC, R87 — agent does not touch MT5 credentials)

1. Open raw VNC `ballast.proxy.rlwy.net:25873` (maps to device :5900; x11vnc LISTEN confirmed).
2. **Memory decision first (QB8 fork below)** — with the current ~1 GB limit the terminal cannot stay up even for login; owner words trigger `supervisorctl start metatrader` (+ headroom measures).
3. In the MT5 terminal: broker demo login (File → Login to Trade Account) + enable Algo Trading button; the data-only EA/bridge then serves 15557.
4. Agent-side verification after owner says connected: 15557 LISTEN + broker M1 flow + market watch symbols (health checks only).

## QB8 fork presented to owner (no unilateral decision; ruin default unchanged)

- **Option A — Railway plan memory upgrade** (owner spend decision): only structural fix. WARNING (R92): a plan change on Railway redeploys the container → NO volume → device filesystem wiped → the PROVEN DR path applies (reseed-from-repo-mirror per DR_RUNBOOK_newrailway.md, executed successfully 2026-12-22 19:07Z; ~20 min). After DR: `supervisorctl start metatrader` + owner VNC login + bridge wiring + kill-switch decision.
- **Option B — no spend**: MT5 stays halted (documented WAITING_FOR_EA honest); pipeline/shadow/gates continue on Binance collector data within the 1 GB fit; R96 REAL-broker-quote shadow sustain remains NOT MET (blocked), rubric stays 77.0 with the same ladder.

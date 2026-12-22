# 3P cycle-2 checkpoint 15 — PA5 VNC HANDOFF + PA6 FIRST LIVE CYCLE (2026-12-22T19:3x–19:4xZ)

Owner words in force: **PUSHER MIRROR / GATES RESUME / R87**. Evidence:
`data/forward/reports/v52_pa6_first_cycle.json` + device logs (verbatim quotes).

## PA5 — owner VNC handoff (R87 respected end-to-end)

- Agent NEVER touched MT5 login keys. Health-poll only: metatrader RUNNING pid 1575;
  :5900 LISTEN (raw VNC via `ballast.proxy.rlwy.net:25873`); 15557 pending owner login+EA.
- TG handoff sent (owner decision requested on kill-switch clearance — see below).
- noVNC web :6900 absent in image (disclosed, non-blocking; raw VNC primary per owner).

## PA6 — first post-reseed live cycle evidence

| Artifact | State |
| --- | --- |
| counters (device) | `fwd_paper=8 fwd_demo=0 hist=8,125,655 never_summed=true` EXACT |
| cells_v14.jsonl | 91,322 lines (composition archive reseeded) |
| shadow journal | 853 lines, chain verified device-side; shadow LIVE emitting (uncounted, R52) |
| collector | LIVE — T3 gate admitted PEPEUSDT; m1 backfills DOGE/LINK/AVAX/APT/SUI (Binance real exchange bars) |
| executor | cycles run, halted by pre-registered kill-switch BEFORE trade computation (honest fail-safe) |
| binds (R88) | all UNBOUND — rebuild arms at first post-reseed live cycle once owner clears kill-switch (honest PENDING_OWNER) |
| pusher mirror (R90) | **device commit `ad310ad` on origin/main** (shadow_summary + shadow_track_record, counters recomputed idempotently) |

## Concurrency incident (found + fixed, disclosed verbatim)

Pipeline respawns during PA3/PA4 left **orphaned child generations** (3 collectors,
2 executor services) → tmp-rename races (`forward_service_heartbeat.tmp` FileNotFoundError)
+ double exchange polling. Fix per R19 (kill by EXACT pid / pid files only):
- 79 orphans killed by exact pid (list in device shell history; 3 gen sweep);
- collectors deduped via authoritative `pids/collector.pid`;
- `stopasgroup=true killasgroup=true` added to [program:pipeline_loop] stanza
  (supervisor now reaps the whole tree — structurally prevents recurrence);
- surviving re-parented executor killed by exact pid 8365.
Final state: **exactly 1 process per child** (/proc scan), pusher 1, metatrader 1.

## Env deployment (R87 boundary held)

`/root/ats/.env` + `/root/.env` (both 600): TELEGRAM_BOT_TOKEN + TELEGRAM_OWNER_CHAT_ID
ONLY (agent-owned alerting creds). NO MT5 keys deployed — those remain owner-VNC-only.

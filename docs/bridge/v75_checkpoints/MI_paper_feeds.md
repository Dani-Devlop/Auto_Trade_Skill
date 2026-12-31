# MI PAPER-FEEDS TIER (v75) — 20261231T111704Z
- MI0: paper-feeds ACTIVE. Root-cause note: carried pair (pids 5465/5527, first_run 2026-12-30T23:56:22Z) was ALIVE the whole session; a duplicate engine spawned by this cycle was killed; single-instance verified via /proc scan
- engine: v701_forward_engine --loop --cycle-seconds 60 --hours 24 (deadline 2027-01-01T11:16Z approx); R274 crypto 24/7 + FX replay cursor; rc=7 V8 guard; completed-bar only
- MI1: dispatcher ACTIVE per-minute via v70_watch (paper, max 0.01, G0-G9 gates: daily-loss 3%, circuit-breaker, fat-finger, idempotent keys)
- MI3: counters labeled PAPER-FEEDS (ladder_counters.json v701 schema; fwd_demo separate; 8,125,655 replays NEVER summed)
- MI5: per-fill log = decisions.jsonl ORDER_PLACED lines (bridge-gated; currently no PONG -> no orders possible, disclosed)
- MI9: bounded 24h watcher armed (nohup+poll+15min bucket checkpoints; R97 self-terminating)
- DEDUP CORRECTION ($ts): tail-based kill dropped the wrong pids (scanner-self exclusion misapplied) -> 2 instances transiently; bracket-trick kill (ps|grep [s]cripts) applied; single instance each verified: engine=1 watcher=1; engine_state.json parsed OK

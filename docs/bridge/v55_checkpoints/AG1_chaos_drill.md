# AG1 — CHAOS (kill-drills + market-attack) — LIVE DEVICE DRILL EXECUTED
- Status: DONE (live drill this cycle)
- Drill: executor child killed mid-session (2026-12-28T18:05:08Z exit). Observed: pipeline_loop auto-restart with backoff; executor back at 18:10:19Z with pinned binds; counters recomputed idempotently (demo 0; never_summed intact); binds SURVIVED (tz_bound/ty_bound pinned values intact); no orphans; no OOM (memory stable ~600 MB available); pusher unaffected (state pushed at 18:11:13Z).
- Market-attack generators: six-F F5 (flash/sweep/spoof/stale) signature-pinned (v56.1 RC); fail-closed adversarial semantics carried; enforcement ledger v561_rc6_defense_ledger.json (F1 decay PASS 5/17, F2 sweep PASS 8/17, F3 NOT_EVALUABLE_NO_VOLUME disclosed, F4 regime FAIL 17/17 -> ALL MONITOR_ONLY honest zero).
- The sshd restart drill itself is deferred to an owner-attended window (AA1 note).

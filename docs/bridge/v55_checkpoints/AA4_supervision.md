# AA4 — SUPERVISED PIPELINE (no orphans)
- Status: DONE
- Supervisor programs added (idempotent, additive): `pipeline` (scripts/pipeline_loop.sh), `pusher` (v14_pusher.py --resume --every 300), `gate_loop` (v543_gate_loop.sh hourly), `onchain_loop` (v543_onchain_loop.sh 900s), `confluence_loop` (v543_confluence_loop.sh 120s), `news_veto_loop` (v561_news_veto_loop.sh 900s JOURNAL-ONLY).
- Observed RUNNING (verbatim `supervisorctl status`): metatrader, pipeline, pusher, sshd, x11vnc, confluence_loop, gate_loop, news_veto_loop, onchain_loop — all RUNNING; dbus/slim/envstart (platform) RUNNING.
- Pipeline children (loop-managed, restart backoff): collector, executor, alerts, tg_daily, z8loop. Executor first-run failed honestly (missing prereg_v14.json) -> fixed by AA3 prereg restore -> cycles green.
- No orphans: process census 14 python3 procs, all accounted (loops + children); memory ~604 MB available at 18:15Z; load guard (GUARD_WARN>4/DEFER>8, fail-open capped per R5) active.
- Device-side test proof: pytest subset on device (TY pins + completed-bar + RB3 + guardrails + news-veto) -> "79 passed in 1.99s".

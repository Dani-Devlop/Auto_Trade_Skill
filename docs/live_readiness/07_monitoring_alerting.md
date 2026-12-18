# 07 — Monitoring / alerting (BUILD-ONLY)

## Supervision (two layers)

1. **supervisord** (rebuild image): every daemon supervised with autorestart
   — sshd, Xvfb, openbox, x11vnc, noVNC, MT5-under-Wine, pipeline supervisor.
2. **pipeline_loop.sh** supervisor: children (collector, executor, tg_daily,
   alerts, z8loop, autofire, gate_actions, shadow, kill_switch, reconcile)
   each with restart loop + PID files (v31 R19: restart by PID file only,
   never pkill -f self-match).

## Liveness artifacts (committed by the pusher every 5 min)

| Artifact | Producer | Freshness expectation |
| --- | --- | --- |
| data/forward/forward_service_heartbeat.json | forward_execution service | <= 5 min |
| data/forward/collector_heartbeat.json | collector | <= 5 min |
| heartbeat (pipeline supervisor) | pipeline_loop | <= 30 s |
| data/forward/mt5_bridge_status.json | MT5 bridge | <= 5 min (bridge up) |
| selfcheck_latest.json | boot selfcheck | at boot |
| data/forward/shadow/shadow_summary.json | shadow engine | <= 5 min |

Staleness beyond 3x the expectation = incident: alerts engine (v34_alerts)
raises a state-transition alert; Telegram via §T (scrubbed, T8 retry).

## Telegram reporting contract (§T, unchanged)

- §2 runtime reports: every 2h of service runtime.
- Daily accrual report (tg_daily): counts, honest zero, distances.
- Per-1k trade reports, final report on graceful stop (T4/T5 progress bars).
- v45.1 additions: GB1 shadow record, GB2 package, GB3 expansion, GB4
  portfolio, GB5 dossiers, GB6 product, GB7 rubric pre/post, GB8 rebuild,
  GA3 gate-fire, GA4 confirm, GA5 reject — each a separate scrubbed message.
- Failures NEVER block state writes (report is retried/logged, T8).

## Alert taxonomy (v45.1)

| Severity | Example | Channel |
| --- | --- | --- |
| CRITICAL | kill-switch active; reconcile mismatch x2 runs; counters-vs-cells drift | Telegram immediate + state file |
| WARN | bridge dead (data-only mode); staleness; journal verify fail | Telegram + log |
| INFO | daily accrual; shadow summary; gate no-op hours | daily/2h cadence |

## Dashboards

Owner dashboard v2 (GB6) reads the committed JSON artifacts (counters, shadow
record/curve, rubric) — static, scrubbed, no secrets, regenerable from git
history alone.

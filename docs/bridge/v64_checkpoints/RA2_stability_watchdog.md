# v64 RA2 — IA STABILITY: UPTIME PROOF + WATCHDOG + RSS/CPU BASELINE (cycle-1)

## RA2.1 uptime sampler (bounded, self-terminating — R97-compliant disclosure)

`/root/v64_uptime_sampler.sh` started detached 18:16:56Z: 60 samples x 60s, then
self-terminates. NOT a recurring scheduled task (R97): single bounded observation run
for this cycle's stability proof. Output:
`/root/forward_state/data/forward/reports/v64_uptime_probe.jsonl` (pusher-whitelisted;
reaches origin). Sample fields: utc, sup_running, sup_fatal, p15557, loadavg.

First samples verbatim:
- `{"utc":"2026-12-29T18:16:56Z","sup_running":13,"sup_fatal":0,"p15557":1,"loadavg":"2.85 3.02 2.59"}`
- `{"utc":"2026-12-29T18:17:57Z","sup_running":13,"sup_fatal":0,"p15557":1,"loadavg":"2.02 2.76 2.52"}`

TRUTHFUL WINDOW DISCLOSURE: the 60-minute design window started 18:16:56Z; the FINAL
reported window in the RE3 final report will state the ACTUAL samples collected by
cycle end (no extrapolation). One full drill restart cycle (18:14Z) precedes the
window start — the window measures post-drill steady state.

## RA2.2 watchdog verification

- `v62_watchdog` supervised (autorestart=true, startsecs=10), RUNNING pid 17682 after
  the ss→netstat fix (`5c7f481`).
- Historic behavior verbatim (16:53:22Z, during the real dark episode):
  `{"down_for_s":303.5,"event":"REATTACH_ATTEMPT","out":"metatrader: stopped\nmetatrader: started","ports":{"15557":false,"15558":false,"error":"FileNotFoundError"},"utc":"2026-12-29T16:53:22Z"}`
  — dark >300s triggered exactly ONE `supervisorctl restart metatrader` (cap 1/episode)
  + TG alert; caps + dedup (re-alert ≤1800s) verified in code. The FileNotFoundError
  port artifact is FIXED (netstat fallback); behavior contract unchanged: DOWN>5min ⇒
  TG + bounded re-attach; supervisord unreachable ⇒ TG only (fail-closed).
- `--once` probe after fix: silent (no event) while 15557 is up — correct.

## RA2.3 RSS/CPU baseline

`/root/forward_state/data/forward/reports/v64_resource_baseline.json` (pusher-whitelisted)
captured 18:16:56Z: loadavg `2.85 3.02 2.59`; free -m snapshot; top-RSS processes
(wine/terminal64, supervisord children, python loops); df /root. Alert rule per v63
R229 lineage: sustained >85% memory or sustained load escalation ⇒ TG alert (watchdog
log + sampler serve as the measurement source). Current state well inside bounds
(11/185 procs-threads, 24G disk free per MT5 log line).

## RA2.4 clock note (honesty)

Device OS clock == sandbox clock within 3s (18:18:15Z vs 18:18:18Z). Broker server
time = UTC+2 (`server_gmt_offset_s=-7199` from the EA itself); MT5 bar epochs are
server-time-rendered — all RB2 arithmetic in RB0_RB4_bridge_verify.md accounts for
this offset explicitly.

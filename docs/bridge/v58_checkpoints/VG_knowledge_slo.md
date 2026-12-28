# VG6-VG7 DASHBOARD / KNOWLEDGE / SLO / INCIDENT (cycle-1)

Generated: 2026-12-28 cycle-1.

## VG6 knowledge set

- DASHBOARD v4 regenerated fresh this cycle: snapshot
  `data/forward/reports/v52_dashboard_snapshot.json` sha16 `d8e7c4bfca6e12b2`
  (counters / composition_cells / trades_forward_sum / per_track_trades / suite /
  rubric / onchain).
- PLAYBOOK bumped v20 -> v21 via section-29 v58 addendum (comprehensive backtest,
  mining survivors, accrual economics, risk stance, carry adjudication).
- TAXONOMY + FAILURE ATLAS: this cycle adds two atlas entries — (1) d1-gap-fill
  artifact class (BH survivors on unvalidated replay semantics; NOT staged), and
  (2) occurrence-floor dominance on daily bars (8756/10000 mining variants fail
  n<50; 729/888 VA cells fail n<50).
- OWNER MANUAL + ENCYCLOPEDIA: unchanged (content current); EDGE-ATTRIBUTION:
  the 5 VB survivors attribute to vol-level percentile (FF), return-skew regime
  (FH x2), up-close fraction (FD), vol-acceleration (FI) on atr_trail_trend D1BIAS
  bases — recorded in the mining artifact + staging spec.

## VG7 SLO / error-budget / incident / backlog / improvement

| SLO | target | measured | state |
|---|---|---|---|
| pusher origin freshness | <=10min at commit time | last pusher commit 19:12Z; counters 20:17Z; cycle commits pushed fresh | MET |
| gate_loop hourly tick | 1/h | 17:55/18:55/19:55Z | MET |
| collector cycle | ~133s | 133.4s (heartbeat) | MET |
| audit chain integrity | 100% links | 150/150 prev-links verified | MET |
| pytest | >=692/0 | 859/0 fresh + 3 v58 pins = 862 expected | MET |
| counters invariants | never_summed | held | MET |

- INCIDENT (OPEN): MT5/wine EXITED 2026-12-28 18:28 device-local; bridge port
  15557 not listening; near-cell counters read 0 post-crash; accrual paused.
  Runbook: device rescue path (supervisord `metatrader` autorestart=false per repo
  reference; owner VNC attach per v55/v56.1 runbooks). Impact: ETAs frozen;
  demo/demo-readiness unaffected (already gated OFF).
- ANOMALY: H34 near-counter 9 -> 0 across the crash boundary (state-source reset,
  not trade regression) — documented, monitor uses last coherent snapshot.
- HYPOTHESIS BACKLOG: (1) gap-adjusted d1 replay prereg (unblock 27 VA BH
  candidates); (2) fetch-guard 50->300 row floor fix (POLUSDT substitution for
  MATICUSDT); (3) CSCV-PBO + DSR + SPA at Track VB device-bind staging;
  (4) accrual-max re-measure after device recovery.
- IMPROVEMENT items: inbox drain automation on executor resume; near-cell state
  persistence across MT5 restarts (counter continuity).

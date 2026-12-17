# v34.1 Z4-Z13 — OPS DEPLOY + DECISION SUPPORT (checkpoint 02)

## Z4 — Demo rehearsal COMPLETE: 7/7 PASS (mock, locked rc=7)

`scripts/v34_z4_demo_rehearsal.py` on v28_demo_ops components: E1 gate-refusal end-to-end
(locked flow never reaches transport + halt backstop), E2 partial fill (40% fill / 60%
cancelled, accounting verified), E3 slippage spike (spread-cap block), E4 reconnect
(no record on drop, retry after reconnect), E5 EOD flatten (tamper-evident sha journal),
E6 kill-switch daily-loss halt, E7 stale-quote guard + paper->demo LOCKED.
**UNTESTED on real demo — labeled.** rc=7 refusal semantics verified everywhere.

## Z5 — Concrete risk framework: docs/risk_framework_v34.md

Per-trade rung ladder 0.10/0.16/0.25% (ALL verified ruin<1% at portfolio level in Z3);
daily halt 1.0%; weekly halt 3.0%; campaign max DD 15% (P1 breach=REJECT); ruin budget
<1%; kill-switch armed always; integration with P8 ladder + promotion gates unchanged.

## Z6+Z9 — Monitoring/alerts DEPLOYED (device, bounded refresh x2)

- `scripts/v34_alerts.py` runs as pipeline_loop child (pid 7924 post-deploy-2):
  A1 DD>10%, A2 DD>15% breach, A3 SPRT boundary proximity<1.0, A4 selfcheck anomalies,
  A5 heartbeat stale>300s, A6 N30-READY; state-transition dedup + resolve + 6h re-alert;
  every send/failure logged verbatim (R5). Z9 daily sequential boundary table
  (once/UTC-day) — full per-track CONFIRM/REJECT/HOLD flags.
- First live outputs (verbatim, sent=True): N30-READY V10-019296 (later silenced by the
  membership fix), dd15 V10-022762 (same), selfcheck anomalies, Z9 daily 3 cells.
- **Deploy-1 evidence**: markers 17/17 OK; R19 exact-PID kills (supervisor 2723/2730-2732,
  executor 4645, selfcheck 4434); executor.log 20:15:24Z "50 scenarios (A 3 / B 14 / E 5 /
  F 5 / G 2 / K 2 / H34 1 / C 18) ... k_bound=UNBOUND, h34_bound=UNBOUND".
- **Deploy-2 evidence**: binds observed verbatim -> commit e50ead8 sets
  TRACK_K/H34_FORWARD_START_UTC = 2026-12-17T20:15:24Z; executor now logs
  k_bound=2026-12-17T20:15:24Z, h34_bound=2026-12-17T20:15:24Z; counters track_k/h34
  accruing from bind (n=0 at first cycles, bars 404/404/402 post-bind).
- **LESSONS (verbatim, R4)**: (1) refresh kill-set with bare "python3" argv missed the
  collector (pipeline launches /usr/bin/python3) -> orphan 2907 double-polling; found,
  SIGTERM-survivor -> SIGKILL by exact PID, verified gone; refresh target_sets fixed.
  (2) alerts counted-detection by prefix flagged Track-C research cells; fixed to
  counters scenarios_meta membership (C NEVER counts). (3) deploy-2 first attempt
  aborted by a stale marker expecting UNBOUND defaults — fail-safe worked as designed
  (no processes touched), marker updated to accept bind-set state.

## Z7 — n>=30 readiness automation: scripts/v34_z7_n30_readiness.py

Auditor-side pack per counted cell (rung ladder, ruin gate, stress P1-P5 bars, C3 PBO +
R14 n>=300+deflated, promotion checklist); auto-flags cells crossing n>=30 (device A6
alert mirrors it). Current: 0 ready cells (all n<30). Artifact
data/forward/reports/v34_z7_n30_readiness.json regenerated per fetch.

## Z8 — Enhanced closed-loop DEPLOYED: scripts/v34_z8_closed_loop.py

Daily guard; auto-post-mortem per counted cell with npz (loss concentration by 6h bucket
/ hold quartile / worst loss-run) -> postmortems_v34.jsonl; variant PROPOSALS ONLY
(cap<=20/cycle, R13 — owner word AUTHORIZE NEW HYPOTHESIS + NEW pre-reg required);
closed_loop_ledger.jsonl auto-append; preflight interpreter/numpy/heartbeat (O1);
selftest PASS on device. v32 H7 stub superseded by this implementation (H7 file kept).

## Z10 — Track F fork: default = KEEP AS RESEARCH (owner word absent)

F stays accrual-only UNDERPOWERED-RESEARCH-flagged (n=2, wide variance); no auto-retire
(R22). Owner fork options remain (continue / RETIRE F / RAISE FORWARD N).

## Z12 — Rebuild: proposal stays deploy/ (no REBUILD NOW word)

Deploy/Dockerfile + rollback remain proposal-only; live service untouched (R2).

## Z13 — Decision support (no blocks; accrual continues)

No counted cell REJECTed (all n<30 VARIANCE); no PBO/ruin block active at cell level
(Z3 portfolio-level gate PASSED; per-cell packs pending n>=30); nothing requires
ACCEPT_HONEST_ZERO today. Options for OWNER: continue accrual (default) / RAISE FORWARD
N / RETIRE F / TINY-SIZE-ACK (demo rehearsal sizing once CONNECT MT5) / AUTHORIZE NEW
HYPOTHESIS (Z8 proposals when they appear) / STOP CAMPAIGN.

## Final integrity

Auditor fetch sha-verified; integrity 28/28 PASS (added Track K/H34 monotonic +
double-count + binds + registry literals); STARVED 0/27; contexts 30 incl 5 m5;
hist 8,125,655 CONSTANT never summed; demo 0; fwd_paper gated 0; PASS SET=0.

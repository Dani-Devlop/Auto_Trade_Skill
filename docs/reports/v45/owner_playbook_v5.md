# OWNER PLAYBOOK v5 (v45.1 — PRODUCTION-READINESS LEAP)

Supersedes v4 (docs/reports/v40/owner_playbook_v4.md). Reflects the v45.1
GB-mission delivery (2026-12-19, sandbox; device applies via GitHub-as-transport
R51 + owner rebuild deploy GB8). PASS SET=0. No bar lowering. No fabricated
metrics. No orders (R1/R52).

## 0. Standing state (post-v45.1 GB delivery)

- Counted forward n (committed snapshot 2026-12-18T10:29:30Z): A 11
  (auto-REJECT pre-staged ~12-29), E 5, F 4, K 1, H34 2 (CONFIRM pre-staged
  ~12-30), G/L2/M/N/P/R 0; T (5 cells) + T2 (7 cells) enqueued, bind UNBOUND
  until first post-patch cycle observed verbatim (lesson-26); B RETIRED frozen
  35; C research 129 (never counts); demo 0; historical 8,125,655 (never
  summed). 41 enqueued cells / 13 tracks.
- v45.1 additions: shadow-demo ENGINE (GB1, sandbox-validated, device
  REAL-DEMO run PENDING_DEVICE_RUN), live-readiness package (GB2, BUILD-ONLY),
  candidate expansion Track V/W/X (GB3: N=80 disclosed, HONEST ZERO at the
  unchanged bar, 0 enqueued), portfolio prereg (GB4, not_liveable on current
  evidence — the gate working), 6 dossier prebuilds (GB5), dashboard v2 +
  playbook v5 + briefs (GB6), rubric pre 53.0% -> post 72.0% (GB7, in the
  60-74% target band), rebuild-verify runbook (GB8).
- Pipeline children (rebuild image): collector, executor, tg_daily, alerts,
  z8loop, autofire, gate_actions, shadow (new), kill_switch (new),
  reconcile (new).

## 1. Owner words (exact tokens; act on exact words only)

Carried: CONNECT MT5 / CONNECT LIVE / AUTONOMOUS DEMO / AUTONOMOUS LIVE /
PROMOTE RELAXED / RELAX WR40 / RELAX RR15 / KEEP BAR / ACCEPT_HONEST_ZERO /
STOP CAMPAIGN / ROTATE NOW / RAISE FORWARD N / RETIRE F / RETIRE G / REBUILD
NOW / TINY-SIZE-ACK / AUTHORIZE NEW HYPOTHESIS.
New in v45.1 (given): DEPLOY REBUILD (owner) ; CONTINUE ACCRUAL ; GATE EVENTS
AUTO ; DEMO READINESS ; AUTHORIZE SHADOW-DEMO ; AUTHORIZE LIVE-READINESS
PACKAGE ; AUTHORIZE CANDIDATE EXPANSION ; AUTHORIZE PORTFOLIO ; AUTHORIZE
OWNER PRODUCT ; TARGET 60-74%.

## 2. Scenario trees (updated)

### A. A-017850/017900/017853 n>=30 (A-017853 DD 28.25% at n=11 already above bar)

v44 gate-actions (hourly, R50): first n>=30 checkpoint with DD@rung > 15%
-> auto-REJECT: retirements.json switch + verbatim report (pre-declared v39.1)
| counters FROZEN | executor excludes next cycle.
Fork: RETIRE A | KEEP (default until n=30) | REGIME-GATE A (=
AUTHORIZE NEW HYPOTHESIS + NEW prereg).

### B. E/F/K/H34/T/T2 reach n=30 (cadence ESTIMATE on dashboard v2)

bundle (auto-fire, hourly): P1 SPRT both legs + DD 15 + PF 1.2 + ruin<1%
(REAL tails) + stress + FULL B6 -> ALL pass -> CONFIRM -> GB5 dossier
auto-fill (instant) -> PROPOSE -> owner word (R25).
any fail -> honest-fail verbatim; accrual continues (bar unchanged).

### C. Shadow-demo ramp (GB1)

after GB8 rebuild deploy: executor emits FORWARD_SIGNAL lines (fail-open)
-> shadow engine simulates fills on REAL broker demo quotes (5-min child)
-> shadow_track_record.json + pnl curve committed every 5 min.
CRITICAL kill-switch: SHADOW_DD >= 15% -> HALT (new entries blocked).
Owner forks: none needed (AUTHORIZED); STOP CAMPAIGN stops everything.

### D. Demo execution (CONNECT MT5; pass-set=0 INERT)

preconditions: pass-set>0 + kill-switch clean + reconcile OK.
then: RB-2 runbook (docs/live_readiness/08_owner_runbooks.md) — switch
LOCKED rc=7 until owner word repeated in a message (v44 FA6 T1-T7).
Sizing 0.25% demo rung; portfolio heat + ruin budget per GB4 prereg
(portfolio_v45.json computed at activation; currently NOT LIVEABLE on
thin evidence — gate working as designed).

### E. New-hypothesis / expansion (GB3 outcome)

Track V/W/X: HONEST ZERO at the unchanged bar (N=80 disclosed, BH-FDR
clean, 0 enqueued — R45). Re-run possible with new data via the same
prereg; a NEW hypothesis class needs AUTHORIZE NEW HYPOTHESIS + new prereg.

## 3. Ops quick reference (v45.1)

| Task | Command (device, PY=/usr/bin/python3) |
| --- | --- |
| Rebuild deploy | RB-1 (docs/live_readiness/08_owner_runbooks.md) + deploy/REBUILD_RUNBOOK_v44.md |
| Kill now | echo "reason" > /root/forward_state/KILL |
| Clear kill | v45_kill_switch.py --clear --reason "<owner words>" |
| Daily check | v45_reconcile.py ; v45_shadow_engine.py --verify-journal |
| Shadow verify | v45_shadow_engine.py --verify-journal (exit 0) |
| Portfolio recompute | v45_portfolio_correlation.py --root /root/forward_state |
| Dashboard refresh | v45_dashboard_build.py (regenerates from committed JSON) |
| Rotate creds | RB-6 (owner word ROTATE NOW) |

## 4. What changed vs v4 (traceability)

- GB1 shadow engine + wiring (commit ae1e0d5) — v4 had no shadow namespace.
- GB2 package + kill-switch/reconcile (0b5c85a) — v4 had no live-readiness docs.
- GB3 mining run + honest zero (b7f018d) — v4 queued Track T only.
- GB4 portfolio prereg (3e9c80a) — v4 had no portfolio rule.
- GB5 dossier prebuilds (9671a9b) — v4 had the H34-only prebuild.
- GB6 product (this file + dashboard + briefs) — v4 had no dashboard.
- GB7 rubric (this commit) — completion now measured 53->72 with evidence.
- GB8 rebuild verify — owner checklist committed; deploy pending.

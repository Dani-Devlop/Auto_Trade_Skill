# OWNER PLAYBOOK v6 (PHASE 3K v36k — MASSIVE PRODUCTION READINESS)

Supersedes v5 (docs/reports/v45/owner_playbook_v5.md). Reflects the v36k
HB-mission delivery (2026-12-19, sandbox; device applies via
GitHub-as-transport R51 + owner rebuild deploy). PASS SET=0. No bar lowering.
No fabricated metrics. No orders (R1/R52/R59). Rubric: pre 72.0% -> post
75.0% (HB8, BELOW the 80-85% band — the band requires ONE owner action:
REBUILD NOW; see §6).

## 0. Standing state (post-v36k HB delivery)

- Counted forward n (committed snapshot 2026-12-18T10:29:30Z): A 11
  (auto-REJECT pre-staged ~12-29), E 5, F 4, K 1, H34 2 (CONFIRM pre-staged
  ~12-30), G/L2/M/N/P/R 0; T (5 cells) + T2 (7 cells) enqueued, bind UNBOUND
  until first post-patch cycle observed verbatim (lesson-26); B RETIRED
  frozen 35; C research 129 (never counts); demo 0; historical 8,125,655
  (never summed). 41 enqueued cells / 13 tracks.
- v36k additions (this cycle):
  HB1 mining N=150 (V2/W2/X2/Y/Z) — HONEST ZERO, 0 enqueued (R45), nearest
  miss X2-london-h4-XAUUSD single-symbol pattern (disclosed, not weakened);
  HB2 parallel batch executor — 1.40x @ 2 vCPU sandbox, FULL metric parity
  (seq==par==committed), 8-core device verify PENDING_DEVICE_RUN
  (`scripts/v36k_parallel_mine.py --workers 8`);
  HB3 advanced risk — 71 series + 3 pools: VaR95/99 (hist+param), CVaR95/99,
  S1 tail-shock, S2 no-persistence (KEY FINDING: edge concentrated in small
  trade tail — dropping best 5% collapses pools), S3 costs-x3, S4 bootstrap
  ruin (seed 20261219); pools verbatim: trackd PF 0.614 ruin (failed
  historical exploration), tracke_v27 PF 1.803 ruinP 0.989, tracke_b2 PF
  4.681 ruinP 0.002 (arithmetic, not forecast);
  HB4 portfolio — prereg a785bc7 BEFORE run; 21 clusters (5 multi) at
  |rho|>=0.50 on 20-overlap-day rule; 4 weight schemes (equal-risk/risk-
  parity/MV/quarter-Kelly); 19/21 clusters NOT_LIVEABLE at 0.5% floor; Kelly
  refuses 19/21; LOCKED (R53/R58); forward-ledger gate insufficient_days;
  HB5 demo pipeline — END-TO-END MOCK rehearsal PASSED (8 MOCK fills,
  kill-switch FIRED at DD 18.9561%, flatten + post-halt block, chain verified
  37 lines, reconcile invariants hold); rc=7 refusal paths executed live;
  tests 5/5; demo STILL LOCKED (R49);
  HB6 owner product — dashboard v2.1 (risk gauges, cycle panel, audit tail,
  LOCKED panels) + 5 decision briefs;
  HB7 audit trail — signed append-only ledger (8 entries, chain verified);
  HB8 rubric — 75.0% honest, below band, missing-list+plan emitted.
- Pipeline children (rebuild image): collector, executor, tg_daily, alerts,
  z8loop, autofire, gate_actions, shadow, kill_switch, reconcile
  (+ audit child READY for adoption on device — scripts/v36k_audit.py).

## 1. Owner words (exact tokens; act on exact words only)

Carried: CONNECT MT5 / CONNECT LIVE / AUTONOMOUS DEMO / AUTONOMOUS LIVE /
PROMOTE RELAXED / RELAX WR40 / RELAX RR15 / KEEP BAR / ACCEPT_HONEST_ZERO /
STOP CAMPAIGN / ROTATE NOW / RAISE FORWARD N / RETIRE F / RETIRE G / REBUILD
NOW / TINY-SIZE-ACK / AUTHORIZE NEW HYPOTHESIS / DEPLOY REBUILD (owner) /
CONTINUE ACCRUAL / GATE EVENTS AUTO / DEMO READINESS / AUTHORIZE SHADOW-DEMO /
AUTHORIZE LIVE-READINESS PACKAGE / AUTHORIZE CANDIDATE EXPANSION /
AUTHORIZE PORTFOLIO / AUTHORIZE OWNER PRODUCT.
New in v36k (given): KEEP BAR ; AUTHORIZE MASSIVE EXPANSION ; AUTHORIZE
PARALLEL SCALE ; AUTHORIZE ADVANCED RISK ; AUTHORIZE PORTFOLIO OPTIMIZATION ;
AUTHORIZE DEMO PIPELINE (MOCK rc=7) ; AUTHORIZE OWNER PRODUCT ; TARGET 80-85%.

## 2. Scenario trees (unchanged verdict mechanics; evidence extended)

### A. A-017850/017900/017853 n>=30 (A-017853 DD 28.25% at n=11 already above bar)
Unchanged: hourly gate-actions (R50) auto-REJECT on first n>=30 DD-breach
checkpoint; retirement = state-side switch + verbatim report; counters FROZEN.
Fork: RETIRE A | KEEP (default until n=30) | REGIME-GATE A (= AUTHORIZE NEW
HYPOTHESIS + NEW prereg).

### B. E/F/K/H34/T/T2 reach n=30 (cadence ESTIMATE on dashboard v2.1)
Unchanged: full-bundle auto-fire -> auto-dossier (6 prebuilt) -> PROPOSE
(R25) -> owner decides. H34 closest ~12-30; F ~01-06; K ~01-12.

### C. HB1 mining cycle N=150 -> HONEST ZERO
Fork (per HB6 Brief 3): if the NEXT 150-variant cycle also yields zero AND
forward accrual stays flat, preregistrable pivot = metals-only session family
(same gates, same bar — R10). No decision taken beyond ruin default (HB11).

### D. Portfolio (HB4) — LOCKED
Weights apply ONLY after CONNECT MT5 AND pass-set>0. Today the gate refuses
(insufficient evidence) — this is the correct behavior, not a failure.

### E. Demo pipeline (HB5) — rehearsal proven, activation LOCKED
CONNECT MT5 -> demo on REAL broker quotes (R52 sustained) -> reconcile daily
-> fire-drill -> then live words. Order module is MOCK-ONLY structurally.

## 3. Ops quick reference

- state: /root/forward_state (device) | mirror: data/forward/ (GitHub)
- boot_restore: sh /root/boot_restore.sh | rebuild: deploy/Dockerfile (ACTIVE)
- PY=MUST /usr/bin/python3 | tests: pytest tests/ (379/0; paths 7/7; merge
  16/17 device-fetch skip disclosed since v39; secret scan 1746 files clean)
- audit: /usr/bin/python3 scripts/v36k_audit.py verify (chain) | record
  --action X --note Y --refs Z
- dashboard: /usr/bin/python3 scripts/v36k_dashboard_build.py (regenerates
  from committed JSON; device run post-deploy for live numbers)
- mining: scripts/v36k_mine_hb1.py (N=150 deterministic) | parallel:
  scripts/v36k_parallel_mine.py [--workers 8 on device]
- risk: scripts/v36k_risk_metrics.py | portfolio: scripts/v36k_portfolio_optimize.py
- rehearsal: scripts/v36k_demo_rehearsal.py (rc=0 expected)
- rubric: scripts/v36k_rubric_score.py --check

## 4. Kill / halt matrix (unchanged mechanics, HB5-proven)

MANUAL KILL file | SHADOW_DD>=15% | FWD cell n>=30 DD>15% -> executor halts
BEFORE trade computation; flatten + journal HALT event + TG (non-blocking);
reconcile mismatch -> exit 1 + TG. Post-halt entries blocked (HB5 invariant).

## 5. Traceability vs v5

v5 §0 standing state carried forward (counters unchanged); v5 §1 words
extended with v36k set; §2 trees A/B unchanged, C/D/E rewritten for v36k
artifacts; §3 commands extended (mining/parallel/risk/portfolio/rehearsal/
audit/rubric); §4 verified by HB5 rehearsal; §6 below is NEW.

## 6. Path to the 80-85% band (HB8 verbatim plan)

Single blocking dependency = OWNER DEPLOY of the rebuild: infra 0.40->1.00
(+6.0 -> 81.0%, IN BAND) -> device pendings (soak verify, fire-drill,
selfcheck, dashboard wiring +8.0 -> 89.0%) -> REAL-DEMO sustained record
(up to +5.0 -> 94.0%). The band is reachable ONLY through owner-executed
device actions; no rubric component was bent upward (R54).

## 7. Honesty footer

No fabricated metrics; every number traces to a committed artifact; failures
documented verbatim; no bar lowering (R10); no auto-promotion (R25); no
orders (R1/R52/R59); demo LOCKED (R49); portfolio LOCKED (R53/R58); audit
chain verified at every cycle close (R61).

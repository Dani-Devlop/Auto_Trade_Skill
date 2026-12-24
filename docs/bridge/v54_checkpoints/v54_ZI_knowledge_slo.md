# v54.1 ZI1..ZI3 — FAILURE ATLAS + KNOWLEDGE + OWNER MANUAL + SLO + INCIDENT + IMPROVEMENT

## ZI1 — FAILURE ATLAS update (no resurrection without prereg)

New entries this cycle (all honest, verbatim):

| # | Failure | Class | Disposition |
|---|---|---|---|
| F-54.1 | v53.2 R163 composition-pin fix LOST in auto-heal rebase (HEAD re-carried 244) | infra/regression | FOUND by exhaustive gate; R159 fail-closed hotfix + full-segment assert (ZA2); audit-disclosed |
| F-54.2 | ZD2 prereg TAG2KS key-naming defect (F→L rename left FA..FP keys; runner KeyError) | research-harness | FOUND PRE-RUN (zero variants evaluated); amendment-2 BEFORE run (R13); module sha re-pinned |
| F-54.3 | R167 target ≥50 survivors NOT MET (round-4 17 + round-5 20 = 37) | honest-zero | disclosed verbatim; NO bar lowering; target stands for future rounds |
| F-54.4 | L-series LK family computability-zero (vb.indicators lacks e8/e21) | computability | disclosed amendment-1; variant fail-closed; LK survivors correctly absent |
| F-54.5 | Seasonality N=960 → 0 passers; meta-label AUC 0.31–0.44 → 0 survivors; ensemble eligible-set empty | honest-zero ×3 | disclosed; no resurrection without new prereg |
| F-54.6 | Lead-lag XAU→XAG IC −0.031 significant-but-below-gate | gate-honest | FAIL by prereg gate (0.05); recorded as observation only |
| F-54.7 | Chaos: collector NOT auto-supervised (did not auto-restart after kill) | ops fragility | FOUND by chaos drill; R159 relaunch; improvement I-54.1 filed |
| F-54.8 | Pusher stall post-chaos-restart (origin 39min stale) | ops | manual freshness restore (cac54cd) + pusher restarted; disclosed |
| F-54.9 | Test-pin ordering overclaim (C-ZD commit message claimed pins before they were changed) | process | HONEST REPAIR commit with verbatim disclosure; suite re-proven 713/0 |

Carried atlas (honest zero 8,125,655; B RETIRED; A-017853 prestaged-REJECT; SPA-fail series; retirements) unchanged — no resurrection.

## ZI2 — Knowledge taxonomy + owner manual update

- Taxonomy: E-series (EA..EP) and L-series (LA..LP) families added to the family encyclopedia with per-family novelty arguments + computability notes; regime-refinement (rvol tercile conditioning) added as a new refinement class; microstructure class restricted to REAL-data IC evidence (funding/taker; OBI/term unavailable → not tested).
- Edge-attribution: 37 new survivor edges attributed (9 E-families × 12 bases; 10 L-families × 10 bases) with per-cell filt_oos legs committed.
- OWNER MANUAL addendum: bind lifecycle (prereg → run → BH → spec sha16 → AA0-pattern patch → UNBOUND observe → pin → verify counters) now documented as the standard operating procedure with the three v54.1 binds as worked examples; owner decision forks pointers updated (ZJ5).

## ZI3 — SLO / error budget / incident runbook / anomaly / improvement loop

- **SLOs (fresh-measured)**: executor cycle success ≥99% (1,840/1,840 today = 100%); reconcile mismatch = 0 sustained; audit chain verification = 100%; push-gate freshness ≤10min (breached once post-chaos — repaired; 1 error-budget unit spent); secret-scan CLEAN; suite 713/0 per cycle.
- **Error budget**: 1 incident this cycle (collector unsupervised → 4-min data gap + manual restore) — within budget; **INCIDENT RECORD: I-54.1** (timeline verbatim in ZG2): kill → no restart → R159 relaunch → verified; **IMPROVEMENT filed**: enroll collector in supervisord (autorestart=true) — pending owner-worded config change (R51 no silent config rewrite).
- **Anomaly detection**: selfcheck anomalies surfaced JPXJPY staleness + reconcile transients — detection working as designed; v28 quality monitor + memory watchdog + alerts live.

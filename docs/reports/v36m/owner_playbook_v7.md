# OWNER PLAYBOOK v7 (PHASE 3K v36 MASSIVE — IA/IB mission, cycle-1)

Supersedes v6 (docs/reports/v36k/owner_playbook_v6.md). Reflects the v36m IA/IB
delivery (2026-12-19, sandbox; device applies via GitHub-as-transport R51 + owner
rebuild deploy). PASS SET=0. No bar lowering. No fabricated metrics. No orders
(R1/R52). Rubric: pre 75.0% -> post 76.0% (IB7, BELOW the 80-85% band — the band
requires ONE owner action: REBUILD NOW; see §5).

## 0. Standing state (post-v36m IB delivery)

- Counted forward n (committed snapshot 2026-12-18T10:29:30Z, FROZEN — device down
  24h29m+ at cycle start, zero pusher commits since 36fc278; every ETA slips
  day-for-day): A 11 (auto-REJECT pre-staged ~12-29), E 5 (~01-16/17), F 4
  (~01-01/02), K 1 (~01-04/05), H34 2 (CONFIRM pre-staged, honest band 12-26..30),
  G/L2/M/N/P/R 0; T + T2 enqueued, binds UNBOUND (lesson-26); B RETIRED frozen35;
  C research 129 (never counts); demo 0; historical 8,125,655 (NEVER summed).
  41 enqueued cells / 13 tracks.

## 1. v36m additions this cycle (all committed+pushed, audit seq 21-28)

- IA line: device verified DOWN via GitHub (R51, no fake access); IA2 REAL-DEMO
  shadow PENDING_DEVICE_RUN; accrual frozen honestly; gates R50 zero live-crosses.
- IB1 MASSIVE MINING **N=500** (12 new families CA..CM, prereg ef2038b BEFORE run):
  **HONEST ZERO #3** — 0 candidates, 0 BH-FDR survivors; 86/86 configs fail G1/G2;
  structural single-symbol pattern (best: CL-h4-XAUUSD p75 n73 PF3.16 DD5.91% —
  XAUUSD only). Cycle total mined: **770** across 4 cycles.
- IB2 DEEP REGIME: atlas 24 series (GMM k=3 IS-frozen, GMM-state-sequence — NO
  Baum-Welch claimed, sklearn unavailable disclosed); regime-conditional expectancy
  for ALL 11 families (CC donchian s2 +0.173R; CF sweep s0 +0.178R; CL squeeze s2
  +0.147R — research observations, NOT forward-eligible); regime-gated variants
  N=444: HONEST ZERO (closest PF 1.077 << 1.5).
- IB3 PORTFOLIO DEEP (BUILD-ONLY LOCKED R53/R58; honest refuse stands, investable=0):
  universe 123 series; 4,576 rho pairs -> 37 clusters; NEW rolling-90d rho (4,002
  pairs, 88 persistent — top = sibling twins, overlap artifact honestly labeled);
  ruin budget UPGRADED to 10k MC: demo accepts 11/65; NEW CVaR95-optimal weights
  (1/13); mega-cluster concentration lesson.
- IB4 ADVANCED RISK: 140 series; VaR/CVaR/Sharpe/Sortino/Calmar verbatim + NEW S5
  black-swan (median DD 77.1%, worst 100%) + S6 regime-shift worst-state (DD 100%
  examples) — stress statistics show why ruin gates + honest zero protect capital.
- IB5 DEMO PIPELINE re-run at HEAD: PASSED rc=0 (identical trace, DD 18.9561%
  kill-switch fire, 37-line chain verified); rc=7 refusal exit code 7 verified LIVE.
- IB6 PRODUCTION PACKAGE: dossiers 9/9 COMPLETE (NEW: A, B-retired, G-research) +
  docs/dossiers/README.md index.
- IB7 RUBRIC: 75.0 -> 76.0 (only bump: promotion pipeline 0.80->0.90, dossier 9/9);
  BELOW band honestly; single blocking dependency = OWNER DEPLOY (+6.0 -> 82.0 IN
  BAND).

## 2. What the owner can do next (owner-words menu)

- **REBUILD NOW** (recommended — ends the SSH-fragility era; unlocks everything):
  deploy `deploy/Dockerfile` via Railway dashboard; GB8 10-assertion checklist is
  the acceptance test; post-deploy the device resumes accrual, shadow recording,
  hourly pusher reports.
- CONNECT MT5 / AUTONOMY words: still gated by pass-set>0 (currently 0).
- ACCEPT_HONEST_ZERO: day-30 (2027-01-11, 23d out) ladder ready (IB9).
- TINY-SIZE-ACK / RAISE FORWARD N / RETIRE F / ROTATE NOW / STOP CAMPAIGN: supported.

## 3. Honesty invariants (unchanged)

- Counters EXACT 8,125,655 / fwd_demo=0, NEVER summed; pass-set=0; rc=7 LOCKED;
  no promotion (R25); no bar movement (R10); audit chain 28 entries verified;
  secret scan clean (1,799 files); tests 379/0 + paths 7/7 + merge 16/17 (same
  disclosed device-fetch skip since v39).

## 4. Ops quick reference

- Rebuild/deploy: GB8 runbook (docs/bridge/v45_checkpoints/GB8_rebuild_verify_owner.md),
  rollback <10min.
- Device verify: IA1-IA5 checkpoint (a681fdb) — GitHub-only, never SSH.
- Dashboards: docs/bridge/dashboard_v2/index.html (regenerated from committed JSON).
- Dossiers: docs/dossiers/README.md (9/9 index).
- Audit: data/forward/audit/v36k_ledger.jsonl (chain verify:
  `/usr/bin/python3 scripts/v36k_audit.py verify`).

## 5. Path to the band (verbatim §6 discipline carried from v6)

1. OWNER DEPLOY (+6.0 -> 82.0 IN BAND).
2. Device soak verify + fire-drill + selfcheck + dashboard wiring (+8.0 -> 90.0).
3. REAL-DEMO sustained record >=24h or >=100 signals (up to +5.0 -> 95.0).

## 6. Traceability vs v6

v6 (v36k HB state) remains valid for its items; v7 adds the IA/IB cycle-1 delivery,
the dossier 9/9 completion, the 76.0 rubric, and refreshed ETAs (day-for-day slip
disclosed). No v6 statement was retracted; supersede = extend.

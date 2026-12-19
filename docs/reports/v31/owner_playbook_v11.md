# OWNER PLAYBOOK v11 — PHASE 3M state (supersedes v10; lineage v6/v7/v8/v9/v10 carried, no downgrade)

Generated: 2026-12-19 (UTC, cycle-1 close). Every number traces to committed artifacts;
scrubbed; UNTESTED items labeled; no fabricated signals/orders anywhere.

## Standing state after 3M cycle-1 (commits e4f719b..cycle-1 close)
- Device: STILL DARK since 2026-12-18T10:42:25Z (~31h at cycle-1 close). ROTATE/REBUILD
  remain owner-pending (Railway -> Redeploy latest; if rebuild: deploy/Dockerfile,
  KEEP /root volume). Verify harness armed (scripts/v313l_rotate_verify.py,
  composition pin updated to 142 — device tail will report the pre-3M count until
  redeploy+sync; drift is reported, never assumed away).
- Counters invariants EXACT: historical 8,125,655 (NEVER summed), fwd_demo=0,
  never_summed true. pass-set=0. rc=7 LOCKED. No orders (R1). No bar movement (R10).
  No auto-promotion (R25).
- **3M_IA0 IN-CYCLE FINDING + REMEDIATION (disclosed verbatim, self-caught)**: the R15
  entry-side row-filter pattern read the INCOMPLETE bar containing the entry
  (open-stamped series verified: h1 stamp 13:00 == m15 [13:00,14:00) aggregate exact;
  d1 stamp = same-day OHLC). Classes: A intraday (42/47 3L Track W cells), A1 d1
  entry-day close (3 M2 W cells), A3 Track Z executor gate (entry-day GMM state),
  B d1-bias current-day (historical only; counted/bound exposure = Track E 005713
  ONLY — annotation, forward honest, semantics unchanged). 8.1M honest zero
  UNAFFECTED (leaks inflate; pass-set=0 stands). ALL affected cells were UNBOUND
  (n=0) — correction strictly BEFORE any device binding. Remediation: mine re-run
  N=228 under corrected completed-bar conventions (gates/seed/IS/BH VERBATIM
  unchanged) => survivors 47 -> **37** (Track W spec v2 sha16 8c8ab987b6f97171,
  mechanical, removed/added carried verbatim); Track Z executor gate corrected to
  C3 (3L atlas verified SAFE — no re-run); executor + parity tests + pins updated;
  pytest 453/0.
- Deep research (owner words in force): **3M_IA1 mining N=606** (38 NEW families
  PA..QL, zero-overlap proof, corrected conventions from the first line) => **46
  BH-FDR survivors (7.6% yield)** => **Track V 46 cells ENQUEUED** (UNBOUND, shared
  fam_cond implementation — parity by construction + per-cell EXACT parity tests).
  **3M_IA2 atlas v4 dwell-age N=24 => HONEST ZERO** (Track X/Y not consumed);
  descriptive: dwell/transition refresh + expectancy join 591,793 rows / 27 families.
  **3M_IA3 verification: ALL staged tracks forward-computable** (W37 + V46 + Z2 +
  U2-4) from completed-bar device stores.
- Composition: executor **142 scenarios** (A3/B0/E5/F5/G2/K2/H34-1/L2-1/M1/N1/P1/R1/
  Z2/W37/V46 + staging T5/T2-7/U2-4 + C18). B RETIRED frozen35. G research-only (R47).
- Gate-fire monitor (R50): no gate fired (device dark); distances + honest ETA carried
  (A-017853 n=11 dist=19 PRESTAGED auto-REJECT armed — fires ONLY at the live n>=30
  checkpoint; H34-001 n=2 dist=28; F/K/E further out). No verdict pre-applied.
- Rubric: 77.0 carried UNCHANGED (R54 no inflation; recompute in cycle-4; single
  blocker remains OWNER ROTATE/redeploy => infra 0.40->1.00 = +6.0 => **83.0 IN BAND**).
- Integrity: pytest 453/0 canonical (+ paths 7/7, merge 16/17 same disclosed skip);
  secret scan CLEAN (1,922 tracked files); audit chain verified after every append
  (3M_* taxonomy additive); dashboard **v3.2** rebuilt (3M addendum, committed JSONs
  only); playbook v11.
- Day-30 contingency: 2027-01-11 (23 days out). Ladder carried verbatim from 3K IA12
  (RUNG1 default: continue counted tracks / research stopped; acceptance criteria in
  brief 4). Gate ETAs are DEVICE-ACTIVE days (day-for-day slip while dark).

## OWNER ACTION TABLE (highest leverage first)
| # | Owner word/action | Effect (traceable) |
|---|---|---|
| 1 | Railway dashboard -> Redeploy latest (or REBUILD via deploy/Dockerfile, KEEP /root) | device recovery; harness flips verdict; +6.0 rubric => 83.0 IN BAND; W-v2/V/Z + all tracks resume accrual under the CORRECTED conventions |
| 2 | CONNECT MT5 (after pass-set>0) | demo orders enabled (R11/R49 path); shadow child on REAL broker demo quotes (R52/R56) |
| 3 | (after sustained shadow + fire-drill) TINY-SIZE-ACK then CONNECT LIVE / AUTONOMOUS | live path per how-to-go-live brief; hard rails unchanged |
| 4 | PROMOTE RELAXED / RELAX WR40 / RELAX RR15 | only on owner decision; R10/R25 defaults stand otherwise |
| 5 | ACCEPT_HONEST_ZERO | day-30 ladder (2027-01-11) |
| 6 | RAISE FORWARD N / AUTHORIZE NEW HYPOTHESIS | new pre-reg cycle (R13/R46 pattern) |
| 7 | STOP CAMPAIGN | stop all processes |

## DO-NOT-DECIDE (agent defaults in force)
R25 no auto-promotion; R10 no bar lowering; R49 demo-activation locked; R11 demo
before live; R53 live-readiness locked; R58 portfolio refuse stands. The only agent
default is the ruin/kill-switch rule.

## In-cycle self-catches this cycle (disclosed verbatim)
1. R15 filter off-by-one leak (the 3M_00 finding) — empirically verified, disclosed,
   remediated pre-binding with prereg-before-run; self-parity asserted on the C2 base
   replication; parity ALL cells EXACT.
2. Mining prereg N miscount (576 -> 606) corrected pre-run by the grid-count check
   (3L precedent).
3. Refactor main()-extraction bug crashed the miner BEFORE any output — no artifact
   corrupted; rebuild + re-run asserted IDENTICAL results (all 606 legs + p_t) before
   staging.

## Remaining 3M cycles (per owner phase plan)
- CYCLE-2: microstructure v4 (computability-honest funding legs) + risk modeling v4
  (VaR/CVaR/stress/ratios on the frozen universe + forward ledgers).
- CYCLE-3: portfolio unlock attempt (mechanical rule, honest verdict) + production-
  ready verification refresh.
- CYCLE-4: rubric recompute (80-85% or missing+plan) + gate distances/ETA +
  confirm/reject status + FINAL report + STOP.

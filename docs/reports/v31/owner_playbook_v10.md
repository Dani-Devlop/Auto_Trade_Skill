# OWNER PLAYBOOK v10 — PHASE 3L state (supersedes v9; lineage v6/v7/v8/v9 carried, no downgrade)

Generated: 2026-12-19 (UTC). Every number traces to committed artifacts; scrubbed; UNTESTED
items labeled; no fabricated signals/orders anywhere.

## Standing state after 3L cycle-1 (commit 880b59e..HEAD)
- Device: STILL DARK since 2026-12-18T10:42:25Z (>29h at cycle end). ROTATE NOW is
  owner-authorized; the trigger is an OWNER dashboard action (Railway -> Redeploy latest;
  if rebuild: source deploy/Dockerfile, KEEP /root volume). Sandbox verify harness is LIVE
  (scripts/v313l_rotate_verify.py) and will flip DEVICE_STILL_DARK -> DEVICE_HEALTHY on the
  first fresh device artifact; rotate runbook + 10-gate health checklist committed.
- Counters invariants EXACT: historical 8,125,655 (NEVER summed), fwd_demo=0, never_summed
  true. pass-set=0. rc=7 LOCKED. No orders (R1). No bar movement (R10). No auto-promotion (R25).
- Gate-fire monitor (R50): no gate fired; distances+ETA committed (A-017853 n=11 dist=19
  PRESTAGED auto-REJECT armed — fires ONLY at the live n>=30 checkpoint; H34-001 n=2 dist=28
  dossier ready for PROPOSE-on-CONFIRM; F/K/E further out). No verdict pre-applied.
- Deep research (owner word): IE1 regime atlas v3 => 2 BH-FDR survivors => Track Z ENQUEUED
  (2 cells, pinned GMM params, UNBOUND); IE3 mining N=228 => 47 BH-FDR survivors => Track W
  ENQUEUED (mechanical order, UNBOUND); IE4 risk v3 delivered; IE2 portfolio refuse STANDS.
  Caveats disclosed verbatim (regime concentration, base-edge inheritance).
- Rubric: post 77.0 UNCHANGED (R54 no inflation). Below the owner band 80-85 by 3.0.
  SINGLE BLOCKER: OWNER ROTATE/redeploy => infra 0.40->1.00 = +6.0 => **83.0 IN BAND**.
- Production-ready verification: 21/21 sandbox-side checks PASS; device-gated remainder
  (sustained REAL-DEMO shadow >=24h/>=100 signals, fire-drill, soak, dossier fire) pending
  rotate — reported honestly, not counted.
- Integrity: pytest 448/0 canonical (+ paths 7/7, merge 16/17 same disclosed skip); secret
  scan CLEAN (1900 files); audit chain 60 entries verified; dashboard v3.1 rebuilt with 3L
  addendum; daily TG flow operational.
- Composition: executor 106 scenarios (A3/B0/E5/F5/G2/K2/H34-1/L2-1/M1/N1/P1/R1/Z2/W47 +
  staging T5/T2-7/U2-4 + C18). B RETIRED frozen35. G research-only (R47).
- Day-30 contingency: 2027-01-11 (23 days out). Ladder carried verbatim from 3K IA12
  (RUNG1 default: continue counted tracks / research stopped; acceptance criteria in
  brief 4). Gate ETAs (device-active days, day-for-day slip while dark): A ~10d,
  H34 ~9d, F ~14d, K ~18d after resume.

## OWNER ACTION TABLE (highest leverage first)
| # | Owner word/action | Effect (traceable) |
|---|---|---|
| 1 | Railway dashboard -> Redeploy latest (or REBUILD via deploy/Dockerfile, KEEP /root) | device recovery; harness flips verdict; +6.0 rubric => 83.0 IN BAND; Z/W + all tracks resume accrual |
| 2 | CONNECT MT5 (after pass-set>0) | demo orders enabled (R11/R49 path); shadow child on REAL broker demo quotes (R52/R56) |
| 3 | (after sustained shadow + fire-drill) TINY-SIZE-ACK then CONNECT LIVE / AUTONOMOUS | live path per how-to-go-live brief; hard rails unchanged |
| 4 | PROMOTE RELAXED / RELAX WR40 / RELAX RR15 | only on owner decision; R10/R25 defaults stand otherwise |
| 5 | ACCEPT_HONEST_ZERO | day-30 ladder (2027-01-11) |
| 6 | RAISE FORWARD N / AUTHORIZE NEW HYPOTHESIS | new pre-reg cycle (R13/R46 pattern) |
| 7 | STOP CAMPAIGN | stop all processes |

## DO-NOT-DECIDE (agent defaults in force)
R25 no auto-promotion; R10 no bar lowering; R49 demo-activation locked; R11 demo before
live; R53 live-readiness locked; R58 portfolio refuse stands. The only agent default is
the ruin/kill-switch rule.

## In-cycle self-catches this cycle (disclosed verbatim)
1. Track Z pinned-params assignment initially dropped the per-component log-det term
   (48/601 bars mismatched DiagGMM.predict) — caught by parity test BEFORE commit, BEFORE
   any counted trade (Z UNBOUND). Fixed (executor + test + params JSON).
2. Track W executor filter used `is True` identity on numpy bools — would have silently
   dropped EVERY filtered entry — caught by the full parity test BEFORE deploy (W n=0).
   Fixed to truthiness.
3. Mining prereg N miscount (216 -> 228) corrected pre-run by the run's own grid assert.
4. IE4 interpretation guard: forward ledger spans 0.5-6d make ann_* extrapolations —
   values unaltered, guard recorded.

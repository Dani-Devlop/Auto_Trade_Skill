# v47.1 UG — RESEARCH EXPANSION (UG1..UG10) — honest, enqueue only gate-passers

## UG1 MINING N=1000+ — N=1024 MET (R55/R13)
- Prereg BEFORE run: docs/preregistration/v471_mining_prereg_j1.json (commit e70649a BEFORE the
  run; sha16 ca2a6bff4eb5a59b asserted in the runner). 16 bases (6 nib1 bases + 10 counted/
  research cells across XAUUSD/XAGUSD/CHFJPY; series availability verified) x 16 NEW J-series
  tags x 4 ks = 1024; grid asserted == N.
- Tag-collision proof: zero overlap vs ALL prior prereg tags AND code-level predicate series
  (v33 P/Q, v46 R/S, v48 T/Z, v49 U) — asserted in the runner + tests.
- Frozen gate set VERBATIM (R10): filt n>=50, PF>=1.5, PF>=1.2x base, DD<=15, cost2x PF>=1.5,
  cost2x expR>0, shuffle PF<filt, p_t<=0.05, BH alpha 0.05, seed 1234; conventions C1/C2 shared.
- RESULT: 1024/1024 evaluated; **9 BH-FDR survivors**; 106 near-miss one-leg; the rest honest
  FAIL. Survivor ids (mine_id): FJAbody_hi-V10-024378, FJAbody_vhi-V10-024378,
  FJBclv_vtop-V10-024378, FJCz_hi-V10-024378, FJDrv_low-V10-024378, FJJrsi_ob_2-V10-024378,
  FJEe200_far_up-V10-002209, FJAbody_hi-V10-022785, FJEe200_far_dn-V10-022785.
- Target >=10 enqueued: **9 = BELOW target** — disclosed verbatim (no padding, no gate easing).
- Artifact: data/battery/v471_j1_mine.json; honesty flags (no_enqueue_in_script /
  counters_untouched / no_orders) all true.

## UG1-ENQUEUE — Track AJ staged UNBOUND (separate commit, mechanical order)
- scripts/v471_trackaj_spec.py => data/preregistration/trackaj_cells_v471.json (sha16
  25876d975839b407; ids TRACKAJ-001..009 in prereg enumeration order; no selection either way).
- Executor machinery committed INERT: v471_families import + spec loader + _track_aj_keep
  (SHARED fam_cond parity by construction) + UNBOUND gate (TRACK_AJ_FORWARD_START_UTC=None =>
  nothing counts until the bind commit; lesson-26 two-deploy bind). Device deploy verified:
  py_compile OK; spec sha matches; composition UNCHANGED 241 (no scenarios_meta patch; no
  restart). Counters untouched; staging != promotion (R25); gates fire only at live cross (R50).

## UG2 REGIME REFINEMENT — carried: regime atlas 13/13 (GMM+HMM) from v46; TC2 eligibility
refinement continues against the atlas; NO new regime enqueues this cycle (honest scope: this
cycle's regime work went to UE7/UF3 conditioning instead of new cells).

## UG3 MICROSTRUCTURE — carried: funding asymmetry documented FAILS multiplicity (R113 applies);
micro Track X cumulative 0/288 honest zero (4th consecutive). NO new micro enqueues.

## UG4 CROSS-ASSET — NOT run this cycle (honest scope decision: cycle budget went to N=1024
mining + AJ staging + sustain completion); lead-lag/crypto-metals-FX spillover prereg deferred
to next cycle — disclosed as MISSING, not claimed.

## UG5 SEASONALITY — covered INSIDE the J grid (JL hour-window family: day_open/day_close/
lon_open/ny_open ks across 16 bases): 64 hypotheses, 0 survivors (honest zero inside the grid).

## UG6 EVENT-DRIVEN — macro/news-proxy volatility events NOT run this cycle (scope disclosed);
candidate design (vol-event windows from quote bursts) noted in playbook v22 for prereg next.

## UG7 ML META-LABEL — carried: Track AG 3 cells enqueued (v45 LB1); no NEW meta-label run this
cycle (scope disclosed). R118 same-gates rule stands for any future run.

## UG8 ENSEMBLE — NOT run (R118: combine VALIDATED edges only; the counted set currently has no
CONFIRM cell to combine) => honest zero by construction; disclosed.

## UG9 CONFIRMATORY CARRY (R113) — single pre-reg confirmatory funding-short carry NOT run this
cycle (scope disclosed; prior asymmetry failed multiplicity; the confirmatory hypothesis needs
its own prereg BEFORE any run — logged as a next-cycle candidate, NOT executed).

## UG10 DIVERSITY/STABILITY — AJ survivors diversity: 6 distinct families (JA x3, JB, JC, JD,
JJ, JE x2) on 3 bases (XAGUSD m30, XAUUSD m30, XAUUSD h1); walk-forward ranking of survivors
uses the SAME frozen OOS split (is_oos flag; IS 75% / OOS 25% rows in the base rows — the
filter stats reported are OOS rows of the bases, disclosed in the spec caveats).

## HONESTY SUMMARY (R55 disclosure duty)
N=1024 declared and delivered; BH-FDR applied across ALL 1024; 9 survivors enqueued UNBOUND
(9 < target 10 — shortfall disclosed); zero fabricated signals/orders; counters untouched;
no bar movement; re-shopping prohibited (R113) — the J grid is a NEW prereg, not a re-test of
failed hypotheses.

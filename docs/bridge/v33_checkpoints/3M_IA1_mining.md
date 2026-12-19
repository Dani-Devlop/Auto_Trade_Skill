# 3M_IA1 — DEEP MINING N=606 + TRACK V ENQUEUE (prereg 0dfb34f + amendment 2c0e080
# committed BEFORE run, R13; staging SEPARATE commit per enqueue rule)

Generated: 2026-12-19T18:20:00Z (UTC). Owner words: AUTHORIZE 4-CYCLE DEEP RESEARCH ;
AUTHORIZE MINING N=500+ ; KEEP BAR. All work sandbox-first; device dark (~30.9h).

## WHAT RAN
- `scripts/v33_mine_ia1.py`: 6 registry bases (same as 3L IE3 for lineage; V10-005713
  rows under C2 bias-at-entry, self-parity asserted) x **38 ENTIRELY NEW filter
  families PA..QL** (fixed ks) = **N=606** variants.
- Zero-overlap proof: all 38 tags NEW vs EVERY committed prereg (programmatic assert at
  run time: "38 new tags vs 16 prior tags" PASS); PS ks 6/9 avoid O1's 12/24/48/96;
  PR mid-0.5 vs DC extremes 0.3/0.7; PU p10/p90 vs VP terciles; QB raw-volume pctile vs
  VS MA-ratio; PW GP-safe semantics (entry-day open + prior close + trailing median).
- CORRECTED conventions from the first line: C1 completed-bar index on every family
  (windows END at the C1 index); NO bar containing the entry is ever read.
- Gates VERBATIM v36/v39 (n>=50, pf>=1.5 AND >=1.2x base, dd<=15, cost2x pf>=1.5
  expR>0, shuffle<pfilt, p_t<=0.05) + BH-FDR alpha 0.05 across ALL 606; shuffle seed
  1234; IS 0.75 — identity asserted at run time (R10 no movement).
- **PRE-RUN SELF-CATCH (disclosed verbatim)**: amendment 2c0e080 corrected the drafted
  N=576/96-per-base to the true mechanical enumeration 101/base = **N=606** (PM 4->6 ks,
  PN 4->6 ks, PQ 2->3 terciles added during authorship while the header kept the draft
  count). Zero computation had run. (3L IE3 precedent.)

## RESULT (mechanical, zero selection)
- **46 BH-FDR survivors (7.6% yield)** — far more selective than the leaky 3L v1
  (47/228 = 20.6%), consistent with the corrected conventions.
- By base: 017853=16, 017850=14, 024378=8, 002209=7, 005713=1, 016567=0 (small base
  n=49 OOS < filt.n>=50 — honest, carried from 3L).
- 35 distinct (family, k) cells; largest family counts: PWbig_dn 3, PAabove/PIup/
  POabove/PSk6a/PYk5a/QCup/QDabove/QLtop/PTdn 2 each.
- 98 one-leg near-misses enumerated in the artifact.
- Artifact: `data/battery/v33_ia1_mine.json` (survivors + full legs + fails per variant).

## REFACTOR PARITY (in-cycle self-catch disclosure)
During staging the predicate library was refactored into
`v33_conventions.fam_cond` (single source of truth shared by miner AND executor —
parity by construction). The re-run was asserted IDENTICAL to the pre-refactor run:
all 606 results (survivors, legs, p_t) EXACT. An intermediate refactor bug ( misplaced
`main()` extraction) crashed BEFORE writing any output — no artifact was corrupted;
the final miner was rebuilt cleanly and the identity assertion passed before staging.

## TRACK V STAGING (this commit, mechanical)
- `data/preregistration/trackv_cells_v33.json` sha16 **1ba773dd64bcfc01** (46 cells,
  prereg enumeration order, NO selection; caveats carried verbatim).
- Executor: TRACK_V spec-loaded cells (fail-closed), `_track_v_keep` DELEGATES to
  `v33_conventions.fam_cond` (identical implementation as the miner — parity by
  construction), truthiness pattern (np.bool_ lesson carried), own forward_start
  UNBOUND (lesson-26), own counters namespace track_v, C2 bias for the bias-d1
  base replay (bound tracks untouched, R10/R50), composition log + metrics + summary
  note + shadow attribution track_v + alerts label + tg_daily line.
- Tests: test_v313l_trackv.py — spec frozen pins, verbatim-base proof (46 cells),
  FULL parity vs the mining run (keep count + PF EXACT per cell), unbound/fail-closed,
  attribution + composition pin 142.
- Pins: registry-sync track_v=46 EXPECTED_TOTAL 126; trackw/trackz/t2 composition pins
  142; rotate-verify 142 (device-tail drift reported, not assumed); alerts; tg_daily.

## INTEGRITY
- Canonical pytest **453/0** (448 + 5 trackv) + paths 7/7 + merge 16/17 same disclosed
  skip. Executor composition: **142 scenarios** (A3/B0/E5/F5/G2/K2/H34-1/L2-1/M1/N1/
  P1/R1/Z2/W37/V46 + staging T5/T2-7/U2-4 + C18).
- Counters: historical 8,125,655 EXACT (never summed); fwd_demo=0; pass-set=0; rc=7.
- Forward-feature computability: ALL 46 cells computable on device from own h1/h4/d1 +
  XAU/XAG h1 completed-bar stores (R45-safe; verified per family feature source pin in
  the prereg; formal verification report = 3M_IA3).

## HONESTY
- Staging != promotion (R25); per-cell n>=30 forward verdict gate + FULL B6 +
  C3 PBO-aware + R14 rider UNCHANGED; historical-replay evidence NOT forward proof;
  2024-25 metals-bull regime concentration disclosed (carried); filters inherit base
  edge (shuffle leg weak at high keep rates — carried); no orders (R1).

# v35.1 (2Z.1) — AB1 WALK-FORWARD PARAMETER STABILITY (results — CORRECTED E SET)

- generated_utc: 2026-12-17T21:16Z; method frozen in d806332 (+tier-B pre-declaration 00b);
  artifacts: data/battery/v35_ab1_walkforward.json (primary), data/battery/v35_ab1b_walkforward_smallcell.json (secondary tier-B).
- Scope: DIAGNOSTIC ONLY — dossier evidence (AB9). No gate change, no promotion, no forward-count impact.
- Engine-exact: registry_v10 scenarios + v10 battery engine + CostEngine; historical rows only;
  forward counters untouched; historical NEVER summed with forward.

## CORRECTION (R12/R4, verbatim)

- The FIRST results commit (5046e37) used a WRONG Track E cell set: the v27_b1 gate audit
  candidates (V10-004543/022785/017311/019306/022475). The AUTHORITATIVE forward Track E set
  (counters.json scenarios_meta + executor registry, verified 21:14Z fetch) is
  V10-023912/024378/005713/016567/002209 (v25-era admission, track_e_note "N_confirm=1 PSR").
  Three of the wrong-set cells (022785/017311/019306) are Track C RESEARCH cells (never count).
- All E rows below are REBUILT with the correct set; A/B/G/K/H34 rows unchanged. The wrong-set
  numbers stay in git history (5046e37..9ec5e98) — never overwrites history.
- LESSON: cell-set authority = counters.json scenarios_meta + executor registry, NOT audit
  artifacts. Fixed in scripts (ab1.CELLS) and re-run 21:16Z.

## Primary tier (frozen W=400 / max(150,0.6N), test 40%, max 12 folds)

| Track | Cell | N | folds | verdict |
| --- | --- | --- | --- | --- |
| A | V10-017850 / 017900 / 017853 | 545 / 103 / 713 | 2 / 0 / 2 | insufficient (all) |
| B | 10 cells (battery n>=30 filter) | 384..34 | 0-2 | insufficient (all 10) |
| E | 023912 / 024378 / 005713 / 016567 / 002209 | 288/784/477/174/256 | 2/2/2/1/2 | insufficient (all 5) |
| G | TRACKG-001 / 002 | 6249 / 11636 | 12 / 12 | mixed (mode .500/.583, edge .583/.500) |
| K | TRACKK-001 / 002 | 5506 / 6294 | 12 / 12 | mixed (mode .417/.500, edge .750/.833) |
| H34 | TRACKH34-001-REGDIV-XAGUSD | 1011 | 4 | **ROBUST** (mode 1.000, edge 1.000) |

## Secondary tier-B (NEW pre-declared in 00b; W=max(110,0.5N), max 6 folds, min 3)

| Track | Cell | N | folds | mode | edge+ | verdict |
| --- | --- | --- | --- | --- | --- | --- |
| A | V10-017850 | 545 | 3 | 1.000 | 0.667 | **robust** |
| A | V10-017853 | 713 | 3 | 1.000 | 1.000 | **robust** |
| B | V10-022206 | 384 | 3 | 1.000 | 0.333 | mixed |
| B | V10-022208 | 497 | 3 | 1.000 | 0.000 | **FRAGILE** |
| B | V10-022223 | 304 | 3 | 1.000 | 1.000 | **robust** |
| B | V10-022226 | 292 | 3 | 1.000 | 1.000 | **robust** |
| B | V10-026133 | 388 | 3 | 1.000 | 1.000 | **robust** |
| E | V10-023912 | 288 | 3 | 0.667 | 0.667 | **robust** |
| E | V10-024378 | 784 | 3 | 0.667 | 0.667 | **robust** |
| E | V10-005713 | 477 | 3 | 0.667 | 1.000 | **robust** |
| E | V10-002209 | 256 | 3 | 1.000 | 1.000 | **robust** |

Cells with N<200 (A 017900; B 022211/022212/022227/026134/026168; E 016567) remain insufficient
under BOTH tiers — honest limitation (no windows fit; disclosed).

## Combined verdict (24 declared cells)

- ROBUST: 10 — H34 (primary) + A-017850/017853, B-022223/022226/026133, E-023912/024378/005713/002209 (tier-B).
- MIXED: 5 — G-001, G-002, K-001, K-002 (meta theta refit drifts inside the pre-declared grid;
  test edge positive 50-83% of folds) and B-022206 (stable choice, weak test edge).
- FRAGILE: 1 — B-022208 (squeeze_break XAGUSD m15 ny): preset stable but test edge 0/3 folds
  (battery pf 0.672; weakest B cell; consistent with its battery profile).
- INSUFFICIENT: 8 (N<200 or windows unfit).

## Lessons (verbatim)

- LESSON: tier-B first run errored on all 11 cells ("'chosen_regs'") — ab1.finish_cell
  dispatches on kind string; "rule_tierb" fell into the regime-subset branch. Fixed by
  passing kind="rule" (tier label carried in gridinfo instead). Disclosed (R4).
- LESSON (correction, see above): E set authority error found during AB6 integrity fetch —
  counters.json scenarios_meta is the single source of truth for track membership.

## Interpretation (bounds, not promotion)

- Parameter stability evidence supports the dossier pipeline for the robust cells; G/K meta
  cells marked mixed because refit theta drifts inside the grid — pinned forward models
  unchanged (no re-pin, no re-fit of forward).
- No verdict changes any gate: forward confirmation (P1 SPRT, n>=30 floor, FULL bar) remains
  the only path to CONFIRM-CANDIDATE (R24/R25). Unlocks NOTHING.

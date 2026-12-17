# v35.1 (2Z.1) — AB1 WALK-FORWARD PARAMETER STABILITY (results)

- generated_utc: 2026-12-17T21:03Z; method frozen in d806332 (+tier-B pre-declaration 00b);
  artifacts: data/battery/v35_ab1_walkforward.json (primary), data/battery/v35_ab1b_walkforward_smallcell.json (secondary tier-B).
- Scope: DIAGNOSTIC ONLY — dossier evidence (AB9). No gate change, no promotion, no forward-count impact.
- Engine-exact: registry_v10 scenarios + v10 battery engine + CostEngine; historical rows only;
  forward counters untouched; historical NEVER summed with forward.

## Primary tier (frozen W=400 / max(150,0.6N), test 40%, max 12 folds)

| Track | Cell | N | folds | mode freq | test-edge+ frac | verdict |
| --- | --- | --- | --- | --- | --- | --- |
| A | V10-017850 | 545 | 2 | — | — | insufficient |
| A | V10-017900 | 103 | 0 | — | — | insufficient (N<150) |
| A | V10-017853 | 713 | 2 | — | — | insufficient |
| B | 022206/022208/022211/022212/022223/022226/022227/026133/026134/026168 | 384..34 | 0-2 | — | — | insufficient (10 cells) |
| E | V10-004543 | 1567 | 8 | 1.000 | 1.000 | **ROBUST** |
| E | 022785/017311/019306/022475 | 776/586/531/222 | 2 | — | — | insufficient |
| G | TRACKG-001-ML-XAUUSD | 6249 | 12 | 0.500 | 0.583 | mixed |
| G | TRACKG-002-ML-XAGUSD | 11636 | 12 | 0.583 | 0.500 | mixed |
| K | TRACKK-001-ML-SHORT-XAUUSD | 5506 | 12 | 0.417 | 0.750 | mixed |
| K | TRACKK-002-ML-XAUUSD | 6294 | 12 | 0.500 | 0.833 | mixed |
| H34 | TRACKH34-001-REGDIV-XAGUSD | 1011 | 4 | 1.000 | 1.000 | **ROBUST** |

## Secondary tier-B (NEW pre-declared in 00b; W=max(110,0.5N), max 6 folds, min 3; 11 cells 200<=N<800)

| Track | Cell | N | folds | mode | edge+ | verdict |
| --- | --- | --- | --- | --- | --- | --- |
| A | V10-017850 | 545 | 3 | 1.000 | 0.667 | **robust** |
| A | V10-017853 | 713 | 3 | 1.000 | 1.000 | **robust** |
| B | V10-022206 | 384 | 3 | 1.000 | 0.333 | mixed |
| B | V10-022208 | 497 | 3 | 1.000 | 0.000 | **FRAGILE** |
| B | V10-022223 | 304 | 3 | 1.000 | 1.000 | **robust** |
| B | V10-022226 | 292 | 3 | 1.000 | 1.000 | **robust** |
| B | V10-026133 | 388 | 3 | 1.000 | 1.000 | **robust** |
| E | V10-022785 | 776 | 3 | 1.000 | 1.000 | **robust** |
| E | V10-017311 | 586 | 3 | 1.000 | 1.000 | **robust** |
| E | V10-019306 | 531 | 3 | 1.000 | 1.000 | **robust** |
| E | V10-022475 | 222 | 3 | 1.000 | 0.667 | **robust** |

Cells with N<200 (A 017900; B 022211/022212/022227/026134/026168) remain insufficient under BOTH
tiers — honest limitation (no windows fit; disclosed).

## Combined verdict (25 cells evaluated: 24 declared + tier-B re-run of 11)

- ROBUST: 11 cells — E-004543, H34, A-017850, A-017853, B-022223, B-022226, B-026133,
  E-022785, E-017311, E-019306, E-022475. In every robust cell the registered frozen preset
  was re-chosen in 100% of folds (choice mode = 1.000) and test-edge was positive in >=2/3
  (primary cells: 8/8 and 4/4) folds.
- MIXED: G-001, G-002, K-001, K-002 (meta theta refit drifts within 0.45-0.60 grid; test edge
  positive 50-83% of folds) and B-022206 (stable choice, weak test edge).
- FRAGILE: B-022208 (squeeze_break XAGUSD m15 ny) — chosen preset stable but test edge 0/3
  folds (battery pf 0.672; weakest B cell; consistent with its battery profile).
- INSUFFICIENT: 6 cells (N<200).

## Lessons (verbatim)

- LESSON: tier-B first run errored on all 11 cells ("'chosen_regs'") — ab1.finish_cell
  dispatches on kind string; "rule_tierb" fell into the regime-subset branch. Fixed by
  passing kind="rule" (tier label carried in gridinfo instead). Disclosed verbatim (R4).

## Interpretation (bounds, not promotion)

- Parameter stability evidence supports the dossier pipeline for the robust cells; G/K meta
  cells are marked mixed because the refit theta drifts inside the pre-declared grid — their
  pinned forward models remain unchanged (no re-pin, no re-fit of forward).
- No verdict here changes any gate: forward confirmation (P1 SPRT, n>=30 floor, FULL bar)
  remains the only path to CONFIRM-CANDIDATE (R24/R25). Unlocks NOTHING.

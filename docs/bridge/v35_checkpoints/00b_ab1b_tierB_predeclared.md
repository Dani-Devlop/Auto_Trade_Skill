# v35.1 (2Z.1) — AB1-b SECONDARY TIER PRE-DECLARATION (committed BEFORE its results)

- Context (verbatim): primary AB1 (d806332, frozen W=400 / max(150,0.6N), test=40%, max 12
  folds) returned "insufficient" (<3 valid folds) for 15 registry cells because N (full-history
  rows) is too small for those windows: A 545/103/713; B 384/497/67/48/304/292/34/388/41/37;
  E 776/586/531/222. Primary verdicts stand UNCHANGED — no laundering, no retroactive edit.

- NEW frozen tier-B spec (applies ONLY to registry cells with 200 <= N < 800, 11 cells:
  A 017850/017853; B 022206/022208/022223/022226/026133; E 022785/017311/019306/022475):
  W = max(110, int(0.5*N)); test = 40% of W; roll forward by test length; max 6 folds;
  require >=3 valid folds else verdict stays "insufficient".
  Grids/objective/verdict thresholds: IDENTICAL to primary AB1 (d806332).
  Cells with N<200 (6 cells: A 017900; B 022211/022212/022227/026134/026168) remain
  "insufficient" under both tiers — honest limitation, disclosed.
- Disclosure: 3-fold windows carry lower statistical power than the primary 8-12 fold cells;
  all tier-B outputs are labeled SECONDARY.
- Scope: diagnostic only; no gate change; no promotion; forward untouched.

## CORRECTION (appended 2026-12-17T21:16Z)

Tier-B target list above included wrong-set E cells (022785/017311/019306/022475). Corrected
targets: A 017850/017853; B 022206/022208/022223/022226/026133; E 023912(N=288)/024378(784)/
005713(477)/002209(256); E-016567 (N=174<200) stays insufficient under both tiers. All
tier-B specs (windows/thresholds) unchanged. See 01_AB1 correction.

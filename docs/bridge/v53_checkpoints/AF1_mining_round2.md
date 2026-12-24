# v53 AF1 — MINING ROUND-2 (N=1024, prereg-first, honest ZERO)

- Prereg committed BEFORE run (R13/R154): `docs/preregistration/v53_af1_mining_prereg.json` sha16
  **ea74974b51898d4f** (sandbox commit 7604cf8 before the run; gates VERBATIM frozen tuple
  50/1.5/1.2/15/1.5/0.05/0.05/1234 asserted at run start).
- Mechanical base selection: registry order; 45 used sids excluded (all prior staging specs + preregs incl.
  ZG1's 16); candidates data-tested AT SELECTION with the actual corrected_bias_rows walk-forward test
  (amendment-1 lesson — no file-glob heuristics); rejections disclosed in-file (e.g. V10-000000 oos<50 (0),
  V10-000006 series RuntimeError, V10-000019 oos<50 (29), …). First 16 passing: V10-000037 NZDUSD m15 (319),
  000038 GBPCHF h1 (93), 000040 GBPJPY m30 (105), 000043 GBPJPY h4 (68), 000045 BCOUSD m30 (255), 000046
  AUDUSD m30 (707), 000049 EURAUD m30 (546), 000050/000051 EURCHF h1, 000052-000055 SPXUSD h4, 000060/000061
  CADJPY h1, 000064 BCOUSD m15.
- Run (sandbox R101/R143): grid 16 × 16 predicates × 4 ks = **1024**; prereg sha verified BEFORE evaluation;
  33 series loaded (missing tfs => fam_cond None => variant fails computability, disclosed).
- **Result: gate-passers = 5 → BH-FDR alpha 0.05 across ALL 1024 → SURVIVORS = 0.**
- Honest zero: no variant survives multiplicity control in round-2 → **no Track CT staged** (nothing to
  stage; composition stays 338; no counters touched; no orders). Round-1 (ZG1) remains the only survivor
  source (18 → CS). Per-variant fails verbatim in `data/battery/v53_af1_mining_runs.json`.
- rc=7 LOCKED; pass-set=0; 8,125,655 never summed.

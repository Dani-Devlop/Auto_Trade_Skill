# v53.2 BE1-BE5 — RESEARCH (honest; enqueue-only gate-passers)

## BE1 MINING round-3 N=1024 — RUN COMPLETE (prereg-first R13/R154)

- PREREG committed BEFORE run (R13): docs/preregistration/v53_be1_mining_prereg.json, sha16
  **7299a1db3f1afdb8**, commit **85118dc** (sandbox→origin, push-gate verified), then the runner asserted
  the sha16 before evaluation.
- Mechanical selection: registry order; excluded EVERY base sid referenced in ANY prior staging spec or
  prereg — 61 used sids (incl. ZG1's 16 and AF1-r2's 16); candidate must PASS the actual walk-forward
  data test (corrected_bias_rows oos>=50); first 16 passing: V10-000065/66/67 (CHFJPY h4, GBPCHF m30),
  V10-000147/148 (BCOUSD m30, EURCHF m30), V10-000149/150 (GBPJPY h1), V10-000152 (USDCHF m15),
  V10-000153 (JPXJPY m15), V10-000162 (NZDUSD h4), V10-000166 (CHFJPY m30), V10-000170/171/172/173
  (EURAUD/GBPCHF/NZDUSD/CADJPY m15), V10-000176 (JPXJPY h1). N = 16 x 16 FROZEN v51_families_q
  predicates x 4 ks = 1024. Gates VERBATIM frozen tuple (50/1.5/1.2/15/1.5/0.05/0.05/1234).
- RESULT: **N=1024 → gate-passers=8 → BH-FDR alpha 0.05 across ALL 1024 → 3 SURVIVORS** (commit
  **d348558**):
  1. EBLd1rng_ext V10-000153 (JPXJPY m15): n=251 wr 0.3785 pf 1.6867 exp_R 0.4527 dd 3.93% p_t 0.00011
  2. EBLd1rng_wide V10-000166 (CHFJPY m30): n=109 wr 0.4404 pf 2.1565 exp_R 0.6911 dd 2.14% p_t 0.00014
  3. EBLd1rng_wide V10-000172 (NZDUSD m15): n=78 wr 0.5769 pf 3.065 exp_R 1.0775 dd 1.55% p_t 1e-06
- ENQUEUE: INERT staging spec data/preregistration/trackbe1_cells_v53_2.json (TRACKBE1-001..003,
  mechanical enumeration order) — **R158 accrual-only semantics: NO bind without owner word; composition
  UNCHANGED at 338; SPA registered SERIES-PENDING; backtest-survivor caveat disclosed (historical store
  walk-forward rows, NOT fresh OOS)**. Counters untouched.
- Honest notes: round-2 (AF1) was N=1024 → 5 passers → 0 BH survivors; round-3 produces 3 BH survivors —
  BH discipline still binding (multiple-testing across rounds continues in the SAME alpha family per
  prereg text); no bar movement; no selection beyond mechanical order.

## BE2 REGIME/MICRO/CROSS/SEASON/EVENT — disclosed (queued; no new run this cycle)

- v53 AF2 queued these behind prereg-first discipline (R13/R154). No new run this cycle (compute budget
  went to BE1 round-3 + the full-suite verification); prereg drafts remain NEXT-cycle or on an explicit
  AUTHORIZE NEW HYPOTHESIS word. Micro honest-zero streak stands (4 consecutive zero rounds, carried).

## BE3 ML META-LABEL + triple-barrier purged-CV — carried precedent; no new run

- Carried precedent: Track AU (meta_label_lr_v51 pinned weights, IN-SAMPLE fit DISCLOSED, bound
  accrual-only 11:05:24Z, n=0) + Track AG (3 meta-label cells, purged walk-forward CV, 2W LB1 prereg).
- No new ML run this cycle (queued; SAME gates + BH-FDR + OOS required before any staging).

## BE4 CONFIRMATORY — carried precedent; no new run

- Carried precedent: Track AD (S3 regime confirmatory, perm_p 0.0000 REJECT H0, bound 2026-12-23T23:32:26Z,
  R151). Single pre-registered hypothesis + honest perm_p required when run; none this cycle.

## BE5 ENSEMBLE (R148 validated-only) — EMPTY BY CONSTRUCTION

- pass-set=0 (no track has passed the forward gates; 0 active@30) → NO validated components exist to
  ensemble; any ensemble now would be fabricated. Disclosed zero; machinery carried.

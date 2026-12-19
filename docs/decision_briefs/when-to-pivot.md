# DECISION BRIEF 3/5 — WHEN TO PIVOT (owner: Dani-Devlop)

Question: when does continued mining on a surface become waste, and what does a disciplined pivot
look like?

## Pivot triggers (pre-declared, evidence-backed)
1. **Zero-survivor cycles on a surface**: the current record is 4 honest-zero mining cycles
   (N=150 HB1, N=120 AE4-lineage, N=500/444 v36m, N=294 3J w/ 2 survivors later gated honestly,
   N=24 regime-v2 3K). A surface earns PIVOT-CONSIDERATION after 3 consecutive zero cycles with
   N disclosed and BH-FDR applied; it earns STOP after the owner sees the disclosure and does not
   issue AUTHORIZE NEW HYPOTHESIS.
2. **Cost-structure explanation**: when a persistence edge exists but dies at the cost hurdle
   (3J IC2: taker ACF1 0.165/0.171 real; net-of-cost -9.94/-10.00 bps), the surface is not
   "wrong" — it is mispriced at the current horizon/cost. Pivot = change horizon or instrument
   class via NEW prereg, not bar lowering.
3. **Structural unsatisfiability**: single-symbol families (DC precedent) cannot satisfy the
   >=2-symbol pooling gate — retire the family, pivot the grid.
4. **Data-bound discoveries**: IA2 v2 found the carry regime lives at 8h-4d horizons (funding ACF
   half-lives 2-12 x 8h). A pivot candidate: 8h-horizon carry-side research on crypto — BUT crypto
   is not wired to the engine, so this requires an engine-wiring decision + NEW prereg first.

## What a disciplined pivot includes
- A pre-registered hypothesis doc (R13) with N, gates, BH-FDR family, seed — committed BEFORE run.
- Zero grid-cell overlap vs prior variants (primitive enumeration proof, 3J IB1 precedent).
- Disclosed lineage: what failed before, why the new surface differs structurally.
- A stop condition declared up front (e.g., 2 zero cycles -> STOP).

## What a pivot is NOT
- Not a threshold change (R10: the bar never moves to make a surface pass).
- Not a re-run of the same grid with more shuffles until something survives (that is p-hacking;
  BH-FDR over the SAME family would catch it, and it is forbidden by the honesty contract).
- Not a decision the engine makes alone: pivots are forked to the owner (brief 5 of the fork menu:
  AUTHORIZE NEW HYPOTHESIS). Default in force: mining STOP-until-new-surface.

## Trace
docs/bridge/v38_checkpoints (3J IB1 zero+2-survivor), data/battery/v313k_ia1_results.json,
data/battery/v313k_ia2_micro.json, docs/preregistration/* (all preregs), 3K IA13 forks.

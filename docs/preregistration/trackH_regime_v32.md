# PRE-REGISTRATION — Track H: REGIME META-MODEL (v32.1 H4, owner word AUTHORIZE REGIME PREREG)

Registered 2026-12-17 BEFORE any n>=30 evaluation. R10: no retroactive edits.

- **Classifier (rule-based, NOT fitted — zero overfit parameters)**: regime at entry from
  ADX14 on the trade TF (engine field): trend if ADX>=25, range if ADX<20, mixed otherwise.
  Identical to the D6 stress S5 split (consistent definitions, no new fitting).
- **Allocation rule (pre-registered)**: for each registered counted cell (8: A 017850/017900/
  017853, E 023912/024378/005713/016567/002209), run the FULL registered scenario (session and
  regime masks unchanged) on its own symbol/TF store; TRAIN = first 75% by entry ts;
  keep-regimes = {regime : train expR > 0 AND train n >= 15}; allocation = trade only in
  keep-regimes. No regime re-fitting; the rule reads engine regime field only.
- **GATE per cell (all required, then BH-FDR alpha=0.05 across 8 tests)**: conditional OOS PF
  >= 1.1x unconditional OOS PF AND conditional OOS PF >= 1.5 AND conditional OOS n >= 30 AND
  DD <= 15% at 0.10 rung AND cost2x PF>=1.5 & expR>0 AND shift1 expR>0 AND shuffle-attribution.
- **Enqueue**: only on PASS -> Track H cells = regime-gated variants (identical params, keep-
  regime mask pinned verbatim in executor spec), own forward_start = first executor cycle after
  the refresh carrying TRACK_H_IDS (lesson-26 mechanical bound). BH-FDR cap N=8.
- **No exit change** (R15). PBO-aware C3 gate unchanged. Failure => not enqueued, negative
  recorded verbatim. H12 note: regime-conditional allocation is an OWNER decision option
  regardless of gate outcome (decision support, not auto-deployment).

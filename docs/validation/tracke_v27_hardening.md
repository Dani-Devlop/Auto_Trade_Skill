# v27.1 B4 — Validation hardening for Track E candidates (pre-forward-window)

Artifacts: data/battery/tracke_hardening.json (machine-readable), script scripts/v27_b4_hardening.py.
Scope: the 5 registered Track E cells + the full 8-variant B2 set. NO strategy change (evidence only).

## 1. Purged + embargoed walk-forward (K=6 contiguous folds, embargo 2% both sides, purge = holding-window overlap)

Per-fold OOS exp_R (chronological; purged/embargoed train sets; per-trade battery-faithful re-runs):

| cell | folds expR (1..6) | agg | verdict |
| --- | --- | --- | --- |
| V10-023912 XAGUSD m30 ny/trend | 0.18, 2.15, 2.66, **-1.03**, 2.60, 1.74 | +1.80 | 1 negative fold (fold 4) |
| V10-024378 XAGUSD m30 all/trend | **-0.06**, 0.84, 1.93, 0.38, 1.21, 1.89 | +1.24 | 1 marginal fold |
| V10-005713 XAUUSD h4 range | 0.32, 1.75, 2.99, 2.99, 2.99, 2.30 | +1.77 | ALL positive (strongest) |
| V10-016567 XAUUSD m15 trend | 1.42, 2.00, 0.68, 2.19, **-0.21**, 1.76 | +1.33 | 1 negative fold |
| V10-002209 XAUUSD m30 range | 0.43, **-0.21**, 1.84, 2.09, **-0.21**, 1.01 | +0.93 | 2 negative folds |

DSR@N=8 on the WF-OOS series: 1.000 / 1.000 / 1.000 / 0.999 / **0.443** (V10-002209 collapses — weakest cell;
per-trade SR too small at its n=63). Reference DSR on the independent (non-purged) OOS: identical values
(purge/embargo changed composition minimally at these densities — disclosed). Battery-granularity context
(N=99/19324/29586 DSR=0.0) stands disclosed from B1/B2 artifacts.

## 2. Proper CSCV PBO across the 8 B2 variants (16 blocks, 800 sampled of C(16,8), IS=complement)

**PBO = 0.705** (n_variants=8). Battery-level v11 PBO was 0.114 but used a different IS/OOS role
convention (v11's `pbo_cscv_s8` vs this run's complement-roles; both committed, both disclosed).
VERDICT (honest warning, no action against the pre-reg): within the 8-variant selection set, the
IS-best variant ranks below-median OOS 70.5% of the time — the top-5 selection carries substantial
set-level selection-overfitting risk. This is consistent with the B1 lesson (metals bull beta) and is
EXACTLY why: (a) counting is forward-only, (b) per-cell verdict gate n>=30, (c) retirement conditions
R1-R6 are fixed in the pre-reg, (d) the FULL B6 forward bar (incl. >=2 symbols / >=2 regimes across
cells and PF>=1.5 at 2x costs) remains UNCHANGED (R10). The forward window decides; nothing is
promoted on this historical evidence.

## 3. Deflated Sharpe (Bailey & LdP, per-trade series, disclosed N=8)

Per-cell DSR@N=8 computed on purged-WF OOS (table above) and on independent OOS (json). At the
pre-registration N_confirm=1 (Track A precedent, AD-017) the promotion decision uses FORWARD PSR
only; these historical DSR values are context, not admission criteria (admission used PSR_no_deflation
>=0.90 + MinBTL_N1 + BH-FDR q=0.05 at N=8 — all committed in the gate artifacts).

## Consequences for the campaign

1. Track E 5 cells: stand as pre-registered; hardening adds fold-level fragility map (which folds
   were negative) + the 0.705 PBO warning to the ledger. V10-002209 flagged weakest (2 negative
   folds, DSR 0.443) — first candidate to watch for the R5-style cell retirement on forward data;
   NOT removed pre-emptively (would be outcome-based editing of a committed pre-reg, R10).
2. Next-cycle rule (recorded): any Track E expansion candidate must additionally pass
   purged-WF (>=5/6 folds expR>0) AND set-level CSCV-PBO recomputed with the enlarged candidate set.
3. Methods are reusable: scripts/v27_b4_hardening.py (battery-faithful re-runs, purge/embargo
   semantics, CSCV roles) — committed for the promotion-approach candidates per mission B4.

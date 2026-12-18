# v40 BA1 — CROSS-ASSET STRUCTURE (checkpoint)

- Prereg: `data/preregistration/v40_ba1_prereg.json` sha16 `6f1a1100fe92c601`, committed BEFORE eval (7798344); amendment-1 (crypto cost fallback t1_alt, 12 long-tail syms) committed BEFORE any crypto-panel result — R10 respected.
- Miner: `scripts/v40_ba1_crossasset.py` (asserts prereg sha16; shuffle seed 1234). Artifact: `data/battery/v40_ba1_crossasset.json`.
- Sandbox-first (R38): device SSH down since ~10:30Z.

## Track T — cross-asset lead-lag entry filter (108 declared, gate verbatim v36, BH alpha .05 within 108)
- Evaluated 108/108 (no drops). BH: 108 valid, rejected rank k=86.
- **12 gate+BH survivors** (near-misses with exactly one failing leg: 27):
  | cell | lead->base | k | filt n | filt PF | base PF | expR | DD@rung |
  |---|---|---|---|---|---|---|---|
  | TRACKT-001 | XAU->017853 XAU m15 | 24 | 142 | 1.7597 | 1.454 | 0.758 | 5.77% |
  | TRACKT-002 | SPX->017850 XAG h4 | 4 | 73 | 7.4958 | 4.999 | 3.943 | 3.59% |
  | TRACKT-003 | BTC->017850 XAG h4 | 12 | 76 | 6.4081 | 4.999 | 3.661 | 3.77% |
  | TRACKT-004 | XAG->017850 XAG h4 | 12 | 93 | 9.7498 | 4.999 | 3.358 | 2.65% |
  | TRACKT-005 | XAG->017850 XAG h4 | 24 | 89 | 8.9905 | 4.999 | 3.539 | 2.26% |
  | TRACKT-006 | EUR->017853 XAU m15 | 12 | 99 | 2.4844 | 1.454 | 1.156 | 2.71% |
  | TRACKT-007 | EUR->017853 XAU m15 | 24 | 114 | 2.8646 | 1.454 | 1.289 | 2.75% |
  | TRACKT-008 | EUR->005713 XAU h4 | 4 | 51 | 10.7397 | 6.763 | 2.126 | 0.71% |
  | TRACKT-009 | JPY->024378 XAG m30 | 4 | 126 | 5.5326 | 4.459 | 1.375 | 0.93% |
  | TRACKT-010 | SPX->005713 XAU h4 | 4 | 55 | 9.5380 | 6.763 | 2.043 | 0.51% |
  | TRACKT-011 | XAU->002209 XAU m30 | 4 | 60 | 3.1076 | 2.355 | 1.137 | 0.94% |
  | TRACKT-012 | XAU->002209 XAU m30 | 24 | 54 | 3.8197 | 2.355 | 1.270 | 0.83% |
- All 12 also passed cost-2x leg (PF>=1.5, expR>0) and shuffle-attribution (random same-count subset PF < filtered PF).
- BTC-lead cell discloses partial lead coverage (BTC 1h from 2024-11); earlier entries dropped structurally.
- **Enqueue**: 12 Track T cells => `data/preregistration/v40_track_st_queue.json` (SANDBOX QUEUE; device SSH pending; UNBOUND lesson-26; UNTESTED device-side). No executor change made (R16/R25).

## Track S — pair stat-arb scan (441 declared pairs; 363 tested; 78 skipped by overlap; research-only)
- Crypto panel loaded 18/22 declared (BONKUSDT/FLOKIUSDT/SHIBUSDT/WIFUSDT have NO local h1 — availability drop, disclosed verbatim).
- 42 pairs classified S-pass (declared sim criteria: test n>=20, PF>=1.5, expR>0, DD<=15).
- Strongest with BOTH cointegration methods AND sim aligned:
  - EURGBP-NSXUSD: EG p 7.5e-4 (train), Johansen 5% reject, test sim n=40 PF 1.618
  - EURGBP-SPXUSD: EG p 8.5e-4, Johansen reject, n=40 PF 1.518
  - LTCUSDT-XRPUSDT: EG p 1.3e-2, Johansen reject, n=58 PF 2.161
- Honest caveat: sim expR is small (0.01-0.06R/trade) and n=30-67; classification does NOT gate on cointegration stats by design; **no engine primitive exists** => NO enqueue; owner fork AUTHORIZE NEW HYPOTHESIS required for any future use.

## Matrix D2 — lead-lag return correlation (2904 declared; 1680 FX+metals, 1224 crypto)
- **BH-FDR: k=0 in BOTH panels — HONEST NEGATIVE.** No h1 lead-lag return effect survives multiple-testing (largest |t|=3.49 EURJPY->EURGBP L1 corr -0.040; BH rank-1 threshold 4.10).
- Shuffle attribution on top-20 per panel: raw |t| values exceed i.i.d. null p95 (cluster structure), but effect sizes are ~|0.03-0.05| correlations — economically negligible after costs.
- Reading: Track T improvements are CO-MOVEMENT CONDITIONING (trend alignment across assets), not return predictability. Consistent with AE4 F1/F2 semantics.

## Honesty
- No orders; no bar lowering; no fabrication; disclosed drops: 4 missing meme h1 files, 78 overlap-skipped pairs, BTC-lead partial coverage. Forward counters untouched (A 11 / E 5 / F 4 / K 1 / H34 2 / G 0 as of 2026-12-18T10:29:30Z device pull).

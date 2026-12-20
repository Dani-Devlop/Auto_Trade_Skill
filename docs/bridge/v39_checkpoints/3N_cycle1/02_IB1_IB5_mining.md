# 3N_IB1-IB5 — MASSIVE MINING + TRACK AC ENQUEUE (cycle-1)

- Owner word: MASSIVE MINING (500+ candidates); target >=10 enqueued if gates pass.
- Prereg: `docs/preregistration/v49_mining_prereg_nib1.json` (sha16 b577f4119161ea8e,
  commit e596c71 BEFORE run, R13).
- Run artifact: `data/battery/v49_nib1_mine.json`; stability: `data/battery/v49_stability.json`.

## IB1 — mining run (deterministic, 4s)

- N=576 = 6 SAME registry metals bases x 24 NEW families (UA..UX, first 24 free
  tags alphabetically; ZERO collision vs all 138 prior prereg tags — asserted at
  run) x 4 ks. Gates VERBATIM frozen (n>=50 / pf>=1.5 / pf>=1.2*base / dd<=15 /
  cost2x pf>=1.5 / cost2x expR>0 / shuffle<filt / p_t<=0.05) + BH-FDR alpha 0.05
  across ALL 576 + shuffle seed 1234 + IS 0.75 + C1/C2 (identical to 3M IA1 /
  3L IB1 / 3M MB1; identity asserted in miner).
- **25 BH-FDR survivors** (4.3%) + 76 near-miss-one-leg (disclosed, no inflation).
- Survivor profile: PF 2.13-13.66, all cost2x PF >= 2.05, DD <= 3.5%, p_t <= 1.97e-03
  (10 survivors p_t exactly 0.0 at float precision). Base-edge inheritance disclosed:
  V10-017850 contributes 9/25 survivors mirroring its base PF 5.0.

## IB2 — validation (R45 computability)

- All 13 survivor families use own h1/h4/d1 OHLC + XAU/XAG + atr/ema/adx/rsi/
  stoch/cci subsets only — device-computable from bridge M1 aggregates. No volume/
  funding/taker/OBI/depth anywhere in the grid.
- FULL executor-vs-miner parity asserted per-cell (n + pf EXACT) in
  `tests/test_v49_trackac.py::test_executor_filter_parity_vs_miner` (wiring proof,
  shared v49_families.fam_cond).

## IB3 — Track AC ENQUEUE (staging != promotion, R25)

- Spec `data/preregistration/trackac_cells_v49.json` sha16 **6147c0e319f0ff99**,
  25 cells TRACKAC-001..025 in mechanical prereg enumeration order (NO selection).
- Executor patch mirrors Track AA pattern exactly: spec load fail-closed /
  `_track_ac_feature` / `_track_ac_keep` delegating ff49.fam_cond /
  `_track_ac_scenarios` / attribution `_v45_shadow_track` -> "track_ac" /
  composition log / cycle-loop UNBOUND bind (lesson-26 FWD_START=None => trades=[])
  / per-scen meta / counters namespace `track_ac_*`.
- Pins bumped: registry-sync EXPECTED track_ac=25 EXPECTED_TOTAL 201->226; alerts
  counted-set + track_ac; tg_daily AC line; production check composition
  217->242; rotate-verify cells 217->242; 10 test pins (9 files) 217->242 +
  EXPECTED_TOTAL 201->226.
- Canonical suites after patch: **pytest 483/0 (478+5 AC) + paths 7/7 + merge
  16/17 (same disclosed skip: /tmp/v37fetch recycled; T6 context-store check)**.
- Composition 217 -> **242**. Track AC UNBOUND n=0 — ZERO counted impact until
  device bind (lesson-26).

## IB4 — diversity

- 13 families across 10 feature classes; max 4 cells/family (UH close-count,
  UO d1-e21-level), max 6/class (momentum cluster) — no single-family domination.
- Base concentration disclosed verbatim (see above); no over-concentration flag
  in artifact (`v49_stability.json` diversity block).

## IB5 — walk-forward stability (descriptive, R10 unchanged gates)

- Method: 70/30 time split of the SAME miner oos rows; purge+embargo 24h BOTH
  sides of the boundary; PF via frozen pool_metrics; stability = min/max ratio.
- **25/25 survivors PF>=1.0 on BOTH legs** (stability 0.66-0.95; top:
  FUBpos200-024378 0.9521, FUOabove_wide-017853 0.9220, FUWbull_wide-002209 0.9098).
- Ranking committed in `data/battery/v49_stability.json` (descriptive only; gates
  and staging order untouched, R10).

Counters EXACT 8,125,655 fwd_demo=0 never_summed untouched; no orders.

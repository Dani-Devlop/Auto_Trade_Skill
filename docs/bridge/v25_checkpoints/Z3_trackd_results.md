# Z3 — TRACK D FAST-TF PRE-REGISTRATION + BACKTEST RESULTS (cycle-1: ALL 20 RETIRED)

Date: 2026-12-16 (PHASE 2P v25 cycle-1). Owner authority: "AUTHORIZE TRACK D FAST-TF PREREG".
Grid of record: `docs/preregistration/trackd_grid_v25.json` (written BEFORE any Z2-data result
was seen; sha256 committed in gate JSON). Results: `data/battery/trackd_v25_results.json`
(+ `trackd_v25_oos_pnl.npz` per-variant OOS return arrays). Gate decision (pre-registered
checks only): `data/battery/trackd_v25_gate.json`. Engine path: UNCHANGED v10 battery
functions (vb.indicators / prim.PRIMITIVES / vb.replay_fast / vb.gate_filter); harness
validated against battery cell V10-017853 semantics on Z2 XAUUSD m15 (66 trades / 43d ≈
battery rate 1.0-1.5/day; same code path). Track D session filters (asia_skip, sunfri_skip)
are additive masks defined in scripts/v25_z3_trackd_backtest.py (v10_battery.py untouched).

## Verdict: HONEST ZERO — 20/20 variants FAIL the pre-registered gate. NONE enqueued to
forward confirmation. PASS SET = 0 (unchanged). Per grid on_fail: retired verbatim below +
lessons to Learned4BookAfterBackTest.md.

## Results table (OOS = last 25% by series time, costs v10 model, dd at rung 0.10%)

| Variant | TF | Family | Filter | OOS n | OOS WR | OOS PF | OOS expR | dd@rung | DSR | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| TD-01 | m15 | pullback_ma | none | 40058 | 0.4045 | 0.6641 | −0.7517 | 100% | 0.0 | FAIL |
| TD-02 | m15 | pullback_ma | asia_skip | 26827 | 0.4132 | 0.7018 | −0.6724 | 100% | 0.0 | FAIL |
| TD-03 | m15 | pullback_ma | sunfri_skip | 29017 | 0.4049 | 0.6759 | −0.6979 | 100% | 0.0 | FAIL |
| TD-04 | m15 | squeeze_break | none | 9790 | 0.3424 | 0.7526 | −0.1975 | 86.4% | 0.0 | FAIL |
| TD-05 | m15 | squeeze_break | asia_skip | 6701 | 0.3479 | 0.7831 | −0.1702 | 76.8% | 0.0 | FAIL |
| TD-06 | m15 | squeeze_break | sunfri_skip | 7098 | 0.3391 | 0.7541 | −0.1957 | 76.8% | 0.0 | FAIL |
| TD-07 | m15 | vol_breakout | none | 4015 | 0.2553 | 0.7828 | −0.1769 | 58.7% | 0.0 | FAIL |
| TD-08 | m15 | vol_breakout | asia_skip | 2573 | 0.2577 | 0.7880 | −0.1718 | 41.3% | 0.0 | FAIL |
| TD-09 | m15 | vol_breakout | sunfri_skip | 2653 | 0.2522 | 0.7752 | −0.1824 | 48.7% | 0.0 | FAIL |
| TD-10 | m5 | pullback_ma | none | 27594 | 0.3762 | 0.4959 | −1.1246 | 100% | 0.0 | FAIL |
| TD-11 | m5 | pullback_ma | asia_skip | 18413 | 0.3727 | 0.5024 | −1.1156 | 100% | 0.0 | FAIL |
| TD-12 | m5 | pullback_ma | sunfri_skip | 20468 | 0.3841 | 0.5560 | −0.9356 | 100% | 0.0 | FAIL |
| TD-13 | m5 | squeeze_break | none | 7405 | 0.2737 | 0.4771 | −0.4954 | 97.5% | 0.0 | FAIL |
| TD-14 | m5 | squeeze_break | asia_skip | 5036 | 0.2641 | 0.4624 | −0.5109 | 92.5% | 0.0 | FAIL |
| TD-15 | m5 | squeeze_break | sunfri_skip | 5570 | 0.2856 | 0.5179 | −0.4424 | 91.6% | 0.0 | FAIL |
| TD-16 | m5 | vol_breakout | none | 3641 | 0.2041 | 0.4499 | −0.5005 | 85.7% | 0.0 | FAIL |
| TD-17 | m5 | vol_breakout | asia_skip | 2436 | 0.1979 | 0.4222 | −0.5297 | 74.6% | 0.0 | FAIL |
| TD-18 | m5 | vol_breakout | sunfri_skip | 2552 | 0.1951 | 0.4393 | −0.5088 | 74.0% | 0.0 | FAIL |
| TD-19 | m15 | pullback_ma | none (XAUUSD) | 176 | 0.4716 | 1.0013 | +0.0023 | 19.5% | 0.0 | FAIL |
| TD-20 | m15 | vol_breakout | none (XAUUSD) | 18 | 0.5000 | 2.0641 | +0.5361 | 0.5% | 0.359 | FAIL (n<100) |

## Multiple-testing (P5, N=20 disclosed)
- BH-FDR q=0.10: **18 crypto variants REJECTED** (p≈0 — significantly NEGATIVE expectancy,
  not merely "not proven good"). TD-19 p=0.498 (null), TD-20 n too small.
- DSR (N_trials=20): 0.0 for all crypto; 0.359 TD-20 (insufficient n).
- **CSCV PBO (coarse, 16 splits × 800 sampled combos) = 0.8825** — the grid itself was a
  doomed search space (88% overfitting probability across variants).
- P2 cost sensitivity: every variant expR_oos ≤ 0 at 0.5x/1x/2x (fail all).
- P3 bias: shuffle collapses (≤0); +1-bar shift collapses; ±20% params never reach the
  stability band (WR≥0.52 & PF≥1.2) for crypto.

## Lessons (verbatim, into Learned4BookAfterBackTest.md)
1. **Track A/B family edge does NOT transfer to crypto T1 at m15/m5 (long-only).** pullback_ma
   WR collapses 57.6% (battery, metals h4) → 40.5%; squeeze_break 34.2%; vol_breakout 25.5%.
   The battery's profitable cells for these families live on FX/metals h4/h1 — the edge is
   TF- and asset-class-specific, not a universal pattern.
2. **m5 is worse than m15 for every family** (expR −0.44..−1.12 vs −0.17..−0.75): taker+slip
   cost structure + noise kills the fast end. m5 = dead end at current crypto cost model.
3. **Session filters do not rescue losing variants** (asia_skip/sunfri_skip deltas < 0.1R;
   they only reduce n). Filters help a positive strategy, not a negative one.
4. **PBO 0.88 across the 18-variant crypto grid** — searching this grid was overfitting by
   construction; future grids must start from a transfer hypothesis, not a TF sweep.
5. **The under-power unblock is NOT solved by crypto fast-TF.** Remaining honest paths:
   (a) Track A XAUUSD m15 (already accruing 2.75/day → t200 ≈ 73d at current rate);
   (b) metals/FX fast-TF variants on the NOW-ACTIVE broker M1 source — only after
   broker-vs-exchange parity evidence accrues (new pre-reg, cycle-2+, owner-gated);
   (c) Z1 proposals P-1..P-3 (data-mechanics revisions, owner approval required).

## Disclosures
- Yahoo 15m depth for FX/metals = 43d actual (58d requested; 1 chunk gap each, logged) —
  TD-19/20 small-n reflects this; gate applied honestly, no extrapolation.
- Crypto broker spreads NOT measurable via MT5 safe actions (FX/metals only) — crypto costs
  = v10 model + sensitivity band; disclosed in grid.
- XAUUSD cells use GC=F futures proxy (COMEX), disclosed since 2B.
- NO active pre-reg edited (R10); Track A/B/C forward counters untouched; pass-set=0.

# PHASE 3L (v33) — 3L_IB1..IB4 — MASSIVE MINING (N=612) + TRACK Y ENQUEUE

Generated: 2026-12-20T09:40:00Z. Owner word: `MASSIVE MINING (500+ candidates)`.

## IB1 — MINING RUN (prereg BEFORE run, R13; gates VERBATIM frozen, R10)

| Item | Value |
|---|---|
| Prereg | `docs/preregistration/v46_mining_prereg_ib1.json` sha16 **5b2115b33df399f1**, commit **a77aa9b** BEFORE run |
| Grid | **N=612** = 51 NEW families (tags RA..RZ + SA..SZ minus SE) x 2 ks x 6 SAME registry metals bases |
| Tag collision proof | 51 new tags vs **61 prior tags** across ALL prior preregs — zero overlap (SE skipped: collides with v313l) |
| Bases | V10-017853 XAUUSD m15 (oos 187) / V10-017850 XAGUSD h4 (121) / V10-024378 XAGUSD m30 (301) / V10-002209 XAUUSD m30 (63) / V10-005713 XAUUSD h4 (102, C2-corrected self-parity asserted) / V10-016567 XAUUSD m15 (49) |
| Gates | filt n>=50, pf>=1.5, pf>=1.2*base, dd<=15%, cost2x pf>=1.5, expR>0, shuffle<filt, p_t<=0.05; shuffle seed **1234**; BH-FDR alpha **0.05 across ALL 612** |
| Result | **59 BH-FDR survivors** (9.6%) + 101 near-miss-one-leg disclosed; run artifact `data/battery/v46_ib1_mine.json` (commit **d7bbafa**) |
| Volume disclosure | metals series carry NO volume (v=0 verified) => volume families EXCLUDED from grid by design (not run as guaranteed-fail padding) |
| Conventions | C1 completed-bar windows + C2 bias-at-entry (self-parity asserted); R15 leak class structurally excluded from the first line |

## IB2 — CANDIDATE VALIDATION (forward-computability, R45)

All 59 survivors belong to 35 families whose features are OWN h1/h4/d1 OHLC +
XAU/XAG h1/d1 OHLC + indicator subsets (atr14 / rsi14 / adx14 / ema8/20/21/50/200 /
bollinger / macd) — **every one device-computable from bridge M1 aggregates**; no
volume, no funding, no taker, no depth input anywhere in the grid. Parity is by
construction (miner and executor share `v46_families.fam_cond`) AND per-cell parity
is asserted by `tests/test_v46_tracky.py::test_executor_filter_parity_vs_miner`
(keep-count + pf EXACT vs the committed run, executor path, 55+ cells covered).

## IB3 — ENQUEUE (Track Y, mechanical order, UNBOUND)

- Spec `data/preregistration/tracky_cells_v46.json` sha16 **05f4f1fb60e88936**,
  59 cells TRACKY-001..059 in mining-enumeration order (bases x families x ks),
  NO selection either direction; cells = registry base VERBATIM + FROZEN entry filter.
- Executor patch (Track V pattern replicated exactly): spec load + attribution +
  `_track_y_feature`/`_track_y_keep` (delegates `ff46.fam_cond`, fail-closed) +
  `_track_y_scenarios` + select_scenarios + composition log + per-scen meta +
  cycle-loop bind (UNBOUND lesson-26: `TRACK_Y_FORWARD_START_UTC = None` => trades=[])
  + counters namespace (track_y_trades_forward / cells_forward / bound_utc / note).
- Pins updated: registry-sync EXPECTED track_y=59, EXPECTED_TOTAL 131->**190**;
  rotate-verify composition 147->**206**; alerts counted-set + track_y;
  tg_daily Track Y line; 10 test composition pins 147->206; production check
  composition:206.
- **Composition: 206 scenarios** (A3 B0 E5 F5 G2 K2 H34-1 L2-1 M1 N1 P1 R1 Z2 W37
  V46 X2 AG3 **Y59** + staging T5/T2-7/U2-4 + C18). Registry: **190** counted cells.
- Counters monotonic: historical EXACT 8,125,655; fwd_demo=0; Track Y starts n=0
  UNBOUND — zero counted impact until device deploy + bind observed.
- Tests: `tests/test_v46_tracky.py` **5/5**; canonical pytest **468/0**
  (458+5 AG+5 Y); paths 7/7; merge 16/17 (same disclosed skip).

## IB4 — DIVERSITY ANALYSIS (no single-family concentration)

35 distinct survivor families across 7 classes (59 cells):
trend/MA-state 13 families | momentum/streak 9 | range/position 7 | volatility 6 |
cross-asset 3 | time 3 | candle-anatomy 2. Max cells per family = 3 (RK, RL, RP,
SQ, SW) — **no over-concentration** (largest family contributes 5.1% of cells).
Survivors by base: 017853 x17 / 017850 x15 / 024378 x13 / 002209 x10 / 005713 x4 /
016567 x0 (base too small n=49 OOS — filters cannot reach n>=50 keep; honest).

## Enqueue target vs owner word

Owner word: target >=10 enqueued if gates pass => **59 enqueued** (target EXCEEDED;
disclosed: these are entry-side filters ON EXISTING registry bases — staging != 
promotion, R25; per-cell n>=30 forward verdict gates + FULL B6 + C3 PBO-aware +
R14 rider UNCHANGED).

No orders; counters EXACT 8,125,655 / fwd_demo=0 untouched; pass-set=0.

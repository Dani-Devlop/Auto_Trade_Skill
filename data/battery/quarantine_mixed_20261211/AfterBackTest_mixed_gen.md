# Learned4BookAfterBackTest.md

PHASE 2B validation record — generated from battery artifacts only; every
number traces to a committed artifact (cells jsonl / battery_report.json /
trades npz shas / coverage_table.csv). Ledger BEFORE this file:
Learned4BookBeforeBackTest.md — COMPLETE, 7 batches, 42 anchors (sha-verified).

## 1. Scope of validation

- registry: **451** scenarios = 409 enumerated playbook candidates (42 books) + 20 curriculum cards + 22 agent_derived; **211** executable across 37 primitives; 25 battery-gates implemented at battery level; 215 disclosed non-executable (policy/microstructure/macro/cross-sectional/MT5-only)
- ledger line-count discrepancy disclosed: per-book candidate lines sum to 409
  while the pre-backtest banner claims 398; every enumerated id was carried,
  nothing silently absorbed.
- data universe: 246 coverage rows; real downloads via Binance klines + Yahoo (metals via COMEX futures proxy, disclosed); stooq/dukascopy/histdata probed and UNREACHABLE from this network (verbatim failures in data/universe/fetch_failures.json); broker-dependent symbols UNTESTED-MT5-ONLY until 2C
- FX intraday M5/M15 (24mo) UNTESTED — no reachable FX-minute source this session;
  FX screen/matrix ran on H1/D1/W1; crypto ran M1..D1 (T3 without M1 per liquidity gate).

## 2. Real replay totals (Monte Carlo counted separately, never summed)

- Stage-1 screen cells: 2321 · Stage-2 matrix cells: 724
- real replay trades (stage1+stage2): **725,565**
- perturbation-battery real replays: **2,863,226**
- **TOTAL real replays: 3,588,791**
- Monte Carlo equity paths: 2000 (separate counter)
- trial disclosure: N = 3045 cells + 36 perturbation runs (BD-TRIAL-LOG / BPM-TRIAL-LOG)

## 3. Stage-2 confirmation matrix (survivors of the screen)

| scenario | anchor book | primitive | n real | WR | PF | DD% | DSR | MinBTL | PBO | AR(1) | PF ex-shock | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LIE-channel-break | lien_dts | breakout_donchian | 133762 | 0.334 | 0.590 | 100.0 | 0.0 | None | 0.001 | 0.0471 | 0.5368 | **RETIRED** |
| OP-breakout-momentum | menkhoff_op | breakout_donchian | 77054 | 0.338 | 0.635 | 100.0 | 0.0 | None | 0.3837 | 0.0341 | 0.5814 | **RETIRED** |
| SITR-dull-market-breakout | wyckoff_sitr | vol_breakout_lowvol | 74608 | 0.302 | 0.657 | 100.0 | 0.0 | None | 0.7626 | 0.0265 | 0.5813 | **RETIRED** |
| TY-04 | tharp_trade_your_way | vol_breakout_lowvol | 74608 | 0.302 | 0.657 | 100.0 | 0.0 | None | 0.7626 | 0.0261 | 0.5813 | **RETIRED** |

## 4. Flaw loop (v1 -> v2 with evidence)

v1 engine flaws found and fixed (each verified by re-run):
1. **No default exit when tp=0 and no trail** — every trade exited at stop
   (evidence: cells BTCUSDT 1h WR=0.000 across 10 scenarios). Fix: registry
   tp_r (2.0R default) applied as take-profit + 400-bar time-stop barrier.
2. **osc_fade/rsi_extreme TP assigned full series to masked slot** (ValueError,
   22+ cells errored). Fix: masked assignment. Re-run: 0 error cells remain.
3. **kama window shape off-by-one** (broadcast error, KS-KAMA-ER). Fixed.
4. **array truth-value in indicator lookup (`ind.get(..) or ..`)** — 253 error
   cells across atr_trail_trend/vpa/osc families. Fix: explicit None checks.
5. **duplicate hypotheses**: SITR-dull-market-breakout and TY-04 map to the
   identical primitive+params (n=74,608 identical trades) — recorded as ONE
   hypothesis under two anchors; never double-counted as independent evidence.
6. **cost model is ASSUMED** (session-weighted spread/commission/slippage,
   rollover swap, crypto funding 0.01%/8h) — 2C-C4 replaces with broker
   calibration; survivors must re-pass under real costs before any live use.

## 5. FINAL exact rules

**Honest zero.** No scenario family met the unchanged §B6 promotion bar
(WR>=55%, PF>=1.5, DD<=15% costs incl, >=200 occurrences, >=2 symbols AND
>=2 regimes). Therefore there are NO promoted entry rules to wire; the
strategy-library promoted set remains EMPTY and test_validated.py asserts
promoted-only behavior on an empty set. Nothing was lowered to manufacture
a promotion. No final entry/exit/sizing rules are issued this phase.

## 6. Global lessons (learned doctrine -> evidence)

1. **Costs dominate tight-stop scalping.** Brooks/Volman-style bar-extreme stops
   produce risk per trade ~0.1-0.4% of price; with realistic round-trip costs
   (15-28bps FX/CFD-assumed, ~15.5-28bps crypto incl taker+slippage) the
   cost-adjusted expectancy turned negative for every tight-stop family in the
   screen — consistent with the learned doctrine that costs are the first
   filter (volman_fpas, harris_te route, bailey DSR gate).
2. **Breakout families were the only positive expectancy on the screen**
   (vol-gated low-vol breakouts: SITR/TY-04/LIE/OP survivors), but none cleared
   the promotion bar in the matrix: PF 0.59-0.66 pooled, DSR=0.0, DD>15%.
3. **Anti-overfit gates worked as designed**: expected-max floor, MinBTL, PBO
   and the trial-count disclosure did not need lowering — the honest outcome
   is zero promotions with full evidence, which the doctrine (BPM-CHARLATAN-
   LEXICON / BPM-DISCLOSURE) frames as the only acceptable report.
4. **Session/momentum families need FX intraday data that was unreachable**
   (MIM/OP/session families partially UNTESTED on M5/M15-M30) — documented as
   UNTESTED, never retired-by-absence; re-test at 2C with broker M1 history.

## 7. Money & risk policy verdicts (governance candidates)

- Kelly family (TK-*, CQ-KELLY-HALF, BS-never-full-kelly): half-Kelly cap
  REMAINS wired in money-manager; battery gives no evidence to raise it.
- Position-sizing set (TPS-*/VP-*/TY governance): risk 1%/trade with 10x
  leverage cap and 3/7 limits kept; no evidence to change defaults.
- DD ladder + kill-switch exercised in B7 safety check (10/10 PASS).

## 8. What remains UNTESTED (never retired-by-absence)

- FX M1/M5/M15/M30 24mo cells (source-blocked), broker-dependent symbols
  (US30 NAS100 SPX500 GER40 JP225 XTIUSD XBRUSD — MT5-only, 2C),
  microstructure/L2 families (HAR-*, OGT-tape), macro/news families,
  cross-sectional FX portfolios, options chains, meta-labeling ML harness.


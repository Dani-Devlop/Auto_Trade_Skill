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
- data universe: 260 coverage rows; real downloads via Binance klines + Yahoo (metals via COMEX futures proxy, disclosed); stooq/dukascopy/histdata probed and UNREACHABLE from this network (verbatim failures in data/universe/fetch_failures.json); broker-dependent symbols UNTESTED-MT5-ONLY until 2C
- FX intraday M5/M15 (24mo) UNTESTED — no reachable FX-minute source this session;
  FX screen/matrix ran on H1/D1/W1; crypto ran M1..D1 (T3 without M1 per liquidity gate).
- generation note: a pre-repair engine/data generation of this phase (truncated crypto
  series, 4 screen survivors) is preserved VERBATIM under data/battery/quarantine_mixed_20261211/;
  this record is the FINAL full-repaired-data re-run (recycle #5 recovery, deterministic pipeline).

## 2. Real replay totals (Monte Carlo counted separately, never summed)

- Stage-1 screen cells: 2321 · Stage-2 matrix cells: 0
- real replay trades (stage1+stage2): **4,272,580**
- perturbation-battery real replays: **0**
- **TOTAL real replays: 4,272,580**
- Monte Carlo equity paths: 0 (separate counter)
- trial disclosure: N = 2321 cells + 0 perturbation runs (BD-TRIAL-LOG / BPM-TRIAL-LOG)

## 3. Stage-2 confirmation matrix (survivors of the screen)

| scenario | anchor book | primitive | n real | WR | PF | DD% | DSR | MinBTL | PBO | AR(1) | PF ex-shock | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Zero survivors — matrix empty.** No scenario passed the stage-1 screen on the
repaired full-data universe (prune: pooled cost-adjusted expectancy_R>0 AND n>=100
AND >=3/4 quarters exp_R>0 at n>=20; expected-max factor 3.937 at N=2321 trials).
Stage-2 confirmation therefore ran on zero scenarios. The pre-repair generation's
4 screen survivors (SITR-dull-market-breakout, TY-04, LIE-channel-break,
OP-breakout-momentum) FAIL the same screen on full data — their pooled cost-adjusted
expectancy is <= 0 across the 11-cell screen pool (independently recomputed from
cells1.jsonl), i.e. the earlier survivor set was an artifact of truncated series.

## 4. Flaw loop (v1 -> v2 with evidence)

v1 engine flaws found and fixed during this phase (items 1-4 evidenced in the
pre-repair generation, quarantined verbatim; fixes verified by the final full-data
re-run: 0 error cells across 2,321 screen cells):
1. **No default exit when tp=0 and no trail** — every trade exited at stop
   (evidence: cells BTCUSDT 1h WR=0.000 across 10 scenarios). Fix: registry
   tp_r (2.0R default) applied as take-profit + 400-bar time-stop barrier.
2. **osc_fade/rsi_extreme TP assigned full series to masked slot** (ValueError,
   22+ cells errored). Fix: masked assignment. Re-run: 0 error cells remain.
3. **kama window shape off-by-one** (broadcast error, KS-KAMA-ER). Fixed.
4. **array truth-value in indicator lookup (`ind.get(..) or ..`)** — 253 error
   cells across atr_trail_trend/vpa/osc families. Fix: explicit None checks.
5. **duplicate hypotheses**: SITR-dull-market-breakout and TY-04 map to the
   identical primitive+params in the registry (identical screen pools this run)
   — recorded as ONE hypothesis under two anchors; never double-counted as
   independent evidence.
6. **cost model is ASSUMED** (session-weighted spread/commission/slippage,
   rollover swap, crypto funding 0.01%/8h) — 2C-C4 replaces with broker
   calibration; any future survivor must re-pass under real costs before live use.

## 5. FINAL exact rules

**Honest zero.** Zero scenarios passed the stage-1 screen (prune bar: pooled
cost-adjusted expectancy_R>0 AND n>=100 AND >=3/4 quarters exp_R>0), so the
unchanged §B6 promotion bar (WR>=55%, PF>=1.5, DD<=15% costs incl, >=200
occurrences, >=2 symbols AND >=2 regimes) was never reached this round.
There are NO promoted entry rules to wire; the strategy-library promoted set
remains EMPTY and test_validated.py asserts promoted-only behavior on an empty
set. Nothing was lowered to manufacture a promotion. No final entry/exit/sizing
rules are issued this phase.

## 6. Global lessons (learned doctrine -> evidence)

1. **Costs dominate tight-stop scalping.** Brooks/Volman-style bar-extreme stops
   produce risk per trade ~0.1-0.4% of price; with realistic round-trip costs
   (15-28bps FX/CFD-assumed, ~15.5-28bps crypto incl taker+slippage) the
   cost-adjusted expectancy turned negative for every tight-stop family in the
   screen — consistent with the learned doctrine that costs are the first
   filter (volman_fpas, harris_te route, bailey DSR gate).
2. **Full repaired data killed every screen survivor.** The four families that
   survived the pre-repair screen on truncated crypto series (SITR/TY-04/LIE/OP
   vol-gated breakouts) all have pooled cost-adjusted expectancy <= 0 on the full
   24-month series — exactly the failure mode the learned doctrine warns about
   (bailey expected-max / taleb cohort screen: edges that vanish on fuller data
   were overfit to the sample). Retired at the SCREEN stage, never promoted.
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
- Stage-2 matrix / perturbation battery / Monte-Carlo paths ran on ZERO scenarios
  this round (no survivors); the harness is wired and proven on the quarantined
  pre-repair generation and will exercise on any future survivor set.


---

## 2B-EXT (v9 F5) — intel-gated re-run, 2026-12-11

- Trigger: owner v9 (PHASE 2D-INTEL+). Intel gates ACTIVE for the first time:
  r2 variants `__FGATE` (crypto: measured Binance funding p90-contra) and
  `__CGATE` (FX/metals: COT TFF leveraged-money z-align; metals = disagg
  money-manager; release lag +4d anti-lookahead). 422 variants, 2,321 stage-1
  cells, 3,853,075 additional REAL replay trades; cumulative 8,125,655 (MC
  paths 10,000 — separate counter, never summed).
- Flaw loop v2 -> v3 (evidence cells from this run):
  1. Stage-1 screen cells remain the weak link: 20 CGATE scenarios passed the
     screen (FX/metals trend-breakout family) but ALL failed the full matrix
     (WR 0.255-0.381, PF 0.819-0.948, DD 57.8-99.8%). Fix verified: the
     UNCHANGED stage-2 bar caught every screen survivor — screen cannot
     promote, only propose (v3 rule: screen survivors are CANDIDATES-BY-
     SCREEN only, never registry entries).
  2. Funding gate (crypto): 0 survivors with measured costs applied — assumed
     0.01%/8h funding was NOT the blocker; the edge itself is absent at this
     cost level. Keep measured-funding cost model as default for all future
     crypto replays (artifact: cost_model_measured.json, n=2400 per symbol).
  3. COT z-align gate increases stage-1 passage (20/422 vs 0/451 ungated) but
     NOT final quality: gating selects the same trend-breakout family that
     dies on sub-period stability. COT gates stay wired for LIVE G11 evidence
     (real-time context), not as a standalone edge source.
  4. histdata 2026 in-progress year is not published for download (get.php 0B
     on 2 passes); coverage = 2024+2025 (24mo complete). No fabrication.
- Verdict: promotion bar UNCHANGED and still **honest zero** —
  StrategyAfterPassedBackTest.md PASS SET = 0 (enforced by
  tests/test_validated.py + strategy-library/validated.py loader).
- Money/risk policy verdicts (unchanged from 2B, reaffirmed at 8.1M replays):
  paper ON / live OFF, per-order typed approval, leverage cap 10x, DD ladder,
  3/7 limits, kill-switch armed, small-caps research-only with liquidity gate.

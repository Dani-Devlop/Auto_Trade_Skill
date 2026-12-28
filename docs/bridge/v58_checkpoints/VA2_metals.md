# VA2 BACKTEST METALS (4)

Generated: 2026-12-28T20:17:10Z (sandbox cycle-1). Phase 5G-FULL (v58), rule R214.
Prereg sha16 `b40e89be225fc2f3` (committed BEFORE run, R13); gates VERBATIM frozen tuple
`(n>=50, pf>=1.5, dd<=15, cost2x_pf>=1.5, cost2x_expR>0, p_t<=0.05, BH 0.05, seed 1234)`
identity-asserted in runner. Engine: corrected_bias_rows (engine-exact replay,
self-parity asserted per scenario); tf d1; completed-bar trim at run-date 00:00Z (R220).
filt==base: VA has NO predicate filter, so filt_pf_vs_base and shuffle-vs-filt are
computed mechanically but non-discriminative (prereg N/A scope, NOT a relaxation).
intel_gate=none (COT/funding fail-open disclosure — prereg).

## Verdict counts (artifact counts block)

- cells declared N=888 (12 families x 74 symbols, mechanical order V58VA-0001..0888)
- evaluated: 876 | ERROR (DATA_SHORT/load): 12
- frozen-tuple gate-passers (pre-BH): 61 | BH-FDR survivors: 27 | FAIL_BH: 34
- bind_candidates (pooled promotion bar): **0** => HONEST ZERO at family level

## Disclosures (verbatim from artifact)

- filt==base (NO predicate filter in VA): filt_pf_vs_base + shuffle-vs-filt computed mechanically but non-discriminative (prereg N/A scope, NOT relaxation)
- intel_gate=none (prereg disclosure: COT/funding fail-open for new symbols)
- completed-bar trim at run-date 00:00Z UTC (R220)
- class-default cost entries for new symbols (prereg cost_policy, ASSUMED-TYPICAL disclosed)
- d1 replay semantics UNVALIDATED: registry_v10 contains ZERO d1 scenarios (battery tfs m15/m30/h1/h4 only); replay_fast fills intrabar stops at stop price WITHOUT gap adjustment => d1 holds across weekend gaps UNDERSTATE losses (long bias in uptrends); cell-level BH survivors are ENGINE-UNVALIDATED findings, NOT staged and NOT bound; a gap-adjusted d1 replay prereg is required before any d1 finding is trusted
- DATA_SHORT symbols (series <300 bars or load failure => cells ERROR, disclosed verbatim): MATICUSDT (12 cells, 254 rows 2024-01-01->2024-09-10, Binance renamed MATIC->POL; prereg POLUSDT fallback did NOT trigger because fetch guard was 50 rows vs battery 300-row floor — fetch-logic shortfall disclosed)
- committed cost-model gap completed mechanically: legacy US30 (and GER40) per_symbol entries lacked swap_night_frac (battery never ran them on d1); class-median conservative setdefault applied per CostEngine instance, committed file untouched (disclosed)
- binding action for PASS families: staged INERT + FORWARD-ONLY shadow (rc=7, no orders; demo/live owner-gated)
- counters namespace untouched: hist 8,125,655 never_summed

## Class result table

| symbol | source | rows | span | verdicts |
|---|---|---|---|---|
| XAGUSD | committed battery series | - | committed | FAIL x12 |
| XAUUSD | committed battery series | - | committed | FAIL x12 |
| XPDUSD | yahoo_chart_v8 | 751 | 2024-01-02..2026-12-28 | BH_SURVIVOR x1, FAIL x11 |
| XPTUSD | yahoo_chart_v8 | 752 | 2024-01-02..2026-12-28 | FAIL x12 |

verdict totals: BH_SURVIVOR=1, FAIL=47

### BH survivors in this class (ENGINE-UNVALIDATED — see d1 gap disclosure; NOT staged, NOT bound)

| family | symbol | n | wr | pf | dd% | cost2x pf | cost2x expR | p_t |
|---|---|---|---|---|---|---|---|---|
| nr_breakout__p0__R3__short | XPDUSD | 84 | 0.4524 | 2.4994 | 1.91 | 2.4421 | 0.7735 | 1.05e-04 |


## First-fail legs histogram (this class)

filt.n<50=44, filt.pf<1.5=3, (pre-BH pass)=1

## Honest summary

- 4 symbols, 48 cells declared for this class; evaluated cells scored against the
  frozen tuple; dominant fail leg: occurrence floor (filt.n<50) on d1 horizons —
  occurrence counts are structurally thin at daily bars (KEEP BAR, not lowered).
- All family-level pooled promotion-bar checks FAIL for this class (see VA4).
- Cell-level BH survivors, if any, are ENGINE-UNVALIDATED (d1 replay gap-fill
  semantics; registry has zero d1 scenarios) — disclosed, NOT staged, NOT bound.
- No orders; counters untouched (hist 8,125,655 never_summed); rc=7 LOCKED.

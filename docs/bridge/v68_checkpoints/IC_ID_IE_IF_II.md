# v68 IC/ID/IE/IF/II — REPAIR LADDER + KNOWLEDGE + ENTRY-QUALITY + GRID + WF (cycle-1)

**PHASE 8A (v68) missions IC0-IC2, ID0-ID1, IE0-IE1, IF0-IF1, II0 — 2026-12-30.**

## IC0/IC1/IC2 — REPAIR-FIRST LADDER COMPLETE (R242)

`scripts/v68_repair_ladder.py` (engine-exact path vb -> vg.run_rows -> g1.pool_metrics;
completed-bar R220; cost-aware vb.CostEngine; NO lookahead):
- 102 REPAIRABLE cells selected by proximity-to-bar (v57.3 WA FAIL results ranked
  exp_R/pf, n_test>=30) + forced: thin AK-005 XAUUSD + BH-failed TRACKAS-017 EURUSD
- **763 attempts ALL logged** (data/universe/repair_ledger_v68.jsonl, R242 log-all)
- **50 promoted REPAIRED** (carried bar wr>0.55 pf>=1.5 dd<=15 n>=30 — NO bar
  lowering — plus stability rung exp_R>0 on BOTH time halves; full purged WF
  re-check delegated to II0)
  - headline: TRACKAK-005 XAUUSD (thin n15) repaired via param_lo
    trend_ema 25->17.5: n=91 wr=0.7802 pf=6.8498 exp_R=4.1133 dd=3.6%
  - dominant rungs: bias_d1 (35), param_lo (8), exit_x2 (5), regime (1), session (1)
- **36 IRREPARABLE** ONLY after full ladder exhaustion (reason logged verbatim;
  cells NOT deleted — R242/R243)
- 16 skipped series_missing (crypto M1 stores absent in sandbox clone — disclosed)

## ID0/ID1 — KNOWLEDGE LIBRARY (R245)

`scripts/v68_knowledge_library.py`:
- **count discrepancy disclosed verbatim**: directive says "45 books/papers";
  committed evidence is **42 anchors** (Learned4BookBeforeBackTest.md, sha-verified)
  + 20 curriculum + 22 agent_derived = **84 knowledge sources**. Unreconciled
  (owner may reconcile). Library built over committed evidence only.
- **41 rule templates across 5 styles** (tec/ict/pa/wyckoff/vol — ICT/SMC:
  OB-retest, FVG-retrace, liquidity-sweep-reclaim, impulse-pullback, BOS,
  second-entry, failure-fade; Wyckoff: balance-break, extreme-fade, climax-fade,
  value-zone, overnight-split; volume: VPA climax/no-supply, low-vol breakout,
  vol-regime; price-action: inside-bar, shadow-tail, belt-hold, open-drive,
  spike-channel, wedge, NR-breakout, double-extreme, S/R-hold, perfect-order,
  round-number; technical: MA-pullback/cross/50-200, supertrend, KAMA, Donchian,
  squeeze, osc-fade, stoch, triple-screen, z-score MR, EWMAC, TSMOM)
- every template maps to an EXISTING engine-exact primitive (56 in
  p2b_primitives) — R233 lineage; nothing invented that the engine cannot run
- **828 NEW candidates** (template x param x tf x session x regime x symbol),
  **prereg-FIRST**: docs/preregistration/v68_knowledge_mining_prereg.json +
  sha16 ede0ca68a4be6ff9 pinned BEFORE any backtest (R221/R224); candidate
  count fixed before the grid

## IE0/IE1 — ENTRY-QUALITY GATES (R246 score-not-kill)

`scripts/entry_quality_v68.py`:
- confluence score [0,1]: trend_align .25 / entry_zone .20 / regime_match .15 /
  session_q .15 / d1_bias .15 / vol_state .10 (weights sum 1.0, pinned)
- engine-aligned: ema50/adx14/atr from vb.indicators; ATR percentile via
  prim.pct_rank(atr,250) — PAST window only (no-lookahead, engine semantics);
  SESSION_HOURS mirror pinned against v10_battery.session_mask
- **LIVE strict >=0.65 ; DEMO relaxed >=0.45**; gate fail-closed on unknown mode;
  thresholds are RANKING gates, never universe-killers (ungated metrics stay
  in every ledger)

## IF0/IF1 — MASSIVE GRID (background batch, checkpointed)

`scripts/v68_grid.py` (prereg sha asserted at load; budget-capped, disclosed):
- 828 knowledge candidates: **756 evaluated / 72 series-missing (disclosed) /
  7 bar-pass at single-sample full-history** (tec 5, pa 2, ict 0, wyckoff 0,
  vol 0 — honest style breakdown; zero-fabrication: bar-pass alone does NOT
  promote, flagged bar_pass_single_sample)
- entry-quality confluence rung on top-24 cells (demo/live thresholds): live
  strict cuts n hard (e.g. donchian-d1 XAGUSD 41->2; tscocktail 153->57) with
  mixed exp_R — logged per cell; ungated metrics preserved (score-not-kill)

## II0 — WALK-FORWARD + STATS (honest zero discipline)

`scripts/v68_wf_run.py` (prereg e97ff74e0c9c7ea2 pinned BEFORE run; WF machinery
v57.3 verbatim: wf_folds train40/test20/step20/max8/embargo24, fold_eval purge
by entry-ts, sharpe_pt, pvalue_t):
- 50 repaired cells walked forward: **1 gate passer** = TRACKAK-005 XAUUSD
  param_lo — **THIN (n_test=20 < 30) => cannot promote to live candidacy**
  (R124 FIRST-CONFIRM; LIVE-PASS remains 0)
- BH-FDR alpha 0.05 across the full evaluated grid (wa23 method verbatim): the
  thin passer is the sole BH survivor
- **CSCV PBO 0.5625** (S=16, seed 20261230, fold mean-R matrix) — HIGH
  overfitting probability at grid level, disclosed as a warning that 49/50
  repaired cells did NOT survive OOS
- **DSR = normal approximation** (skew/kurt not estimable from R-rows) —
  disclosed limitation; survivor DSR 0.9531
- 392,070 bar_tests achieved (declared vs achieved disclosed, budget cap 40min)

## Ledger state after fold (R243)

REPAIRED 53 (3 WA BH non-thin + 50 ladder) / REPAIRABLE 13,757 (incl. 756
knowledge cells added with metrics) / IRREPARABLE 36 / NEW 20 / LIVE-PASS 0 /
**total 13,866** — nothing deleted.

## Pins

tests/test_v68_universe_ledger.py (updated composition pins) +
tests/test_v68_wf_run.py (3 pins incl. prereg-before-run + thin-disclosure +
PBO/DSR disclosures) — all pass; suite-wide 918/0 in IK0.

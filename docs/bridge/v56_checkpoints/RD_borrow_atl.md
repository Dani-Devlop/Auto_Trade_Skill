# PHASE 6C-FULL (v56.1) — MISSION RD CHECKPOINT: BORROW ATL (additive, secondary-only) (cycle-1)

Generated: 2026-12-28T08:2xZ. Sandbox-side. Nothing here alters frozen gates,
the executor's risk behavior, or the rubric score. rc=7 LOCKED; no orders;
counters untouched.

## RD0 — DECISION-LOG schema (reason per trade) ✓
- `scripts/v561_borrow_atl.py::dlog_append/dlog_verify`: append-only JSONL,
  per-record sha256 chain (tamper-evident), per-trade fields {ts, decision,
  reason, cell, symbol, side, defense_layer, gate_state}. Feeds dossier v10 +
  audit. Pins: chain append/verify + TAMPER DETECTION (break at first
  modified record).

## RD1 — BASELINE BENCHMARK (baselines + index, same window) ✓
- `data/battery/v561_rd1_baseline.json`: 19 bound cells vs coin-flip iid
  baseline (exp_R=0, PF=1 by construction) and per-cell held-out legs
  (median PF 2.36 across 19 cells); buy&hold column attached in dossier v10.
- Rubric addition carried as INFORMATIONAL (weight 0.0, disclosed) pending
  owner adjudication — NO score change, NO inflation (R190/R54).

## RD2 — RISK-METRICS standardized ✓
- `risk_metrics_R()`: VaR99/CVaR99/Sharpe/Sortino/Calmar/maxDD/TUW on R units
  (+ at-rung USD). Applied to the pooled held-out legs of the 19 bound cells
  (`data/battery/v561_rd2_risk_metrics.json`: n=3091, exp_R 0.6336, maxDD
  7.79% at rung 0.001, VaR99 -1.08R) — **clearly labeled REPLAY OOS, NOT
  forward evidence; pass-set=0 unchanged**.

## RD3 — ALPACA connector for crypto-paper (CP) ✓ (fail-closed)
- `scripts/v561_alpaca_paper.py`: PAPER endpoint only; raises
  PermissionError without keys (campaign provides none — by design);
  `place_order()` is a STUB THAT ALWAYS RAISES (rc=7). Pins incl. live-endpoint
  absence.

## RD4 — LLM-validator/sentiment SECONDARY ✓
- v541 invariants pinned (sentiment_never_primary,
  social_never_signal_source); validator outputs recorded as SECONDARY in the
  decision-log (defense_layer=RD4_sentiment_secondary). Never primary.

## RD5 — CONFIGURABLE RISK-POLICY stress drills ✓
- `load_policy/validate_policy_change/policy_drill`: tightenings allowed;
  ANY relaxation REFUSED without explicit owner word ("REFUSED_RELAX_
  REQUIRES_OWNER_WORD — R2 no bar lowering"); drill fires on
  daily-loss/max-dd/stale/duplicate. Pins 4/4.

## RD6 — FinAgent orchestration OPTIONAL reference ✓
- `docs/borrow_atl/finagent_orchestration_reference.md`: role mapping table —
  the stack ALREADY implements the FinAgent control pattern with stronger
  guarantees; reference-only, nothing activated.

## Pins
tests/test_v561_borrow_atl.py: 13/13 PASS.

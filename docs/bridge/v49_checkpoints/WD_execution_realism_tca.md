# WD EXECUTION REALISM + TCA — v49.1 cycle-1 (owner words: EXECUTION REALISM, TCA)

## WD1 COST CALIBRATION (REAL demo evidence, 1,283 SYMBOLINFO snapshots)
- Per-symbol p50/p90/max spread price-units + bridge RTT p50/p90/p99 committed in
  data/forward/reports/v49_wd_execution_realism.json (XAUUSD p50 0.15 = 15 pts,
  XAGUSD 0.006, FX 3e-5..8e-3; latency p99 max 192.4ms).
- commission/swap/partial-fill: NOT OBSERVABLE (rc=7 LOCKED — no real orders;
  commission bands carried from cost_model_broker.json v25; swap fields not
  collected by SA3 poller — structural disclosure; partial fills not modeled) —
  all three disclosed verbatim, nothing silently assumed.

## WD2 MARKET IMPACT — MODEL-BOUND-EXCLUDED
- Metals/FX volume + OBI ABSENT (R45 scope fact): size-dependent impact is
  UNCALIBRATABLE. Model FORM documented (sqrt-in-notional) but NOT applied to
  any P&L/counter; impact engine LOCKED until volume/OBI data exists.

## WD3 SHADOW COST DRAG (calibrated, counterfactual vs mid-fill)
- Engine ALREADY fills at bid/ask crossings + slip = max(0.25*spread, 1bp*mid):
  the calibrated cost IS embedded in shadow P&L. Counterfactual quantifies the
  embedded drag: per real-quote trade cost = p50 spread x point per side;
  median cost bps/side computed in the artifact (10 real-quote closed trades;
  approximation at 5-min snapshot cadence DISCLOSED).

## WD4 LATENCY BUDGET (tick-to-fill)
- Observed bridge RTT: p99 max 192.4ms across the polled universe.
- PROPOSED LIVE BOUNDS (LOCKED until CONNECT LIVE, R137): SYMBOLINFO RTT p99
  <= 500ms; signal-to-order RTT p99 <= 250ms; breach => order REFUSED
  (fail-closed) + alert. Bounds fire only via R137 drills at rung2+.

## WD5 PARTIAL-FILL/REJECT TESTS
- tests/test_v49_wd_execution.py (6 pins): artifact disclosures; real-demo
  evidence coverage; latency bounds LOCKED + observed-within; engine fill-model
  pins (cross+slip, next-bar entry, SL-first conservative, MODEL_DEFAULT labels,
  NO_FILL_DATA fail-closed skip); NO partial-fill path (full-fill semantics).

## WD6 TCA (implementation shortfall + slippage attribution)
- Per-trade spread_cost_rel_entry (bps) for closed shadow trades committed;
  attribution = SPREAD-DOMINATED (engine crosses bid/ask); latency cost ~0 IN
  SIMULATION (same-M1 fill — simulation limitation DISCLOSED; live attribution
  requires CONNECT LIVE data). P&L honesty carried: NEGATIVE expectancy (R52).

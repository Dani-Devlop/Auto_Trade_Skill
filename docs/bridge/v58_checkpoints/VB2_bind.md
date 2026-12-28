# VB2 BIND ALL SURVIVORS (R215) — staged INERT, forward-only

Generated: cycle-1 sandbox. Staging spec: `data/preregistration/trackvb_cells_v58.json`
(sha16 `bf7b118ac852d7cd`), 5 survivors registered.

## Binding action (mechanical, per prereg staging clause + v56.1 RE precedent)

- All 5 BH survivors staged **INERT** with **FORWARD-ONLY** shadow registration:
  they accrue forward evidence ONLY from the day of staging; NO historical trades
  count toward any future first-confirm n>=30 (hist 8,125,655 never summed, R-carry).
- Executor impact: **NONE** — no executor spec patch shipped, no allocation change,
  counters untouched (monotonic trivially), kill-switch unchanged and armed,
  parity miner==executor holds trivially (zero executor rows for Track VB).
- The cells remain device-computable candidates (F-series predicates read h1/h4/d1
  OHLC + ema/atr/rsi/bollinger/adx indicators ONLY — R45 volume-free), so a future
  device-side bind after first-confirm is possible WITHOUT new data dependencies.
- Promotion path (unchanged, owner-gated): device-side bind -> forward accrual ->
  first-confirm n>=30 + all gates (expectancy>0, PF>1.5, DD<15, wr>0.5) ->
  portfolio unlock (p_ruin<0.05) -> dossier + PROPOSE -> owner word. Nothing here
  is auto-promoted (R25/R207).

## Composition / counters

- composition UNCHANGED (INERT staging is not an executor bind);
- counters EXACT: fwd paper n=9 / demo 0 / hist 8,125,655 never_summed; pass-set=0;
  rc=7 LOCKED; no orders; no scheduled tasks (R97).

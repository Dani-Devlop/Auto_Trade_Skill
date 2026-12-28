# VC3 A PRESTAGED-REJECT — armed verbatim, never pre-applied

Generated: 2026-12-28T20:23:51Z (cycle-1). Inputs: device-pulled near-cell snapshot
(device_pull/v47c_near_etas.json — LAST COHERENT state, 2026-12-24, pre-MT5-exit),
origin device-pushed data/forward/cells_v14.jsonl (last device write 2026-12-28T19:12Z),
counters.json (generated 2026-12-28T20:17:57Z), device gate_loop hourly log (fetched 2026-12-28T20:23:51Z).
R251: signals arrive at market pace; code cannot accelerate; ETAs are honest
lower bounds and slip day-for-day while accrual is paused.

Armed rule (carried verbatim from prior cycles): the A-class prestaged
auto-REJECT fires ONLY at a LIVE n>=30 checkpoint. It evaluates the cell's
recorded gate set (expectancy>0, PF>1.5, DD<15%, wr>0.5) at that moment and, if
failing, emits the rejection VERBATIM into the gate actions log; it is never
pre-applied, never re-pressed without a new prereg, and never used to lower any
bar (R50/R113/R124 carried).

Device evidence this cycle: gate_actions.log ticks 17:55/18:55/19:55Z 2026-12-28
all report "no gate crossed (honest no-op): A_reject_candidates=0" — the reject
is armed and correctly idle (no cell at n>=30).

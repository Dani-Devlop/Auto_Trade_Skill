# VC0 GATE ACCEL MAX (R216) — prioritization + measured uplift

Generated: 2026-12-28T20:23:51Z (cycle-1). Inputs: device-pulled near-cell snapshot
(device_pull/v47c_near_etas.json — LAST COHERENT state, 2026-12-24, pre-MT5-exit),
origin device-pushed data/forward/cells_v14.jsonl (last device write 2026-12-28T19:12Z),
counters.json (generated 2026-12-28T20:17:57Z), device gate_loop hourly log (fetched 2026-12-28T20:23:51Z).
R251: signals arrive at market pace; code cannot accelerate; ETAs are honest
lower bounds and slip day-for-day while accrual is paused.

## Prioritization (near-cells first)

1. **K-002 / TRACKK-002-ML-XAUUSD** dist 15 @ 2.14/d — closest active track cell
2. **V10-017853** dist 9 @ 1.43/d — smallest absolute distance (A-class)
3. V10-022775 dist 11 @ 2.57/d; V10-019311 dist 16; V10-019282 dist 19; H34-001 dist 21
4. Track VB INERT cells (5) — READY for device-side staging the moment the device
   binds them; zero allocation until then (owner-gated).

## Measured uplift (verbatim)

- new binds this cycle: VA=0, VB=5 INERT (no executor rows) => **uplift 0.00/day**
- combined near-cell measured rate 15.14/day (market-paced, unchanged)
- crypto 24/7 collector T3: LIVE (AAVEUSDT/PEPEUSDT/UNIUSDT admitted; 133.4s cycle)
- multi-symbol executor allocation: unchanged (composition untouched)

## Device-plane constraint (disclosed)

MT5/wine EXITED 2026-12-28 18:28 device-local; near-cell counters read 0 in
post-crash gate ticks (17:55Z tick last coherent: H34_n=9) => accrual PAUSED.
Accel has no lever while the bridge is down; VNC attach remains owner-side action
per runbook. Counters untouched; no orders; rc=7 LOCKED.

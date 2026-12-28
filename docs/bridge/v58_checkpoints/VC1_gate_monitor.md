# VC1 GATE-MONITOR HOURLY REFRESH — distances + ETAs

Generated: 2026-12-28T20:23:51Z (cycle-1). Inputs: device-pulled near-cell snapshot
(device_pull/v47c_near_etas.json — LAST COHERENT state, 2026-12-24, pre-MT5-exit),
origin device-pushed data/forward/cells_v14.jsonl (last device write 2026-12-28T19:12Z),
counters.json (generated 2026-12-28T20:17:57Z), device gate_loop hourly log (fetched 2026-12-28T20:23:51Z).
R251: signals arrive at market pace; code cannot accelerate; ETAs are honest
lower bounds and slip day-for-day while accrual is paused.

## Hourly cadence evidence

- device gate_loop (supervisor RUNNING) ticks hourly: 17:55:55Z, 18:55:55Z,
  19:55:56Z on 2026-12-28 — "no gate crossed (honest no-op)" each tick.
- sandbox-side refresh this cycle: once (cycle-1); hourly continuation is the
  device gate_loop's job (R97: no scheduled tasks created by the campaign).

## Per-cell monitor table (n / dist-to-30 / ETA at realized rate)

| cell | n | dist30 | rate/day | eta_hours | eta_date | last_trade |
|---|---|---|---|---|---|---|
| V10-017853 | 21 | 9 | 1.43 | 151.2 h | 2026-12-31 | 2026-12-23T13:30Z |
| V10-022775 | 19 | 11 | 2.57 | 102.7 h | 2026-12-29 | 2026-12-21T20:45Z |
| TRACKK-002-ML-XAUUSD | 15 | 15 | 2.14 | 168.0 h | 2026-12-31 | 2026-12-24T03:45Z |
| V10-019311 | 14 | 16 | 1.71 | 224.0 h | 2027-01-03 | 2026-12-22T08:30Z |
| V10-022785 | 14 | 16 | 2.00 | 192.0 h | 2027-01-01 | 2026-12-22T14:00Z |
| V10-019282 | 11 | 19 | 1.57 | 290.3 h | 2027-01-05 | 2026-12-22T16:00Z |
| V10-022791 | 10 | 20 | 1.29 | 373.3 h | 2027-01-09 | 2026-12-22T14:00Z |
| TRACKH34-001-REGDIV-XAGUSD | 9 | 21 | 1.29 | 391.9 h | 2027-01-10 | 2026-12-23T14:15Z |
| V10-024378 | 8 | 22 | 1.14 | 461.9 h | 2027-01-13 | 2026-12-24T03:00Z |

- cells at n>=30: **0** (NO FIRE)
- accrual paused since MT5 exit 2026-12-28 18:28 device-local; ETAs frozen and
  slip day-for-day until recovery; no TG progress alert fired (no progress).
- counters namespace: forward paper n=9 / demo 0 / hist 8,125,655 never_summed=True.

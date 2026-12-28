# VB3 ACCRUAL-MAX (R167/R216) — measured signals/day uplift, verbatim log

Generated: cycle-1 sandbox. Measurement basis: device-pulled near-cell accrual
snapshot (`device_pull/v47c_near_etas.json`, 2026-12-24 device state) + collector
heartbeat (T3 admissions) + this cycle's bind outcome.

## Measured rates (verbatim from snapshot)

| cell | n | dist30 | measured rate/day (7d) | eta |
|---|---|---|---|---|
| TRACKH34-001-REGDIV-XAGUSD | 9 | 21 | 1.286 | 2027-01-10 |
| TRACKK-002-ML-XAUUSD | 15 | 15 | 2.143 | 2026-12-31 |
| V10-017853 | 21 | 9 | 1.429 | 2026-12-31 |
| V10-019282 | 11 | 19 | 1.571 | 2027-01-05 |
| V10-019311 | 14 | 16 | 1.714 | 2027-01-03 |
| V10-022775 | 19 | 11 | 2.571 | (in file) |
| (+ 3 more near cells in file) | | | | |

- combined measured rate across the 9 tracked near cells: **15.14 trades/day**
  (7d windows; device-side measurement, market-paced — R251: code cannot
  accelerate signal arrival).
- collector T3 multi-symbol crypto 24/7 path: LIVE (T3 admitted AAVEUSDT,
  PEPEUSDT, UNIUSDT per device heartbeat; 133.4s cycle).

## Uplift computation (honest)

- New binds THIS cycle: VA=0, VB=5 INERT-staged (zero executor allocation until
  device-side bind + first-confirm) => **measured uplift from new binds: 0.00
  signals/day** (disclosed verbatim — allocation cannot be fabricated).
- Gate-accel maximum therefore implemented as: (a) near-cell-first monitor
  prioritization (K-002/V10-017853 at dist 9-15 are the closest to n=30),
  (b) multi-symbol 24/7 crypto collector already at maximum admitted set,
  (c) the 5 Track VB INERT cells are READY for device-side staging the moment
  the device binds them (would add their market-paced signal rates then).
- Honest ETA note: at current device-paced rates, K-002 (dist 15 @ 2.14/d) and
  V10-017853 (dist 9 @ 1.43/d) reach n=30 around 2026-12-31..2027-01-08 IF device
  accrual resumes; day-for-day slip while device accrues at lower rate.
- counters untouched; no orders; rc=7 LOCKED.

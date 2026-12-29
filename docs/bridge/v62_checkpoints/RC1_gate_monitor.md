# v62 RC1 — GATE MONITOR (per-ACTIVE-cell n + ETA) — hourly-cadence refresh, 2026-12-29 cycle

Canonical monitor re-run state-side (scripts/v313l_gate_monitor.py --resume 2026-12-29) over FRESH origin truth (counters.json 14:3xZ + cells latest snapshots): **NO FIRE — 0 counted cells at n>=30.**

| counted cell | n | dist | rate | ETA (device-active days) | status |
|---|---|---|---|---|---|
| V10-017853 (Track A, XAUUSD m15) | 12 | 18 | 0.71/d | ~2027-01-23 | PRESTAGED-REJECT armed (R50 live-cross-only) |
| TRACKF-002-PEF-AUDJPY | 4 | 26 | 0.33/d | ~2027-03-18 | accrue |
| TRACKF-003-PEF-CHFJPY | 5 | 25 | 0.41/d | ~2027-02-28 | accrue |
| TRACKK-002-ML-XAUUSD | 5 | 25 | 0.42/d | ~2027-02-25 | accrue |
| V10-017850 / V10-017900 / V10-002209 / V10-005713 / V10-016567 / TRACKF-001/004/005 | 0 | 30 | 0.00/d | n/a (rate 0) | accrue when signals |

- Artifact refreshed: data/forward/reports/v313l_gate_distances.json (committed with this doc; device pusher will supersede with device-side writes once accrual resumes — both are the same canonical monitor).
- Retired cells EXCLUDED from the counted set (Track B RETIRED 2026-12-18 frozen n=35; retirement registry authoritative).
- ETA honesty: rates are WINDOW-BOUNDED on active-namespace data; 2026-12-29 contributed 0 forward trades (RC0) so all ETAs carry a day-for-day slip for any further dark/stale day. The ETAs are lower bounds, never promises.
- TG progress notification sent at cycle start and at RA/RB milestone (canonical path); hourly-cadence monitoring continues via the device gate_loop child (carried RUNNING 12:47Z v60 probe; live re-verify PENDING_DEVICE).

**RC1 verdict: NO FIRE; A n=12 dist=18; monitor artifacts refreshed and committed.**

# AC0 — GATE MONITOR (hourly, distance + ETA)
- Status: DONE (LIVE on device)
- v543_gate_loop.sh supervised RUNNING (hourly; process loop, NOT cron — R97).
- First device run VERBATIM (2026-12-28T18:10Z):
  "3L IC4 GATE DISTANCES (device dark 0.1h; last data 2026-12-28T18:05:59Z)
   V10-017850 n=0 dist=30 rate=0.00/d eta=n/a(rate0)
   V10-017853 n=12 dist=18 rate=0.75/d eta=2027-01-21 [PRESTAGED-REJECT armed]
   V10-017900 n=0 dist=30 rate=0.00/d eta=n/a(rate0)
   ... TRACKK-002-ML-XAUUSD n=0 dist=30 ...
   R50: fire-on-live-cross only; no verdicts pre-applied; no orders"
- Honest transient: n values recomputed from mid-backfill bars (collector restoring 4.07-day outage gap); the v55-carried first-confirm state (K-002 n=17 dist13, H34 n=9 dist21, 0 active@30) predates the outage; the device recompute is authoritative once backfill completes; monitor recomputes hourly.
- Writes data/forward/reports/v313l_gate_distances.json each cycle (pushed by pusher).

# WA5 BIND DEPLOY — Track VWA device activation evidence (v57.3 cycle-1)

Owner words: BIND PASSERS (WA5) + ALL BINDS (carry). Pattern = ZB0/ZC2 (R158
accrual-ONLY; lesson-26 mechanical bind; promotion forward-gated R142/R145).

## Deploy evidence chain (verbatim)

1. Staging commit `d302de0` — Track VWA spec
   `data/preregistration/trackvwa_cells_v573.json` sha16 `adbae4e31d7deff7`;
   executor registration composition 394→398; production pin R159 394→398;
   12 test pins MOVED; NEW tests 11 pins. FULL pytest **873 passed / 0 failed**;
   production 31/31 + 21/21.
2. Deploy commit `8735f4a` — WA namespace fix (parity-restoring; run
   byte-identical; AMEND-1 disclosed) + checkpoint battery. Pushed.
3. Device pull: /root/ats == `8735f4a216e6`; `supervisorctl restart pipeline`
   → RUNNING.
4. **First post-patch cycle OBSERVED VERBATIM: executor.log
   2026-12-28T23:26:52Z "v14 executor: 398 scenarios (A 3 / B 0 / E 5 / F 5 /
   G 2 / K 1 / H34 1 / L2 1 / M 1 / N 1 / P 1 / R 1 / Z 2 / W 37 / V 46 / X 2 /
   AG 3 / Y 59 / AA 10 / AB 1 / AC 25 / AD 2 / AJ 9 / AK 29 / AO 19 / AQ 1 /
   AS 18 / AT 2 / AU 1 / CS 18 / BE1 3 / DA 9 / DB 20 / GC 1 / TZ 10 / TY 13 /
   T 5 / T2 7 / U2 4 / C 16)"** (+ VWA 4 inside the 398 total;
   track_vwa_trades_forward=0 UNBOUND; fwd=9/res=32 unchanged monotonic;
   reconcile OK).
5. Bind PIN commit `aa4a067` — `TRACK_VWA_FORWARD_START_UTC =
   "2026-12-28T23:26:52Z"` (lesson-26; trades counted ONLY from this instant,
   R114; never retroactive); test moved None→pinned with verbatim evidence.
6. Device pull == `aa4a067a`; pipeline restarted; post-pin counters:
   **track_vwa_bound_utc = 2026-12-28T23:26:52Z; track_vwa_trades_forward = 0**
   (FX/metals symbols fail-closed ZERO-ACCRUAL until the 2026 store gap is
   repaired — owner fork, disclosed in the counters note); fwd=9/res=32
   monotonic; never_summed True; reconcile OK: shadow n=47 fwd=9 res=32
   broker_bal=3000.0.

## Honest disclosures

- VWA cells accrue ZERO forward trades until the FX/metals store gap is
  repaired (owner fork) — same fail-closed policy as Track AS FX/metals cells.
- TRACKVWA-004 thin n=15 WF pool flagged in spec + executor note.
- No orders; rc=7 LOCKED; demo/live owner-gated; audit seq 151 appended.

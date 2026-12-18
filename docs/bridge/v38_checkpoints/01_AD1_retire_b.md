# v38 AD1 — RETIRE B POOL (checkpoint 01)

Owner word (v38, received 2026-12-18): **RETIRE B**. No orders (pass-set=0), no bar
lowering, no fabrication. All actions bounded (R8), exact-PID kills (R19), verbatim
disclosures (R4/R12).

## 1. What was patched (exact, verbatim)

Commit `7b211bd` — "v38 AD1 RETIRE B (owner word 2026-12-18) ..." — 2 files,
+30/-14:

1. `scripts/v14_executor.py` — `select_scenarios()`:
   - The Track-B selection block
     (`if trackb.get("status") == "ACTIVE" and trackb.get("candidates"): ... meta["track_b"].append(...)`)
     was REMOVED and replaced with a config-drift alarm. B cells are no longer
     selectable by ANY config state. `meta["track_b"]` key retained (always empty)
     for counters compatibility.
   - `TRACK_C_FAMS`: the two former B DEFAULTS families
     (`squeeze_break__p1__mm__long`, `vol_breakout_lowvol__p0__R3__long`) removed,
     so the C canary fallback CANNOT re-absorb the 14 cells (without this the
     pool would have silently returned as track_c and 53->39 would have failed).
   - New frozen-ledger constants:
     `TRACK_B_RETIRED_UTC = "2026-12-18T08:30:00Z"`,
     `TRACK_B_FROZEN_TRADES_FORWARD = 34` (n=34, WR 23.53%, PF 0.4441, expR
     -0.3948R — v37 AC1 forensic artifact `docs/reports/v37/b_pool_forensic_report.md`,
     engine-exact 1:1 rebuild).
   - Counters writer emits `track_b_retired_utc`, `track_b_frozen_trades_forward`,
     `track_b_frozen_note` every cycle (freeze is self-healing across restarts).
2. `data/preregistration/trackb_registry.json` — `"status": "ACTIVE"` -> `"RETIRED"`
   + `retired_utc` + `retirement_record`. Pre-registered bar / N_confirm /
   candidates text UNTOUCHED (no retroactive pre-reg edit, AD-017).

## 2. Bounded refresh (v38_refresh.py, v37 pattern verbatim)

- Tarball HEAD verified `7b211bd` (30/30 marker checks OK, including all carried
  v34.1/v36/v37 markers + 8 new B-retirement markers).
- Exact-PID discovery + SIGTERM/SIGKILL: pipeline 10354/10360-10364, executor
  10380, collector 10371, selfcheck 10356, alerts 10376. Post-kill remaining:
  none. Respawn check: clean.
- Swap `/root/ats` = v38 HEAD 7b211bd (prev preserved `/root/ats_prev_v38`).
  `/root/forward_state` untouched. Pipeline + selfcheck relaunched.
- REFRESH-COMPLETE 2026-12-18T08:30:27Z.

## 3. Verification (verbatim evidence)

- Executor log, first post-refresh cycles:
  ```
  2026-12-18T08:30:29Z v14 executor: 39 scenarios (A 3 / B 0 / E 5 / F 5 / G 2 / K 2 / H34 1 / L2 1 / M 1 / N 1 / C 18), ...
  2026-12-18T08:31:28Z v14 executor: 39 scenarios (A 3 / B 0 / E 5 / F 5 / G 2 / K 2 / H34 1 / L2 1 / M 1 / N 1 / C 18), ...
  2026-12-18T08:33:28Z v14 executor: 39 scenarios (A 3 / B 0 / E 5 / F 5 / G 2 / K 2 / H34 1 / L2 1 / M 1 / N 1 / C 18), ...
  ```
  Operational retirement bound = **2026-12-18T08:30:29Z** (first post-refresh cycle).
- Counters: `track_b_status=RETIRED`, `track_b_retired_utc=2026-12-18T08:30:00Z`,
  `track_b_frozen_trades_forward=34`, `scenarios_meta.track_b=[]`, TOTAL=39
  (A3/E5/F5/G2/K2/H34 1/L2 1/M1/N1/C18), `research_trades=94` (B contributes 0
  new; the 93->94 delta is non-B accrual), fwd 0, demo 0,
  historical 8,125,655 never summed.
- Selfcheck: executor_rc=0, collector_rc=0, anomalies=[].

## 4. Two-file registry mechanism (disclosure + lesson)

The executor reads `data/preregistration/trackb_registry.json` from the
`--root` STATE root (`/root/forward_state/...`, preserved across refreshes), not
from the repo copy. After the refresh the state copy still said ACTIVE, and the
new code's drift alarm fired verbatim 3x:

```
2026-12-18T08:32:28Z v38 AD1 RETIRE B: trackb_registry status='ACTIVE' still says ACTIVE but Track B selection is REMOVED from code (owner word RETIRE B 2026-12-18) - CONFIG DRIFT, B cells are NOT selected
```

Because B selection is CODE-ENFORCED (not config-enforced), retirement held
throughout (39 scenarios at every cycle). State copy synced to the repo version
at 08:33Z; subsequent cycles clean. Lesson recorded: preserved-state copies of
registry toggles need a sync step in refresh; code enforcement made the stale
copy non-blocking.

## 5. B pool final ledger (frozen)

- Forward n=34 (bound era 2026-12-13 -> 2026-12-18T08:30:29Z), WR 23.53%,
  PF 0.4441, expR -0.3948R, max loss run 10, trough -18.19R.
- Verdict: RETIRE (v37 AC1 forensic: no counterfactual removal lifts pool PF>=1.0,
  best 0.8418; damage concentrated 12-16 UTC / ADX>=25 / CHFJPY m15 / XAG V10-022208).
- The 34 trades REMAIN verbatim in the research ledger with track_b attribution
  (history is not rewritten). C canary pool never counts (unchanged).
- Re-enable requires an explicit owner word.

PASS SET=0. No orders. STOP not yet — cycle continues (AD2..AD11).

---

## CORRECTION (appended 2026-12-18T09:0xZ, v38 AD6 — no history rewrite)

The frozen B count above says n=34 (the v37 AC1 forensic snapshot, 2026-12-17T19:50Z,
battery-engine-exact: WR 23.53% / PF 0.4441 / expR -0.3948R). ONE final B trade
accrued BEFORE the retirement bind (08:30:29Z) and is embedded in the executor's
per-cell aggregates. Verified from cells_v14 last rows over the 14 retired ids
(2026-12-18T08:57Z): **frozen pool = n=35** (V10-022206=7, V10-022208=16,
V10-022223=8, V10-026133=3, V10-026179=1, rest 0; pool totalR -21.84R in the
executor accounting; per-trade R-series NOT stored for B — trades_file null,
disclosed). TRACK_B_FROZEN_TRADES_FORWARD corrected 34 -> 35 (commit in AD6);
registry retirement_record corrected verbatim. Both ledgers retained: forensic
(battery engine, n=34) and executor forward aggregates (n=35) use different cost
accounting and are NOT interchangeable. The earlier AD1 Telegram quoted n=34 —
corrected here and in the AD6 report.

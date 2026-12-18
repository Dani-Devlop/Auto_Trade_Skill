# v41.1 CA1 — ENQUEUE TRACK T (checkpoint)

- Owner word: **ENQUEUE TRACK T** (v41.1, 2026-12-18). Terms: the 12 UNBOUND Track T survivors committed at v40 BA1 (queue `data/preregistration/v40_track_st_queue.json` sha16 `069e7230cf32f34b`; prereg `v40_ba1_prereg.json` sha16 `6f1a1100fe92c601`, committed BEFORE eval).
- Device: **SSH DOWN** (CA0 bounded probe, banner reset Errno 104, ONE attempt — R19) → sandbox-first per R38. Patch ships via GitHub; applied by owner one-liner `sh /root/boot_restore.sh` (now EXTENDED) or on next agent SSH window.

## R45 FORWARD-FEATURE-COMPUTABILITY SCREEN (run BEFORE enqueue — result verbatim)

R45 (this phase's hard rule): "ENQUEUE only gate-passing + forward-feature-computable". Screened all 12 committed queue survivors against the collector universe (`data/forward/v14_universe.json` — the ONLY forward feature source):

| cell | lead | k | verdict | reason (verbatim) |
|---|---|---|---|---|
| TRACKT-001-LLXAU-V10-017853-k24 | XAUUSD | 24 | **ENQUEUED** | yah_XAUUSD_h1 store fetched (GC=F 1h) |
| TRACKT-002-LLSPX-V10-017850-k4 | SPXUSD | 4 | BLOCKED-FEATURE | NO collector mapping for SPXUSD |
| TRACKT-003-LLBTC-V10-017850-k12 | BTCUSDT | 12 | BLOCKED-FEATURE | collector fetches binance m1 ONLY (no h1 store); m1→h1 derivation unverified, not prereg-exact |
| TRACKT-004-LLXAG-V10-017850-k12 | XAGUSD | 12 | **ENQUEUED** | yah_XAGUSD_h1 store fetched (SI=F 1h) |
| TRACKT-005-LLXAG-V10-017850-k24 | XAGUSD | 24 | **ENQUEUED** | yah_XAGUSD_h1 store fetched (SI=F 1h) |
| TRACKT-006-LLEUR-V10-017853-k12 | EURUSD | 12 | BLOCKED-FEATURE | NO collector mapping for EURUSD |
| TRACKT-007-LLEUR-V10-017853-k24 | EURUSD | 24 | BLOCKED-FEATURE | NO collector mapping for EURUSD |
| TRACKT-008-LLEUR-V10-005713-k4 | EURUSD | 4 | BLOCKED-FEATURE | NO collector mapping for EURUSD |
| TRACKT-009-LLJPY-V10-024378-k4 | USDJPY | 4 | BLOCKED-FEATURE | universe maps USDJPY=X to 5m ONLY (no h1 store) |
| TRACKT-010-LLSPX-V10-005713-k4 | SPXUSD | 4 | BLOCKED-FEATURE | NO collector mapping for SPXUSD |
| TRACKT-011-LLXAU-V10-002209-k4 | XAUUSD | 4 | **ENQUEUED** | yah_XAUUSD_h1 store fetched |
| TRACKT-012-LLXAU-V10-002209-k24 | XAUUSD | 24 | **ENQUEUED** | yah_XAUUSD_h1 store fetched |

**Delivered: +5 enqueued (NOT +12).** Enqueueing a cell whose lead cannot be computed forward would create a permanently-dead scenario (every entry dropped on missing feature) — refused under R45, exactly the Track Q precedent (v39.1 AE4: UPX survivor NOT enqueued, research-only). The committed v40 queue file is NOT edited (no retroactive artifact edit); the screen result lives in this checkpoint, in the executor `TRACK_T_BLOCKED_FEATURE` constant, and is emitted verbatim in counters `track_t_blocked_feature` every cycle.
**Owner fork to unlock the 7**: word **AUTHORIZE COLLECTOR EXTENSION** (new yahoo mappings SPXUSD/EURUSD + USDJPY 1h, VERIFIED binance m1→h1 derivation) then a NEW pre-reg amendment BEFORE eval (R13/R10). Until then they remain queued, research-visible, uncounted.

## Executor patch (scripts/v14_executor.py, applied at HEAD; sandbox-verified)

1. `TRACK_T_CELLS` = 5 cells verbatim from the queue (hist stats carried for reference); `_track_t_scenarios()` = registry base copied VERBATIM, only id changed (R15; P/R precedent). Rule at bind: `side*ret(lead h1, k)>0`, feature = `_track_t_feature_ret` (bisect_right-1, EXACT v40 mining semantics).
2. Own bind: `TRACK_T_FORWARD_START_UTC = None` → **t_bound=UNBOUND, count 0** until the first post-patch cycle is observed verbatim in device executor.log, then committed in the follow-up deploy (**lesson-26 TWO-DEPLOY bind**, Track P/R precedent 2026-12-18T09:55:01Z). Nothing before bind counts; never retroactive.
3. Own counter namespace: `track_t_cells_forward` / `track_t_trades_forward` / `track_t_bound_utc` / `track_t_note`; per-cell metadata (`track_t_bound`, filter citation, raw-pre-filter count). FULL B6 bar + n>=30/cell verdict gate + C3 PBO-aware gate + R14 rider UNCHANGED; never summed with the historical 8,125,655.
4. **SELF-CAUGHT CORRECTION #5** (pre-result, zero counted impact): `_track_pr_feature_ret` (Tracks P/R, deployed v39.1) used `np.searchsorted(..., side='left')` with NO `-1`, contradicting its own docstring and the v39 prereg semantics — for an entry ts NOT exactly on an h1 boundary it selected the NEXT h1 bar (one-bar lookahead). Corrected to `side='right'-1` == bisect_right-1 (prereg-exact). P n=0, R n=0 forward as of the last device pull (2026-12-18T10:29:30Z) → ZERO counted-data impact; P/R bind ts UNCHANGED; disclosed verbatim in counters `track_pr_semantics_correction_v41`. Track T was implemented with the prereg-exact semantics from the start.
5. **TEST-DEBT FIX (pre-existing failures at HEAD 1a45033, stash-verified before fixing)**: 4 stale Track B assertions (`tests/test_v14.py`, `tests/test_preregistration.py`, `tests/test_v14_trackb_defaults.py`) still asserted the v15-era `status == "ACTIVE"` / B 14-cell selection, failing identically at HEAD before any v41.1 change. Aligned with the committed owner-word state (RETIRE B, v38 AD1, 2026-12-18T08:30:00Z; counters frozen n=35). Pre-registered fields preserved verbatim (AD-017). Full suite after fix: **313 passed / 0 failed** (+ paths suite 7/7 standalone; merge-integrity suite remains device-fetch-dependent SKIPPED-with-reason as documented in v40 BA10).

## Sandbox verification (fixture rehearsal, /tmp/v41_verify — repo fixture untouched)

- Log line verbatim: `v14 executor: 46 scenarios (A 3 / B 0 / E 5 / F 5 / G 2 / K 2 / H34 1 / L2 1 / M 1 / N 1 / P 1 / R 1 / T 5 / C 18), ... p_bound=2026-12-18T09:55:01Z, r_bound=2026-12-18T09:55:01Z, t_bound=UNBOUND` — **41 → 46 scenarios** (5 enqueued; the mission's nominal 41→53 is reduced by the 7 R45-blocked cells, disclosed above).
- Counters: `track_t_cells_forward` all 5 cells = 0 (UNBOUND, count 0); `track_t_blocked_feature` len 7; `track_pr_semantics_correction_v41` present; A cells unchanged (V10-017853=11 — monotonic vs device pull); `historical_replays_total_all_phases` = 8,125,655 unchanged; `forward_demo_trades` = 0.

## Deployment (device SSH down)

1. This commit pushed to GitHub (source=GitHub, push⇒refresh).
2. boot_restore EXTENDED (scripts/device_boot_restore.sh): refreshes /root/ats to origin/main (bounded `timeout 60` fetch; unpushed device commits auto-saved to `backup/local-<ts>` branch; never fatal), then restarts the pipeline by EXACT PID FILES (R19) and relaunches — so the owner one-liner `sh /root/boot_restore.sh` applies ALL enqueues.
3. **Owner instruction (only if agent SSH stays down)**: Restart + `sh /root/boot_restore.sh`. The first post-patch executor.log line (`... T 5 ... t_bound=UNBOUND`) is the lesson-26 bind evidence; the bind ts is committed in the next agent window (deploy 2 of the two-deploy bind).
4. When reachable: agent applies the same via SSH (git refresh + pipeline restart), fetches state + integrity suite + monitor reconcile (v40 queued tasks), then commits the bind ts.

## Honesty

No orders (rc=7 path intact); no bar lowering; no fabrication; forward counters monotonic and untouched (bind UNBOUND count 0); the 7 blocked cells are a DISCLOSED DELIVERY REDUCTION against the mission's nominal "+12" — justified by R45 hard rule and Track Q precedent, reversible by owner word.

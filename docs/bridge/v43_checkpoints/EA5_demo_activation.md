# v43 EA5 — DEMO-ACTIVATION READINESS (BUILD-ONLY, LOCKED; R49)

- Owner word: **DEMO-ACTIVATION READINESS**. Deliverable: the SINGLE activation switch + runbook, proven with MOCK end-to-end, **rc=7** (locked). NO real order was placed or is placeable by this package (structural: bridge.place_order under LOCK is instrumented to fail-closed; v41.1 CA5 proven, re-proven here).

## Package components (committed)

1. `scripts/v43_demo_activation.py` — `DemoActivationSwitch` state machine (LOCKED → ARMED → ACTIVATED) over the LOCKED v41.1 CA6 trigger conditions T1-T7:
   - T1 candidate n>=30 verdict CONFIRM at FULL B6 bar — **false** (auto-fire latest: 0 at/above n=30)
   - T2 pass-set>0 (owner PROMOTE) — **false** (pass-set=0, R25)
   - T3 owner word CONNECT MT5 — **false** (no word file; R16)
   - T4 device reachable — **false at cycle time** (SSH down; re-checked at activation time)
   - T5 demo creds present (existence ONLY, values never read/printed — R3) — true
   - T6 kill-switch armed — component check, mock-verified — true
   - T7 hash-chained journal initialized — component check, mock-verified — true
   → switch state: **LOCKED** (honest); artifact `data/battery/v43_demo_activation.json`.
2. Activation runbook (inside the artifact + printed by the script): STEP 0 candidate crosses all gates → auto-dossier + PROPOSE → owner PROMOTE (T2) → STEP 1 word CONNECT MT5 (T3) → STEP 2 connect broker DEMO terminal + **verify account trade_mode == DEMO** (refuse any non-demo account) → STEP 3 journal init + kill-switch armed (T6/T7 re-check) → STEP 4 ONE mock order end-to-end (signal → risk → order → journal → halt) against the paper backend; place_order call count asserted (0 under LOCK, 1 in rehearsal mode) → STEP 5 switch → ACTIVATED; first demo trade ONLY from the confirmed candidate's own cell at CA4 dossier sizing (risk 0.01, rung 0.001) → STEP 6 forward_demo_trades counter + daily TG + kill-switch stays armed.
3. MOCK end-to-end proof (this cycle's run): gate rc=7 (why: pass_set=0) ✓; bridge place_order calls under lock = **0 (structural)** ✓; rehearsal branch: 1 MOCK order sent ✓; halt_and_flatten executed (positions after = {}) ✓; journal events = 2 (hash-chained) ✓. **Script exit code: 7** (activation-ready AND locked).

## Boundaries (verbatim)

- Real demo orders happen ONLY after: candidate confirmed + owner PROMOTE + pass-set>0 + owner word CONNECT MT5 + device reachable + kill-switch armed (T1-T7) — never before; never autonomous (R49/R16).
- REBUILD NOW (EA7) is orthogonal: this package does not depend on it; the boot_restore one-liner deploys the T2 enqueues regardless.

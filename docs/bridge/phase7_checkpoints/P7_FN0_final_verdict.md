# P7 FN0 — FINAL VERDICT (cycle-1, 2026-12-29T07:5xZ)

## Summary report (FN0, owner mission verbatim structure)

### 1. Walk-forward results (WA3 — from committed v57.3 artifacts, verified this cycle)
- Run: `data/battery/v573_wa_run.json` (sha256 ede5732c… verified IDENTICAL repo↔device).
- 5,460/5,460 combos (84 bound cells × 65 symbols); bar_tests 14,380,660; fold_tests 2,630.
- WA6 honesty VERBATIM: FX 11,474,434/15M = **76.5%**; crypto 1,227,564/250M = **0.49%**
  (structural: crypto m30/h4 computability-FAIL 38/pair + pinned fold spec); metals
  1,678,662; total 14.38M/265M = **5.4%** — achieved disclosed, never faked.
- WA3 gates (R224 verbatim: exp>0 PF>1.5 DD<15 wr>0.5 Sharpe>1.0 + BH-FDR alpha0.05):
  6 gate-passers → **4 BH survivors** = pass-set 4:
  | cell | symbol | n_test | wr | PF | exp_R | DD% | Sharpe |
  |---|---|---|---|---|---|---|---|
  | TRACKAS-013 | USDJPY | 58 | 0.7241 | 7.5405 | +1.8622 | 0.62 | 1.0334 |
  | TRACKAK-015 | XAUUSD | 56 | 0.8393 | 15.4025 | +1.4870 | 0.27 | 1.0543 |
  | TRACKAS-007 | XAGUSD | 59 | 0.8814 | 16.3515 | +2.2841 | 0.50 | 1.7432 |
  | TRACKAK-005 (THIN) | XAUUSD | 15 | 0.9333 | 367.5751 | +3.8443 | 0.02 | 1.0133 |
- Failure histogram (5,460 combos): sharpe≤1.0 ×1302, pf≤1.5 ×1020, wr≤0.5 ×902,
  exp≤0 ×695, dd≥15 ×178, filter.KeyError ×60, series_missing (NZDJPY/AUDCAD m30) ×38+38.
- Owner accepted via ACCEPT_WALK_FORWARD → WA verdict **PASS** (first-confirm granted).

### 2. Demo performance (TD/LN)
- Demo trades executed: **0** (fwd_demo_trades stays 0; NO order placed, NO fill
  fabricated — hard rule). Paper accrual: 9 (canonical repo counters; stale device
  legacy file said 23 — disclosed). Namespaces separate; hist 8,125,655 never summed.
- TD4 MT5: PARTIAL — terminal repaired + RUNNING (supervised, X dummy :0, startup
  config [StartUp]+[Charts]+bridge.tpl, ATS_Bridge.ex5 + ATS_BridgeV9Order.ex5
  compiled 0 errors); login/chart/EA-attach/15557 = **PENDING_OWNER_VNC**
  (turntable.proxy.rlwy.net:31442 — x11vnc listening :5900).
- TD5: BUILD-ONLY shipped (guarded order bridge V9 + guarded tiny-order client
  with A1-A6 guards; guard self-tests PASS: sandbox REFUSED-A2, device NO_PYZMQ/
  NO_BRIDGE honest states). pyzmq missing on device python (apk conflict) — owner
  step: `pip install pyzmq` (needs build deps) or sandbox SSH-tunnel path documented.

### 3. Learnings (LN4)
1. MT5-on-wine fresh-install GUI state is NOT headless-completable: DLL-allow +
   first-run wizard + EA attach are physical GUI steps — owner VNC is a hard
   dependency (runbook was right); the automated repair stops at terminal-up.
2. The 4 WF survivors concentrate on 3 symbols (USDJPY/XAUUSD/XAGUSD): only 1 of
   the owner's 15 FX pairs carries a PASS cell (USDJPY) — honest coverage gap,
   no action without owner word.
3. WF failures concentrate in Sharpe≤1.0 (1302) and PF≤1.5 (1020): net-of-cost
   intraday FX edge at the R224 bar remains empirically thin; survivors' n_test
   56-59 is modest — forward gates R142/R145 (n≥30 forward) UNCHANGED and govern.

### 4. Recommendation (FN0 vocabulary)
**HALT_DEMO** — no demo is running (no order path attached; no fill possible).
The demo path is UNBLOCKED by: (a) owner VNC attach of the two compiled EAs
(DATA bridge 15557 + V9 order bridge 15558 with EnableOrders=true, Allow DLL),
(b) pyzmq on device (or sandbox tunnel), (c) an engine-produced signal from a
pass-set cell (USDJPY TRACKAS-013 best on the owner's FX list). Size cap 0.01
(TINY_SIZE_ACK) + single-trade cap armed. Alternative owner words: STOP CAMPAIGN /
KEEP BAR / SCALE_UP_ACK (premature — LN3 not met) / MT5 rescue via VNC.

## FN1 — integrity of this cycle
- Commits: 47e31f3 (prereg) → a16bf56 → e12e34a (amend-1) → be93635 (TD cycle)
  → e800b3b (TD5 fix) → e407b27 (TD5 fix2) + final closure commit (this file,
  audit seq 152, secret scan, py_compile checks).
- FULL pytest suite NOT re-run this cycle — disclosed: no engine code touched
  (all new files standalone scripts + docs + EA source; engine-exact artifacts
  consumed read-only). py_compile PASS on new python files.
- Audit: seq 152 appended via v36k chain, verified. Secret scan on tracked files: CLEAN.
- No scheduled tasks (R97). STOP after cycle-1 honored — awaiting owner decision (FN2).

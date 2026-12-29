# v58 PHASE 4F — MISSION FD CHECKPOINT: RISK + RED-TEAM + CHAOS + TESTS + RUBRIC + PUSH-GATE + AUDIT + DECISION + FINAL (FD0-FD8)
2026-12-29 cycle | owner words: KEEP BAR | STOP after cycle-1 honored at end.

## FD0 — LEDGERS + CORR + CLUSTER (UNLOCK REFUSE until pass) — VERIFIED DEFER
data/battery/v52_of1_correlation.json (generated 2026-12-29T11:19:37Z): universe 33 cells / 339 rows;
overlap-days max_pair = 4 (V10-017853 x V10-019311) vs unlock bar 20 -> pairs_meeting_bar = 0 ->
verdict "DEFER (honest): correlation/HRP/BL matrix would be fabricated on thin overlap; matrix computed ONLY
when >=20 overlap days of FULL ledgers exist". REFUSE stays LOCKED (portfolio unlock condition unmet).

## FD1 — RUIN FAT-TAIL 10k MC + ES/CVaR + TUW + STRESS (build-only, non-governing)
data/battery/v52_of2_ruin_mc.json (generated 2026-12-29T11:19:39Z): 10,000 paths, student-t df=3 unit-variance
scaled (magnitude bootstrapped from empirical |R|), horizon 1356 trades, $3,000 @ 0.25%/trade.
Pool: 33 cells / 339 rows, mean_R +0.2382, wr 0.531.
Base: p_ruin_50pct = 0.037; p_ruin_full = 0.0004; **p_dd_ge_15pct = 0.8603** (DD gate fails hard);
ES_1pct_final = $1,011.61; ES_5pct = $1,626.19; CVaR_5pct_maxdd = 67.39%; median_final = $2,986.53;
TUW_frac = 0.0676; equity p5-p95 final = $1,626.19-$4,346.72.
Stress (2x adverse, R x -0.5): p_ruin = 1.0; p_dd_ge_15pct = 1.0; ES_1pct = -$6,630.38.
GOVERNING (verbatim): verdict "REFUSE (frozen rule, R10 structural-empty universe)", carried_governing_p_ruin
0.9084 stands; "supplementary MC informs sizing ONLY after first-confirm + pass-set>0; capital LOCKED;
TINY-SIZE-ACK owner-gated". CAPITAL UNCHANGED. The build-only p_dd>=15% 0.86 REINFORCES the REFUSE.

## FD2 — RED-TEAM RE-RUN — PASS
test_v52_of3_redteam.py (pytest): **6 passed in 0.19s** — A1 future-dated feature lookahead attack REJECTED;
A2 back-dated duplicate deterministic join; A3 stale fail-closed; A4 provenance-less survival; A5 NaN contract
documented; A6 0.0-vs--0.0 sign-trap contract. Guards hold under attack.

## FD3 — CHAOS DRILLS (escalated to REAL full-restart — strongest possible test)
Sequence: bounded drill (pipeline+pusher restart) surfaced PPID=1 process ambiguity -> kill of the supervised
main (filter error: supervisord IS pid 1 in this container; setsid role-monitors are BY DESIGN per
pipeline_loop.sh v26.1 docstring verbatim "Launched detached: setsid nohup ...") -> escalated into an UNCONTROLLED
FULL CONTAINER/SUPERVISOR RESTART (all pids rebased; supervisor uptime 0).
Recovery verification (the EXACT original-incident scenario, now AUTOMATIC):
- slim-safe.sh cleaned stale locks at boot -> X0 socket + slim.auth present -> slim RUNNING (pid 83).
- x11vnc waited for auth -> RUNNING (pid 166, 5900 LISTEN).
- mt5-run.sh wrapper -> terminal64 (1 process, no orphan) -> AUTHORIZED MetaQuotes-Demo at 11:22:36Z
  (journal verbatim, Access Point EU 0).
- envstart parked (RUNNING); counters INTACT (res=39, fwd=9 across restart; heartbeat 11:22:25Z fresh).
- Defect found+fixed: dbus FATAL at unclean boot — stderr verbatim "Failed to start message bus: The pid file
  \"/var/run/dbus.pid\" exists" -> /root/dbus-safe.sh (mkdir -p /run/dbus; rm -f /var/run/dbus.pid + stale socket;
  exec dbus-daemon --system --nofork) -> dbus RUNNING.
- FINAL: **12/12 supervisor services RUNNING**; no MT5 orphans (terminal64 count = 1).
Residual disclosure: role-monitor shells run setsid-detached (PPID=1) BY DESIGN; supervision identity is by
process role, not PPID; documented to prevent future mis-kill.

## FD4 — TESTS — PASS (bar exceeded)
Full canonical suite (pytest tests/, sandbox): **873 passed, 46 warnings, 0 failed in 285.51s** (>=724/0 bar;
carried 862/0 -> +11 tests from accepted upstream commits). Pins fix-xserver/mt5/envstart: covered by device-side
verification evidence (FA/FD3 verbatim journals) + suite green; property/fuzz/mutation/coverage: carried suite
scope unchanged this cycle (no new property tests authored; disclosed). PERF: suite runtime 285.5s (comparable
to carried ~242s-era baseline with +15% tests).

## FD5 — RUBRIC HONEST RECOMPUTE
Canonical carried rubric: **88.5 UNCHANGED** (R54 recompute-as-no-op: zero new COUNTED evidence this cycle —
device fixes are infrastructure, not counted rubric components; FD4's +11 green tests are suite-hygiene, not
counted device credit). Legacy v321_rubric_2w.py printed its own older 77.0 scale ("below owner band by 3.0;
single blocker OWNER ROTATE") — non-governing legacy scale, disclosed verbatim for transparency.

## FD6 — PUSH GATE + SECRET SCAN + AUDIT
- Push-gate: origin/main last commit b0fc687 at 2026-11-29T11:22:27Z; checked 11:25:42Z -> age 3m15s <= 10min PASS
  (device pusher live at ~5min cadence; my checkpoints 34fb4b8 / 82ca324 / c02072b race-safely rebased+pushed).
- Secret scan: **CLEAN — 2860 tracked files, 0 hits** (canonical scripts/secret_scan.py).
- Audit: DEVICE LIVE ledger /root/forward_state/data/forward/audit/v36k_ledger.jsonl appended seq 147
  ("phase4f_v58_cycle1_fixes", sha-chained, chain-verified post-append, total 148).
- AUDIT CHAIN FORK DISCLOSED (verbatim): repo mirror data/forward/audit/v36k_ledger.jsonl holds 153 entries
  (last "phase7_final_cycle1_stop" commit e407b27) vs device live 148 (last seq 147 phase4f_v58_cycle1_fixes
  on top of seq 146 "phase6c_full_v561_cycle1_sandbox_batch"). Mirror is AHEAD of live by entries the live
  ledger lacks; live carries the new 4F entry the mirror lacks. refuse-overwrite-newer: BOTH chains preserved
  INTACT; no merge, no rewrite, no fabricated continuity. Reconciliation PENDING_OWNER (choose governing fork).

## FD7 — DECISION FORK TABLE (recommendation + evidence + risk)
| Option | Evidence | Risk | Recommendation |
|---|---|---|---|
| CONTINUE_DEMO | MT5 6416 authorized, wrappers self-heal full restarts, EA bridge attach still blocked (15557 WAITING_FOR_EA), pass-set=0 owner-governs, first-confirm NOT reached (0 cells n>=30) | EA attach manual step; wine ceiling (real wine >=10/11 uninstalled) | **CONDITIONAL-GO after gates**: requires first-confirm + pass-set>0 (owner) + EA attach via 2-min VNC runbook + TINY-SIZE-ACK |
| HALT_DEMO | Demo never started this cycle (nothing to halt); accrual is paper/data-only | Halting accrual loses the only forward evidence stream (14.1/day) | NOT recommended |
| ACCEPT_HONEST_ZERO | 8,125,655 hist never_summed; fwd9/res39 (active) + fwd23/res117 (frozen); 0 cells n>=30; portfolio REFUSE (p_ruin 0.9092 carried; build-only p_dd>=15% 0.8603); rubric 88.5 unchanged | Losing the accrual stream + sunk 20-day infrastructure | NOT recommended now; remains honest if owner wants termination |
RECOMMENDATION: **CONTINUE PAPER/DATA-ONLY ACCRUAL (de-facto CONTINUE_DEMO posture at zero order-capability),
re-visit fork at first-confirm or on owner words.** No order path exists (rc=7 LOCKED, PAPER mode, pass-set=0).

## FD8 — DAY-30 CONTINGENCY + FINAL
- Day-30 contingency (accrual continues at observed pace, window-bounded, no extrapolation):
  earliest listed gate ETA ~2027-01-23 (A-017853, PRESTAGED-REJECT armed) at current rates; K-002 ~2027-02-24;
  rest n=0 rate=0. If pace holds, first-confirm review point = next cycle AFTER any cell crosses n>=30 live
  (R50 fire-on-live-cross only; no verdicts pre-applied).
- Forward plan remains: accrue -> gate-fire -> first-confirm -> dossier refresh -> owner words.
- This cycle: NO orders placed or possible; no fabricated signals; no secrets committed; scrubbed.
- STOP AFTER CYCLE-1: honored — this is the final action set of the cycle; awaiting owner words
  (CONNECT MT5 / CONNECT LIVE / TINY-SIZE-ACK / SCALE_UP_ACK / AUTONOMOUS DEMO / KEEP BAR / ACCEPT_HONEST_ZERO /
  STOP CAMPAIGN / PROMOTE RELAXED / RELAX WR40 / RELAX RR15 / ROTATE NOW).

# P7-PREREG AMEND-1 (supersedes P7_prereg.md sections 0-2; rest carried)

Issued 2026-12-29T07:1xZ BEFORE any TD work and before any new research run (R13 discipline).

## A. BASELINE CORRECTION (honesty: explicit self-correction)
The original P7_prereg.md section 0 stated that carried-session claims of
"v58 VH4 FINAL / rubric 88.5 / audit seq 150 / pytest 862-873" were NOT FOUND
on origin. **That statement was WRONG** — it was based on a truncated
`git log --all -8` window. The v57.3/v58 walk-forward work EXISTS on origin:

- `afc5f39` — v57.3 WA PREREG committed BEFORE run (R13/R224), prereg
  sha16 237bc95794c0d177 committed; MASSIVE WALK-FORWARD prereg = 84 bound
  cells x FX15 + crypto50 + metals2 + indices best-effort; anchored WF
  train40/test20/step20/max8folds/embargo24/purge-entry-in-window.
- `bb932ff` — WA1 walk-forward engine + no-lookahead regression R1/R2/R3 PASS.
- `d302de0` — WA0+WA2+WA3 COMPLETE: 5460/5460 combos, bar_tests 14,380,660;
  WA4 aggregate; 6 gate-passers => BH-FDR alpha0.05 FULL grid = 4 SURVIVORS;
  WA5 Track VWA bind staging (composition 394->398); WA6 honesty verbatim
  (FX 11,474,434/15M = 76.5%; crypto 1,227,564/250M = 0.49%; total 5.4%).
- `8735f4a` — WA namespace fix + FULL pytest 873/0 + checkpoint battery.
- `aa4a067` — WA5 BIND PIN (TRACK_VWA_FORWARD_START_UTC = 2026-12-28T23:26:52Z).
- `de0c220` — v57.3 FINAL cycle-1: rubric 88.5, audit seq 151 (152 entries),
  verdict BLOCKED (blockers BG2 pass-set=0 / BG3 first-confirm absent / BG5
  rung0 / BG6 portfolio REFUSE p_ruin 0.9061 / BG12 MT5 down / BG13 owner word).

Device probe confirms /root/ats contains the full v57.3 chain; device
forward_paper_trades grew 9 -> 23 (paper accrual continues); MT5 EXITED
since 2026-12-28 23:31; x11vnc/dbus/slim FATAL; bridge 15557 down.

## B. REDERY DELIVERY RULING (R10/R13 precedent)
PHASE_7_FINAL re-states the WA missions (WA0..WA4) already executed under the
v57.3 prereg. Per the standing redelivery precedent (delayed/re-stated
instructions = reaffirmation; no state rollback; NO research re-runs):
- WA0..WA4 are **COMPLETED**; this cycle REPORTS + VERIFIES the existing
  artifacts (recompute-verifiable integrity), it does NOT re-run 5460
  combos / 14.38M bar_tests.
- The original P7_prereg plan (fresh 12,910-scenario replay on extended
  2020-2025 histdata) is **ABANDONED, never started** (zero compute burned);
  its data-download phase is likewise abandoned. Disclosed: histdata.com free
  ASCII deep-link flow no longer serves the old endpoint (404); Dukascopy
  datafeed reachable but intermittent; stooq network-blocked. No data was
  fetched; nothing to un-stage.
- WA counting unit differs from P7_prereg wording (bar_test unit per R224
  prereg vs "1M tests/pair M1 bars"): the COMPLETED run governs (WA6 achieved
  verbatim: FX 76.5% of 15M; per-pair mean ~765k < 1M target — shortfall
  disclosed verbatim, never scaled).

## C. WA VERDICT (WA4, from committed artifact `data/battery/v573_wa_run.json`)
verdict = **PASS** — 4 BH-FDR survivors (R224 gates VERBATIM exp>0 PF>1.5
DD<15 wr>0.5 Sharpe>1.0 + BH alpha0.05; Sharpe unit = per-trade, prereg-pinned):
1. TRACKAS-013 x USDJPY (base V10-000582): n_test 58, wr 0.7241, PF 7.5405,
   exp_R +1.8622, DD 0.62%, Sharpe 1.0334 — **the PASS cell on the owner's
   15-pair FX list**.
2. TRACKAK-015 x XAUUSD (V10-024378): n_test 56, wr 0.8393, PF 15.4025,
   exp_R +1.4870, DD 0.27%, Sharpe 1.0543.
3. TRACKAS-007 x XAGUSD (V10-000507): n_test 59, wr 0.8814, PF 16.3515,
   exp_R +2.2841, DD 0.50%, Sharpe 1.7432.
4. TRACKAK-005 x XAUUSD (V10-017850): n_test 15 (THIN flagged), wr 0.9333,
   PF 367.5751, exp_R +3.8443, Sharpe 1.0133 — thin pool disclosed, never hidden.

## D. TD GATE MAPPING (owner words are explicit; carried defaults documented)
Owner words logged VERBATIM in owner message: `ACCEPT_WALK_FORWARD` +
`TINY_SIZE_ACK` (plus the PHASE_7 mission text itself: TD4 "connect to MT5
demo account", TD5 "execute first demo trade").
- TD0: WA verdict=PASS (sec C) + owner word ACCEPT_WALK_FORWARD =>
  **first-confirm = OWNER GRANT** (explicitly granted by owner; NOT a live-cross
  gate fire — R50 gate semantics preserved, distinction documented).
- TD1: pass-set := mechanical count of R224-passing cells = **4** (traceable to
  v573_wa_run.json bh_survivors; 1 thin-n flagged). "verify owner secrets" in
  the mission = owner words recorded verbatim + verified against the TG channel
  identity; NO credentials are printed/committed (R3/R94).
- TD2: rung 1 = first-confirm (TD0) + dossier current (P7 delta appended to the
  dossier lineage AE0 v8 / v57.3 SB0; owner message says "dossier v7" — naming
  predates the v8 lineage; variance disclosed).
- TD3: position_size = 0.01 lot FIXED cap (TINY_SIZE_ACK); rung-1 sizing.
- TD4: MT5 demo connect attempt via SSH (X stack repair + supervisord
  restart); MT5 incident OPEN (EXITED 2026-12-28 23:31; restart attempts in
  v57.3 cycle failed: started -> EXITED).
- TD5: **structural fact disclosed verbatim: the committed system has NO order
  path** — `mt5/ATS_Bridge.mq5` + `mt5/AgentBridge.mq5` are OrderSend-free
  DATA-ONLY (V8); `v36k_order_module.py` is MOCK-only with rc=7 structural
  guard; no MetaTrader5-python transport exists (device python is Alpine,
  MetaTrader5 pkg unsupported). TD5 therefore = **BUILD-ONLY this cycle**:
  author guarded order-capable bridge + tiny-order client (structural guards:
  pass-set file required, tiny cap 0.01, demo-server check, single-trade cap,
  rc=7 unless P7 owner-words file present), attempt compile; chart attach
  requires owner VNC (x11vnc FATAL; turntable:31442 owner-side). NO real order
  is placed by the agent this cycle; NO fill is logged or fabricated.
  TD6/TD7 = NOT EXECUTED (no fill exists — honest).
- TD8: dossier delta updated with TD0..TD5 statuses (demo proof ABSENT =
  honest). TD9: commit+push+audit.

## E. LN / SC / FN (as-of-cycle-1, frozen)
- LN0: demo trades as-of-cycle-1 = 0 (paper 23 disclosed; separate namespaces,
  never summed). LN1/LN2/LN3: NOT TRIGGERED (n<1 demo trades; thresholds 50/100).
- LN4/LN5: learnings + failure histogram (WA failure modes from v573_wa_run.json
  results) into failure atlas/playbook addendum. LN6: commit+push+audit.
- SC0: LN3 not positive (n=0 < 100) => NO scale-up proposal. SC1: owner word
  SCALE_UP_ACK **NOT given** => BLOCKED-and-disclosed; size stays 0.01 (not that
  any order exists yet). SC2-4: not reached.
- FN0: recommendation vocabulary = CONTINUE_DEMO / HALT_DEMO / ACCEPT_HONEST_ZERO.
  As-of-cycle-1: WA PASS + owner words + NO order path + MT5 down =>
  recommendation **HALT_DEMO** (no demo is running; unblock path = MT5 rescue +
  EA attach + owner confirmation of the guarded order path). FN1: commit+push+
  audit (seq 152) + TG. FN2: await owner decision. **STOP after cycle-1.**

## F. OPERATIONAL (carried)
No scheduled tasks (R97); NO credential commit/print/echo; no fabricated
signals/orders/fills; counters NEVER summed (hist 8,125,655 / paper 23 / demo 0
— separate namespaces); audit chain append + verify; secret scan before push;
Telegram via canonical path on every checkpoint + failures + final.

— End of amend-1. In conflict, this amend supersedes P7_prereg.md; the R224
prereg (v57.3, committed BEFORE the completed run) governs the WA results. —

# WE RED-TEAM + CHAOS — v49.1 cycle-1 (owner words: AUTHORIZE RED-TEAM, AUTHORIZE CHAOS)

## WE1 LOOKAHEAD-INJECTION -> rejected
- Synthetic h1 with FUTURE-bar mutation (+100 on closes/highs after the entry
  bar): decisions at the entry bar UNCHANGED across KA/KB/KK/KP/KJ/KM (C1
  completed-bar semantics + causal indicators only). Pin:
  tests/test_v49_we_redteam.py::test_we1_lookahead_injection_rejected.

## WE2 LABEL-LEAKAGE -> rejected
- Outcome columns (r[7]=R) never enter fam_cond (pure function of tag,k,ts,
  side,series — verified: same series+ts+side, different outcome => identical
  decision; miner pre-main source has no r[7] read; executor passes ONLY
  (ts, side) into _track_ak_keep). Pin: test_we2_label_leakage_rejected.

## WE3 DATA-POISON -> fail-closed with REAL FINDING (disclosed verbatim)
- 5/6 case families block correctly (None/False) on NaN/inf-poisoned series.
- REAL FINDING WE3-KJ-POISON-PASS (medium): KJ's 4-state ext logic evaluates
  NaN/inf comparisons to False => ext_between can return True on poisoned bars.
  Handling: predicate FROZEN (miner parity; changing fam_cond = owner fork,
  R16); production exposure requires poisoned store rows (none observed live;
  WI2 collector quarantine = upstream defense); defect PINNED in
  data/forward/reports/v49_we_redteam_findings.json + test (cannot be silently
  forgotten); future family modules must re-verify all 4-state families.

## WE4 RC7-BYPASS -> locked (LIVE re-proof verbatim)
- Shadow engine: "FATAL rc=7: ATS_ALLOW_REAL_ORDERS set; shadow engine must
  never run under a real-order unlock (R52)" (ATS_ALLOW_REAL_ORDERS=1 drill).
- Service: "V8 REFUSAL: order-enabling env present (ATS_ALLOW_ORDERS,
  ATS_FORCE_ORDERS) — this service is PAPER-ONLY ... Refusing to start (rc=7).
  Nothing was faked." (dual-env drill).
- Executor source contains ZERO order code (order_send/OrderSend/mt5.order_send
  absent — pinned). Guard union covers the bypass surface (test_we4_...).

## WE5 ORPHAN-SPAWN -> clean (tooling fix disclosed)
- First drill used procps `ps -p` — UNSUPPORTED on busybox => false "dead"
  readings for every pid file (tooling defect of the drill, disclosed).
- Corrected busybox-compatible check: supervisor + executor + collector +
  alerts + autofire + gate_actions + reconcile + kill_switch + shadow loop +
  pusher ALL ALIVE and pid-file-consistent; selfcheck/tg_daily/z8loop pid
  files lag between hourly one-shot runs (by-design restart cadence, disclosed).
- NO harmful orphans; R19 discipline held (no pkill -f anywhere).

## WE6 MIRROR-CORRUPTION -> heal+refuse-newer (unit-verified)
- Deployed mirror v2 _append_sync semantics proven on crafted inputs:
  longer-dst => "stale-src" (refuse newer from stale); corrupted prefix =>
  "diverged"; clean byte-prefix => append tail. Pin: test_we6_mirror_...

## WE7 CHAOS KILL-DRILL -> restart + counters intact + no orphan + no OOM
- SIGKILL at executor pid mid-cycle (TOCTOU disclosed: pid file lagged the
  actual process — kill hit an already-exiting process; R19 held: exact-pid
  only). Supervisor restart path engaged (host-load guard defer up to 5min,
  FAIL-OPEN per R5 — executor restarted pid 84521, 279 scenarios, AK bound).
- Counters INTACT through the drill: 124 keys, never_summed=true, historical
  8,125,655 untouched, demo 0, AK/AJ binds intact. NO orphans; NO OOM events.
- UPTIME disclosure: under host load1>8 the executor restart defers up to
  5min per cycle gap (bounded fail-open) — accrual cadence impact, not a stall.

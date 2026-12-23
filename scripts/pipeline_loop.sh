#!/bin/sh
# v26.1 V0 — PERSISTENT ON-DEVICE PIPELINE SUPERVISOR (Railway container).
# Children, each restart-on-crash with bounded backoff:
#   A) collector daemon : v14_collector.py --resume --root /root/forward_state
#      (polite exchange polling: Binance 1m T1/T2 + T3-gated, Yahoo 15m/1h/1d
#       incl. NEW 15m SI=F + CHFJPY=X per DATA FIX P1, COT weekly)
#   B) executor service : forward_execution.py --cycle-seconds 60 --no-collector
#      --root /root/forward_state  (idempotent forward-paper recompute; V8
#      guard rc=7; pass-set=0 -> zero order code paths)
#      --no-collector because child A owns collection: prevents double-polling
#      of exchange APIs (disclosed design choice, R4).
#   C) heartbeat writer : touch /root/forward_state/heartbeat every 30s
#   D) tg_daily         : one scrubbed accrual message per UTC day (requests)
# State lives on the persistent volume /root/forward_state. Code lives in
# /root/ats (codeload tarball, refresh per deploy). NO order placement anywhere
# (R1): any ATS_* order env var makes the executor refuse rc=7.
# Launched detached: setsid nohup /root/ats/scripts/pipeline_loop.sh </dev/null
LOGD="${ATS_LOGD:-/root/forward_state/logs}"
mkdir -p "$LOGD"
# v31 T3 FIX (disclosed, verbatim in checkpoint): the 2026-12-17 09:10:40Z restore ran
# boot_restore.sh from the VNC console shell whose PATH resolves python3 ->
# /usr/local/bin/python3 (3.7.10, NO numpy/requests) instead of /usr/bin/python3
# (3.8.15, numpy 1.19.5) — the interpreter every historical forward run used. Executor
# crash-looped 12+ cycles on ModuleNotFoundError: numpy (ModuleNotFoundError verbatim in
# logs); tg_daily failed on the same divergence. Canonical interpreter is now HARD-CODED
# so the pipeline is immune to caller-PATH divergence (VNC console vs SSH shell).
PY=/usr/bin/python3
ATS=/root/ats/scripts
STATE=/root/forward_state

say() { echo "$(date -u '+%Y-%m-%dT%H:%M:%SZ') [pipeline_loop] $*" >> "$LOGD/pipeline_loop.log"; }

# v45 SA7 (R101, owner word LOAD OFFLOAD): LOAD-AVERAGE GUARD — warn>4, defer>8.
# ATS_LOADAVG overrides the load source file (tests); ATS_GUARD_TICK_SEC overrides
# the defer sleep (tests); ATS_LOGD overrides the log dir (tests).
# DISCLOSED: inside this Railway container /proc/loadavg reflects the HOST
# (multi-tenant) load, not this cgroup (no lxcfs masking) — the guard is
# therefore deliberately BOUNDED: after 5 defer ticks it FAILS OPEN and starts
# the child anyway (GUARD_DEFER_CAP logged; R5: the pipeline never silently
# stalls on neighbors' load).
LOAD_SRC="${ATS_LOADAVG:-/proc/loadavg}"
load1() { cut -d' ' -f1 "$LOAD_SRC" 2>/dev/null || echo 0; }
load_check() {  # load_check <name>: returns 0 when the caller may start the child
  name="$1"
  tick="${ATS_GUARD_TICK_SEC:-60}"
  i=0
  while :; do
    l=$(load1)
    if awk "BEGIN{exit !($l > 8)}"; then
      say "GUARD_DEFER $name (load1=$l > 8; tick $i/5)"
    else
      if awk "BEGIN{exit !($l > 4)}"; then
        say "GUARD_WARN $name (load1=$l > 4 — starting, watch memory)"
      fi
      return 0
    fi
    i=$(( i + 1 ))
    if [ "$i" -ge 5 ]; then
      say "GUARD_DEFER_CAP $name after 5 ticks (load1=$l) — FAILING OPEN per R5"
      return 0
    fi
    sleep "$tick"
  done
}
# self-test hook (tests/test_v45_load_guard.py): run the guard standalone and exit
# BEFORE any state mutation (no pid files, no children)
if [ "${ATS_GUARD_SELFTEST:-0}" = "1" ]; then
  load_check "selftest"
  say "selftest done"
  exit 0
fi

child() {  # child <name> <max_backoff_s> <cmd...>
  name="$1"; shift; bmax="$1"; shift
  backoff=5
  while :; do
    load_check "$name"   # v45 SA7 R101: warn>4 / defer>8 (bounded 5 ticks, fail-open)
    say "start $name"
    "$@" >> "$LOGD/$name.log" 2>&1 &
    cpid=$!
    # v31 R19 (owner word): PID files so any restart kills BY PID FILE / exact PID only
    # (never pkill -f self-match — v28.1 lesson). Rewritten on every child restart.
    mkdir -p "$STATE/pids"
    echo "$cpid" > "$STATE/pids/$name.pid"
    wait "$cpid"
    rc=$?
    say "child $name exited rc=$rc (restart in ${backoff}s)"
    sleep "$backoff"
    backoff=$(( backoff * 2 ))
    [ "$backoff" -gt "$bmax" ] && backoff=$bmax
  done
}

say "pipeline supervisor pid $$ starting (py=$PY)"
mkdir -p "$STATE/pids"; echo "$$" > "$STATE/pids/supervisor.pid"
child collector   300 $PY $ATS/v14_collector.py       --resume --root $STATE &
child executor    300 $PY $ATS/forward_execution.py   --cycle-seconds 60 --no-collector --root $STATE &
child tg_daily   3600 $PY $ATS/v26_tg_daily.py        --state-root $STATE &
# v34.1 Z6/Z9: alerts + sequential boundary monitor (120s internal loop, R5: never
# dies silently — every failure logged verbatim; state-transition dedup on device)
child alerts      300 $PY $ATS/v34_alerts.py &
# v34.1 Z8: enhanced closed-loop (daily guard inside; supervisor respawn=hourly no-op
# until next UTC day; cap<=20 proposals/cycle; PROPOSALS ONLY, R13)
child z8loop     3600 $PY $ATS/v34_z8_closed_loop.py &
# v41.1 CA9: N>=30 AUTO-FIRE checker — hourly, read-only over $STATE (one artifact
# + auto-dossiers on CONFIRM; PROPOSE never promote, R25; G excluded as RESEARCH
# per owner word v41.1/R47). Hourly cadence keeps the ruin-proxy bootstrap cheap.
child autofire   3600 sh -c "while :; do $PY $ATS/v38_ad8_autofire.py --root $STATE >> $LOGD/autofire.log 2>&1; sleep 3600; done" &
# v44 FA3+FA4: PRE-STAGED GATE ACTIONS engine — hourly, read-only over $STATE
# UNTIL a pre-declared predicate crosses live (R50): A auto-REJECT (v39.1
# DD-breach declaration, window ~2026-12-28/29) writes ONLY the state-side
# retirements.json switch; H34 CONFIRM (~2026-12-30 window) writes ONLY an
# auto-dossier + PROPOSE (never promote, R25; orders impossible, R1). No
# crossing = honest no-op exit 0 (never pre-apply).
child gate_actions 3600 sh -c "while :; do $PY $ATS/v44_gate_actions.py --root $STATE >> $LOGD/gate_actions.log 2>&1; sleep 3600; done" &
# v45.1 GB1 (R52): SHADOW-DEMO ENGINE — 5-min, simulated fills on REAL broker
# demo quotes (bridge wire M1 + SYMBOLINFO median spreads); NEVER places orders
# (rc=7 structural lock + ATS_ALLOW_REAL_ORDERS guard); tamper-evident journal;
# writes ONLY under data/forward/shadow/ (uncounted namespace); executor feeds
# signals via fail-open signals_inbox.jsonl (dedup by scenario|ts_in|side).
# v45 SA3 (R102): REAL-QUOTE poller precedes EACH engine run — SYMBOLINFO median
# spreads -> broker_spread_snapshots.jsonl + bridge wire M1 (true-UTC ts after
# server_gmt_offset correction) -> broker/wire/M1_<SYM>.csv. Read-only actions
# ONLY (PING/SYMBOLINFO/M1, R1/R106); exit 3 if all symbols fail — the engine
# still runs (R5 fail-open spirit; engine keeps EXCHANGE_M1/MODEL_DEFAULT labels).
child shadow 300 sh -c "while :; do $PY $ATS/bridge/v45_sa3_quote_poller.py --once >> $LOGD/quote_poller.log 2>&1; $PY $ATS/v45_shadow_engine.py --run >> $LOGD/shadow.log 2>&1; sleep 300; done" &
# v45.1 GB2 (R53 BUILD-ONLY): kill-switch evaluator (5-min: manual KILL file +
# pre-declared auto triggers; writes ONLY the state-side trigger file the
# executor consumes as halt-before-compute) + daily reconcile (6h read-only
# ledger cross-check; mismatch -> TG alert, exit 1).
child kill_switch 300 sh -c "while :; do $PY $ATS/v45_kill_switch.py --root $STATE >> $LOGD/kill_switch.log 2>&1; sleep 300; done" &
child reconcile 3600 sh -c "while :; do $PY $ATS/v45_reconcile.py --root $STATE >> $LOGD/reconcile.log 2>&1; sleep 21600; done" &

# heartbeat: proves the supervisor itself is alive
while :; do
  date -u '+%Y-%m-%dT%H:%M:%SZ' > "$STATE/heartbeat"
  sleep 30
done

# v47.1 UI/UA4: selfcheck child (15-min cadence; writer of selfcheck_latest.json that
# v34_alerts A4 reads). Effective on next supervisor restart; no live restart this cycle.
child selfcheck 900 sh -c "while :; do $PY $ATS/v27_selfcheck.py --once >> $LOGD/selfcheck.log 2>&1; sleep 900; done" &

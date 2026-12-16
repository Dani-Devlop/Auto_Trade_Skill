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
LOGD=/root/forward_state/logs
mkdir -p "$LOGD"
PY=python3
ATS=/root/ats/scripts
STATE=/root/forward_state

say() { echo "$(date -u '+%Y-%m-%dT%H:%M:%SZ') [pipeline_loop] $*" >> "$LOGD/pipeline_loop.log"; }

child() {  # child <name> <max_backoff_s> <cmd...>
  name="$1"; shift; bmax="$1"; shift
  backoff=5
  while :; do
    say "start $name"
    "$@" >> "$LOGD/$name.log" 2>&1
    rc=$?
    say "child $name exited rc=$rc (restart in ${backoff}s)"
    sleep "$backoff"
    backoff=$(( backoff * 2 ))
    [ "$backoff" -gt "$bmax" ] && backoff=$bmax
  done
}

say "pipeline supervisor pid $$ starting"
child collector   300 $PY $ATS/v14_collector.py       --resume --root $STATE &
child executor    300 $PY $ATS/forward_execution.py   --cycle-seconds 60 --no-collector --root $STATE &
child tg_daily   3600 $PY $ATS/v26_tg_daily.py        --state-root $STATE &

# heartbeat: proves the supervisor itself is alive
while :; do
  date -u '+%Y-%m-%dT%H:%M:%SZ' > "$STATE/heartbeat"
  sleep 30
done

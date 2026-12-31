#!/bin/sh
# v76 SA5 — relaunch-if-dead pipeline (idempotent; R97 no cron; bounded 24h).
# Relaunches ONLY if no running instance found (bracket-trick ps match).
LOGD=/root/forward_state/logs
ATS=/root/ats/scripts
PY=/usr/bin/python3
mkdir -p "$LOGD"
TS=$(date -u '+%Y%m%dT%H%M%SZ')

relaunch() {  # name, ps-pattern, cmd
  NAME=$1; PAT=$2; CMD=$3
  N=$(ps w | grep -E "$PAT" | grep -v grep | wc -l)
  if [ "$N" -ge 1 ]; then
    echo "KEEP $NAME (already running x$N)"
  else
    echo "LAUNCH $NAME: $CMD"
    eval "$CMD"
    sleep 1
    N2=$(ps w | grep -E "$PAT" | grep -v grep | wc -l)
    echo "  -> post-launch instances: $N2"
  fi
}

echo "=== v76 relaunch-if-dead $TS ==="
relaunch engine    "[v]701_forward_engine" \
  "nohup $PY $ATS/v701_forward_engine.py --loop --cycle-seconds 60 --hours 24 >> $LOGD/v702_engine.log 2>&1 &"
relaunch watch     "[v]70_watch.py" \
  "nohup $PY $ATS/v70_watch.py --hours 24 >> $LOGD/v70_watch.log 2>&1 &"
echo
echo "=== post-state ==="
sleep 3
ps w | grep -E "[v]701_forward_engine|[v]70_watch" | head -5
echo
echo "engine log tail:"; tail -3 "$LOGD/v702_engine.log" 2>/dev/null
echo "watch log tail:";  tail -3 "$LOGD/v70_watch.log" 2>/dev/null
echo
echo "NOTE: dispatcher runs INSIDE v70_watch per-minute as subprocess (--once);"
echo "no separate dispatcher daemon to relaunch. Engine self-exits at +24h"
echo "(deadline recorded in log line 'loop start')."

#!/bin/sh
# v39.1 AG1 — SUPERVISED PUSHER + WATCHDOG (sandbox side; bounded).
# Runs v14_pusher.py in a restart loop with rate-limited FATAL alerts via the
# device alerts.reporter (R19 one-channel daemon), plus a watchdog that TGs when
# the pusher heartbeat goes stale. All alerts rate-limited (>=1800s between).
# Secrets never printed; alerts go through the device reporter (creds stay there).
PUSH_DIR=/home/z/my-project/repo-work/Auto_Trade_Skill
LOG=/home/z/my-project/pusher_v39.log
HB=/home/z/my-project/.pusher_v39_hb
ALERT_TS=/home/z/my-project/.pusher_v39_last_alert
MAX_CONSEC_FAILS=6
FATAL_TG_RATE=1800

tg_alert() {
  NOW=$(date +%s)
  LAST=$(cat "$ALERT_TS" 2>/dev/null || echo 0)
  AGE=$((NOW - LAST))
  [ "$AGE" -lt "$FATAL_TG_RATE" ] && return 0
  echo "$NOW" > "$ALERT_TS"
  echo "$1" > /tmp/v39_watchdog_msg.txt
  python3 /home/z/my-project/scripts/v39_watchdog_send.py >/dev/null 2>&1
}

echo "$(date -u +%FT%TZ) AG1 supervisor start (pid $$)" >> "$LOG"
(
  while true; do
    sleep 300
    NOW=$(date +%s)
    HB_AGE=$((NOW - $(stat -c %Y "$HB" 2>/dev/null || echo 0)))
    if [ "$HB_AGE" -gt 1500 ]; then
      echo "$(date -u +%FT%TZ) WATCHDOG: pusher heartbeat stale ${HB_AGE}s" >> "$LOG"
      tg_alert "pusher heartbeat stale ${HB_AGE}s (supervisor alive, restarting)"
    fi
  done
) &
WATCHDOG_PID=$!
CONSEC=0
while true; do
  echo "$(date -u +%FT%TZ) pusher start (consec_fail=$CONSEC)" >> "$LOG"
  touch "$HB"
  python3 "$PUSH_DIR/scripts/v14_pusher.py" --every 300 --resume >> "$LOG" 2>&1 &
  PUID=$!
  # heartbeat touch loop while the pusher runs
  (
    while kill -0 "$PUID" 2>/dev/null; do
      touch "$HB"
      sleep 60
    done
  ) &
  HBLOOP=$!
  wait "$PUID"
  RC=$?
  kill "$HBLOOP" 2>/dev/null
  if [ "$RC" -eq 0 ]; then
    CONSEC=0
    echo "$(date -u +%FT%TZ) pusher exited rc=0 (graceful; restart in 30s)" >> "$LOG"
    sleep 30
  else
    CONSEC=$((CONSEC + 1))
    echo "$(date -u +%FT%TZ) pusher FATAL rc=$RC (consec=$CONSEC)" >> "$LOG"
    tg_alert "pusher FATAL rc=$RC consecutive=$CONSEC"
    if [ "$CONSEC" -ge "$MAX_CONSEC_FAILS" ]; then
      echo "$(date -u +%FT%TZ) backoff 900s (max consec fails)" >> "$LOG"
      sleep 900
      CONSEC=$((MAX_CONSEC_FAILS - 2))
    else
      sleep 60
    fi
  fi
done

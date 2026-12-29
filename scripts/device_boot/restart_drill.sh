#!/bin/sh
# v64 RA1 RESTART DRILL (honest rewrite of v62 RB2 drill).
# Proves UNATTENDED recovery of X + MT5 + EA + 15557 after a REAL dirty kill:
#   1. capture pre-state (terminal64 pid, ports)
#   2. REAL kill: wineserver -k + pkill terminal64 (dirty shutdown, like a crash)
#   3. supervisorctl restart slim x11vnc metatrader
#   4. BOUNDED waits, each condition explicitly re-checked:
#      x_up: /tmp/.X11-unix/X0 socket + /var/run/slim.auth (auth_up fixes v62 bug
#            where auth_up was never set)
#      mt5_up: a NEW terminal64 pid (different from pre-kill pid)
#      p15557: LISTEN after the kill (v62 bug: checked before anything restarted)
#      ea_init: an 'INIT OK' line in TODAY'S MQL5/Experts log TIMESTAMPED AFTER
#            drill start (v62 bug: cumulative daily log false-positived)
#   5. verdict JSON -> data/forward/reports/v64_restart_drill.json (pusher-whitelisted)
# NO order path anywhere; reads only process/port/log state.
set -u
OUT=/root/forward_state/data/forward/reports/v64_restart_drill.json
LOG=/root/forward_state/data/forward/reports/v64_restart_drill.log
TS=$(date -u +%FT%TZ)
T0=$(date -u +%H%M%S)
say() { echo "$(date -u +%FT%TZ) $*" | tee -a "$LOG"; }

PRE_PID=$(pgrep -f "terminal6[4]" | head -1)
say "drill begin (pre terminal64 pid=${PRE_PID:-none})"

# REAL dirty kill (supervisor stop alone is escaped by wine re-parenting)
/usr/bin/wineserver -k 2>/dev/null
pkill -f "terminal6[4]" 2>/dev/null
sleep 3
say "wine killed; supervisorctl restart slim x11vnc metatrader"
supervisorctl restart slim x11vnc metatrader || say "supervisorctl restart rc=$? (logged verbatim)"

# bounded waits (up to 300s)
x_up=0; auth_up=0; mt5_up=0; p15557=0; ea_init=0
i=0
while [ $i -lt 300 ]; do
  [ -S /tmp/.X11-unix/X0 ] && x_up=1
  [ -f /var/run/slim.auth ] && auth_up=1
  NEW_PID=$(pgrep -f "terminal6[4]" | head -1)
  if [ -n "$NEW_PID" ] && [ "$NEW_PID" != "$PRE_PID" ]; then mt5_up=1; fi
  if [ "$x_up" = 1 ] && [ "$auth_up" = 1 ] && [ "$mt5_up" = 1 ]; then break; fi
  sleep 2; i=$((i+2))
done
i=0
while [ $i -lt 180 ]; do
  if netstat -tln 2>/dev/null | grep -q ':15557'; then p15557=1; break; fi
  sleep 2; i=$((i+2))
done
# EA INIT OK with timestamp AFTER drill start (same-day HH:MM:SS compare)
TODAY=$(date -u +%Y%m%d)
LOGF="/root/Metatrader/MQL5/Logs/${TODAY}.log"
[ -f "$LOGF" ] || LOGF="/root/.wine/drive_c/Program Files/MetaTrader 5/MQL5/Logs/${TODAY}.log"
if [ -f "$LOGF" ]; then
  # bounded re-check (<=60s): the INIT OK line flushes to the log file a few
  # seconds AFTER the 15557 socket appears (log flush latency, verbatim 18:13Z
  # run: port=1 but ea_init=0 at verdict time).
  j=0
  while [ $j -lt 60 ]; do
    LAST_INIT=$(tr -d "\000\r" < "$LOGF" | grep "INIT OK" | tail -1 | grep -oE "[0-9]{2}:[0-9]{2}:[0-9]{2}" | tr -d ":")
    [ -n "$LAST_INIT" ] || LAST_INIT=0
    if [ "$LAST_INIT" -ge "$T0" ]; then ea_init=1; break; fi
    sleep 2; j=$((j+2))
  done
fi

verdict="PASS"
[ "$x_up" = 1 ] || verdict="FAIL"
[ "$auth_up" = 1 ] || verdict="FAIL"
[ "$mt5_up" = 1 ] || verdict="FAIL"
[ "$p15557" = 1 ] || verdict="FAIL"
[ "$ea_init" = 1 ] || verdict="PARTIAL(EA-init-unverified)"

mkdir -p "$(dirname "$OUT")"
cat > "$OUT.tmp" <<EOF
{"utc":"$TS","verdict":"$verdict","x_socket":$x_up,"slim_auth":$auth_up,"terminal64_new_pid_differs":$mt5_up,"port_15557":$p15557,"experts_init_after_start":$ea_init,"pre_pid":"${PRE_PID:-none}","drill":"wineserver -k + restart slim+x11vnc+metatrader; NEVER Redeploy","orders_sent":0}
EOF
mv "$OUT.tmp" "$OUT"
say "drill verdict: $verdict"
exit 0

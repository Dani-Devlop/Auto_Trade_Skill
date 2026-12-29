#!/bin/sh
# v62 RB2 RESTART DRILL — proves X + MT5 + EA + 15557 recover UNATTENDED.
# Restart-only (NEVER Redeploy, R92/R91 lineage): slim + x11vnc + metatrader.
# Verdict JSON -> /root/forward_state/data/forward/reports/v62_restart_drill.json
# (data/forward/reports/ is pusher-whitelisted => verdict reaches origin).
# NO order path anywhere; reads only process/port/log state.
set -u
OUT=/root/forward_state/data/forward/reports/v62_restart_drill.json
LOG=/root/forward_state/data/forward/reports/v62_restart_drill.log
TS=$(date -u +%FT%TZ)

say() { echo "$TS $*" | tee -a "$LOG"; }

say "drill begin: supervisorctl restart slim x11vnc metatrader"
supervisorctl restart slim x11vnc metatrader || say "supervisorctl restart rc=$? (logged verbatim)"

# bounded waits
x_up=0; auth_up=0; mt5_up=0; ea_init=0; p15557=0
i=0
while [ $i -lt 180 ]; do
  [ -S /tmp/.X11-unix/X0 ] && [ -f /var/run/slim.auth ] && x_up=1
  pgrep -f 'terminal64' >/dev/null 2>&1 && mt5_up=1
  if [ "$x_up" = 1 ] && [ "$mt5_up" = 1 ]; then break; fi
  sleep 2; i=$((i+2))
done
i=0
while [ $i -lt 120 ]; do
  if ss -ltn 2>/dev/null | grep -q ':15557'; then p15557=1; break; fi
  sleep 2; i=$((i+2))
done
# Experts log "INIT OK" (v64 RA1 path FIX: portable layout is the LIVE one —
# /root/Metatrader/MQL5/Logs/<date>.log; the v62 path pointed at the non-portable
# wine 'Program Files' layout and always missed => PARTIAL verdicts. UTF-16LE:
# strip NULs before grep; accept both 'initialized' and 'INIT OK').
TODAY=$(date -u +%Y%m%d)
LOGF="/root/Metatrader/MQL5/Logs/${TODAY}.log"
[ -f "$LOGF" ] || LOGF="/root/.wine/drive_c/Program Files/MetaTrader 5/MQL5/Logs/${TODAY}.log"
[ -f "$LOGF" ] && tr -d "\000" < "$LOGF" | grep -qE 'initialized|INIT OK' && ea_init=1

verdict="PASS"
[ "$x_up" = 1 ] || verdict="FAIL"
[ "$mt5_up" = 1 ] || verdict="FAIL"
[ "$p15557" = 1 ] || verdict="FAIL"
[ "$ea_init" = 1 ] || verdict="PARTIAL(EA-log-unverified)"

mkdir -p "$(dirname "$OUT")"
cat > "$OUT.tmp" <<EOF
{"utc":"$TS","verdict":"$verdict","x_socket":$x_up,"slim_auth":$auth_up,"terminal64":$mt5_up,"port_15557":$p15557,"experts_initialized":$ea_init,"drill":"restart slim+x11vnc+metatrader; NEVER Redeploy","orders_sent":0}
EOF
mv "$OUT.tmp" "$OUT"
say "drill verdict: $verdict"
exit 0

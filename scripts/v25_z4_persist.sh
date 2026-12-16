#!/bin/sh
# v25 Z4 STEP3: persistence loops — re-CONFIG subscription loop (instance-2 quotes) + boot_restore extension
# Changes (R4 verbatim):
#   NEW /root/src/v25_resub_loop.sh + persistent setsid loop (re-runs CONFIG probe for the 4
#       Track A/B symbols every 900s + appends a spread snapshot via existing sweep tool;
#       subscription is session-scoped per Y3 finding)
#   EXTENDED /root/boot_restore.sh: appends instance-3 relaunch + resub loop relaunch lines
#       (idempotent markers; existing lines untouched)
#   NEW /root/src/v25_resub_loop.log, snapshots appended to /root/src/broker_spread_snapshots.jsonl
set -e
echo "[z4-persist] $(date -u +%Y-%m-%dT%H:%M:%SZ) start"

cat > /root/src/v25_resub_loop.sh <<'EOF'
#!/bin/sh
# v25: persistent Market-Watch re-subscription loop (instance-2, session-scoped quotes).
# Every 900s: CONFIG {symbol} for the 4 Track A/B symbols (proven op, ERR_SUCCESS) then
# one sweep snapshot appended to /root/src/broker_spread_snapshots.jsonl.
LOG=/root/src/v25_resub_loop.log
SAY() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*" >>"$LOG"; }
while :; do
  for SYM in EURUSD XAUUSD XAGUSD CHFJPY; do
    python3 /root/src/v24_y1_config_probe.py "$SYM" >>"$LOG" 2>&1 || SAY "CONFIG_FAIL $SYM"
    sleep 2
  done
  python3 /root/src/v24_y1_sweep.py >>"$LOG" 2>&1 || SAY "SWEEP_FAIL"
  SAY "resub cycle done"
  sleep 900
done
EOF
chmod 700 /root/src/v25_resub_loop.sh

# start loop if not already running (idempotent)
if ! pgrep -f 'v25_resub_loop.sh' >/dev/null 2>&1; then
  setsid nohup /root/src/v25_resub_loop.sh </dev/null >/dev/null 2>&1 &
  sleep 1
  pgrep -f 'v25_resub_loop.sh' >/dev/null 2>&1 && echo "[z4-persist] resub loop STARTED" || echo "[z4-persist] RESUB_LOOP_FAILED_TO_START"
else
  echo "[z4-persist] resub loop already running"
fi

# extend boot_restore.sh (idempotent marker append)
if ! grep -q 'v25-instance-3' /root/boot_restore.sh 2>/dev/null; then
  cat >> /root/boot_restore.sh <<'EOF'

# ===== v25 Z4 (2026-12-16): instance-3 AgentBridge file-IPC DATA-ONLY + resub loop =====
# v25-instance-3
if [ -x /root/launch_mt5_inst3.sh ]; then
  sh /root/launch_mt5_inst3.sh >>/root/src/boot_restore.log 2>&1
  echo "[boot_restore] instance-3 (AgentBridge) relaunch issued"
fi
# v25-instance-3
if [ -x /root/src/v25_resub_loop.sh ]; then
  pgrep -f 'v25_resub_loop.sh' >/dev/null 2>&1 || setsid nohup /root/src/v25_resub_loop.sh </dev/null >/dev/null 2>&1 &
  echo "[boot_restore] resub loop ensured"
fi
EOF
  echo "[z4-persist] boot_restore.sh EXTENDED (instance-3 + resub loop)"
else
  echo "[z4-persist] boot_restore.sh already has v25 block"
fi

tail -6 /root/boot_restore.sh
echo "[z4-persist] done"

#!/bin/sh
# PHASE 6A-FULL-TAKEOVER (v54.3) — supervised hourly gate-monitor loop (TC1).
# Process loop (NOT cron/scheduled task; R97 compliant). Runs the canonical
# gate monitor every 3600s; fire-on-live-cross only (R50); no order path.
PY=/usr/bin/python3
cd /root/ats || exit 2
export PATH="/usr/bin:/usr/sbin:/bin:/sbin:$PATH"
while true; do
  echo "=== gate_loop cycle $(date -u '+%Y-%m-%dT%H:%M:%SZ') ==="
  $PY scripts/v313l_gate_monitor.py >> /root/forward_state/gate_loop.log 2>&1
  echo "=== gate_loop cycle done rc=$? $(date -u '+%Y-%m-%dT%H:%M:%SZ') ===" >> /root/forward_state/gate_loop.log
  sleep 3600
done

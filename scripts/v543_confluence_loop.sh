#!/bin/sh
# PHASE 6A-FULL-TAKEOVER (v54.3) — supervised confluence journaler loop (TF0).
# Process loop (NOT cron; R97). Journaler is offset-aware (torn-line R193 safe);
# a fast 120s cadence is cheap and keeps FORWARD-ONLY confluence current.
PY=/usr/bin/python3
cd /root/ats || exit 2
export PATH="/usr/bin:/usr/sbin:/bin:/sbin:$PATH"
while true; do
  echo "=== confluence cycle $(date -u '+%Y-%m-%dT%H:%M:%SZ') ==="
  $PY scripts/v52_confluence_journaler.py >> /root/forward_state/confluence_loop.log 2>&1
  echo "=== confluence cycle done rc=$? $(date -u '+%Y-%m-%dT%H:%M:%SZ') ===" >> /root/forward_state/confluence_loop.log
  sleep 120
done

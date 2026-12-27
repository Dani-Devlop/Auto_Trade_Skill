#!/bin/sh
# PHASE 6A-FULL-TAKEOVER (v54.3) — supervised on-chain collector loop (TF0/TC4).
# Process loop (NOT cron; R97). One canonical collector pass every 900s.
# Fail-closed per R202: on failure the journaler sees stale state and confluence
# cannot fire. Provenance is committed by the collector itself.
PY=/usr/bin/python3
cd /root/ats || exit 2
export PATH="/usr/bin:/usr/sbin:/bin:/sbin:$PATH"
while true; do
  echo "=== onchain cycle $(date -u '+%Y-%m-%dT%H:%M:%SZ') ==="
  $PY scripts/v52_onchain_collector.py >> /root/forward_state/onchain_loop.log 2>&1
  echo "=== onchain cycle done rc=$? $(date -u '+%Y-%m-%dT%H:%M:%SZ') ===" >> /root/forward_state/onchain_loop.log
  sleep 900
done

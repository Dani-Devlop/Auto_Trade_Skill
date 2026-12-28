#!/bin/sh
# PHASE 6C-FULL (v56.1) — supervised news-veto journal loop (RF2).
# Process loop (NOT cron; R97). One journaling pass every 900s.
# JOURNAL-ONLY enforcement (R222: vol/regime veto legs stay OFF per the
# v541_nv7 ON/OFF verdict); calendar state fail-closed for downstream
# stricter-only consumers. No order APIs in the layer (NV8 invariants).
PY=/usr/bin/python3
cd /root/ats || exit 2
export PATH="/usr/bin:/usr/sbin:/bin:/sbin:$PATH"
while true; do
  echo "=== news_veto cycle $(date -u '+%Y-%m-%dT%H:%M:%SZ') ==="
  $PY scripts/v561_news_veto_run.py >> /root/forward_state/news_veto_loop.log 2>&1
  echo "=== news_veto cycle done rc=$? $(date -u '+%Y-%m-%dT%H:%M:%SZ') ===" >> /root/forward_state/news_veto_loop.log
  sleep 900
done

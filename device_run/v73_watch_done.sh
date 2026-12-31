#!/bin/sh
# v73 bounded completion watcher (R97-compliant: event-driven, self-terminating, 9h cap).
# Waits for the v75 mine chain (MD 240min + MF 240min) to emit V75_MINE_CHAIN_DONE,
# then runs MF harvest + WF-new on all enqueued passers + final v73 harvest aggregate.
cd /root/ats || exit 1
LOG=/root/forward_state/logs/v73_watch_done.log
echo "watcher start $(date -u +%FT%TZ)" >> "$LOG"
i=0
while [ $i -lt 54 ]; do
  grep -q V75_MINE_CHAIN_DONE /root/forward_state/logs/v75_mine_chain.log && break
  sleep 600
  i=$((i+1))
done
if grep -q V75_MINE_CHAIN_DONE /root/forward_state/logs/v75_mine_chain.log; then
  echo "chain done detected $(date -u +%FT%TZ)" >> "$LOG"
  python3.8 device_run/v75_md_harvest.py  >> "$LOG" 2>&1
  python3.8 device_run/v75_mf_harvest.py  >> "$LOG" 2>&1
  python3.8 scripts/v73_wf_new.py --budget-min 40 >> "$LOG" 2>&1
  python3.8 scripts/v73_harvest.py --final >> "$LOG" 2>&1
  echo "V73_HARVEST_DONE at $(date -u +%FT%TZ)" >> "$LOG"
else
  echo "watcher cap 9h reached WITHOUT chain completion $(date -u +%FT%TZ)" >> "$LOG"
fi

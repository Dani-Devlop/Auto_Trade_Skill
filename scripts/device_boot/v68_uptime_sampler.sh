#!/bin/sh
# v68 IA2 bounded stability sampler: 75 samples x 60s (>=60min window required
# by MISSION IA2) then SELF-TERMINATES. Single bounded run — NOT a recurring
# scheduled task (R97): it is launched once per cycle with nohup and ends itself.
# Samples: supervisor RUNNING/FATAL counts, 15557 listener, loadavg, and the
# terminal64 RSS baseline (memory-growth guard). Order-free, read-only.
LOG=/root/forward_state/data/forward/reports/v68_uptime_probe.jsonl
i=0
while [ $i -lt 75 ]; do
  RUN=$(supervisorctl status 2>/dev/null | grep -c RUNNING)
  FAT=$(supervisorctl status 2>/dev/null | grep -c FATAL)
  P57=$(netstat -tln 2>/dev/null | grep -c ":15557 ")
  LD=$(cut -d" " -f1-3 /proc/loadavg 2>/dev/null)
  RSS=$(ps -o rss=,args= 2>/dev/null | grep "terminal6[4]" | grep -v grep | awk '{print $1}' | head -1)
  CPU=$(ps -o pcpu=,args= 2>/dev/null | grep "terminal6[4]" | grep -v grep | awk '{print $1}' | head -1)
  echo "{\"utc\":\"$(date -u +%FT%TZ)\",\"sup_running\":$RUN,\"sup_fatal\":$FAT,\"p15557\":$P57,\"loadavg\":\"$LD\",\"term_rss_kb\":${RSS:-0},\"term_cpu_pct\":${CPU:-0}}" >> "$LOG"
  sleep 60
  i=$((i + 1))
done
echo "{\"utc\":\"$(date -u +%FT%TZ)\",\"sampler\":\"self-terminated after 75 samples\"}" >> "$LOG"

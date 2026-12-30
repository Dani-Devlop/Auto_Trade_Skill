#!/bin/sh
# v68 IA2 bounded stability sampler: 75 samples x 60s (>=60min window required
# by MISSION IA2) then SELF-TERMINATES. Single bounded run — NOT a recurring
# scheduled task (R97): it is launched once per cycle with nohup and ends itself.
# Samples: supervisor RUNNING/FATAL counts, 15557 listener, loadavg, and the
# terminal64 RSS baseline (memory-growth guard; busybox ps prints human units
# e.g. "221m" — recorded verbatim as term_rss). Order-free, read-only.
# v68 IA2 FIX1: busybox ps has no pcpu and no "-o rss=,args=" — use
# "ps -o rss,args" and grep; term_cpu_pct dropped (honest: unavailable).
LOG=/root/forward_state/data/forward/reports/v68_uptime_probe.jsonl
i=0
while [ $i -lt 75 ]; do
  RUN=$(supervisorctl status 2>/dev/null | grep -c RUNNING)
  FAT=$(supervisorctl status 2>/dev/null | grep -c FATAL)
  P57=$(netstat -tln 2>/dev/null | grep -c ":15557 ")
  LD=$(cut -d" " -f1-3 /proc/loadavg 2>/dev/null)
  RSS=$(ps -o rss,args 2>/dev/null | grep "terminal6[4]" | grep -v grep | head -1 | awk '{print $1}')
  echo "{\"utc\":\"$(date -u +%FT%TZ)\",\"sup_running\":$RUN,\"sup_fatal\":$FAT,\"p15557\":$P57,\"loadavg\":\"$LD\",\"term_rss\":\"${RSS:-n/a}\"}" >> "$LOG"
  sleep 60
  i=$((i + 1))
done
echo "{\"utc\":\"$(date -u +%FT%TZ)\",\"sampler\":\"self-terminated after 75 samples\"}" >> "$LOG"

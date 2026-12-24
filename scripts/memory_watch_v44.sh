#!/bin/sh
# R98 memory ledger watcher v2: 80 samples x 60s, self-contained log
LOG=/root/forward_state/logs/memory_watch_v44.log
i=0
while [ $i -lt 80 ]; do
  ts=$(date -u '+%FT%TZ')
  cur=$(cat /sys/fs/cgroup/memory.current 2>/dev/null)
  anon=$(awk '/^anon/{print $2}' /sys/fs/cgroup/memory.stat 2>/dev/null)
  ok=$(awk '/oom_kill/{print $2}' /sys/fs/cgroup/memory.events 2>/dev/null)
  st=$(supervisorctl status metatrader 2>/dev/null | awk '{print $2}')
  t64rss=0; t64n=0
  for pr in /proc/[0-9]*; do
    c=$(cat "$pr/comm" 2>/dev/null)
    case "$c" in
      terminal64*) r=$(awk '/^VmRSS:/{print $2}' "$pr/status" 2>/dev/null); t64rss=$((t64rss + ${r:-0})); t64n=$((t64n+1)) ;;
    esac
  done
  p15557=$(netstat -tln 2>/dev/null | grep -c ':15557 ')
  echo "$ts cur=$cur anon=$anon oom_kill=$ok mt5=$st term64_n=$t64n term64_rss_kb=$t64rss p15557=$p15557" >> "$LOG"
  i=$((i+1)); sleep 60
done
echo "WATCHER DONE $(date -u '+%FT%TZ')" >> "$LOG"

#!/bin/sh
D="/root/.wine/drive_c/users/root/Application Data/MetaQuotes/Terminal/Common/Files/bridge"
echo "=== bridge dir ==="; ls -la "$D" 2>/dev/null
echo "=== heartbeat (PII-masked) ==="
sed 's/"login":[0-9]*/"login":***MASKED/; s/"name":"[^"]*"/"name":"***MASKED"/' "$D/bridge_alive.json" 2>/dev/null
echo "=== M1 files ==="
for f in "$D"/M1_*.csv; do
  [ -f "$f" ] && echo "$f: $(wc -l < "$f") lines, mtime $(stat -c %y "$f" | cut -c1-19)"
done
echo "=== inst3 log tail ==="; tail -5 /root/src/mt5_inst3.log 2>/dev/null
echo "=== mem ==="; free -m | head -2 | tail -1
echo "=== procs ==="; ps -eo pid,args | grep terminal64 | grep -v grep

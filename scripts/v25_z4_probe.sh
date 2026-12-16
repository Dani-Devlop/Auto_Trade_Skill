#!/bin/sh
# v25 Z4 probe: container health + instance-2/instance-3 + AgentBridge state (read-only)
echo "=== uptime/mem ==="; uptime; free -m | head -2
echo "=== sshd ==="; pgrep -a sshd | head -3
echo "=== supervisord ==="; pgrep -a supervisord | head -3
echo "=== wine processes ==="; ps aux | grep -iE "wine|Metatrader" | grep -v grep | awk '{print $2, $11, $12, $13, $14}' | head -12
echo "=== ports ==="; netstat -tlnp 2>/dev/null | grep -E "15557|5900|3389" || ss -tlnp 2>/dev/null | grep -E "15557|5900|3389"
echo "=== /root layout ==="; ls /root/ | head -20
echo "=== Metatrader dirs ==="; ls -d /root/Metatrader* 2>/dev/null
echo "=== instance dirs in wine prefix ==="; ls "/root/.wine/drive_c/Program Files/MetaTrader 5" 2>/dev/null | head -5; ls "/root/.wine/drive_c/users/root/Application Data/MetaQuotes/Terminal" 2>/dev/null
echo "=== launch scripts ==="; ls -la /root/*.sh 2>/dev/null
echo "=== boot_restore.sh ==="; cat /root/boot_restore.sh 2>/dev/null
echo "=== src dir ==="; ls -la /root/src/ 2>/dev/null | head -20
echo "=== mt5_login.ini files ==="; find /root -maxdepth 3 -name "mt5_login.ini" 2>/dev/null
echo "=== terminal instances hash dirs ==="; for d in /root/.wine/drive_c/users/root/Application\ Data/MetaQuotes/Terminal/*/; do echo "$d"; ls "$d" 2>/dev/null | head -4; done
echo "=== bridge file-IPC dir (FILE_COMMON) ==="; ls -la "/root/.wine/drive_c/users/root/Application Data/MetaQuotes/Terminal/Common/Files/bridge/" 2>/dev/null
echo "=== AgentBridge compile artifact ==="; ls -la /root/Metatrader2/MQL5/Experts/AgentBridge.ex5 2>/dev/null; sha256sum /root/Metatrader2/MQL5/Experts/AgentBridge.ex5 2>/dev/null
echo "=== M1 csv files anywhere ==="; find /root -name "M1_*.csv" -newer /root/boot_restore.sh 2>/dev/null | head; find "/root/.wine/drive_c/users/root/Application Data/MetaQuotes/Terminal/Common/Files" -name "*.csv" 2>/dev/null | head
echo "=== heartbeat evidence ==="; cat "/root/.wine/drive_c/users/root/Application Data/MetaQuotes/Terminal/Common/Files/bridge/bridge_alive.json" 2>/dev/null | head -5
echo "=== log tails (instance dirs) ==="; for d in /root/.wine/drive_c/users/root/Application\ Data/MetaQuotes/Terminal/*/; do j="$d/logs"; latest=$(ls -t "$j" 2>/dev/null | head -1); if [ -n "$latest" ]; then echo "--- $d/logs/$latest (tail)"; tail -8 "$j/$latest" 2>/dev/null; fi; done

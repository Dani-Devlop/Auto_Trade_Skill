#!/bin/sh
echo "=== launch_mt5.sh ==="; cat /root/launch_mt5.sh
echo "=== Metatrader (instance-1 install) ==="; ls /root/Metatrader/ 2>/dev/null | head -12
echo "=== Metatrader2 (instance-2 install) ==="; ls /root/Metatrader2/ 2>/dev/null | head -12
echo "=== disk ==="; df -h / | tail -2
echo "=== Metatrader2 ini (masked) ==="; sed 's/^Login=.*/Login=***MASKED/; s/^Password=.*/Password=***MASKED/' /root/Metatrader2/mt5_login.ini
echo "=== Presets dir ==="; ls /root/Metatrader2/MQL5/Presets/ 2>/dev/null | head
echo "=== terminal64 binaries ==="; ls -la /root/Metatrader*/terminal64.exe 2>/dev/null
echo "=== instance-2 data dir config ==="; ls /root/.wine/drive_c/users/root/Application\ Data/MetaQuotes/Terminal/39F725282D4C2F56B1C351D400FC0D3C/config/ 2>/dev/null
echo "=== 99F16BB0 dir deeper ==="; ls -la /root/.wine/drive_c/users/root/Application\ Data/MetaQuotes/Terminal/99F16BB0F943D728FF1E6FC0716B4808/ 2>/dev/null
echo "=== ps wine detail ==="; ps -eo pid,args | grep -iE "terminal|metaeditor" | grep -v grep | head -6
echo "=== which wine ==="; ls /root/wine-edge/usr/bin/wine 2>/dev/null && /root/wine-edge/usr/bin/wine --version 2>/dev/null | head -1
echo "=== Xvfb/X ==="; pgrep -a Xvfb | head -2; pgrep -a x11vnc | head -2

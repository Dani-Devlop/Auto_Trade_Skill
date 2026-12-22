#!/bin/sh
# PA1 root-cause deepening: stub check + envstart + real FATAL stdout
echo "=== MARKER v42_pa1b_rootcause v1 ==="
date -u '+DEVICE_UTC %Y-%m-%dT%H:%M:%SZ'
echo "--- binary sizes (stub?) ---"
ls -la /root/Metatrader/*.exe /root/Metatrader/logs 2>/dev/null | head -10
echo "--- terminal64.exe first bytes ---"
head -c 160 /root/Metatrader/terminal64.exe | od -c | head -8
echo "--- start.sh ---"
cat /root/start.sh 2>/dev/null
echo "--- x11vnc-session.sh ---"
cat /root/x11vnc-session.sh 2>/dev/null
echo "--- envstart stanza + what it runs ---"
sed -n '/program:envstart/,/^\[/p' /etc/supervisord.conf | head -12
echo "--- metatrader supervisor stdout tail (REAL fatal evidence) ---"
supervisorctl tail metatrader stdout 2>&1 | tail -30
echo "--- supervisorctl tail metatrader stderr ---"
supervisorctl tail metatrader stderr 2>&1 | tail -10
echo "--- wine prefix drive_c ---"
ls /root/.wine/drive_c/ 2>/dev/null | head -8
ls /root/.wine/drive_c/Program\ Files/ 2>/dev/null | head -8
echo "--- envstart history/log artifacts ---"
ls -la /root/.cache 2>/dev/null | head -8
cat /root/.ash_history 2>/dev/null | head -40
echo "=== END v42_pa1b_rootcause v1 ==="

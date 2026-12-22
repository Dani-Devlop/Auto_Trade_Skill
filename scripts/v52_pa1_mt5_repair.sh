#!/bin/sh
# PHASE 3P (v42) PA1 — MT5 REPAIR batch (device-side, run over SSH stdin).
# Read-only diagnosis FIRST, then bounded fixes only (no secrets touched; R87).
echo "=== MARKER v42_pa1_mt5_repair v1 ==="
date -u '+DEVICE_UTC %Y-%m-%dT%H:%M:%SZ'
echo "--- supervisord config ---"
grep -E '^\[supervisord\]|^logfile|^loglevel|^nodaemon' /etc/supervisord.conf 2>/dev/null | head -6
grep -E '^\[program' /etc/supervisord.conf 2>/dev/null
echo "--- logdir candidates ---"
ls -la /var/log/supervisor/ 2>/dev/null || true
ls -la /var/log/supervisord.log 2>/dev/null || true
LOGD=$(grep -E '^logfile=' /etc/supervisord.conf 2>/dev/null | head -1 | cut -d= -f2)
echo "supervisord logfile=$LOGD"
echo "--- metatrader stanza ---"
sed -n '/program:metatrader/,/^\[/p' /etc/supervisord.conf 2>/dev/null | head -14
echo "--- metatrader FATAL evidence (log tail) ---"
for f in /var/log/supervisor/metatrader*.log* /var/log/supervisord.log "$LOGD"; do
  [ -f "$f" ] && { echo "== $f =="; tail -n 40 "$f" 2>/dev/null; }
done
echo "--- wine / mt5 filesystem state ---"
ls -la /root/Metatrader/terminal64.exe 2>/dev/null || echo "terminal64.exe MISSING"
ls -d /root/.wine 2>/dev/null || echo "/root/.wine MISSING (fresh image default)"
ls /root/Metatrader/ 2>/dev/null | head -10
which wine 2>/dev/null; wine --version 2>/dev/null || echo "wine not runnable"
echo "--- display state ---"
echo "DISPLAY=$DISPLAY"
ps aux 2>/dev/null | grep -E 'Xorg|Xvfb|slim|x11vnc|xvnc' | grep -v grep | head -6
netstat -tln 2>/dev/null | grep -E ':5900|:6900|:15557' || echo "no 5900/6900/15557 listeners"
echo "--- 6900 web client diag ---"
ls /usr/share/novnc 2>/dev/null | head -3 || echo "no /usr/share/novnc"
ps aux 2>/dev/null | grep -iE 'novnc|websock' | grep -v grep | head -3
echo "--- BOUNDED FIXES ---"
mkdir -p /root/.wine
if [ -x /root/Metatrader/terminal64.exe ] || ls /root/Metatrader/terminal64.exe >/dev/null 2>&1; then
  echo "terminal64.exe present -> supervisorctl restart metatrader"
  supervisorctl restart metatrader 2>&1
else
  echo "terminal64.exe MISSING -> restore needed per PA2 (repo scripts/launch_mt5.sh + image files)"
fi
sleep 15
echo "--- post-fix status ---"
supervisorctl status 2>&1 | head -12
netstat -tln 2>/dev/null | grep -E ':15557|:5900' || echo "15557 still not listening (expected if owner login pending, R87)"
for f in /var/log/supervisor/metatrader*.log*; do
  [ -f "$f" ] && { echo "== post-fix tail $f =="; tail -n 15 "$f" 2>/dev/null; }
done
echo "=== END v42_pa1_mt5_repair v1 ==="

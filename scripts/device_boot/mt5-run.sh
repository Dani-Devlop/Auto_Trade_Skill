#!/bin/sh
# v58 FA3 (R225 FIX MT5) — repo-archived verbatim copy of device /root/mt5-run.sh
# (v64 RA1: archived from device 2026-12-29T16:4xZ so apply_boot_bundle.sh can
# reinstall it at every boot; content unchanged from the deployed v58 FA3 fix.)
# v65 SA0 (R236/R231): credential injection added — /root/mt5-inject.sh replaces
# the __V65_ENV_*__ placeholders in start_bridge.ini from /root/.env (600) BEFORE
# terminal launch, at every boot. Fail-closed (missing .env => placeholders stay
# => login fails => watchdog/restart_drill + TG surface it; nothing fabricated).
# v58 FA3 (R225 FIX MT5): chart-load race recovery + adoption wrapper.
# MT5 build 6416 on wine 4.0.3 races profile-chart load vs symbol sync at
# startup; losing the race logs "error loading chart []" (no chart window).
# Behavior: (1) adopt an already-running terminal64 (wine re-parents, so
# supervisor stops do not kill it); (2) otherwise start terminal64 and retry
# up to 6 times until an instance loads WITHOUT the chart error; (3) stay in
# foreground tracking terminal64 so supervisord reflects true state.
# v65 SA0 (R236/R231): credential injection added - /root/mt5-inject.sh replaces
# the placeholders in start_bridge.ini from /root/.env (600) BEFORE terminal
# launch, at every boot. Fail-closed (missing .env => placeholders stay =>
# login fails => watchdog/restart_drill + TG surface it; nothing fabricated).
# v68 IA0 (R241 boot-order): bounded wait (<=120s) for the X socket AND slim.auth
# before any wine launch — metatrader now starts at priority=30 right after
# x11vnc, so it must gate itself on X readiness instead of relying on
# autorestart retries against a not-yet-up display. Adopt path unchanged.
cd /root/Metatrader
export DISPLAY=:0 WINEPREFIX=/root/.wine XAUTHORITY=/var/run/slim.auth
i=0
while [ $i -lt 120 ]; do
  [ -S /tmp/.X11-unix/X0 ] && [ -f /var/run/slim.auth ] && break
  sleep 1
  i=$((i + 1))
done
LOG=/root/Metatrader/logs/$(date +%Y%m%d).log
if pgrep -f "terminal6[4].exe" >/dev/null 2>&1; then
    echo "[mt5-run] existing terminal64 adopted" >&2
else
    sh /root/mt5-inject.sh /root/Metatrader/start_bridge.ini || echo "[mt5-run] inject FAILED (placeholders left; fail-closed)" >&2
    i=0
    while [ $i -lt 6 ]; do
        i=$((i+1))
        SZ=$(wc -c < "$LOG" 2>/dev/null || echo 0)
        /usr/bin/wine terminal64.exe /portable /config:Z:/root/Metatrader/start_bridge.ini >/dev/null 2>&1 &
        sleep 85
        NSZ=$(wc -c < "$LOG" 2>/dev/null || echo 0)
        if [ "$NSZ" -gt "$SZ" ] && tr -d "\000" < "$LOG" | tail -c +"$((SZ+1))" | grep -q "error loading chart"; then
            echo "[mt5-run] try $i race lost - retry" >&2
            /usr/bin/wineserver -k 2>/dev/null
            sleep 6
            continue
        fi
        echo "[mt5-run] try $i OK" >&2
        break
    done
fi
while pgrep -f "terminal6[4].exe" >/dev/null 2>&1; do sleep 10; done

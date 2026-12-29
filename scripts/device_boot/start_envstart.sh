#!/bin/sh
# v62 RB1 envstart ONESHOT (repo-owned durable version of v58 FA6).
# v58 FA5 root cause: winecfg needs a window; with X down it exited instantly
# and autorestart=true spammed 1-2s respawn loops (116KB stderr).
# This wrapper: export env, bounded wait (<=60s) for X, run winecfg ONCE only
# when the wine prefix is missing, then sleep forever (no churn).
# Pair with supervisord autorestart=false (see supervisord_boot_patch.py).
set -u
export WINEPREFIX=/root/.wine
export WINEARCH=win64
export DISPLAY=:0
if [ ! -f "$WINEPREFIX/system.reg" ]; then
  i=0
  while [ $i -lt 60 ] && [ ! -S /tmp/.X11-unix/X0 ]; do
    sleep 1
    i=$((i + 1))
  done
  winecfg || true
fi
exec sleep infinity

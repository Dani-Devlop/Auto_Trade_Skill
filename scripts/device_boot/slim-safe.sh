#!/bin/sh
# v62 RB1 slim-safe wrapper (repo-owned durable version of v58 FA1).
# Clears stale slim/X locks ONLY when no live process holds them, then exec slim.
# Idempotent, crash-recovery safe, ADDITIVE-ONLY (no daemon is killed here).
set -u
pgrep Xorg >/dev/null 2>&1 || { rm -f /tmp/.X0-lock /tmp/.X11-unix/X0; }
pgrep slim >/dev/null 2>&1 || { rm -f /var/lock/slim.lock; }
exec /usr/bin/slim

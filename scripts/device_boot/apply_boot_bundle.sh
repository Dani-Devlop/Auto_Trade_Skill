#!/bin/sh
# v62 RB1 APPLY — idempotent, additive-only boot bundle installer (device-side).
# Installs wrappers to /root/, runs the supervisord patcher (backup-first),
# wires reread/update, installs the watchdog unit. NEVER restarts sshd
# (an in-cycle sshd restart would cut the operator's session mid-apply).
set -u
ATS=/root/ats
SRC="$ATS/scripts/device_boot"
LOG=/root/forward_state/data/forward/reports/v62_boot_apply.log

say() { echo "$(date -u +%FT%TZ) $*" | tee -a "$LOG"; }

say "v62 RB1 apply begin (idempotent)"

install -m 0755 "$SRC/slim-safe.sh" /root/slim-safe.sh
install -m 0755 "$SRC/x11vnc-session.sh" /root/x11vnc-session.sh
install -m 0755 "$SRC/start_envstart.sh" /root/start_envstart.sh
install -m 0755 "$SRC/dbus-safe.sh" /root/dbus-safe.sh
install -m 0755 "$SRC/mt5-run.sh" /root/mt5-run.sh
install -m 0755 "$SRC/mt5-inject.sh" /root/mt5-inject.sh
install -m 0755 "$SRC/v62_watchdog.py" /root/v62_watchdog.py
install -m 0755 "$SRC/restart_drill.sh" /root/restart_drill.sh
install -m 0755 "$SRC/v68_uptime_sampler.sh" /root/v68_uptime_sampler.sh
say "wrappers installed to /root/ (incl. mt5-run.sh + mt5-inject.sh, v65 SA0; dbus-safe.sh + v68 sampler, v68 IA0)"

python3 "$SRC/supervisord_boot_patch.py" || { say "PATCH REFUSED/FAILED rc=$?"; exit 3; }
supervisorctl reread || true
supervisorctl update || true
say "supervisord reread+update done (watchdog program now supervised)"

say "v62 RB1 apply end"
exit 0

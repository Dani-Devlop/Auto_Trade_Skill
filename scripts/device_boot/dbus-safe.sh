#!/bin/sh
# v58 FD3: dbus wrapper — ensure /run/dbus exists, clear stale pid/socket.
# v68 IA0: repo-archived verbatim copy of device /root/dbus-safe.sh (2026-12-30)
# so apply_boot_bundle.sh reinstalls it at every boot (R231 boot-durable).
# The dbus program now starts FIRST in the boot order (supervisord priority=5,
# v68 IA0 R241) — this wrapper stays crash-recovery safe: it only clears stale
# pid/socket files, never kills live processes (ADDITIVE-ONLY lineage).
mkdir -p /run/dbus
rm -f /var/run/dbus.pid /run/dbus/pid /run/dbus/system_bus_socket 2>/dev/null
exec /usr/bin/dbus-daemon --system --nofork

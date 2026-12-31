#!/bin/sh
# v75 MB4 — WINE-11 BOOT BUNDLE (idempotent; reapplies after Redeploy)
# Guarantees: /opt/wine-edge chroot present (else rebuild per committed procedure),
# proc/sys/dev/tmp/root mounts inside chroot, /usr/bin/wine wrapper (symlink-guarded:
# write-through symlinks is a verified silent no-op hazard on this fs), version 11.x.
set -u
fail() { echo "BUNDLE_FAIL: $1"; exit 1; }
if [ ! -x /opt/wine-edge/usr/bin/wine ]; then
  echo "BUNDLE: chroot missing -> rebuild per scripts/device_boot/v75_a2_install_inner_committed.sh"
  sh /root/ats/scripts/device_boot/v75_a2_install_inner_committed.sh || fail "rebuild failed"
fi
mountpoint -q /opt/wine-edge/proc 2>/dev/null || mount -t proc proc /opt/wine-edge/proc
mountpoint -q /opt/wine-edge/sys 2>/dev/null || mount -t sysfs sys /opt/wine-edge/sys
[ -e /opt/wine-edge/dev/null ] || mount -t devtmpfs dev /opt/wine-edge/dev
mountpoint -q /opt/wine-edge/tmp 2>/dev/null || mount --bind /tmp /opt/wine-edge/tmp
mountpoint -q /opt/wine-edge/root 2>/dev/null || mount --bind /root /opt/wine-edge/root
[ -L /usr/bin/wine ] && rm -f /usr/bin/wine
if [ ! -f /usr/bin/wine ] || ! grep -q "wine-edge" /usr/bin/wine 2>/dev/null; then
  [ -f /usr/bin/wine64 ] || cp -a /usr/bin/wine /usr/bin/wine.old 2>/dev/null || true
  printf '#!/bin/sh\nexec /bin/busybox chroot /opt/wine-edge /usr/bin/wine "$@"\n' > /usr/bin/wine
  chmod +x /usr/bin/wine
fi
V=$(wine --version 2>/dev/null | head -1)
case "$V" in
  wine-11*) echo "BUNDLE_OK $V" ;;
  *) fail "wine version $V not 11.x" ;;
esac

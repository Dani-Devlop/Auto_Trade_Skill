# MB0 WINE-11 INSTALL PROCEDURE RECOVERED VERBATIM — 20261231T110117Z
sources: device_run/v712_a2_install_inner.sh (committed to scripts/device_boot/ this cycle) + docs/bridge/v71_checkpoints/QA0-QA2_selffix.md + QA3-QA4_supervisord_stores.md
procedure (verbatim summary):
1. isolated Alpine-edge root at /opt/wine-edge via apk --root /opt/wine-edge --initdb --no-cache --repository edge/main --repository edge/community wine (signature-verified; --allow-untrusted fallback disclosed)
2. host musl 1.2.1 too old -> explicit-loader path BROKEN (/proc/self/exe breaks -> PE segfault ip=0x11f0) -> solution: busybox chroot /opt/wine-edge /usr/bin/wine (chroot provides edge musl)
3. bind mounts: host /root -> /opt/wine-edge/root, host /tmp -> /opt/wine-edge/tmp (mount --bind via /proc/self/fd); proc/sysfs/devtmpfs inside
4. supervised launch: /bin/busybox chroot /opt/wine-edge /usr/bin/wine /root/Metatrader/terminal64.exe /portable /config:/root/Metatrader/mt5_attach.ini (environment DISPLAY=:0 WINEPREFIX=/root/.wine)
5. wineboot -u prefix init via start.sh (envstart)
journal verbatim proof: 'Windows 10 build 17134 on Wine 11.21' (MT5 6416)

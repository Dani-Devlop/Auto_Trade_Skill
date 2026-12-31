===RA2b CHROOT COMMAND FIX===
Thu Dec 31 06:26:36 UTC 2026
--- chroot path diagnosis ---
/usr/sbin/chroot
ls: /usr/bin/chroot: No such file or directory
ls: /bin/chroot: No such file or directory
/usr/bin/chroot
-rwxr-xr-x    1 root     root        824904 Mar 31  2021 /bin/busybox
BusyBox v1.32.1 () multi-call binary.

--- kill stale wineboot orphan ---
clean
--- patch command to busybox form ---
command=/bin/busybox chroot /opt/wine-edge /usr/bin/wine /root/Metatrader/terminal64.exe /portable /config:/root/Metatrader/mt5_login.ini
--- reread + update + start ---
metatrader: changed
metatrader: stopped
metatrader: updated process group
metatrader: ERROR (already started)
--- status at t+35s ---
dbus                             RUNNING   pid 5, uptime 9:21:12
envstart                         RUNNING   pid 10993, uptime 0:02:09
metatrader                       RUNNING   pid 11048, uptime 0:00:36
slim                             RUNNING   pid 3, uptime 9:21:12
x11vnc                           RUNNING   pid 1454, uptime 8:40:16
--- processes ---
11048 root      0:03 {main} /root/Metatrader/terminal64.exe /portable /config:/root/Metatrader/mt5_login.ini
11050 root      0:01 /usr/lib/wine/../../bin/wineserver
--- MT5 log tail (scrubbed) ---
GE	2	00:28:39.119	Chart	error loading chart []
NR	2	06:22:42.351	Accounts	deleted due security reason
IE	0	06:22:42.590	Terminal	MetaTrader 5 x64 build 6416 started for MetaQuotes Ltd.
DQ	0	06:22:42.592	Terminal	Windows 10 build 17134 on Wine 11.21 Linux 6.18.60-railway, 2 x AMD EPYC 9655P 96-Core, AVX2, 0 / 1 Gb memory, 20 / 24 Gb disk, GMT+0
QG	0	06:22:42.592	Terminal	Z:\root\Metatrader
IF	0	06:22:42.603	MCP	started on 127.0.0.1:22346
DS	1	06:22:45.223	Charts	chart EURUSD,M1: history is not available
KJ	0	06:26:51.301	Terminal	MetaTrader 5 x64 build 6416 started for MetaQuotes Ltd.
RR	0	06:26:51.303	Terminal	Windows 10 build 17134 on Wine 11.21 Linux 6.18.60-railway, 2 x AMD EPYC 9655P 96-Core, AVX2, 0 / 1 Gb memory, 20 / 24 Gb disk, GMT+0
KK	0	06:26:51.303	Terminal	Z:\root\Metatrader
LR	0	06:26:51.327	MCP	started on 127.0.0.1:22346
CG	1	06:26:54.581	Charts	chart EURUSD,M1: history is not available
===RA2b DONE===

===RA1i MT5 REGRESSION UNDER WINE 11.21===
Thu Dec 31 06:22:27 UTC 2026
--- clean any stale wineserver ---
clean
--- launch terminal64 (chroot, background, nohup) ---
launch_pid=10820
--- process check at t+55s ---
10820 root      0:03 {main} /root/Metatrader/terminal64.exe /portable /config:/root/Metatrader/mt5_login.ini
10823 root      0:01 /usr/lib/wine/../../bin/wineserver
--- MT5 terminal log (today, UTF-16 decoded, scrubbed) ---
log: /root/Metatrader/logs/20261231.log
﻿DO	0	00:28:35.630	Terminal	MetaTrader 5 x64 build 6416 started for MetaQuotes Ltd.
HG	0	00:28:35.635	Terminal	Windows 10 build 17134 on Wine 4.0.3 Linux 6.18.60-railway, 2 x Intel Pentium 4  2.40GHz, AVX2, 0 / 1 Gb memory, 21 / 24 Gb disk, admin, GMT+0
CO	0	00:28:35.635	Terminal	Z:\root\Metatrader
KM	0	00:28:35.650	MCP	started on 127.0.0.1:22346
JF	2	00:28:37.093	Terminal	unstable and unsupported Wine 4.0.3 Linux 6.18.60-railway, please upgrade to Wine 11.0 or later
DH	2	00:28:37.093	Terminal	please uninstall and download from https://www.metatrader5.com/en/download the latest version for Linux or Mac
GE	2	00:28:39.119	Chart	error loading chart []
NR	2	06:22:42.351	Accounts	deleted due security reason
IE	0	06:22:42.590	Terminal	MetaTrader 5 x64 build 6416 started for MetaQuotes Ltd.
DQ	0	06:22:42.592	Terminal	Windows 10 build 17134 on Wine 11.21 Linux 6.18.60-railway, 2 x AMD EPYC 9655P 96-Core, AVX2, 0 / 1 Gb memory, 20 / 24 Gb disk, GMT+0
QG	0	06:22:42.592	Terminal	Z:\root\Metatrader
IF	0	06:22:42.603	MCP	started on 127.0.0.1:22346
DS	1	06:22:45.223	Charts	chart EURUSD,M1: history is not available
--- launch stderr (first 10) ---
MESA-EGL: warning: DRI3 error: Could not get DRI3 device
MESA-EGL: warning: Ensure your X server supports DRI3 to get accelerated rendering
--- RSS of terminal64 ---
--- resources ---
              total        used        free      shared  buff/cache   available
Mem:           1235         421         393          19         420         662
===RA1i DONE===

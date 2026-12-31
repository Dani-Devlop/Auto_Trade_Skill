===RA1e CLEAN TEARDOWN + MT5 REGRESSION UNDER WINE 11.21===
Thu Dec 31 06:08:15 UTC 2026
--- stop envstart (break wine4 winecfg respawn loop) ---
envstart: stopped
--- kill wine4 leftovers ---
10155 root      0:00 {winedevice.exe} C:\windows\system32\winedevice.exe
10168 root      0:00 {winedevice.exe} C:\windows\system32\winedevice.exe
--- clean prefix upgrade under wine 11.21 (no wine4 server active) ---
wineboot_exit=0
system.reg mtime: Dec 31 06:06
--- MT5 foreground regression launch (wine 11.21) ---
launch_pid=10264
/tmp/v712_deploy_1798697290/run.sh: line 34: 10264 Segmentation fault      DISPLAY=:0 WINEPREFIX=/root/.wine WINEARCH=win64 WINEDEBUG=-all nohup $LOADER --library-path "$LP" $R/usr/bin/wine /root/Metatrader/terminal64.exe /portable /config:/root/Metatrader/mt5_login.ini > /tmp/v63_mt5_test.out 2>&1
--- process check at t+50s ---
--- MT5 log tail (today) ---
log: /root/Metatrader/logs/20261231.log
﻿DO	0	00:28:35.630	Terminal	MetaTrader 5 x64 build 6416 started for MetaQuotes Ltd.
HG	0	00:28:35.635	Terminal	Windows 10 build 17134 on Wine 4.0.3 Linux 6.18.60-railway, 2 x Intel Pentium 4  2.40GHz, AVX2, 0 / 1 Gb memory, 21 / 24 Gb disk, admin, GMT+0
CO	0	00:28:35.635	Terminal	Z:\root\Metatrader
KM	0	00:28:35.650	MCP	started on 127.0.0.1:22346
JF	2	00:28:37.093	Terminal	unstable and unsupported Wine 4.0.3 Linux 6.18.60-railway, please upgrade to Wine 11.0 or later
DH	2	00:28:37.093	Terminal	please uninstall and download from https://www.metatrader5.com/en/download the latest version for Linux or Mac
GE	2	00:28:39.119	Chart	error loading chart []
--- launch stdout (first 8 lines) ---
--- resources ---
              total        used        free      shared  buff/cache   available
Mem:           1235         230         353           7         650         859
===RA1e DONE===

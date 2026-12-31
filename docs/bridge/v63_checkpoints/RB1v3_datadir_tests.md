===RB1v3 DATA DIR + CONFIG PROCESSING===
Thu Dec 31 06:53:59 UTC 2026
--- MT dir full listing ---
total 265380
drwxr-xr-x    9 root     root          4096 Dec 31 06:51 .
drwx------   11 root     root          4096 Dec 31 06:43 ..
drwxr-xr-x    5 root     root          4096 Dec 30 23:30 Bases
drwxr-xr-x    3 root     root          4096 Dec 31 06:22 Config
drwxr-xr-x   12 root     root          4096 Dec 30 22:27 MQL5
drwxr-xr-x    3 root     root          4096 May 20  2025 Profiles
-rw-r--r--    1 root     root        410598 May 20  2025 Terminal.ico
drwxr-xr-x    3 root     root          4096 Dec 30 22:27 Tester
drwxr-xr-x    3 root     root          4096 Dec 30 23:15 llm-agent
drwxr-xr-x    2 root     root          4096 Dec 31 00:28 logs
-rwxr-xr-x    1 root     root      74876856 Dec 30 23:32 metaeditor64.exe
-rw-r--r--    1 root     root      27958344 Dec 30 23:32 metatester64.exe
-rw-------    1 root     root           245 Dec 31 06:51 mt5_attach.ini
-rw-------    1 root     root            81 Dec 30 23:32 mt5_login.ini
-rwxr-xr-x    1 root     root     168445544 Dec 30 23:32 terminal64.exe
-rw-r--r--    1 root     root           133 May 20  2025 uninstall.exe
--- find common.dat / accounts.dat anywhere ---
/root/.wine/drive_c/users/root/Application Data/MetaQuotes/Terminal
=== TEST 1: config-processing probe via StartUp Symbol=XAUUSD ===
Expert=ATS_BridgeV9OrderV2_dedup_attach.ex5
Symbol=XAUUSD
metatrader: stopped
metatrader: started
-- log tail 10 (look for XAUUSD chart line):
JP	0	06:51:51.452	Terminal	MetaTrader 5 x64 build 6416 started for MetaQuotes Ltd.
EO	0	06:51:51.452	Terminal	Windows 10 build 17134 on Wine 11.21 Linux 6.18.60-railway, 2 x AMD EPYC 9655P 96-Core, AVX2, 0 / 1 Gb memory, 20 / 24 Gb disk, GMT+0
PQ	0	06:51:51.452	Terminal	Z:\root\Metatrader
QD	0	06:51:51.470	MCP	started on 127.0.0.1:22346
HM	1	06:51:53.729	Charts	chart EURUSD,M1: history is not available
LE	0	06:54:06.905	Terminal	MetaTrader 5 x64 build 6416 started for MetaQuotes Ltd.
DP	0	06:54:06.908	Terminal	Windows 10 build 17134 on Wine 11.21 Linux 6.18.60-railway, 2 x AMD EPYC 9655P 96-Core, AVX2, 0 / 1 Gb memory, 20 / 24 Gb disk, GMT+0
IF	0	06:54:06.908	Terminal	Z:\root\Metatrader
NG	0	06:54:06.931	MCP	started on 127.0.0.1:22346
JR	1	06:54:08.395	Charts	chart EURUSD,M1: history is not available
=== TEST 2: /config path form = relative (terminal dir) ===
command=/bin/busybox chroot /opt/wine-edge /usr/bin/wine /root/Metatrader/terminal64.exe /portable /config:mt5_attach.ini
metatrader: changed
metatrader: stopped
metatrader: updated process group
metatrader: stopped
metatrader: started
-- log tail 10:
DP	0	06:54:06.908	Terminal	Windows 10 build 17134 on Wine 11.21 Linux 6.18.60-railway, 2 x AMD EPYC 9655P 96-Core, AVX2, 0 / 1 Gb memory, 20 / 24 Gb disk, GMT+0
IF	0	06:54:06.908	Terminal	Z:\root\Metatrader
NG	0	06:54:06.931	MCP	started on 127.0.0.1:22346
JR	1	06:54:08.395	Charts	chart EURUSD,M1: history is not available
NI	2	06:55:19.141	Terminal	cannot load config "Z:\mt5_attach.ini" at start
QP	0	06:55:19.420	Terminal	MetaTrader 5 x64 build 6416 started for MetaQuotes Ltd.
MO	0	06:55:19.421	Terminal	Windows 10 build 17134 on Wine 11.21 Linux 6.18.60-railway, 2 x AMD EPYC 9655P 96-Core, AVX2, 0 / 1 Gb memory, 20 / 24 Gb disk, GMT+0
PQ	0	06:55:19.421	Terminal	Z:\root\Metatrader
FD	0	06:55:19.442	MCP	started on 127.0.0.1:22346
GM	1	06:55:21.000	Charts	chart EURUSD,M1: history is not available
-- EA journal:
EMPTY
-- ports:
not listening
===RB1v3 DONE===

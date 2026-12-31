===RB1v4 INI REBUILD===
Thu Dec 31 06:57:19 UTC 2026
--- encoding diagnosis ---
 5b 43 6f 6d 6d 6f 6e 5d 0a 4c 6f 67 69 6e 3d 31
 30 30 31 33 39 37 36 30 30 32 0a 50 61 73 73 77
python3: can't open file '/root/ats/device_run/v63_rebuild_ini.py': [Errno 2] No such file or directory
REBUILD SCRIPT MISSING — upload next
--- supervisord config path -> ABSOLUTE form (that form produced no load error) ---
command=/bin/busybox chroot /opt/wine-edge /usr/bin/wine /root/Metatrader/terminal64.exe /portable /config:/root/Metatrader/mt5_attach.ini
metatrader: changed
metatrader: stopped
metatrader: updated process group
metatrader: stopped
metatrader: started
--- status ---
metatrader                       RUNNING   pid 12579, uptime 0:01:17
--- log tail 14 (XAUUSD probe + Expert lines + config errors) ---
IF	0	06:54:06.908	Terminal	Z:\root\Metatrader
NG	0	06:54:06.931	MCP	started on 127.0.0.1:22346
JR	1	06:54:08.395	Charts	chart EURUSD,M1: history is not available
NI	2	06:55:19.141	Terminal	cannot load config "Z:\mt5_attach.ini" at start
QP	0	06:55:19.420	Terminal	MetaTrader 5 x64 build 6416 started for MetaQuotes Ltd.
MO	0	06:55:19.421	Terminal	Windows 10 build 17134 on Wine 11.21 Linux 6.18.60-railway, 2 x AMD EPYC 9655P 96-Core, AVX2, 0 / 1 Gb memory, 20 / 24 Gb disk, GMT+0
PQ	0	06:55:19.421	Terminal	Z:\root\Metatrader
FD	0	06:55:19.442	MCP	started on 127.0.0.1:22346
GM	1	06:55:21.000	Charts	chart EURUSD,M1: history is not available
ED	0	06:57:28.260	Terminal	MetaTrader 5 x64 build 6416 started for MetaQuotes Ltd.
IP	0	06:57:28.261	Terminal	Windows 10 build 17134 on Wine 11.21 Linux 6.18.60-railway, 2 x AMD EPYC 9655P 96-Core, AVX2, 0 / 1 Gb memory, 20 / 24 Gb disk, GMT+0
LF	0	06:57:28.261	Terminal	Z:\root\Metatrader
DG	0	06:57:28.291	MCP	started on 127.0.0.1:22346
CQ	1	06:57:30.480	Charts	chart EURUSD,M1: history is not available
--- Expert lines grep ---
NI	2	06:55:19.141	Terminal	cannot load config "Z:\mt5_attach.ini" at start
--- EA journal ---
EMPTY
--- ports ---
not listening
===RB1v4 DONE===

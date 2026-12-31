===RB1 EA ATTACH===
Thu Dec 31 06:44:28 UTC 2026
--- backup login ini + supervisord conf ---
backups done (not printed)
--- build mt5_attach.ini (original preserved, sections APPENDED; values never printed) ---
attach ini built: 17 lines, perms 600
--- key names of attach ini (values REDACTED) ---
[Common]
Login=REDACTED
Password=REDACTED
Server=REDACTED
NewsEnable=REDACTED

[Experts]
Enabled=REDACTED
AllowLiveTrading=REDACTED
AllowDllImport=REDACTED
Account=REDACTED
Profile=REDACTED

[StartUp]
Expert=REDACTED
Symbol=REDACTED
Period=REDACTED
--- point supervisord at attach ini ---
command=/bin/busybox chroot /opt/wine-edge /usr/bin/wine /root/Metatrader/terminal64.exe /portable /config:/root/Metatrader/mt5_attach.ini
--- reread + update + restart ---
metatrader: changed
metatrader: stopped
metatrader: updated process group
metatrader: stopped
metatrader: started
--- status at t+50 ---
dbus                             RUNNING   pid 5, uptime 9:39:20
envstart                         RUNNING   pid 10993, uptime 0:20:17
metatrader                       RUNNING   pid 11936, uptime 0:00:52
slim                             RUNNING   pid 3, uptime 9:39:20
x11vnc                           RUNNING   pid 1454, uptime 8:58:24
11936 root      0:02 {main} /root/Metatrader/terminal64.exe /portable /config:/root/Metatrader/mt5_attach.ini
--- MT5 log tail (EA lines expected, scrubbed) ---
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
KJ	0	06:26:51.301	Terminal	MetaTrader 5 x64 build 6416 started for MetaQuotes Ltd.
RR	0	06:26:51.303	Terminal	Windows 10 build 17134 on Wine 11.21 Linux 6.18.60-railway, 2 x AMD EPYC 9655P 96-Core, AVX2, 0 / 1 Gb memory, 20 / 24 Gb disk, GMT+0
KK	0	06:26:51.303	Terminal	Z:\root\Metatrader
LR	0	06:26:51.327	MCP	started on 127.0.0.1:22346
CG	1	06:26:54.581	Charts	chart EURUSD,M1: history is not available
EO	0	06:44:37.024	Terminal	MetaTrader 5 x64 build 6416 started for MetaQuotes Ltd.
IF	0	06:44:37.025	Terminal	Windows 10 build 17134 on Wine 11.21 Linux 6.18.60-railway, 2 x AMD EPYC 9655P 96-Core, AVX2, 0 / 1 Gb memory, 20 / 24 Gb disk, GMT+0
DH	0	06:44:37.025	Terminal	Z:\root\Metatrader
LM	0	06:44:37.051	MCP	started on 127.0.0.1:22346
ID	1	06:44:39.029	Charts	chart EURUSD,M1: history is not available
--- launch detached PONG watcher (12 min budget) ---
pong_watcher_pid=11992
===RB1 DONE (poll next window)===

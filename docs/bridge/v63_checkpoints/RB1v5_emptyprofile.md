===RB1v5 EMPTY-PROFILE STARTUP + CHR INJECTION===
Thu Dec 31 07:00:55 UTC 2026
--- run rebuild helper ---
attach ini rebuilt: 267 bytes ascii, ProfileLast=BridgeP, StartUp Expert+XAUUSD+M1
BridgeP profile dir ready (empty): []
chart01.chr backup written
expert block injected into chart01.chr (utf-16le)
--- key names only ---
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

[Charts]
ProfileLast=REDACTED

[StartUp]
Expert=REDACTED
Symbol=REDACTED
Period=REDACTED
--- restart ---
metatrader: stopped
metatrader: started
--- status ---
metatrader                       RUNNING   pid 12680, uptime 0:01:22
--- log tail 16 (XAUUSD/Expert/config errors) ---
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
NI	0	07:01:02.519	Terminal	MetaTrader 5 x64 build 6416 started for MetaQuotes Ltd.
GD	0	07:01:02.520	Terminal	Windows 10 build 17134 on Wine 11.21 Linux 6.18.60-railway, 2 x AMD EPYC 9655P 96-Core, AVX2, 0 / 1 Gb memory, 20 / 24 Gb disk, GMT+0
NJ	0	07:01:02.520	Terminal	Z:\root\Metatrader
PS	0	07:01:02.543	MCP	started on 127.0.0.1:22346
RF	1	07:01:03.887	Charts	chart EURUSD,M1: history is not available
--- Expert/error grep ---
GE	2	00:28:39.119	Chart	error loading chart []
NI	2	06:55:19.141	Terminal	cannot load config "Z:\mt5_attach.ini" at start
--- EA journal ---
EMPTY
--- ports ---
not listening
--- PONG watcher (12 min) ---
pong_watcher2_pid=12740
===RB1v5 DONE===

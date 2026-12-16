# v21 checkpoint: wineB2_launch3 — EA ATTACH SUCCESS under Wine 11.21 (verbatim session capture, 2026-12-15T23:28Z)
# Source of truth also on container /root/src/.checkpoints/wineB2_launch3.md (fs intact as of 2026-12-16T00:0xZ)

== B2c: relaunch with Expert=ejtraderMT.ex5 (correct path, MT5 prepends Experts\) ==
killed
ini written V4: Expert=ejtraderMT.ex5
launched pid=1065
--- ps:
 1065 root      0:14 {main} terminal64.exe /portable /config:mt5_login.ini
--- netstat 1555x:
tcp        0      0 0.0.0.0:15557           0.0.0.0:*               LISTEN      1068/wineserver
--- terminal journal tail (acct masked):
PM	0	23:28:17.947	Startup	successfully initialized from start config "Z:\root\Metatrader2\mt5_login.ini"
HN	0	23:28:18.249	Terminal	MetaTrader 5 x64 build 6410 started for MetaQuotes Ltd.
RK	0	23:28:18.250	Terminal	Windows 10 build 17134 on Wine 11.21 Linux 6.18.60-railway, 2 x AMD EPYC 9655 96-Core, AVX2, 0 / 1 Gb memory, 21 / 24 Gb disk, GMT+0
HK	0	23:28:18.250	Terminal	Z:\root\Metatrader2
JP	0	23:28:18.250	Terminal	launched with Z:\root\Metatrader2\mt5_login.ini
QG	0	23:28:18.267	MCP	started on 127.0.0.1:22346
PL	0	23:28:24.237	Experts	expert ejtraderMT (EURUSD,H1) loaded successfully
FI	0	23:28:24.428	Network	'[ACCT]': authorized on MetaQuotes-Demo through Access Point EU 1
HD	0	23:28:24.599	Network	'[ACCT]': terminal synchronized with MetaQuotes Ltd.: 0 positions, 0 orders, 13135 symbols, 0 spreads
ME	0	23:28:24.599	Network	'[ACCT]': trading has been enabled, demo account - hedging mode
KI	0	23:28:24.599	Network	'[ACCT]': balance management has been disabled - demo account
LS	0	23:28:24.622	Trades	use MetaTrader VPS Hosting Service to speed up the execution: 0.07 ms via 'VPS Amsterdam 08' instead of 10000.00 ms
--- EA journal tail:
IP	0	23:28:24.858	ejtraderMT (EURUSD,H1)	Binding sockets...
CD	0	23:28:24.858	ejtraderMT (EURUSD,H1)	Bound 'System' socket on port 15557
--- mem:
Mem:           1235         356         387           9         491         737

# NOTE: earlier relaunch (launch2) with 'Expert=Experts\ejtraderMT.ex5' was refused
# verbatim: MQL5 expert 'Experts\Experts\ejtraderMT.ex5' not found from start config
# (MT5 prepends Experts\ itself). Correction = plain filename (documented in
# BRIDGE_NOTES_v21_ADDENDUM.md §2).

===LA1 CONFIG LOGIN===
Thu Dec 31 09:16:22 UTC 2026
--- rebuild ini from /root/.env (runtime) ---
env keys present: ['MT5_LOGIN', 'MT5_PASSWORD', 'MT5_SERVER', 'MT5_INVESTOR']
sourced: login=[LOGIN-FROM-ENV] server=MetaQuotes-Demo password_len=8 (password NOT printed)
mt5_attach.ini rebuilt: 187 bytes ascii, perms 600, [Common]+[Experts]+[Charts] (no StartUp per R277 owner-gated attach)
--- restore pre-purge settings.ini (avoid startup modal blocking login) ---
metatrader: stopped
settings.ini restored from pre_purge backup
--- supervised restart with fresh-cred ini ---
metatrader: started
--- status ---
metatrader                       RUNNING   pid 16408, uptime 0:01:11
--- journal: authorization/network lines (scrubbed) ---
NR	2	06:22:42.351	Accounts	deleted due security reason
HI	2	07:21:41.293	Network	'10013976002': authorization on FPMarketsKE-Live failed (Invalid account)
--- journal tail 12 ---
JL	0	07:31:37.135	MCP	started on 127.0.0.1:22346
LE	1	07:31:39.771	Charts	chart EURUSD,M1: history is not available
DL	0	07:34:32.592	Terminal	MetaTrader 5 x64 build 6416 started for MetaQuotes Ltd.
GH	0	07:34:32.592	Terminal	Windows 10 build 17134 on Wine 11.21 Linux 6.18.60-railway, 2 x AMD EPYC 9655P 96-Core, AVX2, 0 / 1 Gb memory, 20 / 24 Gb disk, GMT+0
FM	0	07:34:32.592	Terminal	Z:\root\Metatrader
LO	0	07:34:32.618	MCP	started on 127.0.0.1:22346
QI	1	07:34:34.347	Charts	chart EURUSD,M1: history is not available
MQ	0	09:16:43.210	Terminal	MetaTrader 5 x64 build 6416 started for MetaQuotes Ltd.
RL	0	09:16:43.210	Terminal	Windows 10 build 17134 on Wine 11.21 Linux 6.18.60-railway, 2 x AMD EPYC 9655P 96-Core, AVX2, 0 / 1 Gb memory, 20 / 24 Gb disk, GMT+0
CR	0	09:16:43.210	Terminal	Z:\root\Metatrader
HK	0	09:16:43.230	MCP	started on 127.0.0.1:22346
NN	1	09:16:45.142	Charts	chart EURUSD,M1: history is not available
--- ports ---
not listening (EA owner-gated)
===LA1 DONE===

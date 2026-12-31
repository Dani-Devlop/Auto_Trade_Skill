===RA3 POLL + RB PRESTATE===
Thu Dec 31 06:39:05 UTC 2026
--- RA3 monitor verdict ---
{
 "schema": "v63-ra3-stability",
 "utc_end": "2026-12-31T06:36:59Z",
 "checks": 10,
 "interval_s": 60,
 "all_alive": 1,
 "final_supervisor": "metatrader                       RUNNING   pid 11048, uptime 0:10:21",
 "log": "forward_state/v63_ra3_stability.log"
}
--- RA3 log (all checks) ---
2026-12-31T06:27:57Z check=1 terminal_pid=11048 rss_kb=177156 sup=[metatrader                       RUNNING   pid 11048, uptime 0:01:19]
2026-12-31T06:28:57Z check=2 terminal_pid=11048 rss_kb=177156 sup=[metatrader                       RUNNING   pid 11048, uptime 0:02:19]
2026-12-31T06:29:57Z check=3 terminal_pid=11048 rss_kb=177156 sup=[metatrader                       RUNNING   pid 11048, uptime 0:03:19]
2026-12-31T06:30:57Z check=4 terminal_pid=11048 rss_kb=177156 sup=[metatrader                       RUNNING   pid 11048, uptime 0:04:20]
2026-12-31T06:31:58Z check=5 terminal_pid=11048 rss_kb=177156 sup=[metatrader                       RUNNING   pid 11048, uptime 0:05:20]
2026-12-31T06:32:58Z check=6 terminal_pid=11048 rss_kb=177172 sup=[metatrader                       RUNNING   pid 11048, uptime 0:06:20]
2026-12-31T06:33:58Z check=7 terminal_pid=11048 rss_kb=177172 sup=[metatrader                       RUNNING   pid 11048, uptime 0:07:20]
2026-12-31T06:34:59Z check=8 terminal_pid=11048 rss_kb=177172 sup=[metatrader                       RUNNING   pid 11048, uptime 0:08:21]
2026-12-31T06:35:59Z check=9 terminal_pid=11048 rss_kb=177172 sup=[metatrader                       RUNNING   pid 11048, uptime 0:09:21]
2026-12-31T06:36:59Z check=10 terminal_pid=11048 rss_kb=177172 sup=[metatrader                       RUNNING   pid 11048, uptime 0:10:21]
--- supervisor now ---
dbus                             RUNNING   pid 5, uptime 9:33:04
envstart                         RUNNING   pid 10993, uptime 0:14:01
metatrader                       RUNNING   pid 11048, uptime 0:12:28
slim                             RUNNING   pid 3, uptime 9:33:04
x11vnc                           RUNNING   pid 1454, uptime 8:52:08
--- MT5 log today: FULL tail 30 (scrubbed) ---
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
KJ	0	06:26:51.301	Terminal	MetaTrader 5 x64 build 6416 started for MetaQuotes Ltd.
RR	0	06:26:51.303	Terminal	Windows 10 build 17134 on Wine 11.21 Linux 6.18.60-railway, 2 x AMD EPYC 9655P 96-Core, AVX2, 0 / 1 Gb memory, 20 / 24 Gb disk, GMT+0
KK	0	06:26:51.303	Terminal	Z:\root\Metatrader
LR	0	06:26:51.327	MCP	started on 127.0.0.1:22346
CG	1	06:26:54.581	Charts	chart EURUSD,M1: history is not available
--- MQL5 tree pre-state ---
83662 /root/Metatrader/MQL5/Experts/ATS_BridgeV9Order.ex5
83584 /root/Metatrader/MQL5/Experts/ATS_BridgeV9OrderV2.ex5
83662 /root/Metatrader/MQL5/Experts/ATS_BridgeV9OrderV2_attach.ex5
83670 /root/Metatrader/MQL5/Experts/ATS_BridgeV9OrderV2_dedup.ex5
83912 /root/Metatrader/MQL5/Experts/ATS_BridgeV9OrderV2_dedup_attach.ex5
266112 /root/Metatrader/MQL5/Experts/ejtraderMT.ex5
total 840
drwxr-xr-x    2 root     root          4096 May 20  2025 .
drwxr-xr-x   12 root     root          4096 Dec 30 22:27 ..
-rw-r--r--    1 root     root        401408 May 20  2025 libsodium.dll
-rw-r--r--    1 root     root        449536 May 20  2025 libzmq.dll
--- terminal config dir ---
--- v71.2 EA finish attempt (verbatim) ---
#!/bin/sh
# v712 finish-EA-2 (DETACHED): v1-name compile (long) -> restart terminal -> PONG wait -> evidence
MT=/root/Metatrader
FWD=/root/forward_state
log(){ echo "[$(date -u +%H:%M:%S)] $*"; }

echo "===FE1 v1-name compile (timeout 600; source = attach variant)==="
[ -f "$MT/MQL5/Experts/ATS_BridgeV9Order.mq5" ] || cp "$MT/MQL5/Experts/ATS_BridgeV9OrderV2_attach.mq5" "$MT/MQL5/Experts/ATS_BridgeV9Order.mq5"
(cd "$MT" && WINEDEBUG=-all timeout 600 wine metaeditor64.exe /compile:"MQL5\\Experts\\ATS_BridgeV9Order.mq5" /log 2>&1 | tail -1)
LOGF="$MT/MQL5/Experts/ATS_BridgeV9Order.log"
[ -f "$LOGF" ] && (iconv -f UTF-16LE -t UTF-8 "$LOGF" 2>/dev/null || cat "$LOGF") | tail -3
for i in 1 2 3 4 5 6; do
  [ -f "$MT/MQL5/Experts/ATS_BridgeV9Order.ex5" ] && break
  sleep 60
done
if [ -f "$MT/MQL5/Experts/ATS_BridgeV9Order.ex5" ]; then
  log "V1-NAME ATTACH BINARY PRESENT size=$(stat -c %s $MT/MQL5/Experts/ATS_BridgeV9Order.ex5)"
else
  log "V1-NAME ATTACH BINARY ABSENT after 6min wait — WAITING_FOR_EA_COMPLE (disclosed)"
  exit 0
fi

echo "===FE2 restart terminal (apply LiveUpdate 6410 + attach EA via [StartUp])==="
supervisorctl restart metatrader 2>&1 | tail -1
sleep 90
pgrep -af terminal64 | head -1
# terminal may exit again to finish update install; supervisor autorestarts; wait stable
for i in 1 2 3 4; do
  P=$(pgrep -f terminal64.exe | head -1)
  [ -n "$P" ] && break
  sleep 45
done
pgrep -af terminal64 | head -1

echo "===FE3 PONG wait (600s)==="
python3 - <<'PYEOF'
import zmq, json, time
def pong(port):
    try:
        ctx = zmq.Context(); s = ctx.socket(zmq.REQ)
        s.setsockopt(zmq.LINGER, 0); s.setsockopt(zmq.RCVTIMEO, 3000)
        s.connect("tcp://127.0.0.1:%d" % port)
        s.send(b'{"action":"PING"}')
        return s.recv().decode("utf-8", "replace")
    except Exception:
        return None
deadline = time.time() + 600
verdict = "NO_PONG_600s"
last58 = ""
while time.time() < deadline:
--- EA sources in repo ---
ATS_Bridge.mq5
ATS_BridgeV9Order.mq5
ATS_BridgeV9OrderV2.mq5
ATS_BridgeV9OrderV2_dedup.mq5
AgentBridge.mq5
README.md
vendor
--- ports ---
15557/15558 NOT LISTENING
--- profiles ---
Agents
Charts
SymbolSets
Templates
Tester
deleted
British Pound
Default
Euro
Market Overview
chart01.chr
order.wnd
===RA3+RB PRESTATE DONE===

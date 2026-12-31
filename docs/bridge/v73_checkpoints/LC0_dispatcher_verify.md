===LC0/LC2 PAPER TIER VERIFY===
Thu Dec 31 09:19:53 UTC 2026
--- processes ---
 5465 root     53:40 python3 /root/ats/scripts/v701_forward_engine.py --loop --cycle-seconds 60 --hours 24
 5527 root      0:03 python3 /root/ats/scripts/v70_watch.py --hours 24
16605 root      0:00 /usr/bin/python3 /root/ats/scripts/v70_dispatcher.py --once
--- engine state files ---
total 64
drwxr-xr-x    2 root     root          4096 Dec 30 23:58 .
drwxr-xr-x    7 root     root          4096 Dec 31 07:09 ..
-rw-r--r--    1 root     root         31978 Dec 31 09:19 decisions.jsonl
-rw-r--r--    1 root     root            12 Dec 31 09:16 engine_emitted.json
-rw-r--r--    1 root     root          7612 Dec 31 09:16 engine_state.json
-rw-r--r--    1 root     root           468 Dec 30 21:17 ladder_counters.json
-rw-r--r--    1 root     root           176 Dec 31 09:19 state.json
== engine_emitted.json ==
{"keys": []}
--- counters (v63 era) ---
== counters.json ==
{
 "version": "2I-v14",
 "generated_utc": "2026-12-30T04:37:46Z",
 "forward_start_utc": "2026-12-12T16:53:54Z",
 "forward_demo_trades": 0,
 "historical_replays_total_all_phases": 8125655,
 "forward_and_historical_never_summed": true,
 "track_b_status": "RETIRED",
 "track_b_retired_utc": "2026-12-18T08:30:00Z",
 "track_b_frozen_trades_forward": 35,
 "track_b_frozen_note": "B pool RETIRED (owner word v38 2026-12-18): 14 cells removed from executor (53->39); forward counters FROZEN at n=35 (cells_v14 aggregate sum, verified 2026-12-18T08:57Z; v37 AC1 forensic snapshot was n=34 WR 23.53% PF 0.4441 - one final pre-bind trade included; per-trade R-series not stored for B, disclosed); NO new accrua
== v702_counters_baseline.json ==
{
 "utc": "2026-12-30T21:17:53Z",
 "counters": {}
}
--- recent engine logs ---
v702_engine.log
v712_merged.log
v712_wine_install.log
mw2.png
mw1.png
b1_after_boot.png
== tail /root/forward_state/logs/v702_engine.log ==
2026-12-31T08:31:14Z cycle 143: emitted=0 cells=0 no_new=89 skips={"series_missing": 4}
2026-12-31T08:34:43Z cycle 144: emitted=0 cells=0 no_new=89 skips={"series_missing": 4}
2026-12-31T08:38:11Z cycle 145: emitted=0 cells=0 no_new=89 skips={"series_missing": 4}
2026-12-31T08:41:39Z cycle 146: emitted=0 cells=0 no_new=89 skips={"series_missing": 4}
2026-12-31T08:45:08Z cycle 147: emitted=0 cells=0 no_new=89 skips={"series_missing": 4}
2026-12-31T08:48:38Z cycle 148: emitted=0 cells=0 no_new=89 skips={"series_missing": 4}
2026-12-31T08:52:10Z cycle 149: emitted=0 cells=0 no_new=89 skips={"series_missing": 4}
2026-12-31T08:55:43Z cycle 150: emitted=0 cells=0 no_new=89 skips={"series_missing": 4}
2026-12-31T08:59:14Z cycle 151: emitted=0 cells=0 no_new=89 skips={"series_missing": 4}
2026-12-31T09:02:50Z cycle 152: emitted=0 cells=0 no_new=89 skips={"series_missing": 4}
2026-12-31T09:06:25Z cycle 153: emitted=0 cells=0 no_new=89 skips={"series_missing": 4}
2026-12-31T09:09:54Z cycle 154: emitted=0 cells=0 no_new=89 skips={"series_missing": 4}
2026-12-31T09:13:23Z cycle 155: emitted=0 cells=0 no_new=89 skips={"series_missing": 4}
2026-12-31T09:16:54Z cycle 156: emitted=0 cells=0 no_new=89 skips={"series_missing": 4}
--- bridge probe (15557/15558 expected DOWN pre-attach; verbatim) ---
port 15557: NO PONG (Again)
port 15558: NO PONG (Again)
===LC0/LC2 DONE===

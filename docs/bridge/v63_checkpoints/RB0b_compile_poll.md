===RB0b COMPILE POLL + ATTACH FORMAT HUNT===
Thu Dec 31 06:41:53 UTC 2026
--- compile progress ---
{
 "schema": "v63-rb0-compile",
 "utc_end": "2026-12-31T06:41:04Z",
 "log": "forward_state/v63_rb0_compile.log"
}
[2026-12-31T06:40:41Z] compile start
[2026-12-31T06:40:43Z] compiling ATS_Bridge.mq5
rc=0
[2026-12-31T06:40:53Z] ATS_Bridge.mq5 result: Z:\root\Metatrader\MQL5\Include\Mql\Lang\Mql.mqh : information: including Z:\root\Metatrader\MQL5\Include\Mql\Lang\Error.mqh
Result: 0 errors, 0 warnings, 1332 ms elapsed, cpu='X64 Regular'
-rw-r--r--    1 root     root         51964 Dec 31 06:40 /root/Metatrader/MQL5/Experts/ATS_Bridge.ex5
[2026-12-31T06:40:53Z] compiling ATS_BridgeV9OrderV2_dedup_attach.mq5
rc=0
[2026-12-31T06:41:04Z] ATS_BridgeV9OrderV2_dedup_attach.mq5 result: Z:\root\Metatrader\MQL5\Include\Mql\Lang\Mql.mqh : information: including Z:\root\Metatrader\MQL5\Include\Mql\Lang\Error.mqh
Result: 0 errors, 0 warnings, 1711 ms elapsed, cpu='X64 Regular'
-rw-r--r--    1 root     root         71440 Dec 31 06:41 /root/Metatrader/MQL5/Experts/ATS_BridgeV9OrderV2_dedup_attach.ex5
[2026-12-31T06:41:04Z] compile sequence done
--- compile logs (decoded tails) ---
== /root/forward_state/compile_ATS_Bridge.log ==
 : information: generating code 93%
 : information: generating code 95%
 : information: generating code 100%
 : information: code generated
Result: 0 errors, 0 warnings, 1332 ms elapsed, cpu='X64 Regular'
== /root/forward_state/compile_ATS_BridgeV9OrderV2_dedup_attach.log ==
 : information: generating code 93%
 : information: generating code 95%
 : information: generating code 100%
 : information: code generated
Result: 0 errors, 0 warnings, 1711 ms elapsed, cpu='X64 Regular'
--- v28 checkpoints dir ---
00_C1_refresh_tracke_activation.md
01_D1_exit_engine.md
02_C3_pbo_aware_gate.md
03_C4_be1r_accounting.md
04_D6_stress_results.md
99_phase_summary.md
--- grep expert/chr in v28 docs ---
/root/ats/docs/bridge/v28_checkpoints/04_D6_stress_results.md
/root/ats/docs/bridge/v28_checkpoints/99_phase_summary.md
   >=3 sub-periods, stress attach). Stress evidence attaches today; nothing promotes.
Status: D6 suite committed + results artifact; attaches to C3 item 4 for any future
  PSR>=0.95@N=1 fwd + positive set fwd DSR, >=3 positive sub-periods, D6 stress attach).
  017853 regime PASS but range-seg dead. Attaches to C3 item 4.
--- any .tpl templates with expert ---
ADX.tpl
BollingerBands.tpl
Momentum.tpl
--- any profile chr with expert anywhere ---
--- FULL chart01.chr decoded (tail 40) ---
floating_type=1
floating_toolbar=1
floating_tbstate=
background_color=0
foreground_color=16777215
barup_color=65280
bardown_color=65280
bullcandle_color=0
bearcandle_color=16777215
chartline_color=65280
volumes_color=3329330
grid_color=10061943
bidline_color=10061943
askline_color=255
lastline_color=49152
stops_color=255
windows_total=1

<window>
height=100.000000
objects=0

<indicator>
name=Main
path=
apply=1
show_data=1
scale_inherit=0
scale_line=0
scale_line_percent=50
scale_line_value=0.000000
scale_fix_min=0
scale_fix_min_val=0.000000
scale_fix_max=0
scale_fix_max_val=0.000000
expertmode=0
fixed_height=-1
</indicator>
</window>
</chart>--- supervisor + terminal state ---
dbus                             RUNNING   pid 5, uptime 9:35:52
envstart                         RUNNING   pid 10993, uptime 0:16:49
metatrader                       RUNNING   pid 11048, uptime 0:15:16
slim                             RUNNING   pid 3, uptime 9:35:52
x11vnc                           RUNNING   pid 1454, uptime 8:54:56
11048
===RB0b DONE===

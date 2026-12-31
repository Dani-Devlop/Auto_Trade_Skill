===RA1c SHIM FIX + PREFIX HANDOVER===
Thu Dec 31 06:06:01 UTC 2026
--- fix: lib/wine must be DIR symlink to usr/lib/wine (no binary collision) ---
lib/wine -> /opt/wine-edge/usr/lib/wine
/opt/wine-edge/lib/wine/x86_64-unix/ntdll.so
ntdll-resolves-OK
--- usr/share/wine check ---
ln: /opt/wine-edge/share/wine: No such file or directory
share/wine -> 
--- T2 wine --version after fix ---
wine-11.21
wine_version_exit=0
--- stop metatrader (bounded; no conf edit) ---
metatrader: stopped
stop_exit=0
--- kill wine4 wineserver + leftovers ---
winecfg_kill=0
wsk_exit=0
pk_exit=0
10140 root      0:00 winecfg.exe
10146 root      0:00 /usr/bin/wineserver
10155 root      0:00 {winedevice.exe} C:\windows\system32\winedevice.exe
10168 root      0:00 {winedevice.exe} C:\windows\system32\winedevice.exe
--- backup prefix (backup-first) ---
backup OK: 277 MB
--- prefix upgrade to wine 11.21 ---
wineboot_exit=0
--- smoke test: wine cmd echo via wine11 ---
cmd_exit=0
--- prefix state ---
-rw-r--r--    1 root     root       1249415 Dec 30 23:33 /root/.wine/system.reg
-rw-r--r--    1 root     root         41844 Dec 30 23:33 /root/.wine/user.reg
34824
--- wineserver now (should be wine11's) ---
10146 root      0:00 /usr/bin/wineserver
--- resources ---
              total        used        free      shared  buff/cache   available
Mem:           1235         250         292           8         692         845
===RA1c DONE===

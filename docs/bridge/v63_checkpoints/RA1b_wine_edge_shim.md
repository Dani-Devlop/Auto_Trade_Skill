===RA1b WINE-EDGE USR-MERGE SHIM===
Thu Dec 31 06:04:45 UTC 2026
--- T1 diagnostic (no pipe, raw exit) ---
/tmp/v712_deploy_1798697081/run.sh: line 31: 10063 Segmentation fault      PATH=$R/usr/bin:$PATH LD_LIBRARY_PATH=$R/usr/lib timeout 15 $R/usr/bin/wine --version
t1_raw_exit=139
--- shim creation (symlinks only; skip if exist) ---
lib/wine -> /opt/wine-edge/usr/lib/wine
lib/wine -> usr/bin/wine
lib/wine64 -> usr/bin/wine64
lib/wineserver -> usr/bin/wineserver
lib/wineboot -> usr/bin/wineboot
lib/winecfg -> usr/bin/winecfg
lib/msiexec -> usr/bin/msiexec
lib/regsvr32 -> usr/bin/regsvr32
share/wine -> 
--- T2 verify after shim (edge loader) ---
-- wine --version:
wine: could not load ntdll.so:
  Error loading shared library /opt/wine-edge/lib/../lib/wine/x86_64-unix/ntdll.so: Not a directory
t2_exit=1
-- wineserver --version:
Wine 11.21
t3_exit=0
-- wine64 --version:
wine: could not load ntdll.so:
  Error loading shared library /opt/wine-edge/lib/../lib/wine/x86_64-unix/ntdll.so: Not a directory
t4_exit=0
--- resources ---
              total        used        free      shared  buff/cache   available
Mem:           1235         359         463          16         412         721
/proc/self/fd/19         24.6G      3.4G     21.2G  14% /
===RA1b DONE===

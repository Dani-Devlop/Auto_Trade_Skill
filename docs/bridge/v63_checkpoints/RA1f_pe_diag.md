===RA1f PE DIAG===
Thu Dec 31 06:10:21 UTC 2026
--- kill wine4 orphan winedevice ---
clean
--- TEST A: wine cmd /c echo (PE, real exit, no suppression) ---
/tmp/v712_deploy_1798697416/run.sh: line 39: 10327 Segmentation fault      WINEPREFIX=/root/.wine DISPLAY=:0 timeout 40 $LOADER --library-path "$LP" $R/usr/bin/wine cmd /c "echo WINE11-OK" > /tmp/w11cmd.out 2>&1
cmd_rc=139
--- TEST B: wine regedit /E export (PE, file-output mode) ---
/tmp/v712_deploy_1798697416/run.sh: line 39: 10331 Segmentation fault      WINEPREFIX=/root/.wine DISPLAY=:0 timeout 40 $LOADER --library-path "$LP" $R/usr/bin/wine regedit /E /tmp/w11reg.out "HKEY_CURRENT_USER\\Environment" > /tmp/w11reg.err 2>&1
reg_rc=139
--- TEST C: terminal64 with WINEDEBUG=+loaddll,+seh (crash context) ---
/tmp/v712_deploy_1798697416/run.sh: line 39: 10337 Segmentation fault      WINEPREFIX=/root/.wine DISPLAY=:0 WINEDEBUG=+loaddll,+seh,+process timeout 45 $LOADER --library-path "$LP" $R/usr/bin/wine /root/Metatrader/terminal64.exe /portable /config:/root/Metatrader/mt5_login.ini > /tmp/w11mt5.out 2>&1
mt5_rc=139
-- first 30 lines:
-- last 20 lines:
--- TEST D: cpu flags (PE needs SSE2/3/4?) ---
aes avx avx2 lm movbe nx popcnt sse2 sse4_1 sse4_2 ssse3 
model name	: AMD EPYC 9655P 96-Core Processor
--- TEST E: wine lib dirs ---
i386-windows
x86_64-unix
x86_64-windows
x86_64-unix .so count: 36
x86_64-windows PE count: 597
--- TEST F: dmesg segfault hints ---
[65408.879121] Code: Unable to access opcode bytes at 0x11c6.
[65408.885361] wine[10891]: segfault at 11f0 ip 00000000000011f0 sp 00007ffe3e72f158 error 14 likely on CPU 1 (core 1, socket 0)
[65408.885371] Code: Unable to access opcode bytes at 0x11c6.
[65408.895735] wine[10897]: segfault at 11f0 ip 00000000000011f0 sp 00007ffdd2d51af8 error 14 likely on CPU 0 (core 0, socket 0)
[65408.895747] Code: Unable to access opcode bytes at 0x11c6.
===RA1f DONE===

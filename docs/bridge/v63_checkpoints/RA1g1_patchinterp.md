===RA1g1 PATCHINTERP FIX===
Thu Dec 31 06:12:30 UTC 2026
--- tool acquisition ladder: patchelf ---
-- pip attempt --
Successfully installed patchelf-0.19.3.0
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
/usr/bin/patchelf
PATCH=/usr/bin/patchelf  ver=patchelf 0.19.3
--- mount capability probe (chroot fallback feasibility) ---
MOUNT OK
--- backup binaries (.orig_v63) ---
backup wine (14224 bytes)
backup wine64 (4 bytes)
backup wineserver (676024 bytes)
backup wineboot (4 bytes)
backup winecfg (4 bytes)
backup msiexec (4 bytes)
backup regsvr32 (4 bytes)
--- patchelf set-interpreter + set-rpath ---
patched wine rc=0
patched wine64 rc=0
patched wineserver rc=0
patched wineboot rc=0
patched winecfg rc=0
patched msiexec rc=0
patched regsvr32 rc=0
--- T1-DIRECT verify (NO explicit loader, /proc/self/exe = wine) ---
wine-11.21
direct_version_rc=0
--- PE TEST A: cmd echo ---
/tmp/v712_deploy_1798697546/run.sh: line 48: 10430 Segmentation fault      WINEPREFIX=/root/.wine DISPLAY=:0 WINEDEBUG=-all timeout 60 $R/usr/bin/wine cmd /c "echo WINE11-OK" > /tmp/w11cmd2.out 2>&1
cmd_rc=139
--- PE TEST B: regedit export ---
/tmp/v712_deploy_1798697546/run.sh: line 48: 10435 Segmentation fault      WINEPREFIX=/root/.wine DISPLAY=:0 WINEDEBUG=-all timeout 60 $R/usr/bin/wine regedit /E /tmp/w11reg2.out "HKEY_CURRENT_USER\\Environment" > /tmp/w11reg2.err 2>&1
/tmp/v712_deploy_1798697546/run.sh: line 43: /tmp/w11reg2.out: No such file or directory
reg_rc=139  export_bytes=
--- dmesg tail ---
[65537.872544] Code: Unable to access opcode bytes at 0x11c6.
[65537.877761] wine[10995]: segfault at 11f0 ip 00000000000011f0 sp 00007ffdb226b168 error 14 likely on CPU 1 (core 1, socket 0)
[65537.877773] Code: Unable to access opcode bytes at 0x11c6.
===RA1g1 DONE===

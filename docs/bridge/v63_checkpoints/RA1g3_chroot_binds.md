===RA1g3 CHROOT BINDS + PREFIX BOOT===
Thu Dec 31 06:17:03 UTC 2026
--- verbose bind fixes for tmp/root (-o bind) ---
tmp_bind_rc=0
root_bind_rc=0
proc BOUND
sys BOUND
dev BOUND
tmp STILL-MISSING: 
root STILL-MISSING: 
--- prefix visibility inside chroot ---
host prefix VISIBLE via /root bind
MT5 tree VISIBLE via /root bind
--- explicit wineboot with real prefix (90s, output unsuppressed) ---
Terminated
wineboot_rc=143
--- PE TEST A: cmd echo (60s) ---
Terminated
cmd_rc=143
--- PE TEST B: regedit export ---
Terminated
/tmp/v712_deploy_1798697819/run.sh: line 26: /root/w11reg4.out: No such file or directory
reg_rc=143 export_bytes=0
--- wineserver procs now ---
10511 root      0:03 /usr/lib/wine/../../bin/wineserver
===RA1g3 DONE===

===RA1g2 CHROOT PE TEST===
Thu Dec 31 06:13:50 UTC 2026
--- restore original binaries (interpreter /lib/ld-musl valid INSIDE chroot) ---
restored wine
restored wine64
restored wineserver
restored wineboot
restored winecfg
restored msiexec
restored regsvr32
--- chroot infrastructure (idempotent bind mounts) ---
proc: /opt/wine-edge/proc is a mountpoint
BOUND
sys: /opt/wine-edge/sys is a mountpoint
BOUND
dev: /opt/wine-edge/dev is a mountpoint
BOUND
tmp: /opt/wine-edge/tmp is not a mountpoint
MISSING
root: /opt/wine-edge/root is not a mountpoint
MISSING
--- chroot sanity: musl loader + wine binary ---
edge musl loader OK
-- chroot wine --version:
wine-11.21
chroot_version_rc=0
--- chroot PE TEST A: cmd echo ---
Terminated
cmd_rc=143
006c:err:ntoskrnl:ZwLoadDriver failed to create driver L"\\Registry\\Machine\\System\\CurrentControlSet\\Services\\WineBus": c0000142
003c:fixme:service:scmdatabase_autostart_services Auto-start service L"WineBus" failed to start: 1114
008c:err:ntoskrnl:ZwLoadDriver failed to create driver L"\\Registry\\Machine\\System\\CurrentControlSet\\Services\\MountMgr": c0000142
--- chroot PE TEST B: regedit export ---
Terminated
/tmp/v712_deploy_1798697625/run.sh: line 33: /root/w11reg3.out: No such file or directory
reg_rc=143 export_bytes=0
===RA1g2 DONE===

===RA1h CLEAN WINESERVER + PE RETEST===
Thu Dec 31 06:21:40 UTC 2026
--- empirical bind verification ---
host /tmp BOUND (X socket visible)
host /root BOUND (MT5 visible)
--- kill stale wineserver + clear socket dir ---
no wineserver running
cleared /tmp/.wine-0
--- PE TEST: cmd echo with WINEDEBUG=+server (fresh wineserver) ---
cmd_rc=0
-- stdout:
WINE11-OK
-- dbg tail 25:
00a0: close_handle( handle=0000 )
00a0: close_handle() = INVALID_HANDLE
00a0: ioctl( code=IOCTL_CONDRV_SET_MODE, async={handle=000c,event=0000,iosb=0021f9b0,user=7f01e0cc8170,apc=00000000,apc_context=00000000}, in_data={07,00,00,00} )
00a0: ioctl() = NOT_SUPPORTED { wait=0000, options=00000020, out_data={} }
00a0: ioctl( code=IOCTL_CONDRV_GET_MODE, async={handle=000c,event=0000,iosb=00217740,user=7f01e0cc81a0,apc=00000000,apc_context=00000000}, in_data={} )
00a0: ioctl() = ACCESS_DENIED { wait=0000, options=00000000, out_data={} }
00a0: ioctl( code=IOCTL_CONDRV_GET_MODE, async={handle=000c,event=0000,iosb=00217740,user=7f01e0cc81d0,apc=00000000,apc_context=00000000}, in_data={} )
00a0: ioctl() = ACCESS_DENIED { wait=0000, options=00000000, out_data={} }
00a0: ioctl( code=IOCTL_CONDRV_WRITE_CONSOLE, async={handle=000c,event=0000,iosb=00217680,user=7f01e0cc8200,apc=00000000,apc_context=00000000}, in_data={57,00,49,00,4e,00,45,00,31,00,31,00,2d,00,4f,00,4b,00} )
00a0: ioctl() = NOT_SUPPORTED { wait=0000, options=00000020, out_data={} }
00a0: ioctl( code=IOCTL_CONDRV_WRITE_CONSOLE, async={handle=000c,event=0000,iosb=00217680,user=7f01e0cc8230,apc=00000000,apc_context=00000000}, in_data={0d,00,0a,00} )
00a0: ioctl() = NOT_SUPPORTED { wait=0000, options=00000020, out_data={} }
00a0: terminate_process( handle=0000, exit_code=0 )
00a0: terminate_process() = 0 { self=1, exit_code=0 }
00a0: terminate_process( handle=ffffffff, exit_code=0 )
00a0: terminate_process() = 0 { self=1, exit_code=0 }
00a0: *killed* exit_code=0
0024: *wakeup* signaled=0
0024: get_process_info( handle=0060 )
0024: get_process_info() = 0 { pid=009c, ppid=0020, affinity=00000003, peb=10002d000, start_time=1dd98ef37443ed4 (-0.0317060), end_time=1dd98ef37490f04 (-0.0001620), session_id=00000001, exit_code=0, priority=0002, base_priority=0008, disable_boost=0000, machine=8664, image={} }
0024: terminate_process( handle=0000, exit_code=0 )
0024: terminate_process() = 0 { self=1, exit_code=0 }
0024: terminate_process( handle=ffffffff, exit_code=0 )
0024: terminate_process() = 0 { self=1, exit_code=0 }
0024: *killed* exit_code=0
--- if still hung: strace inside edge root ---
chroot: can't execute 'apk': No such file or directory
chroot: can't execute '/usr/bin/strace': No such file or directory
strace_run_rc=127
-- strace last 30 lines:
tail: can't open '/root/w11strace.out': No such file or directory
tail: no files
--- wineserver state ---
10755 root      0:00 /usr/lib/wine/../../bin/wineserver -d
===RA1h DONE===

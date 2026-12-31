===RA2 BOUNDED SUPERVISORD PATCH===
Thu Dec 31 06:24:59 UTC 2026
--- stop foreground test instance (not supervisor-managed) ---
clean
--- backups (R266: last-known-good) ---
backups: start.sh.lastknowngood_20261231T062459Z
supervisord.conf.lastknowngood_20261231T062459Z
conf md5 before: 743d52e84913933f48ec5b7ba4a5de5d
--- patch 1: metatrader command -> chroot wine11 ---
patch1_rc=0
--- patch 2: metatrader environment (add WINEPREFIX/HOME/WINEDEBUG) ---
patch2_rc=0
--- patch 3: start.sh rewrite (wine4 winecfg -> wine11 chroot wineboot -u; hold envstart) ---
patch3_rc=0
#!/bin/sh
# v63 R266-patched: wine 11.21 chroot prefix init (idempotent); hold envstart RUNNING without wine4 procs
WINEPREFIX=/root/.wine WINEARCH=win64 HOME=/root DISPLAY=:0 WINEDEBUG=-all \
  /usr/bin/chroot /opt/wine-edge /usr/bin/wineboot -u
exec sleep infinity
--- verify patched conf block ---
[program:metatrader]
command=/usr/bin/chroot /opt/wine-edge /usr/bin/wine /root/Metatrader/terminal64.exe /portable /config:/root/Metatrader/mt5_login.ini
environment=DISPLAY=:0,WINEPREFIX=/root/.wine,HOME=/root,WINEDEBUG=-all
autorestart=true
conf md5 after: 68db91546efd1502997af4276c5a5d2d (changed: YES)
--- supervisor reread + update (parse check) ---
metatrader: changed
reread_rc=0
metatrader: stopped
metatrader: updated process group
update_rc=0
--- start envstart + metatrader ---
envstart: started
metatrader: ERROR (no such file)
--- status at t+30s ---
dbus                             RUNNING   pid 5, uptime 9:19:35
envstart                         RUNNING   pid 10993, uptime 0:00:32
metatrader                       FATAL     can't find command '/usr/bin/chroot'
slim                             RUNNING   pid 3, uptime 9:19:35
x11vnc                           RUNNING   pid 1454, uptime 8:38:39
10513 root      0:00 {wineboot.exe} C:\windows\system32\wineboot.exe --init
--- MT5 log tail (expect Wine 11.21 line, new start) ---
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
--- resources ---
              total        used        free      shared  buff/cache   available
Mem:           1235         251         470           9         513         837
===RA2 DONE===

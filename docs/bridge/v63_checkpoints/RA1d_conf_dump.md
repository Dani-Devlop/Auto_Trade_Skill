===RA1d SUPERVISORD CONF DUMP===
Thu Dec 31 06:07:07 UTC 2026
--- full conf (scrubbed) ---
[supervisord]
nodaemon=true
user=root

[program:slim]
command=slim
autorestart=true
priority=100

[program:x11vnc]
command=/root/x11vnc-session.sh
autorestart=true
priority=200

[program:dbus]
command=/usr/bin/dbus-daemon --system --nofork
user=root
autorestart=true
priority=300

[program:envstart]
command=/root/start.sh
autorestart=true
priority=400

[unix_http_server]
file = /tmp/supervisor.sock
chmod = 0777
chown= nobody:nogroup
username = $USER
password=REDACTED = $PASSWORD=REDACTED

[supervisorctl]
serverurl = unix:///tmp/supervisor.sock
username = $USER
password=REDACTED = $PASSWORD=REDACTED
prompt = supervisor


[program:metatrader]
command=/usr/bin/wine /root/Metatrader/terminal64.exe /portable /config:/root/Metatrader/mt5_login.ini
environment=DISPLAY=:0
autorestart=true
stdout_logfile=/dev/fd/1
stdout_logfile_maxbytes=0
redirect_stderr=true




[rpcinterface:supervisor]
supervisor.rpcinterface_factory = supervisor.rpcinterface:make_main_rpcinterface
--- conf md5 ---
743d52e84913933f48ec5b7ba4a5de5d  /etc/supervisord.conf
--- envstart child tree ---
10140 root      0:00 winecfg.exe
--- x11 auth file ---
-rw-------    1 root     root            74 Dec 30 21:06 /var/run/slim.auth
===RA1d DONE===

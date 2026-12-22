#!/bin/sh
# PHASE 3P (v42) PA3 — FULL-STACK SUPERVISION batch (device-side, over SSH stdin).
# Adds pipeline_loop (collector+executor+tg_daily+alerts+z8+autofire+gate_actions+
# shadow+kill_switch children per repo pipeline_loop.sh) and pusher (R90, every
# 300s) under the image's existing supervisord (sshd+metatrader already there).
# Idempotent; boot survival = supervisord is the image entrypoint (no volume,
# writable layer persists across Restart; NEVER Redeploy per R92).
echo "=== MARKER v42_pa3_supervise v1 ==="
date -u '+DEVICE_UTC %Y-%m-%dT%H:%M:%SZ'
CONF=/etc/supervisord.conf

if grep -q 'program:pipeline_loop' $CONF; then
  echo "pipeline_loop stanza already present (idempotent skip)"
else
cat >> $CONF <<'EOF'

[program:pipeline_loop]
command=/bin/sh /root/ats/scripts/pipeline_loop.sh
directory=/root
autostart=true
autorestart=true
startretries=10
startsecs=5
stopsignal=TERM
stopwaitsecs=20
stdout_logfile=/var/log/supervisor/pipeline_loop_sup.log
stderr_logfile=/var/log/supervisor/pipeline_loop_sup.err

[program:pusher]
command=/usr/bin/python3 /root/ats/scripts/v14_pusher.py --every 300 --resume
directory=/root/ats
environment=GIT_ASKPASS="/root/ats/.git-auth",GIT_TERMINAL_PROMPT="0"
autostart=true
autorestart=true
startretries=10
startsecs=5
stopsignal=TERM
stopwaitsecs=20
stdout_logfile=/var/log/supervisor/pusher.log
stderr_logfile=/var/log/supervisor/pusher.err
EOF
echo "stanzas appended"
fi

supervisorctl reread 2>&1
supervisorctl update 2>&1
sleep 12
echo "--- status (R91 proof) ---"
supervisorctl status 2>&1
echo "--- listeners ---"
netstat -tln 2>/dev/null | grep -E ':22 |:5900|:15557' || true
echo "--- pipeline children heartbeat ---"
ls /root/forward_state/pids/ 2>/dev/null || echo "pids dir not yet created (fresh state, expected until PA4)"
tail -n 6 /root/forward_state/logs/pipeline_loop.log 2>/dev/null || echo "no pipeline log yet"
echo "=== END v42_pa3_supervise v1 ==="

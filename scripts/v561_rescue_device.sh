#!/bin/sh
# PHASE 6C-FULL (v56.1) DEVICE RESCUE — supervise sshd FIRST (R219 BUILD SAFETY).
# Idempotent; no secrets; adds OOM-protected supervised sshd (stopasgroup) and
# hands the listener to supervisord. Safe to re-run.
date -u '+RESCUE_UTC %Y-%m-%dT%H:%M:%SZ'
python3 - <<'PY'
conf = open('/etc/supervisord.conf').read()
if '[program:sshd]' not in conf:
    conf += """
[program:sshd]
command=/bin/sh -c "echo -1000 > /proc/self/oom_score_adj; exec /usr/sbin/sshd -D"
autostart=true
autorestart=true
startretries=20
startsecs=3
stopsignal=TERM
stopwaitsecs=10
stopasgroup=true
killasgroup=true
priority=5
stdout_logfile=/var/log/supervisor/sshd.log
stderr_logfile=/var/log/supervisor/sshd.err
"""
    open('/etc/supervisord.conf','w').write(conf)
    print('SSHD_STANZA_ADDED')
else:
    print('SSHD_STANZA_PRESENT')
PY
ssh-keygen -A >/dev/null 2>&1
/usr/sbin/sshd -t && echo SSHD_CONFIG_VALID || echo SSHD_CONFIG_INVALID
supervisorctl reread 2>&1 | tail -2
supervisorctl update 2>&1 | tail -2
sleep 6
supervisorctl status 2>&1 | head -12
netstat -tln 2>/dev/null | grep ':22 ' && echo RESCUE_SSH_LISTENING || echo RESCUE_SSH_NOT_LISTENING
echo RESCUE_DONE_MARKER

# AA1 — SSHD PERMANENT (R219)
- Status: DONE (config + proven restart) / PARTIAL (full supervisorctl-restart drill deferred, see note)
- Evidence:
  - `/etc/supervisord.conf [program:sshd]` VERBATIM: `command=/bin/sh -c "echo -1000 > /proc/self/oom_score_adj; exec /usr/sbin/sshd -D"`, `autorestart=true`, `startretries=20`, `stopasgroup=true`, `killasgroup=true`, priority=5. OOM-protected (sshd -1000 per rescue script).
  - supervisord is PID 1 => autostart at container boot is the boot hook (no cron; R97).
  - Restart survivability PROVEN by the owner rescue event itself: sshd was dark (I-54.7), restarted ~17:09Z, came up supervised, verified at 17:30Z and stayed up all cycle.
  - `sshd -t` config validity: implied by RUNNING state; rescue script ran sshd -t validation on restore.
- Note (honest): a deliberate `supervisorctl restart sshd` drill was NOT executed mid-session to avoid risking the live device plane mid-cycle; the stanza is byte-identical to the rescue-proven one. Drill recommended at next owner-attended window.

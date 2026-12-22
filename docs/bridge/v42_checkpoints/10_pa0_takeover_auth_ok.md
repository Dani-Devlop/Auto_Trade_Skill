# 3P cycle-2 checkpoint 10 — PA0 SSH TAKEOVER AUTH_OK (2026-12-22T18:00Z)

Owner delivered SSH password via IM (`SSH_PASSWORD=...`; stored sandbox-side
`/home/z/my-project/.env` + `.sshpw`, chmod 600, NEVER printed/committed, R94).

Probe `scripts/v52_pa0_probe.py` re-run -> verdict **AUTH_OK_HEALTH_COLLECTED**
(evidence: `data/forward/reports/v52_pa0_probe.json`, cycle-1 was AUTH_FAIL_PENDING_OWNER).

## Device survey (Alpine 3.13.4, container 733d6ce8c0d1, host kernel 6.12.22)

| Item | State |
| --- | --- |
| supervisor | dbus/envstart/slim/sshd/x11vnc RUNNING; **metatrader FATAL** (-> PA1) |
| listeners | :22 sshd (owner-bootstrapped), :5900 x11vnc (raw VNC primary); **no 15557, no 6900** |
| volume | overlay writable layer only — R92 no-volume CONFIRMED (mount shows single overlay /) |
| /root/ats | MISSING (fresh container, as expected) |
| /root/forward_state | MISSING (fresh container, as expected) |
| metatrader stanza | `wine /root/Metatrader/terminal64.exe /portable`, autorestart=true, stdout=/dev/fd/1 |
| supervisord logdir | none on disk (`stdout_logfile=/dev/fd/1`) -> FATAL evidence chased process-side (PA1b) |
| python | 3.8.15; zmq/requests/numpy import FAIL (fresh image; -> PA2 installs) |
| rsync/git | absent (scp present) — deploy path = git archive over SSH (PA2 prepared) |
| .ash_history | owner bootstrap visible: apk openssh, sshd stanza appended to supervisord.conf, chpasswd (value NOT reproduced, R94) |

Endpoint is the NEW Railway service; old device (tramway) remains DARK 99.3h+
(separate plane, no failback planned; state continuity via repo mirror reseed PA4).

STOP-word compliance: no orders enabled; rc=7 lock untouched; fwd_demo=0.

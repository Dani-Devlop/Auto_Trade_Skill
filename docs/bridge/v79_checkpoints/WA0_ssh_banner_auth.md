# v79.2 WA0 — SSH BANNER + AUTH (device exec RESTORED)

Date: 2027-01-01 ~06:3xZ (device uptime clock). Executor: autonomous agent (paper/demo only).

## VERDICT: PASS — device reachable, owner-restore confirmed

- TCP banner reseau.proxy.rlwy.net:36034: `SSH-2.0-OpenSSH_8.4` (was TCP-accept+reset / no banner
  during v76 cycle-1/2 darkness 2026-12-31 13:09Z -> 18:14Z; owner performed manual restore per
  v79.2 carried state "sshd UP (owner manual)").
- Auth: paramiko password auth OK (credential from local .sshpw, mode 600, never printed).
  NOTE disclosed verbatim: .sshpw stat anomaly in recycled sandbox (ls size field read 4 bytes,
  runtime read = 15 bytes) — file content valid, auth succeeded, no credential action taken.
- supervisord status (verbatim): dbus FATAL / envstart RUNNING pid 7 / metatrader RUNNING pid 40987
  uptime 11:25:06 / slim RUNNING pid 27 / x11vnc RUNNING pid 43124.
  sshd NOT yet a supervisord program -> WA1 applies R289 supervised-sshd (v561 rescue, R219-safe).
- hostname rep-02cb819b-abd40edc28b0-0-0; uptime 1 day.
- No MT5 restart, no wineserver -k, no config-login override (R290 ADOPT-LIVE in force from now on).

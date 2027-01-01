# v79.2 WA1 — SSHD SUPERVISED (R289) + SSHD-ONLY DRILL

Date: 2027-01-01 06:32-06:34Z. Executor: autonomous agent (paper/demo only).

## VERDICT: PASS — sshd is now a supervised, autorestarting program; metatrader untouched

## Sequence (verbatim evidence)

Pass 1 (v561 lineage + R289 rigor additions) — fail-closed as designed:
- LKG backup OK: /etc/supervisord.conf.lkg_sshd_20270101T063226Z
- SSHD_STANZA_ADDED (OOM-protected: oom_score_adj -1000, stopasgroup, autorestart=true, retries 20)
- reread REJECTED: "CANT_REREAD: ... /var/log/supervisor/sshd.log does not exist" (v561 assumed
  a log dir absent on this device) -> rollback guard fired: ROLLBACK_STANDALONE_STARTED; my live
  session unaffected; metatrader pid 40987 unchanged.
- Disclosure: v561's unconditioned log-path assumption was the root cause; no supervisor state
  corruption (running config untouched; only future reread blocked until fix).

Pass 2 (WA1b hotfix, R159):
- LOGDIR_OK (mkdir -p /var/log/supervisor) -> reread clean: "sshd: available"
- :22 holder identified by netstat: pid 41030 "sshd [listener]" (owner standalone; NOT PPID-1 —
  pass-1 detection window disclosed) -> STANDALONE_KILLED
- supervisorctl update -> "sshd: added process group" -> poll1 sshd RUNNING pid 52984
- SSHD_SUPERVISED_OK (rollback guard PASS path)
- sshd-ONLY drill: supervisorctl restart sshd -> RUNNING pid 52998;
  metatrader pid before=40987 after=40987 -> METATRADER_PID_UNCHANGED_PASS (NEVER restarted MT5)
- External probe (sandbox-side, post-drill): `SSH-2.0-OpenSSH_8.4` banner UP

## Guarantees now in force

- sshd survives crash/restart loops (autorestart=true, startretries=20, OOM-adj -1000) — ends the
  recurring unsupervised-sshd failure mode that darkened 2026-12-31 13:09Z->18:14Z.
- R290 ADOPT-LIVE honored throughout: NO metatrader restart, NO wineserver -k, NO config-login
  override, NO profile rewrite; supervisord status shows metatrader uptime continuity 11:25->11:27h.

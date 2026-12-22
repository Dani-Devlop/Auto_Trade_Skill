# 3P cycle-2 checkpoint 11 — PA1 MT5 REPAIRED: FATAL -> RUNNING (2026-12-22T18:07Z)

Owner word in force: **MT5 REPAIR** (supervisord logdir root-cause first, bounded fixes only).
Evidence: `data/forward/reports/v52_pa1_repair.json`; device batches
`scripts/v52_pa1_mt5_repair.sh` / `v52_pa1b_rootcause.sh` / `v52_pa1c_lfs_pointer.sh`,
fetcher `v52_pa1_lfs_fetch.py`, uploader `v52_pa1_fix_upload.py`.

## Root cause (chased, not guessed)

supervisord has NO on-disk log (`stdout_logfile=/dev/fd/1`) -> logdir iteration found
nothing; root cause established from filesystem evidence instead:

- `/root/Metatrader/terminal64.exe` = **134 bytes**; content = **Git LFS pointer**
  (`version https://git-lfs.github.com/spec/v1 oid sha256:ee0871f4... size 127725264`);
  metaeditor64/metatester64/uninstall.exe identical pattern (133 B each).
- => Railway built the ejtraderLabs/Metatrader5-Docker image **without git-lfs pull**;
  MT5 binaries were never real; `wine terminal64.exe` executes a text file, exits
  instantly; `autorestart=true` retries exhaust -> **FATAL**. 15557 absence is a
  consequence (no terminal process), not an independent fault.
- Secondary fault: metatrader stanza had no `DISPLAY` env -> real binary could not
  reach X :0.

## Bounded fix (all disclosed; no Redeploy; no credentials touched, R87)

1. Fetched true LFS objects sandbox-side from the PUBLIC image repo (lfs batch API,
   no auth), **sha256 verified against the device pointer oids before upload**
   (terminal64 127,725,264 B = ee0871f4...; metaeditor64 60,826,856 B = 6d35e9ab...).
2. SFTP upload -> `/root/Metatrader/` (28.1s / 11.4s), chmod 755.
3. `/etc/supervisord.conf` [program:metatrader] patched: `environment=DISPLAY=:0`
   (sed insert; stanza re-read verified).
4. `supervisorctl reread/update` -> `metatrader: changed -> updated process group`.

## Verification

- `metatrader RUNNING pid 1575` (supervisorctl status, 18:06Z); wine proc
  `/root/Metatrader/terminal64.exe /portable` alive (1:42 CPU); winemenubuilder spawned.
- :5900 LISTEN (x11vnc; raw VNC `ballast.proxy.rlwy.net:25873` primary per owner).
- :15557 NOT listening — **expected**: terminal sits at broker-login screen; keys are
  owner-only via VNC (R87). Agent verified process/listener health only.
- :6900 absent (noVNC web not in image; non-blocking, disclosed).

Restart-safe note: supervisord.conf edit + binaries live in the writable layer —
survive container Restart, LOST on Redeploy (R92: NEVER Redeploy; DR runbook PA9).

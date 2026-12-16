# v23 W1+W1b — SSH DIAGNOSIS (verbatim evidence, 2026-12-16T10:16-10:17Z)

Owner premise: a REDEPLOY wiped ephemeral /opt (/opt/wine-edge/bin/wine MISSING); /root persistent.
All evidence below is verbatim from on-device `sh /root/src/w23_w1_diag.sh` + `w23_w1b_verify.sh`
(via ssh root@tramway.proxy.rlwy.net:53142, sshd owner-restored pid 2835).

## 1. sshd / services (R5, R2)
- `tcp 0.0.0.0:22 LISTEN 2835/sshd [listener]` — sshd UP (owner restored; matches directive).
- supervisord pid 1 alive; slim, X (-nolisten tcp vt07), x11vnc-session.sh + x11vnc RUNNING.
  (dbus/envstart not re-checked this pass; not touched, R2.)
- Supervised instance-1 ALIVE: `2773 root 1:49 {main} /root/Metatrader/terminal64.exe /portable`
- NO instance-2 process (pattern `config:mt5_login.ini`: none) before W3.
- NO listener on 1555x before W3 (EA not attached).

## 2. /usr/bin/wine identity (W1 item)
- `-rwxr-xr-x 319 bytes Dec 15 23:15 /usr/bin/wine` — a `#!/bin/sh` WRAPPER SCRIPT (v21 Part B), not ELF.
- Wrapper content (319b, verbatim):
  ```
  #!/bin/sh
  # v21 Part B wrapper: edge wine 11.21 binaries + edge libs via host musl loader
  # (host-musl mode proven by reg query test; OpenGL/GL may be degraded - qsort_r missing in host musl 1.2.2)
  export LD_LIBRARY_PATH=/opt/wine-edge/usr/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}
  exec /opt/wine-edge/usr/bin/wine "$@"
  ```
- `/usr/bin/wine --version` → `wine-11.21` (wrapper resolved /opt/wine-edge successfully).

## 3. /opt/wine-edge state — INTACT (owner premise DOES NOT hold on this container)
- `ls /opt` → `wine-edge` present.
- `du -sm /opt/wine-edge` → **774 MB**; top-level mtimes Dec 15 22:59-23:02 (= v21 original creation,
  NOT a post-wipe re-creation; package-internal mtimes Nov 11/Nov 30 2026 preserved).
- `/opt/wine-edge/usr/bin/wine` present (14,224 bytes) — NOTE: owner checked `/opt/wine-edge/bin/wine`,
  a path that NEVER existed in the v21 layout (real path is `usr/bin/wine`).
- Absolute-path functional test: `PATH=/opt/wine-edge/usr/bin:$PATH LD_LIBRARY_PATH=/opt/wine-edge/usr/lib
  /opt/wine-edge/usr/bin/wine --version` → `wine-11.21`, **ver_exit=0**; wineserver → `Wine 11.21`.
- Edge musl loader present: `/opt/wine-edge/lib/ld-musl-x86_64.so.1` (670,312 bytes).
- CONCLUSION: no redeploy wiped /opt on THIS container (or this container is the pre-redeploy fs).
  Owner finding recorded verbatim and reconciled: path checked was `bin/wine` (nonexistent layout).

## 4. /root persistence + cache search (W1 items)
- /root: Metatrader, Metatrader2, mt5setup.exe, src, start.sh, x11vnc-session.sh (all present).
- /root/src: BRIDGE_NOTES.md, relaunch2.py, zmtp_ro_client.py, mt5_inst2.log, screens*, etc.
- /root/src/.checkpoints: v21 recon/A1/A2/B1 files + m1_state.json + pip_pyzmq.log.
- **apk cache search: `find /root -maxdepth 5 -name '*.apk' -not -path '*/drive_c/*'` → EMPTY.**
  APKINDEX search → EMPTY. No cached tarballs (v21 did not cache apks under /root).
- v21 resolver script NOT found under /root (v21 used /tmp scripts, wiped); v21-a2 manual resolver
  recovered from the REPO (scripts/v21_a2_extract.sh) and its `I:`-as-provides BUG fixed in v23:
  /root/src/wine_resolver_p.py staged (uses APKINDEX `p:` field), NOT executed (see W2 route).

## 5. MT5 dirs / prefix / EA
- `/root/Metatrader2/MQL5/Experts/ejtraderMT.ex5` + `MQL5/Indicators/ejtraderMTIndicator.ex5` PRESENT
  (portable data dir confirmed).
- `/root/.wine` + `/root/.wine.bak403` present.
- mt5_login.ini present (values masked; keys correct: Login/Password/Server/NewsEnable/Expert/...).
- /root/.env: `-rw------- 243 bytes Dec 15 10:52` (never read; keys only used on-device).

## 6. disk/RAM (R6 guard)
- df: 24.6G total, 3.7G used, 20.9G free (15%) — before W2 copy.
- free -m: total 1235, used 279, available 785.

## W1 verdict
Diagnosis complete. Bridge preconditions: sshd UP, wine 11.21 INTACT (contrary to owner premise —
documented, no blame), EA binary PRESENT, prefix INTACT, NO instance-2 running, NO 1555x listener.

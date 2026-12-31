# MA0 PROBE (v75) — 20261231T105738Z verbatim device truth
- SSH banner+auth: PROVEN (paramiko connect reseau.proxy.rlwy.net:36034, 4-retry ladder unused)
- carried pid 1019: NOT RUNNING -> fresh deploy; supervisord IS pid 1 (container init), uptime 13h41m
- services (as found): dbus/envstart/metatrader/slim/x11vnc ALL RUNNING (0 FATAL)
- wine host /usr/bin/wine --version: wine-4.0.3 (superseded wrapper; see MB)
- wine chroot: chroot /opt/wine-edge /usr/bin/wine --version -> wine-11.21 (carried v71 restore ALIVE)
- MT5: terminal64 build 6416 RUNNING on "Wine 11.21" (journal verbatim 10:34:32Z); supervised via busybox chroot
- ports 15557/15558: NOT LISTENING (EA not attached; bridges down)
- git /root/ats HEAD: c81f5275 (v73 LG1) clean; untracked device_run/ only
- /root/.env: 4 MT5_ keys, perms 600 (owner-verified v73; never echoed)
- /root/ats/.env: keys GH_TOKEN,TELEGRAM_BOT_TOKEN,TELEGRAM_OWNER_CHAT_ID,ATS_PAPER_ONLY,ATS_ALLOW_REAL_ORDERS; perms 600; values never echoed; gitignored (check-ignore PASS)
- booleans: ATS_ALLOW_REAL_ORDERS!=1 (ok); ATS_PAPER_ONLY=1 (ok)
- python3.8.15: numpy 1.19.5 PRESENT; pyzmq MISSING -> repaired this cycle: pip pyzmq==26.4.0 -> import OK
- /root/forward_state: 122 files; v70_dispatch state fresh (cursor 0; day_equity empty)
- audit ledger data/forward/audit/v36k_ledger.jsonl: 166 lines, seq165 tail (carried)
- disk 20.7G free; mem 1235MB total
- pyzmq repair verbatim: WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
pyzmq 26.4.0 libzmq 4.3.5

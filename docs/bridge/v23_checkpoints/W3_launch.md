# v23 W3 — PERSISTENT LAUNCHER /root/launch_mt5.sh WRITTEN + EXECUTED (2026-12-16T10:19Z)

## Deliverable (persistent, survives redeploys)
`/root/launch_mt5.sh` (chmod +x). Behavior:
- reads /root/.env (600) via sed; NEVER prints secrets; aborts if MT5_LOGIN/PASSWORD/SERVER missing.
- writes /root/Metatrader2/mt5_login.ini (600) with printf (no shell expansion of secret bytes):
  `[Common] Login/Password/Server/NewsEnable=0` + `[StartUp] Expert=ejtraderMT.ex5,
  ExpertSymbol=EURUSD, ExpertPeriod=M1` — plain filename (MT5 prepends `Experts\` itself;
  v21 documented refusal of doubled `Experts\Experts\`).
- kills ONLY previous instance-2: `pgrep -f 'config:mt5_login.ini'` → kill by PID.
  Supervised instance-1 (plain `/portable`, no config arg) NOT matched — R2 preserved.
- launches by ABSOLUTE wine path (v23 requirement):
  `cd /root/Metatrader2; WINEPREFIX=/root/.wine DISPLAY=:0
   LD_LIBRARY_PATH=/root/wine-edge/usr/lib setsid nohup /root/wine-edge/usr/bin/wine
   terminal64.exe /portable /config:mt5_login.ini </dev/null >>/root/src/mt5_inst2.log 2>&1 &`
  (v21-proven pattern; /portable kept; only wine binary path made absolute+persistent.)

## Run output (verbatim)
```
no previous instance-2 running
ini written (600): Expert=ejtraderMT.ex5 ExpertSymbol=EURUSD ExpertPeriod=M1
launched pid=3018 wine=/root/wine-edge/usr/bin/wine (absolute) log=/root/src/mt5_inst2.log
```

## System changes (R4)
1. `/root/launch_mt5.sh` (new, persistent, executable).
2. `/root/Metatrader2/mt5_login.ini` rewritten (same keys, values from /root/.env; chmod 600).
3. MT5 instance-2 process started (pid 3018) — paper-only demo terminal; NO order code.
4. `/root/src/mt5_inst2.log` appended by terminal stderr.

Wait ~110s then W4 verification (see W4_verify.md).

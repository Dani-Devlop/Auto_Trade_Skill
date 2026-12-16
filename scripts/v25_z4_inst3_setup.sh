#!/bin/sh
# v25 Z4 STEP1: create instance-3 (AgentBridge file-IPC, DATA-ONLY) — bounded, idempotent
# Changes (R4 verbatim): NEW dir /root/Metatrader3 (copy of essential tree from /root/Metatrader2),
# NEW files: MQL5/Experts/AgentBridge.ex5 (copy), MQL5/Presets/agentbridge_v25.set,
# NEW: /root/Metatrader3/mt5_login_agentbridge.ini (600, secrets from .env, never printed),
# NEW: /root/launch_mt5_inst3.sh (700). NO existing process/dir touched. instance-1 supervised: untouched.
set -e
SRC=/root/Metatrader2
DST=/root/Metatrader3
WINE=/root/wine-edge/usr/bin/wine

echo "[inst3] $(date -u +%Y-%m-%dT%H:%M:%SZ) step1 start"
free -m | head -2 | tail -1

if [ ! -x "$WINE" ]; then echo "FAIL_WINE_MISSING"; exit 1; fi
if [ -f "$DST/terminal64.exe" ] && [ -f "$DST/MQL5/Experts/AgentBridge.ex5" ]; then
  echo "[inst3] already provisioned — skip copy"
else
  mkdir -p "$DST"
  for item in terminal64.exe MQL5 Config Profiles Terminal.ico; do
    [ -e "$SRC/$item" ] && cp -r "$SRC/$item" "$DST/" && echo "[inst3] copied $item"
  done
  cp /root/Metatrader2/MQL5/Experts/AgentBridge.ex5 "$DST/MQL5/Experts/AgentBridge.ex5" 2>/dev/null || true
  echo "[inst3] copy done"
fi

# inputs preset: 4 Track A/B symbols (EURUSD + metals + CHFJPY)
mkdir -p "$DST/MQL5/Presets"
cat > "$DST/MQL5/Presets/agentbridge_v25.set" <<'EOF'
; v25 Z4 agentbridge inputs (Track A/B symbol set; DATA-ONLY)
InpSymbols=EURUSD,XAUUSD,XAGUSD,CHFJPY
InpAliveSec=15
InpMaxBarsPerCycle=10
EOF
echo "[inst3] preset written"

# launch script (mirrors launch_mt5.sh; kill pattern unique to instance-3)
cat > /root/launch_mt5_inst3.sh <<'EOF'
#!/bin/sh
# v25 Z4: PERSISTENT launcher for MT5 instance-3 (AgentBridge.ex5 file-IPC DATA-ONLY)
# - credentials from /root/.env (chmod 600); NEVER printed
# - kills ONLY previous instance-3 (pattern 'config:mt5_login_agentbridge.ini' unique)
ENVF=/root/.env
INI=/root/Metatrader3/mt5_login_agentbridge.ini
WINE=/root/wine-edge/usr/bin/wine
LOG=/root/src/mt5_inst3.log

getenv() { sed -n "s/^$1=//p" "$ENVF" | head -1; }
LOGIN=$(getenv MT5_LOGIN)
PASSWORD=$(getenv MT5_PASSWORD)
SERVER=$(getenv MT5_SERVER)
if [ ! -x "$WINE" ]; then echo "FAIL_WINE_MISSING"; exit 1; fi
if [ -z "$LOGIN" ] || [ -z "$PASSWORD" ] || [ -z "$SERVER" ]; then echo "FAIL_ENV_KEYS_MISSING"; exit 1; fi

PIDS=$(pgrep -f 'config:mt5_login_agentbridge.ini' 2>/dev/null)
if [ -n "$PIDS" ]; then
  for p in $PIDS; do echo "killing previous instance-3 pid=$p"; kill "$p" 2>/dev/null; done
  sleep 3
else
  echo "no previous instance-3 running"
fi

{
printf '[Common]\n'
printf 'Login=%s\n' "$LOGIN"
printf 'Password=%s\n' "$PASSWORD"
printf 'Server=%s\n' "$SERVER"
printf 'NewsEnable=0\n'
printf '[StartUp]\n'
printf 'Expert=AgentBridge.ex5\n'
printf 'ExpertSymbol=EURUSD\n'
printf 'ExpertPeriod=M1\n'
printf 'ExpertParameters=agentbridge_v25.set\n'
} > "$INI"
chmod 600 "$INI"
echo "ini written (600): Expert=AgentBridge.ex5 ExpertParameters=agentbridge_v25.set"

mkdir -p /root/src
cd /root/Metatrader3 || exit 1
export WINEPREFIX=/root/.wine
export DISPLAY=:0
export LD_LIBRARY_PATH=/root/wine-edge/usr/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}
setsid nohup "$WINE" terminal64.exe /portable /config:mt5_login_agentbridge.ini </dev/null >>"$LOG" 2>&1 &
echo "launched instance-3 pid=$! log=$LOG"
EOF
chmod 700 /root/launch_mt5_inst3.sh
echo "[inst3] launch_mt5_inst3.sh written (700)"
echo "[inst3] step1 done — launch via step2"

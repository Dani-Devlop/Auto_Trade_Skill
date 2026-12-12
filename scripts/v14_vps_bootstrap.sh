#!/usr/bin/env bash
# 2I-PERSIST OWNER-BOOTSTRAP (idempotent) — persistent VPS execution env.
#
# Implements owner message "PHASE 2I — MT5 CONNECTION + LIVE FORWARD
# EXECUTION" STEP 1 Option A, wired to the COMMITTED v14 artifacts:
#   ats-forward.service  -> scripts/forward_execution.py  (collector+executor
#                           persistent paper service; Restart=always)
#   ats-pusher.service   -> scripts/v14_pusher.py --every 300 --resume
#                           (whitelist checkpoints + §2 reports)
#   ats-bridge.service   -> scripts/v14_mt5_bridge.py     (optional,
#                           ENABLE_BRIDGE=1; broker M1 DATA-ONLY)
#
# SAFETY (V8, unchanged): nothing here places orders. forward_execution.py
# and v14_mt5_bridge.py contain NO order code and REFUSE order-enabling env
# vars (rc=7). Real-demo orders require pass-set>0 AND owner words
# CONNECT MT5; live orders require CONNECT LIVE — absent.
#
# Usage (idempotent — safe to re-run every session):
#   bash scripts/v14_vps_bootstrap.sh                 # systemd path
#   FALLBACK_NO_SYSTEMD=1 bash scripts/v14_vps_bootstrap.sh   # nohup path
#   ENABLE_BRIDGE=1 bash scripts/v14_vps_bootstrap.sh         # + MT5 bridge
#   INSTALL_MT5_DEPS=1 bash scripts/v14_vps_bootstrap.sh      # + wine/xvfb (V4)
# Env: ATS_DIR (default ~/Auto_Trade_Skill), ATS_CYCLE (default 60)
set -uo pipefail

ATS_DIR="${ATS_DIR:-$HOME/Auto_Trade_Skill}"
REPO_URL="https://github.com/Dani-Devlop/Auto_Trade_Skill.git"
ATS_CYCLE="${ATS_CYCLE:-60}"
SUDO=""
if [ "$(id -u)" -ne 0 ] && command -v sudo >/dev/null 2>&1; then SUDO="sudo"; fi

echo "[1/6] repo at $ATS_DIR"
if [ ! -d "$ATS_DIR/.git" ]; then
  git clone "$REPO_URL" "$ATS_DIR"
else
  git -C "$ATS_DIR" pull --ff-only || { echo "pull failed (keep local state; inspect manually)"; }
fi
cd "$ATS_DIR"

echo "[2/6] python deps (numpy needed by executor; pandas/pytest for suite)"
python3 -m pip install --quiet pandas numpy requests pyyaml pytest || \
  echo "pip install failed — install manually before starting services"

echo "[3/6] .env (chmod 600, gitignored; NEVER printed, NEVER committed)"
if [ ! -f .env ]; then
  cat > .env <<'ENVEOF'
# Fill these BEFORE starting services (values are never echoed by scripts):
GH_TOKEN=
TG_BOT_TOKEN=
OWNER_CHAT_ID=
# MT5 demo (V4 bridge; server MetaQuotes-Demo only):
MT5_LOGIN=
MT5_PASSWORD=
MT5_SERVER=MetaQuotes-Demo
ENVEOF
  chmod 600 .env
  echo "  -> .env created EMPTY: EDIT IT NOW (GH_TOKEN/TG_BOT_TOKEN/OWNER_CHAT_ID/MT5_*); then re-run this script."
else
  chmod 600 .env
  echo "  -> existing .env kept (values untouched)."
fi
grep -q '^\.env$' .gitignore 2>/dev/null || echo ".env" >> .gitignore

echo "[4/6] forward data dirs (append-only, gitignored raw per V1)"
mkdir -p data/forward/bars data/forward/context data/forward/cot \
         data/forward/trades data/forward/reports data/forward/broker \
         data/forward/mt5/bridge
for d in data/forward/bars data/forward/context data/forward/trades \
         data/forward/broker data/forward/mt5 collector.log pusher.log \
         forward_service.log bridge.log; do
  grep -qxF "$d" .gitignore 2>/dev/null || echo "$d" >> .gitignore
done

# ENABLE_BRIDGE=1: map the MT5 wine COMMON Files bridge folder into the
# repo (AgentBridge.mq5 writes there via FILE_COMMON). Idempotent; the
# repo dir is replaced by a symlink ONLY if it exists and is empty.
if [ "${ENABLE_BRIDGE:-0}" = "1" ]; then
  WINEPREFIX="${WINEPREFIX:-$HOME/.wine}"
  WINE_COMMON="$WINEPREFIX/drive_c/ProgramData/MetaQuotes/Terminal/Common/Files/bridge"
  if [ -d "$WINE_COMMON" ]; then
    if [ -d data/forward/mt5/bridge ] && [ -z "$(ls -A data/forward/mt5/bridge 2>/dev/null)" ]; then
      rmdir data/forward/mt5/bridge
    fi
    [ -e data/forward/mt5/bridge ] || ln -s "$WINE_COMMON" data/forward/mt5/bridge
    echo "  bridge dir mapped: data/forward/mt5/bridge -> $WINE_COMMON"
  else
    echo "  wine common bridge dir not found yet ($WINE_COMMON) — keeping plain dir; re-run after MT5 install"
  fi
fi

if [ "${FALLBACK_NO_SYSTEMD:-0}" = "1" ]; then
  echo "[5/6] NO-SYSTEMD fallback (session VPS): starting with nohup"
  nohup python3 scripts/forward_execution.py --cycle-seconds "$ATS_CYCLE" \
    >> forward_service.log 2>&1 &
  echo "  forward service pid $! (log: forward_service.log)"
  nohup python3 scripts/v14_pusher.py --every 300 --resume >> pusher.log 2>&1 &
  echo "  pusher pid $! (log: pusher.log)"
  if [ "${ENABLE_BRIDGE:-0}" = "1" ]; then
    nohup python3 scripts/v14_mt5_bridge.py --every 10 >> bridge.log 2>&1 &
    echo "  MT5 bridge (DATA-ONLY) pid $! (log: bridge.log)"
  fi
  echo "[6/6] hint: re-run this script after every VPS session (idempotent);"
  echo "      pause gaps are backfilled by the collector (still forward)."
  exit 0
fi

echo "[5/6] systemd units"
UNIT_DIR="/etc/systemd/system"
$SUDO tee "$UNIT_DIR/ats-forward.service" >/dev/null <<UNITEOF
[Unit]
Description=ATS 2I-v14 Forward Execution Service (PAPER, V8)
After=network.target

[Service]
Type=simple
User=%p
WorkingDirectory=${ATS_DIR}
EnvironmentFile=-${ATS_DIR}/.env
ExecStart=/usr/bin/python3 ${ATS_DIR}/scripts/forward_execution.py --cycle-seconds ${ATS_CYCLE}
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
UNITEOF
$SUDO tee "$UNIT_DIR/ats-pusher.service" >/dev/null <<UNITEOF
[Unit]
Description=ATS 2I-v14 Checkpoint Pusher (whitelist commits + §2 reports)
After=network.target

[Service]
Type=simple
User=%p
WorkingDirectory=${ATS_DIR}
EnvironmentFile=-${ATS_DIR}/.env
ExecStart=/usr/bin/python3 ${ATS_DIR}/scripts/v14_pusher.py --every 300 --resume
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
UNITEOF
if [ "${ENABLE_BRIDGE:-0}" = "1" ]; then
  $SUDO tee "$UNIT_DIR/ats-bridge.service" >/dev/null <<UNITEOF
[Unit]
Description=ATS 2I-PERSIST MT5 Bridge (broker M1 ingest, DATA-ONLY)
After=network.target

[Service]
Type=simple
User=%p
WorkingDirectory=${ATS_DIR}
EnvironmentFile=-${ATS_DIR}/.env
ExecStart=/usr/bin/python3 ${ATS_DIR}/scripts/v14_mt5_bridge.py --every 10
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
UNITEOF
  $SUDO systemctl daemon-reload
  $SUDO systemctl enable --now ats-bridge.service
fi
$SUDO systemctl daemon-reload
$SUDO systemctl enable --now ats-forward.service ats-pusher.service

if [ "${INSTALL_MT5_DEPS:-0}" = "1" ]; then
  echo "[extra] V4 MT5 deps (bounded attempt, M7 fallback stands on failure)"
  $SUDO apt-get update -qq && $SUDO apt-get install -y -qq wine64 xvfb xdotool screen || \
    echo "  apt install failed — V4 stays BLOCKED-M7, campaign continues via collector"
  echo "  then run (one-shot, bounded): python3 scripts/v14_mt5_attempt.py --go"
  echo "  EA (v15 §5.1, DATA-only bridge, no order code): cp mt5/AgentBridge.mq5 \"\$WINEPREFIX/drive_c/Program Files/MetaTrader 5/MQL5/Experts/\""
  echo "  compile (bounded): WINEPREFIX=\"\$WINEPREFIX\" wine \"drive_c/Program Files/MetaTrader 5/MetaEditor64.exe\" /compile:'MQL5\\Experts\\AgentBridge.mq5' /log   (see mt5/README.md; UNTESTED until compiled; M7 fallback stands)"
fi

echo "[6/6] status"
systemctl is-active ats-forward.service ats-pusher.service || true
echo "logs:  journalctl -u ats-forward -f   |   journalctl -u ats-pusher -f"
echo "VPS-local counters: data/forward/counters.json (recomputed idempotently)"
echo "STOP reminders: forward_demo_trades locked at 0 (V8); Track B awaits"
echo "owner words (USE DEFAULTS or two names); post-campaign: rotate GH_TOKEN."

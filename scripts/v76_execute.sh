#!/bin/sh
# v76 EXECUTE orchestrator — runs ON DEVICE in one session (idempotent, honest).
# SA recon -> SA5 relaunch-if-dead -> SB engine-once + harness scan -> SB3 dispatcher-once
# -> SC0 bounded monitor (30min, early-exit on ORDER_PLACED) -> SC1 force ONLY if monitor found none.
# All outputs captured to /root/forward_state/logs/ + v76_*.json artifacts.
set -u
FWD=/root/forward_state
LOGD=$FWD/logs
ATS=/root/ats
PY=/usr/bin/python3
SV=$LOGD/v76_sa_recon.log
HB=$LOGD/v76_sa5_relaunch.log
SC=$LOGD/v76_sb_scan.log
MC=$LOGD/v76_sc0_monitor.log
FC=$LOGD/v76_sc_force.log
mkdir -p "$LOGD"
TS=$(date -u '+%F %T')

echo "=== v76 EXECUTE start $TS ==="

echo "--- [SA] recon ---"
sh "$ATS/scripts/v76_sa_recon.sh" 2>&1 | tee "$SV" | sed -n '1,200p'

echo
echo "--- [SA5] relaunch-if-dead ---"
sh "$ATS/scripts/v76_sa5_relaunch.sh" 2>&1 | tee "$HB"

echo
echo "--- [SB] engine single cycle (fresh emission attempt) ---"
cd "$ATS" && $PY scripts/v701_forward_engine.py --once 2>&1 | tail -4
echo "--- engine state after once:"
$PY -c "
import json
st = json.load(open('$FWD/v70_dispatch/engine_state.json'))
print('cycles:', st.get('cycles'), 'last_cycle_utc:', st.get('last_cycle_utc'))
print('summary:', json.dumps(st.get('last_summary'))[:300])
ls = st.get('last_sources') or {}
br = {k: v.get('bridge', 0) for k, v in ls.items() if isinstance(v, dict) and v.get('bridge')}
print('bridge-fed series:', json.dumps(br)[:240])
" 2>&1

echo
echo "--- [SB1/SB2] harness scan (all allowlist cells, fresh-window, NO orders) ---"
cd "$ATS" && $PY scripts/v76_force_harness.py --scan 2>&1 | tee "$SC" | tail -30
echo "--- scan artifact:"
head -c 600 "$FWD/v76_signal_scan.json" 2>/dev/null; echo

echo
echo "--- [SB3] dispatcher single pass (gates live) ---"
cd "$ATS" && $PY scripts/v70_dispatcher.py --once 2>&1 | tail -3

echo
echo "--- [SC0] bounded 30min monitor (early-exit on ORDER_PLACED) ---"
$PY scripts/v76_sc0_monitor.py 2>&1 | tee "$MC" | tail -12
MON=$?
echo "monitor rc=$MON"

if [ "$MON" -ne 0 ]; then
  echo
  echo "--- [SC1] FORCE-FIRST-DEMO-ORDER (R304; EA-truth fail-closed; all gates) ---"
  cd "$ATS" && $PY scripts/v76_force_harness.py --force 2>&1 | tee "$FC" | tail -20
  echo "--- force artifact:"
  head -c 600 "$FWD/v76_force_order.json" 2>/dev/null; echo
else
  echo "monitor found ORDER_PLACED - no force needed"
fi

echo
echo "--- [SD0] trade log rebuild ---"
$PY scripts/v76_sd0_trade_log.py 2>&1 | tail -3

echo
echo "--- final quick status ---"
tail -4 "$FWD/v70_dispatch/decisions.jsonl" 2>/dev/null
echo "=== v76 EXECUTE end $(date -u '+%F %T') ==="

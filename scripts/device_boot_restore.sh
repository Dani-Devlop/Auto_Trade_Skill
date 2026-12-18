#!/bin/sh
# v23 W7: ONE-LINE post-redeploy restore. After ANY redeploy the owner pastes exactly ONE line:
#     sh /root/boot_restore.sh
# Everything it needs lives under persistent /root (wine-edge/, launch_mt5.sh, .env, src/).
# It is idempotent: safe to run when everything is already up.
echo "[boot_restore] $(date -u +%Y-%m-%dT%H:%M:%SZ) start"

# v32.1 O1 (owner word OPS HARDENING): pin the canonical interpreter environment.
# The 2026-12-17 09:10:40Z VNC-console restore resolved python3 ->
# /usr/local/bin/python3 (3.7.10, NO numpy/requests) and the executor
# crash-looped 12+ cycles on ModuleNotFoundError: numpy. pipeline_loop.sh now
# hard-codes PY=/usr/bin/python3 (v31 T3 fix); this pins PATH so EVERY child
# boot_restore launches (resub loop, pipeline, future children) inherits an
# environment where python3 resolves to the canonical /usr/bin/python3
# (3.8.15, numpy 1.19.5). Additive only — no behavior change otherwise.
PY=/usr/bin/python3
export PY
export PATH="/usr/bin:/usr/sbin:/bin:/sbin:$PATH"

# 1) sshd (only if not already listening)
if netstat -tln 2>/dev/null | grep -q ':22 '; then
  echo "[boot_restore] sshd already up"
else
  /usr/sbin/sshd 2>/dev/null
  sleep 1
  if netstat -tlnp 2>/dev/null | grep -q ':22 '; then
    echo "[boot_restore] sshd restored"
  else
    echo "[boot_restore] SSHD_FAILED_TO_START (report verbatim to agent)"
  fi
fi

# 2) MT5 instance-2 via persistent wine (launch_mt5.sh is idempotent: kills only its own pattern)
if [ -x /root/wine-edge/usr/bin/wine ]; then
  sh /root/launch_mt5.sh >>/root/src/boot_restore.log 2>&1
  echo "[boot_restore] launch_mt5.sh executed (log: /root/src/boot_restore.log)"
else
  echo "[boot_restore] /root/wine-edge MISSING (true wipe). Fallback:"
  echo "[boot_restore]   python3 /root/src/wine_resolver_p.py   # re-download+extract edge wine (no compile)"
  echo "[boot_restore]   then: sh /root/launch_mt5.sh"
fi

# 3) verify (eyeball)
sleep 2
netstat -tlnp 2>/dev/null | grep -E ':22 |:1555' || echo "[boot_restore] verify: no 22/1555x yet (instance-2 needs ~110s)"
echo "[boot_restore] done — wait ~110s, then port 15557 must LISTEN"

# ===== v25 Z4 (2026-12-16): instance-3 AgentBridge file-IPC DATA-ONLY + resub loop =====
# v25-instance-3
if [ -x /root/launch_mt5_inst3.sh ]; then
  sh /root/launch_mt5_inst3.sh >>/root/src/boot_restore.log 2>&1
  echo "[boot_restore] instance-3 (AgentBridge) relaunch issued"
fi
# v25-instance-3
if [ -x /root/src/v25_resub_loop.sh ]; then
  pgrep -f 'v25_resub_loop.sh' >/dev/null 2>&1 || setsid nohup /root/src/v25_resub_loop.sh </dev/null >/dev/null 2>&1 &
  echo "[boot_restore] resub loop ensured"
fi

# 3) v26.1: MT5 instance-3 (AgentBridge, closed-M1 broker source, ISOLATED)
if [ -x /root/launch_mt5_inst3.sh ]; then
  sh /root/launch_mt5_inst3.sh >>/root/src/boot_restore.log 2>&1
  echo "[boot_restore] instance-3 relaunch executed"
else
  echo "[boot_restore] /root/launch_mt5_inst3.sh MISSING (report verbatim)"
fi

# 4) v26.1: Market-Watch re-subscription loop (session-scoped quotes)
if ! pgrep -f v25_resub_loop.sh >/dev/null 2>&1; then
  setsid nohup sh /root/src/v25_resub_loop.sh </dev/null >/dev/null 2>&1 &
  echo "[boot_restore] resub loop relaunched"
else
  echo "[boot_restore] resub loop already running"
fi

# ===== v41.1 CA1 (2026-12-18): EXTENDED — refresh /root/ats to origin/main HEAD =====
# Owner one-liner now ALSO applies every pushed enqueue/patch before the pipeline
# relaunches (source=GitHub, push=>refresh). Idempotent, bounded, never fatal:
# on any failure the previous checkout is kept and the pipeline still relaunches.
# State lives OUTSIDE the repo (/root/forward_state) and is untouched.
# R19: pipeline restart is by EXACT PID FILES ($STATE/pids/*.pid), never pkill -f.
if [ -d /root/ats/.git ]; then
  OLD=$(git -C /root/ats rev-parse --short HEAD 2>/dev/null)
  if command -v timeout >/dev/null 2>&1; then TO="timeout 60"; else TO=""; fi
  if $TO git -C /root/ats fetch origin main >/dev/null 2>&1; then
    AHEAD=$(git -C /root/ats log origin/main..HEAD --oneline 2>/dev/null | head -1)
    if [ -n "$AHEAD" ]; then
      BK="backup/local-$(date -u +%Y%m%dT%H%M%SZ)"
      git -C /root/ats branch -f "$BK" HEAD >/dev/null 2>&1 \
        && echo "[boot_restore] device had unpushed commits -> saved to branch $BK (verbatim: $AHEAD)"
    fi
    if git -C /root/ats reset --hard origin/main >/dev/null 2>&1; then
      NEW=$(git -C /root/ats rev-parse --short HEAD 2>/dev/null)
      echo "[boot_restore] ats refreshed: ${OLD:-?} -> ${NEW:-?}"
      if [ -d /root/forward_state/pids ]; then
        RESTART=""
        for pf in /root/forward_state/pids/*.pid; do
          [ -f "$pf" ] || continue
          P=$(cat "$pf" 2>/dev/null)
          [ -n "$P" ] && kill "$P" 2>/dev/null && RESTART="$RESTART $P"
        done
        if [ -n "$RESTART" ]; then
          echo "[boot_restore] code refreshed -> restarting pipeline by exact PID(s):$RESTART"
          sleep 3
        fi
      fi
    else
      echo "[boot_restore] ats reset FAILED (kept ${OLD:-?}; pipeline still relaunched)"
    fi
  else
    echo "[boot_restore] git fetch FAILED (offline?) - keeping ${OLD:-?}"
  fi
else
  echo "[boot_restore] /root/ats NOT a git checkout - refresh skipped (report verbatim)"
fi

# 5) v26.1: persistent forward pipeline (collector+executor+heartbeat+tg_daily)
if ! pgrep -f pipeline_loop.sh >/dev/null 2>&1; then
  if [ -f /root/ats/scripts/pipeline_loop.sh ]; then
    setsid nohup sh /root/ats/scripts/pipeline_loop.sh </dev/null >/dev/null 2>&1 &
    echo "[boot_restore] pipeline relaunched (state: /root/forward_state)"
  else
    echo "[boot_restore] /root/ats MISSING - re-run V0 deploy (tarball fetch + state intact)"
  fi
else
  echo "[boot_restore] pipeline already running"
fi
echo "[boot_restore] done $(date -u +%Y-%m-%dT%H:%M:%SZ)"

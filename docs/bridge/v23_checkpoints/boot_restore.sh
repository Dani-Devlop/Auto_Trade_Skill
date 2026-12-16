#!/bin/sh
# v23 W7: ONE-LINE post-redeploy restore. After ANY redeploy the owner pastes exactly ONE line:
#     sh /root/boot_restore.sh
# Everything it needs lives under persistent /root (wine-edge/, launch_mt5.sh, .env, src/).
# It is idempotent: safe to run when everything is already up.
echo "[boot_restore] $(date -u +%Y-%m-%dT%H:%M:%SZ) start"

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

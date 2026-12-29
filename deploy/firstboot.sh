#!/bin/sh
# v44 FA1 — ACTIVE firstboot (owner word REBUILD NOW 2026-12-19).
# Runs at EVERY container start (CMD). Idempotent. Order matters:
#   1. refresh /root/ats from GitHub origin/main (source=GitHub: push => apply)
#   2. sshd host keys + config + v44 hardening drop-in (BEFORE supervisord)
#   3. verify /root volume contents (state + secrets present, never created)
#   4. exec supervisord (it supervises sshd/noVNC/wine/pipeline/selfcheck)
set -eu
LOG=/var/log/ats-firstboot.log
say() { echo "$(date -u '+%Y-%m-%dT%H:%M:%SZ') [firstboot] $*" | tee -a "$LOG"; }

# --- 1. code refresh (ends the manual-apply tax: a GitHub push IS an apply) ---
if [ -d /root/ats/.git ]; then
  say "ats exists on volume: fetch + reset --hard origin/main"
  git -C /root/ats fetch origin main || say "WARN fetch failed (offline boot?) - keeping current tree"
  git -C /root/ats reset --hard origin/main || true
else
  say "ats absent: cloning from GitHub"
  git clone https://github.com/Dani-Devlop/Auto_Trade_Skill.git /root/ats
fi
HEAD=$(git -C /root/ats log --oneline -1 | head -c 80)
say "ats HEAD after refresh: $HEAD"

# --- 2. sshd keys + hardening (v44 FA0) ---
if ! ls /etc/ssh/ssh_host_* 1>/dev/null 2>&1; then
  ssh-keygen -A
  say "ssh host keys generated (fresh per container; never carried on volume)"
fi
sh /root/ats/scripts/v44_fa0_ssh_hardening.sh || say "WARN sshd hardening script rc!=0 (supervisord will still start sshd; verify in report)"
# root password: NOT baked. The owner sets it at first boot via Railway
# variable or console (same secret flow as the legacy container; .env never
# carries passwords, R3). If SSH_PW is injected we apply it once:
if [ -n "${SSH_PW:-}" ]; then
  echo "root:${SSH_PW}" | chpasswd && say "root password applied from injected env (not logged)"
else
  say "SSH_PW not injected - keep legacy volume password state (owner path unchanged)"
fi
sed -i 's/^#\?PermitRootLogin.*/PermitRootLogin yes/' /etc/ssh/sshd_config || true
sed -i 's/^#\?PasswordAuthentication.*/PasswordAuthentication yes/' /etc/ssh/sshd_config || true

# --- 3. volume sanity (NEVER create state/secrets: they are owner assets) ---
[ -d /root/forward_state ] && say "state volume OK: /root/forward_state present" \
  || say "WARN: /root/forward_state ABSENT - pipeline will create dirs but counters stay 0 until the volume is re-attached"
[ -f /root/.env ] && say "secrets file OK: /root/.env present (never printed, R3)" \
  || say "WARN: /root/.env ABSENT - collector/pusher/tg will fail auth; re-attach volume or inject"
chmod 600 /root/.env 2>/dev/null || true
say "interpreter: $(/usr/bin/python3 --version 2>&1) numpy $(/usr/bin/python3 -c 'import numpy;print(numpy.__version__)' 2>/dev/null || echo MISSING)"

# --- 4. device-side verify-apply report (state-side artifact; pusher commits it) ---
if [ -f /root/.env ] || [ -d /root/forward_state ]; then
  /usr/bin/python3 /root/ats/scripts/v44_fa0_verify.py >> "$LOG" 2>&1 \
    && say "v44_fa0_verify report written (pusher commits it back)" \
    || say "WARN: v44_fa0_verify rc!=0 (disclosed in log)"
fi

# --- 4.5 v64 RA1 (R231 BOOT-DURABLE): apply repo-owned boot bundle at EVERY boot.
# Idempotent; installs X-stack wrappers (slim-safe / x11vnc-wait / mt5-run /
# start_envstart / v62_watchdog) and patches /etc/supervisord.conf BEFORE
# supervisord starts, so no Restart/Redeploy can resurrect the v58-era FATAL
# boot defect (slim+x11vnc FATAL / metatrader exit69 / envstart respawn spam).
if [ -f /root/ats/scripts/device_boot/apply_boot_bundle.sh ]; then
  sh /root/ats/scripts/device_boot/apply_boot_bundle.sh \
    || say "WARN: boot bundle apply rc!=0 (disclosed; supervisord still starts)"
else
  say "WARN: boot bundle missing from /root/ats (repo refresh step ran?)"
fi

# --- 5. hand off to supervisord (sshd/noVNC/wine/pipeline/selfcheck) ---
say "firstboot complete - exec supervisord"
exec /usr/bin/supervisord -c /etc/supervisord.conf

#!/bin/sh
# v44 FA0 — DEVICE-SIDE SSH RELIABILITY HARDENING (idempotent; owner words
# REBUILD NOW / APPLY T2 2026-12-19). Ends the two observed fragilities:
#   (1) sshd NOT supervised on the legacy container (a crashed sshd strands
#       the box until owner VNC intervention)  -> fixed at supervisor layer
#       (deploy/supervisord.conf unit sshd, autorestart=true);
#   (2) default sshd connection limits (MaxStartups 10:30:100) drop bursts of
#       unauthenticated connections — exactly the pattern a proxied/monitored
#       network produces (R19 persistent-channel + retry bursts).
# The sandbox-side banner-reset observed v41-v44 is EGRESS-side: TCP connects
# (~0.21s) and the SSH banner never arrives (EOF/RST at protocol layer), while
# HTTP-based noVNC (owner path) is unaffected. Server-side hardening cannot
# force that middlebox, so the durable fix is supervised sshd + higher
# MaxStartups + noVNC as the always-on fallback + GitHub-as-transport
# (push => refresh; state/report artifacts flow back via v14_pusher).
set -eu
SSHD_DIR=/etc/ssh/sshd_config.d
DROP="$SSHD_DIR/99-ats-hardening.conf"
mkdir -p "$SSHD_DIR" 2>/dev/null || true
cat > "$DROP" <<'EOF'
# v44 FA0 SSH reliability (2026-12-19): absorb proxied-client connection
# bursts; keep sessions alive behind NAT/proxies; fast handshake grace.
MaxStartups 100:30:200
LoginGraceTime 60
ClientAliveInterval 60
ClientAliveCountMax 3
TCPKeepAlive yes
UseDNS no
EOF
chmod 644 "$DROP"
# validate config before reload (never brick the only access path)
if sshd -t >/dev/null 2>&1; then
  for PIDF in /var/run/sshd.pid /run/sshd.pid; do
    [ -f "$PIDF" ] && kill -HUP "$(cat "$PIDF")" 2>/dev/null || true
  done
  pgrep -x sshd >/dev/null 2>&1 && for P in $(pgrep -x sshd | head -1); do
    kill -HUP "$P" 2>/dev/null || true
  done
  echo "[fa0] sshd hardening applied + reloaded: $DROP"
else
  echo "[fa0] sshd -t FAILED - drop-in left in place; supervisord will start sshd fresh (autorestart)"
fi
echo "[fa0] done"

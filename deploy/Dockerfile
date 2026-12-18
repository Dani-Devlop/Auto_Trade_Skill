# v44 FA1 — ACTIVE REBUILD IMAGE (owner word `REBUILD NOW`, message 2026-12-19;
# supersedes deploy/Dockerfile.proposal O2/v39-addendum proposal stage).
# Purpose: END SSH FRAGILITY + END THE MANUAL-APPLY TAX.
#   - EVERY service is supervised with autorestart (sshd included) — a crashed
#     daemon can no longer strand the box until owner-VNC intervention.
#   - /root is a KEEP volume: /root/forward_state (state), /root/.env (secrets,
#     NEVER baked, R3), /root/ats (code, refreshed from GitHub every boot).
#   - firstboot refreshes /root/ats from origin/main at EVERY container start
#     (source=GitHub: push => refresh) — a push to GitHub IS an apply.
# State is NEVER baked and NEVER rewritten by a build (R2; recompute-only).

FROM debian:bookworm-slim

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates curl gnupg wget supervisor openssh-server git \
    xvfb x11vnc openbox xdotool novnc websockify \
    build-essential pkg-config libssl-dev zlib1g-dev libreadline-dev \
 && rm -rf /var/lib/apt/lists/*

# WineHQ 11 stable (package-managed; replaces the manual wine-edge extraction
# the legacy container used — one of the fragility sources).
RUN mkdir -pm755 /etc/apt/keyrings && \
    wget -qO- https://dl.winehq.org/winehq/keys/archive/winehq.key | gpg --dearmor -o /etc/apt/keyrings/winehq.key && \
    echo "deb [signed-by=/etc/apt/keyrings/winehq.key] https://dl.winehq.org/winehq/debian bookworm main" > /etc/apt/sources.list.d/winehq.list && \
    apt-get update && apt-get install -y --no-install-recommends winehq-stable && \
    rm -rf /var/lib/apt/lists/*

# Canonical interpreter: python 3.8.15 + numpy 1.19.5 (selfcheck asserts this
# exact pair; PATH hard-pinned inside pipeline_loop.sh). numpy 1.19.5 ships
# cp38 manylinux wheels, so a source-built 3.8.15 installs it cleanly — the
# v32 proposal's 3.8.10 fallback note is resolved by the wheel check below.
RUN set -eux; \
    VER=3.8.15; \
    curl -fsSL "https://www.python.org/ftp/python/${VER}/Python-${VER}.tgz" -o /tmp/py.tgz; \
    tar -xzf /tmp/py.tgz -C /tmp; cd /tmp/Python-${VER}; \
    ./configure --prefix=/usr/local/py38 --enable-optimizations=no; \
    make -j"$(nproc)" && make install; \
    ln -sf /usr/local/py38/bin/python3 /usr/bin/python3; \
    /usr/bin/python3 -m ensurepip; \
    /usr/bin/python3 -m pip install --no-cache-dir "numpy==1.19.5" requests; \
    /usr/bin/python3 -c "import numpy,sys; assert sys.version_info[:2]==(3,8); assert numpy.__version__=='1.19.5'" && \
    python3 --version && /usr/bin/python3 --version

# sshd run dir + host keys are generated at first boot (firstboot.sh), NOT in
# the image layer (keys are per-container ephemeral; the volume carries state,
# not keys — a rebuild must never resurrect old host keys into a new container).
RUN mkdir -p /run/sshd /etc/ssh/sshd_config.d

COPY supervisord.conf /etc/supervisord.conf
COPY firstboot.sh /usr/local/sbin/firstboot.sh
RUN chmod 755 /usr/local/sbin/firstboot.sh

# Code is NOT baked: firstboot refreshes /root/ats from GitHub (origin/main)
# at every container start. If the volume already carries /root/ats it is
# fetched+reset (push => refresh); otherwise it is cloned.
# Secrets are NEVER baked (R3): /root/.env lives on the KEEP volume (600).
# State is NEVER baked (R2): /root/forward_state lives on the KEEP volume.

EXPOSE 22 6080
HEALTHCHECK --interval=60s --timeout=15s --retries=5 \
  CMD sh -c 'supervisorctl -c /etc/supervisord.conf status 2>/dev/null | grep -q "sshd.*RUNNING" || exit 1; [ $(( $(date +%s) - $(stat -c %Y /root/forward_state/heartbeat 2>/dev/null || echo 0) )) -lt 180 ]'
CMD ["/bin/sh", "/usr/local/sbin/firstboot.sh"]

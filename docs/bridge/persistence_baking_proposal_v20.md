# PERSISTENCE BAKING PROPOSAL v20 — Railway MT5 image rebuild

STATUS: PROPOSAL ONLY. Committed for owner review. NOT applied. No redeploy performed (R2/R4 respected).
Base image: `gmag11/metatrader5_vnc:2.4` (Alpine, Wine 4.0.3, MT5 build 4885 binaries, Xvfb-less real X under slim, x11vnc, supervisord).

## Why a rebuild is REQUIRED (evidence from this session)

1. MetaQuotes-Demo rejects build 4885: `authorization on MetaQuotes-Demo failed (Old version)`. The terminal must run ≥6410.
2. MT5 6410 states verbatim: `unstable and unsupported Wine 4.0.3 ... please upgrade to Wine 11.0 or later` and in practice **cannot create charts** on Wine 4.0.3 (`Chart error loading chart []` on every path) → EA cannot attach → bridge dead without Wine upgrade.
3. x11vnc runs `-nopw` (no VNC password) — must be set at build.
4. sshd is started manually (not under supervisord) — a supervisord/service hiccup can leave SSH dead; sshd must be supervised.
5. Everything under /root is ephemeral; artifacts must be re-baked or synced out.

## Dockerfile diff proposal (sketch, UNTESTED)

```dockerfile
FROM gmag11/metatrader5_vnc:2.4

# --- system deps ---
RUN apk add --no-cache openssh-server python3 py3-pip py3-zmq xdotool imagemagick \
    && ssh-keygen -A

# --- Wine upgrade: Alpine's packaged wine may lag; prefer a pinned wine build ---
# Option A (if apk provides wine>=11): RUN apk add --no-cache wine
# Option B: vendor a wine tarball into the image (glibc-based distro required — Alpine musl
#           will NOT run winehq glibc builds; if Option B is chosen, base the image on Debian).
# DECISION POINT FOR OWNER: Option B is the safer path for MT5 6410.

# --- credentials at build/run ---
COPY mt5_login.ini /root/Metatrader/mt5_login.ini       # login config (values injected at build or runtime secret)
COPY .env /root/.env                                    # chmod 600; owner-owned secrets
RUN chmod 600 /root/Metatrader/mt5_login.ini /root/.env

# --- VNC password ---
RUN mkdir -p /root/.vnc && echo "$VNC_PW" | vncpasswd -f > /root/.vnc/passwd \
    && chmod 600 /root/.vnc/passwd                      # x11vnc: -rfbauth /root/.vnc/passwd

# --- EA auto-attach prep (re-test after Wine fix; [StartUp] Expert was ignored on 6410+wine4.0.3) ---
COPY mt5_login.ini /root/Metatrader/mt5_login.ini       # [StartUp] Expert=ejtraderMT ExpertSymbol=EURUSD ExpertPeriod=M1
# Baked chart profile fallback: ship Profiles/Charts/<profile>/*.chr with ejtraderMT pre-attached
# (needs one manual attach in a working chart session, then save profile; commit the profile into the image)

# --- artifact survival ---
COPY src-sync.sh /root/src-sync.sh                      # git push /root/src to PRIVATE repo every 5 min
```

## supervisord diff proposal (UNTESTED)

```ini
[program:sshd]
command=/usr/sbin/sshd -D
autorestart=true
priority=10                      ; start before X

[program:x11vnc]
command=/usr/bin/x11vnc -xkb -noxrecord -noxfixes -noxdamage -display :0 -repeat
       -rfbauth /root/.vnc/passwd -wait 5 -permitfiletransfer -tightfilexfer
       -auth /var/run/slim.auth
autorestart=true

[program:metatrader]
command=/usr/bin/wine /root/Metatrader/terminal64.exe /portable /config:Z:\root\Metatrader\mt5_login.ini
environment=DISPLAY=":0"
autorestart=true

[program:src-sync]
command=/bin/sh /root/src-sync.sh
autorestart=true
```

Notes:
- keep `slim`/X as-is (works today);
- mount `/root/src` and `/root/.env` as volumes OR sync out — container FS is ephemeral;
- memory guard: Railway service limit ~1 GB + swap; MT5 6410 + Wine 11 measured peak in this session ≈ 300–400 MB per instance (two instances fit but chart-heavy use will not);
- News: `NewsEnable=0` in login config (instance 2 ran with it; R6 guard);
- after rebuild with Wine 11: re-test `[StartUp] Expert` auto-attach — if it still fails, do the one-time manual attach (BRIDGE_NOTES §5), save the profile, and bake the profile into the image so restarts are fully automatic.

## Credential hygiene

- `mt5_login.ini` currently holds the MT5 password in cleartext inside the container. Baked images must inject it via Railway secrets at runtime (entrypoint writes the ini from env), never via image layers.
- Owner may issue `ROTATE NOW` to rotate all credentials; baking plan must keep rotation possible without image rebuild (env-driven ini generation).

## Decision list for owner

1. Wine: Option A (apk, if ≥11 available) vs Option B (Debian base + winehq tarball). Recommend B.
2. Bake profile-with-EA vs rely on `[StartUp] Expert` after Wine fix. Recommend bake after one manual attach.
3. VNC password value: owner sets `VNC_PW` secret; not printed anywhere.
4. src-sync private repo name + deploy key.

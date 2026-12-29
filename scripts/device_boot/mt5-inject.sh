#!/bin/sh
# v65 SA0 injector (R236/R231): replace credential placeholders in the MT5
# startup ini from /root/.env BEFORE terminal launch. Called by mt5-run.sh
# pre-launch (boot-durable via apply_boot_bundle.sh).
# Fail-closed: if .env or MT5_PASSWORD is missing, placeholders REMAIN and the
# terminal login will fail -> restart_drill/watchdog + TG surface it; nothing
# is fabricated, nothing is printed.
# NOTE: the demo password contains only [A-Za-z0-9*] chars; '*' is literal in
# a sed REPLACEMENT (special only in patterns), so plain sed is safe here.
# If a future credential ever contains '&', '\' or '/' this script must be
# reworked (documented constraint).
set -eu
INI="${1:-/root/Metatrader/start_bridge.ini}"
ENVF=/root/.env
[ -f "$ENVF" ] || { echo "injector: $ENVF missing; placeholders left (fail-closed)" >&2; exit 1; }
# shellcheck disable=SC1090
set -a; . "$ENVF"; set +a
if [ -z "${MT5_PASSWORD:-}" ]; then
  echo "injector: MT5_PASSWORD missing in .env; placeholders left (fail-closed)" >&2
  exit 1
fi
if ! grep -q "^Password=__V65_ENV_MT5_PASSWORD__$" "$INI"; then
  exit 0   # already injected (or non-v65 ini) — idempotent no-op
fi
sed -i -e "s/^Login=.*/Login=${MT5_LOGIN:-}/" \
       -e "s/^Password=.*/Password=$MT5_PASSWORD/" \
       -e "s/^Server=.*/Server=${MT5_SERVER:-}/" "$INI"
chmod 600 "$INI"
echo "injector: credentials injected from .env into $INI (values never printed)"

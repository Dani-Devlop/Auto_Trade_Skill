#!/bin/sh
# v65 SA0 (R236) — rotate the MT5 demo password OUT of the plaintext
# start_bridge.ini into /root/.env (600). Boot-durable re-injection is done by
# mt5-inject.sh called from mt5-run.sh (R231 bundle). Idempotent; fail-closed;
# secrets are NEVER printed, never committed.
# Proof of correctness WITHOUT touching the running terminal:
#   1. scrub the live ini to placeholders;
#   2. dry-run mt5-inject.sh against a COPY in /tmp;
#   3. byte-compare (cmp) the injected copy against the pre-scrub backup —
#      identical == the boot injection reproduces the working config exactly.
set -eu
INI=/root/Metatrader/start_bridge.ini
ENVF=/root/.env
BAK="$INI.bak_v65sa0"
[ -f "$INI" ] || { echo "FATAL: $INI missing"; exit 1; }
# 1. one-time backup of the pre-scrub state (device-only, 600, never committed)
[ -f "$BAK" ] || { cp -p "$INI" "$BAK"; chmod 600 "$BAK"; }
# 2. .env gets the three keys (from the backup) unless already present
if ! grep -q '^MT5_PASSWORD=' "$ENVF"; then
  PW=$(sed -n "s/^Password=//p" "$BAK" | head -1 | tr -d '\r')
  LG=$(sed -n "s/^Login=//p" "$BAK" | head -1 | tr -d '\r')
  SV=$(sed -n "s/^Server=//p" "$BAK" | head -1 | tr -d '\r')
  [ -n "$PW" ] || { echo "FATAL: no Password= line in backup; aborting (no state change)"; exit 1; }
  {
    printf '\n# v65 SA0 (R236): MT5 demo login moved out of plaintext start_bridge.ini;\n'
    printf '# stored here (600). mt5-inject.sh re-injects at every boot (R231). NEVER print/commit.\n'
    printf 'MT5_LOGIN=%s\nMT5_PASSWORD=%s\nMT5_SERVER=%s\n' "$LG" "$PW" "$SV"
  } >> "$ENVF"
  chmod 600 "$ENVF"
  echo "SA0: MT5_LOGIN/MT5_PASSWORD/MT5_SERVER appended to /root/.env (600)"
else
  echo "SA0: .env already carries MT5_PASSWORD (idempotent no-op)"
fi
# 3. scrub plaintext from the live ini (placeholders; terminal only reads at launch)
sed -i -e "s/^Login=.*/Login=__V65_ENV_MT5_LOGIN__/" \
       -e "s/^Password=.*/Password=__V65_ENV_MT5_PASSWORD__/" \
       -e "s/^Server=.*/Server=__V65_ENV_MT5_SERVER__/" "$INI"
chmod 600 "$INI"
# 4. dry-run injection proof against a /tmp copy, byte-compare vs backup
cp -p "$INI" /tmp/v65_sa0_dryrun.ini
sh /root/mt5-inject.sh /tmp/v65_sa0_dryrun.ini
if cmp -s /tmp/v65_sa0_dryrun.ini "$BAK"; then
  echo "SA0 PROOF: injected-copy == pre-scrub backup (byte-identical) — boot injection reproduces the working config"
  rm -f /tmp/v65_sa0_dryrun.ini
else
  echo "SA0 FATAL: injected copy differs from backup — restoring backup to live ini and aborting"
  cp -p "$BAK" "$INI"
  exit 1
fi
# 5. disclosure line in the ini header (kept, scrubbed of secrets)
if ! grep -q "v65 SA0" "$INI"; then
  sed -i "1i ; v65 SA0 (R236): credentials moved to /root/.env (600); mt5-inject.sh injects at boot (R231). Placeholders below are replaced pre-launch." "$INI"
fi
echo "SA0 DONE: live ini now carries placeholders; .env (600) carries credentials; running terminal unaffected (ini read only at launch)"

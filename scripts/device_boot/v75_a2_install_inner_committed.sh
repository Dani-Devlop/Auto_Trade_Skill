#!/bin/sh
# v21 A2 install: isolated Alpine-edge root at /opt/wine-edge (NO host system mutation)
C=/root/src/.checkpoints
EDGE_MAIN=https://dl-cdn.alpinelinux.org/alpine/edge/main
EDGE_COMM=https://dl-cdn.alpinelinux.org/alpine/edge/community
{
echo "== A2 install: isolated edge root /opt/wine-edge =="
mkdir -p /opt/wine-edge/etc/apk/keys /tmp/edgekeys/x
echo "--- fetch alpine-keys from edge main (key package itself fetched with --allow-untrusted, bootstrap step)"
apk fetch --allow-untrusted --repository $EDGE_MAIN -o /tmp/edgekeys alpine-keys
echo "keyfetch_exit=$?"
ls /tmp/edgekeys/*.apk 2>/dev/null
tar -xzf /tmp/edgekeys/alpine-keys-*.apk -C /tmp/edgekeys/x
echo "keyextract_exit=$?"
cp -a /tmp/edgekeys/x/usr/share/apk/keys/x86_64/. /opt/wine-edge/etc/apk/keys/ 2>/dev/null
cp -a /tmp/edgekeys/x/usr/share/apk/keys/*.rsa.pub /opt/wine-edge/etc/apk/keys/ 2>/dev/null
echo "--- keys installed into isolated root:"
ls /opt/wine-edge/etc/apk/keys/ | head -12
echo "--- apk add wine 11.21 into isolated root (signature-verified attempt 1)"
apk add --root /opt/wine-edge --initdb --no-cache \
  --repository $EDGE_MAIN --repository $EDGE_COMM wine
rc1=$?
echo "isolated_verified_exit=$rc1"
if [ "$rc1" != "0" ]; then
  echo "--- retry once with --allow-untrusted (owner A2 protocol)"
  apk add --root /opt/wine-edge --initdb --no-cache --allow-untrusted \
    --repository $EDGE_MAIN --repository $EDGE_COMM wine
  echo "isolated_allowuntrusted_exit=$?"
fi
echo "--- installed wine binaries in isolated root:"
ls /opt/wine-edge/usr/bin/ | grep -E '^wine' 
ls /opt/wine-edge/lib/ld-musl-x86_64.so.1 2>/dev/null && echo "edge loader present"
echo "--- TEST 1: wine --version via PATH (host musl loader)"
PATH=/opt/wine-edge/usr/bin:$PATH LD_LIBRARY_PATH=/opt/wine-edge/usr/lib wine --version
echo "test1_exit=$?"
echo "--- TEST 2: wine --version via explicit edge musl loader"
LP="/opt/wine-edge/usr/lib:/opt/wine-edge/usr/lib/wine"
/opt/wine-edge/lib/ld-musl-x86_64.so.1 --library-path "$LP" /opt/wine-edge/usr/bin/wine --version
echo "test2_exit=$?"
echo "--- TEST 3: wineserver --version"
PATH=/opt/wine-edge/usr/bin:$PATH LD_LIBRARY_PATH=/opt/wine-edge/usr/lib wineserver --version
echo "test3_exit=$?"
echo "--- size delta:"
du -sm /opt/wine-edge 2>/dev/null
df -h / | tail -1
free -m | head -2
} > /tmp/v21_a2install.out 2>&1
sed 's/10013976002/[ACCT]/g' /tmp/v21_a2install.out
cat /tmp/v21_a2install.out
cp /tmp/v21_a2install.out "$C/wineA2_install.md"
echo "== checkpoint saved: $C/wineA2_install.md"

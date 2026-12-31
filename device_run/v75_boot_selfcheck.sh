#!/bin/sh
# v75 MA4 boot self-check (idempotent, read-only + evidence JSON)
cd /root/ats
OUT=/root/ats/device_run/v75_boot_selfcheck.json
{
echo "{"
echo " \"ts\": \"$(date -u +%Y-%m-%dT%H:%M:%SZ)\","
echo -n " \"realize_conf\": "; python3 -c "
from supervisor.options import ServerOptions
so=ServerOptions(); so.realize(['-c','/etc/supervisord.conf']); print('\"PASS\"')" 2>/dev/null || echo '"FAIL"'
echo -n " \"wine_chroot_version\": \"$(chroot /opt/wine-edge /usr/bin/wine --version 2>/dev/null | head -1)\","
echo -n " \"terminal64_sha256\": \"$(sha256sum /root/Metatrader/terminal64.exe 2>/dev/null | cut -d' ' -f1 | cut -c1-16)\","
echo -n " \"metaeditor64_sha256\": \"$(sha256sum /root/Metatrader/metaeditor64.exe 2>/dev/null | cut -d' ' -f1 | cut -c1-16)\","
echo -n " \"env_perm\": \"$(stat -c %a /root/.env 2>/dev/null)\","
echo -n " \"ats_env_perm\": \"$(stat -c %a /root/ats/.env 2>/dev/null)\","
echo -n " \"allow_real_orders_is_1\": $(grep -q '^ATS_ALLOW_REAL_ORDERS=1' /root/ats/.env && echo true || echo false),"
echo -n " \"paper_only_is_1\": $(grep -q '^ATS_PAPER_ONLY=1' /root/ats/.env && echo true || echo false)"
echo "}"
} > "$OUT"
cat "$OUT"

#!/usr/bin/env python3
"""PA1 bounded fix: SFTP real MT5 binaries to device, patch supervisord
metatrader stanza with DISPLAY=:0, restart, verify. No credentials touched."""
import pathlib
import sys
import time

sys.path.insert(0, "/home/z/my-project/scripts")
from ssh_run import connect, run  # noqa: E402

CACHE = pathlib.Path("/home/z/my-project/cache_mt5_lfs")
UPLOADS = [
    ("terminal64.exe", "ee0871f4ee8e1439de350d3677b2ecd98953d4bfdcc3b46f87ec699cc2a05baa"),
    ("metaeditor64.exe", "6d35e9ab5907c14c42447727feb36bc66a3d83696699ed30c7039c911ee95cb2"),
]

PATCH = r"""
echo "--- pre sizes ---"
ls -la /root/Metatrader/terminal64.exe /root/Metatrader/metaeditor64.exe
echo "--- patch supervisord metatrader DISPLAY ---"
grep -q 'environment=DISPLAY=:0' /etc/supervisord.conf || \
  sed -i '/^\[program:metatrader\]/,/^\[/ s/^autorestart=true$/environment=DISPLAY=:0\nautorestart=true/' /etc/supervisord.conf
sed -n '/program:metatrader/,/^\[/p' /etc/supervisord.conf | head -8
supervisorctl reread
supervisorctl update
echo "--- start metatrader ---"
supervisorctl start metatrader 2>&1
sleep 25
echo "--- post status ---"
supervisorctl status
ps aux | grep -E 'terminal64|wine' | grep -v grep | head -6
netstat -tln | grep -E ':15557|:5900' || echo "15557 not listening yet (owner VNC login pending, R87 disclosed)"
echo "=== END PA1 FIX ==="
"""


def main():
    cli = connect()
    sftp = cli.open_sftp()
    for name, oid in UPLOADS:
        local = CACHE / ("%s.%s" % (name, oid[:12]))
        remote = "/root/Metatrader/" + name + ".new"
        t0 = time.time()
        sftp.put(str(local), remote)
        print("uploaded %s (%.1f MB) in %.1fs" % (
            name, local.stat().st_size / 1e6, time.time() - t0))
        rc, out, err = run(cli, "mv %s %s && chmod 755 %s" % (
            remote, "/root/Metatrader/" + name, "/root/Metatrader/" + name), 30)
        print("mv rc", rc)
    sftp.close()
    rc, out, err = run(cli, PATCH, 180)
    print(out)
    if err.strip():
        print("[STDERR]", err.strip()[:400])
    cli.close()


if __name__ == "__main__":
    main()

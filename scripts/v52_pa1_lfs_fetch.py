#!/usr/bin/env python3
"""PA1 fix: fetch real MT5 terminal64.exe (and metaeditor64.exe) from GitHub LFS
of the public ejtraderLabs/Metatrader5-Docker image, verify sha256 against the
device-side pointer files, then upload via SFTP to /root/Metatrader/."""
import hashlib
import json
import pathlib
import subprocess
import sys
import time
import urllib.request

CACHE = pathlib.Path("/home/z/my-project/cache_mt5_lfs")
CACHE.mkdir(exist_ok=True)

POINTER_DIR = "/root/Metatrader"
REPO = "ejtraderLabs/Metatrader5-Docker"

# Local copies of the device pointer truth (read via pa1c batch; hardcoded here
# from that verified output, sha256 must match device file exactly).
OBJECTS = [
    {"name": "terminal64.exe",
     "oid": "ee0871f4ee8e1439de350d3677b2ecd98953d4bfdcc3b46f87ec699cc2a05baa",
     "size": 127725264},
    {"name": "metaeditor64.exe",
     "oid": "6d35e9ab5907c14c42447727feb36bc66a3d83696699ed30c7039c911ee95cb2",
     "size": 60826856},
]


def lfs_download_url(oid: str, size: int) -> str:
    """Ask GitHub LFS batch API (public repo, unauthenticated) for a download href."""
    api = "https://github.com/%s.git/info/lfs/objects/batch" % REPO
    body = json.dumps({
        "objects": [{"oid": oid, "size": size}],
        "operation": "download",
    }).encode()
    req = urllib.request.Request(
        api, data=body, method="POST",
        headers={"Accept": "application/vnd.git-lfs+json",
                 "Content-Type": "application/vnd.git-lfs+json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        resp = json.load(r)
    obj = resp["objects"][0]
    actions = obj.get("actions") or {}
    href = (actions.get("download") or {}).get("href")
    if not href:
        raise RuntimeError("no download href: %s" % obj.get("error"))
    return href


def fetch(name: str, oid: str, size: int) -> pathlib.Path:
    out = CACHE / ("%s.%s" % (name, oid[:12]))
    if out.exists() and out.stat().st_size == size:
        print("cached ok size:", out.stat().st_size)
    else:
        href = lfs_download_url(oid, size)
        print("href:", href[:100])
        t0 = time.time()
        subprocess.run(["curl", "-sL", "--fail", "-o", str(out) + ".part",
                        "--max-time", "900", href], check=True)
        out.write_bytes((out.with_suffix(".part")).read_bytes()) if False else None
        pathlib.Path(str(out) + ".part").rename(out)
        print("downloaded %.1f MB in %.1fs" % (out.stat().st_size / 1e6, time.time() - t0))
    h = hashlib.sha256(out.read_bytes()).hexdigest()
    ok = h == oid
    print("sha256 match:", ok, "|", h[:16])
    if not ok:
        out.unlink()
        raise SystemExit("SHA256 MISMATCH for %s" % name)
    return out


if __name__ == "__main__":
    for obj in OBJECTS:
        try:
            fetch(obj["name"], obj["oid"], obj["size"])
        except Exception as e:
            print("FAIL %s: %s" % (obj["name"], e))
            sys.exit(1)
    print("LFS_FETCH_ALL_OK")

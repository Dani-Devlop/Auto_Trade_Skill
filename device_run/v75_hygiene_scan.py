#!/usr/bin/env python3
"""v75 MA10 — hygiene sweep. Pattern scan + VALUE-BASED scan (values loaded
in memory from .env files; never printed, never written). Perms 600 sweep."""
import json, os, pathlib, re, stat, sys

ROOT = pathlib.Path("/root/ats")
PATTERNS = {
    "ghp_token": r"ghp_[A-Za-z0-9]{20,}",
    "github_pat": r"github_pat_[A-Za-z0-9_]{20,}",
    "slack": r"xoxb-",
    "aws": r"AKIA[0-9A-Z]{16}",
    "bot_token": r"\bbot[0-9]{6,}:[A-Za-z0-9_-]{30,}",
    "password_eq": r"(?i)password\s*=\s*['\"]?[^\s'\"]{6,}",
}
def tracked_files():
    out = subprocess_files()
    return out
def subprocess_files():
    import subprocess
    r = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True)
    return [ROOT / f for f in r.stdout.splitlines()]

def scan(values=None):
    hits = {}
    files = tracked_files()
    extra = [pathlib.Path("/root/ats/device_run/v702_payload/run.sh")]
    env_values = []
    if values:
        env_values = [v for v in values if v and len(v) >= 8]
    value_hits = 0
    value_files = set()
    for f in files + extra:
        try:
            if not f.is_file() or f.stat().st_size > 4_000_000:
                continue
            text = f.read_text(errors="ignore")
        except Exception:
            continue
        for name, pat in PATTERNS.items():
            if re.search(pat, text):
                hits.setdefault(name, []).append(str(f))
        for v in env_values:
            if v in text:
                value_hits += 1
                value_files.add(str(f))
    return {"files_scanned": len(files) + len(extra), "pattern_hits": hits,
            "value_hits": value_hits, "value_files": sorted(value_files)}

def main():
    vals = []
    for p in ("/root/.env", "/root/ats/.env"):
        try:
            for line in pathlib.Path(p).read_text().splitlines():
                if "=" in line and not line.strip().startswith("#"):
                    k, v = line.split("=", 1)
                    vals.append(v.strip())
        except Exception:
            pass
    res = scan(vals)
    res["perms"] = {
        "/root/.env": stat.S_IMODE(os.stat("/root/.env").st_mode),
        "/root/ats/.env": stat.S_IMODE(os.stat("/root/ats/.env").st_mode),
    }
    print(json.dumps(res, indent=1))
if __name__ == "__main__":
    main()

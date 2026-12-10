#!/usr/bin/env python3
"""Pre-commit secret scanner (§S3): fails on any secret-looking pattern in
TRACKED files. Prints file:line and the pattern NAME only — never the value.
Also usable as a unit-test helper (tests/test_secrets.py).
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PATTERNS = [
    ("github-pat", re.compile(r"ghp_[A-Za-z0-9]{20,}")),
    ("github-oauth", re.compile(r"gho_[A-Za-z0-9]{20,}")),
    ("github-server", re.compile(r"ghs_[A-Za-z0-9]{20,}")),
    ("github-fine", re.compile(r"github_pat_[A-Za-z0-9_]{20,}")),
    ("telegram-bot-token", re.compile(r"\b\d{8,12}:[A-Za-z0-9_-]{30,}\b")),
    ("aws-access-key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("slack-token", re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}")),
    ("assignment-secret", re.compile(
        r"(?i)\b(password|passwd|api[_-]?key|secret)\b\s*[=:]\s*['\"][^'\"\s]{8,}['\"]")),
    ("env-deref-secret", re.compile(r"(?i)^(MT5_PASSWORD|GH_TOKEN|TELEGRAM_BOT_TOKEN)\s*=\s*\S+")),
]

SKIP_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".zip", ".pdf", ".ico"}


def env_literal_values(root: Path = ROOT) -> list[str]:
    """Real secret VALUES from the local .env (never printed; used as scan needles)."""
    vals = []
    envp = root / ".env"
    if envp.exists():
        for line in envp.read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k = k.strip()
            # only TRUE secrets (tokens/passwords/keys) — identifiers like server
            # names, logins or chat ids legitimately appear in tracked configs
            if not __import__("re").search(r"TOKEN|PASSWORD|SECRET|KEY|INVESTOR", k, __import__("re").I):
                continue
            v = v.strip().strip('"').strip("'")
            if len(v) >= 6:
                vals.append(v)
    return vals


def tracked_files(root: Path = ROOT) -> list[str]:
    try:
        out = subprocess.run(["git", "ls-files"], cwd=root, capture_output=True, text=True, check=True)
        return [line for line in out.stdout.splitlines() if line.strip()]
    except (subprocess.CalledProcessError, FileNotFoundError):
        return []


def scan(root: Path = ROOT) -> list[tuple[str, int, str]]:
    """Return list of (file, line_number, pattern_name) hits in tracked files."""
    hits = []
    for rel in tracked_files(root):
        p = root / rel
        if not p.is_file() or p.suffix.lower() in SKIP_SUFFIXES:
            continue
        try:
            text = p.read_text(errors="ignore")
        except OSError:
            continue
        for lineno, line in enumerate(text.splitlines(), start=1):
            for name, pat in PATTERNS:
                if pat.search(line):
                    hits.append((rel, lineno, name))
        for val in env_literal_values(root):
            if val in text:
                hits.append((rel, 0, "owner-env-value"))
    return hits


def main() -> int:
    hits = scan()
    if hits:
        print("SECRET SCAN FAILED — %d hit(s):" % len(hits))
        for rel, lineno, name in hits:
            print("  %s:%d -> %s (value NOT printed)" % (rel, lineno, name))
        print("Remove the secret, rotate the credential, and record the incident")
        print("in docs/decisions.md (value omitted) per the §S7 contract.")
        return 1
    print("secret scan: clean (%d tracked files)" % len(tracked_files()))
    return 0


if __name__ == "__main__":
    sys.exit(main())

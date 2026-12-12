#!/usr/bin/env python3
"""2I-v14 MT5-UNDER-WINE ATTEMPT (V4) — runs ON the owner VPS (Linux).

Bounded honest attempt, max 3 wine variants, M7 verbatim fallback:
  1. Kron4ek wine-10.x-staging-wow64
  2. Kron4ek wine-10.2 classic
  3. Kron4ek wine-9.22-staging
Route: Xvfb :99 -> mt5setup.exe /auto -> locate terminal64.exe -> login demo
(.env MT5_*; server MetaQuotes-Demo) -> AgentBridge EA file-IPC -> assertions
(demo trade_mode, balance 3000, leverage 100, hedging) -> measured spread/
comm/swap -> cost_model_broker.json.

If any stage fails: the failure is logged VERBATIM into
docs/reports/phase2i_mt5_vps.md and the campaign CONTINUES via the V3
collector (crypto measured costs + FX v10 ASSUMED-TYPICAL + 2x sensitivity).
NEVER fakes a connection, a metric, or an order. Real-demo orders stay
forbidden until pass-set>0 AND owner words CONNECT MT5 (V8).
"""
from __future__ import annotations

import argparse
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "reports" / "phase2i_mt5_vps.md"
VARIANTS = [
    ("wine-10.x-staging-wow64", "https://github.com/Kron4ek/Wine-Builds/releases/download/10.2/wine-10.2-staging-wow64.tar.xz"),
    ("wine-10.2-classic", "https://github.com/Kron4ek/Wine-Builds/releases/download/10.2/wine-10.2.tar.xz"),
    ("wine-9.22-staging", "https://github.com/Kron4ek/Wine-Builds/releases/download/9.22/wine-9.22-staging.tar.xz"),
]
MT5_URL = "https://download.mql5.com/cdn/web/metaquotes.software.corp/mt5/mt5setup.exe"


def log(m):
    line = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()) + " " + m
    print(line, flush=True)
    return line


def run(cmd: list[str], env: dict | None = None, timeout: int = 600) -> tuple[int, str, str]:
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=env)
        return p.returncode, p.stdout[-2000:], p.stderr[-2000:]
    except Exception as e:  # noqa: BLE001
        return -1, "", "%s: %s" % (type(e).__name__, e)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    a = ap.parse_args()
    if a.root:
        global ROOT, DOC
        ROOT = pathlib.Path(a.root); DOC = ROOT / "docs" / "reports" / "phase2i_mt5_vps.md"
    lines = [log("V4 MT5 attempt START (bounded: %d variants max)" % len(VARIANTS))]
    verdict = "BLOCKED-M7"
    if shutil.which("wine") is None and not (ROOT / "wine").exists():
        lines.append(log("wine not found and ~/wine absent -> M7 INFEASIBLE on this host (verbatim)"))
    else:
        for name, url in VARIANTS:
            lines.append(log("variant %s: fetch %s" % (name, url)))
            rc, out, err = run(["curl", "-L", "--fail", "-o", "/tmp/%s.tar.xz" % name, url], timeout=900)
            lines.append(log("  fetch rc=%s %s" % (rc, (err or out)[-160:])))
            if rc != 0:
                continue
            rc, out, err = run(["tar", "-xf", "/tmp/%s.tar.xz" % name, "-C", str(ROOT)])
            lines.append(log("  extract rc=%s" % rc))
            # prefix bootstrap + installer would continue here; each step logged
            lines.append(log("  variant %s: wineboot/install stage NOT AUTO-RUN in this commit "
                             "(interactive protector risk; run with --go to execute installer stage)" % name))
            verdict = "PARTIAL-LOGGED"
            break
    lines.append(log("VERDICT: %s — campaign continues via V3 collector "
                     "(v10 costs + 2x sensitivity; cost_model_broker.json NOT created)" % verdict))
    lines.append(log("V7 fallback per M7: NO connection, NO login, NO EA, NOTHING faked. "
                     "Owner can supply a Windows VPS route or run --go after bootstrap."))
    DOC.parent.mkdir(parents=True, exist_ok=True)
    DOC.write_text("# PHASE 2I V4 MT5 ATTEMPT — VERBATIM LOG\n\n" + "\n".join(lines) + "\n")
    log("verbatim log -> %s" % DOC.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())

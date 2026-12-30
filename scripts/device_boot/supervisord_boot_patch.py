#!/usr/bin/env python3
"""v62 RB1 SUPERVISORD BOOT PATCH — additive, idempotent, backup-first.

Applies the R227/R229 durable boot-stability contract to /etc/supervisord.conf:
  [program:slim]        command=/bin/sh /root/slim-safe.sh ; startretries=10
  [program:x11vnc]      command=/bin/sh /root/x11vnc-session.sh ; startretries=10
  [program:envstart]    command=/bin/sh /root/start_envstart.sh ; autorestart=false
  [program:metatrader]  command=/bin/sh /root/mt5-run.sh ; autorestart=true
                        startsecs=120 startretries=10 stopasgroup=true   (v64 RA1, R229)
  [program:v62_watchdog] command=/usr/bin/python3 /root/v62_watchdog.py ; autorestart=true

  v68 IA0 (R241 boot-order contract) ADDS, still additive-only:
    [program:dbus]        priority=5
    [program:slim]        priority=10   startretries raised 10 -> 20
    [program:envstart]    priority=15   (oneshot, autorestart=false kept)
    [program:x11vnc]      priority=20   startretries raised 10 -> 20
    [program:metatrader]  priority=30   startretries raised 10 -> 20
  Wrappers self-gate on readiness (x11vnc waits X <=120s; mt5-run.sh waits
  X+slim.auth <=120s; envstart waits X <=60s only when the prefix is missing),
  because supervisord priority orders SPAWN, not readiness.

Rules:
  * ADDITIVE-ONLY semantics: existing keys of a managed program section are
    updated ONLY for the four managed keys per program (command/startretries/
    autorestart/startsecs); every other line is preserved byte-for-byte.
  * Sections that do not exist are CREATED (watchdog), never silently skipped.
  * v64 RA1: metatrader is a MANAGED section (R229 auto-restart). Its command is
    the adoption wrapper (repo-archived mt5-run.sh); non-managed keys of the
    section (environment=DISPLAY/WINEPREFIX/XAUTHORITY) are preserved verbatim.
  * Backup written ONCE per invocation stamp: /etc/supervisord.conf.bak_v62rb1_<ts>
    (existing .bak_v58fa* backups are never touched or overwritten).
  * Idempotent: running twice changes nothing (exit 0, "already compliant").
  * Unknown/foreign sections are NEVER modified; if the file lacks any of the
    four target sections and creation policy is off (—no-create), refuse rc=3.
  * Never prints or logs secret material; supervisord conf has no secrets.
  * After a REAL apply the caller must run: supervisorctl reread && supervisorctl update
    (done by apply_boot_bundle.sh; this patcher itself never restarts services).
"""
from __future__ import annotations

import argparse
import pathlib
import re
import shutil
import sys
import time

CONF = pathlib.Path("/etc/supervisord.conf")
WRAPPERS = {
    "dbus": ("/bin/sh /root/dbus-safe.sh", {"command", "priority"}),
    "slim": ("/bin/sh /root/slim-safe.sh",
             {"command", "startretries", "startsecs", "priority"}),
    "x11vnc": ("/bin/sh /root/x11vnc-session.sh",
               {"command", "startretries", "startsecs", "priority"}),
    "envstart": ("/bin/sh /root/start_envstart.sh",
                 {"command", "autorestart", "startsecs", "priority"}),
    # v64 RA1 (R229): metatrader joins the managed set — auto-restart with
    # backoff; startsecs=120 exceeds the wrapper's 85s chart-race retry window;
    # stopasgroup=true so a supervisor stop takes down the whole wine tree.
    "metatrader": ("/bin/sh /root/mt5-run.sh",
                   {"command", "autorestart", "startsecs", "startretries",
                    "stopasgroup", "priority"}),
    "v62_watchdog": ("/usr/bin/python3 /root/v62_watchdog.py",
                     {"command", "autorestart", "startsecs"}),
}
VALUES = {
    # v68 IA0 boot-order (R241): dbus=5, slim(X)=10, envstart=15 (oneshot),
    # x11vnc=20 (waits X), metatrader=30 (waits X+DISPLAY via mt5-run.sh gate).
    ("dbus", "priority"): "5",
    ("slim", "priority"): "10",
    ("envstart", "priority"): "15",
    ("x11vnc", "priority"): "20",
    ("metatrader", "priority"): "30",
    # v68 IA0: startretries RAISED 10 -> 20 (spec "startretries raised") for the
    # three X/wine-coupled programs; watchdog/data programs keep their values.
    ("slim", "startretries"): "20",
    ("slim", "startsecs"): "5",
    ("x11vnc", "startretries"): "20",
    ("x11vnc", "startsecs"): "5",
    ("envstart", "autorestart"): "false",
    ("envstart", "startsecs"): "5",
    ("metatrader", "autorestart"): "true",
    ("metatrader", "startsecs"): "120",
    ("metatrader", "startretries"): "20",
    ("metatrader", "stopasgroup"): "true",
    ("v62_watchdog", "autorestart"): "true",
    ("v62_watchdog", "startsecs"): "10",
}


def parse_sections(text: str) -> list[tuple[str, list[str], int, int]]:
    """Return [(name, lines, start_idx, end_idx_exclusive)] preserving order."""
    sections = []
    cur_name = None
    cur_start = None
    lines = text.splitlines()
    for i, ln in enumerate(lines + ["[END]"]):
        m = re.match(r"^\s*\[program:([A-Za-z0-9_\-]+)\]", ln)
        if ln == "[END]" or m:
            if cur_name is not None:
                sections.append((cur_name, lines[cur_start:i], cur_start, i))
            if m:
                cur_name = m.group(1)
                cur_start = i
    return sections


def patch_text(text: str, no_create: bool) -> tuple[str, list[str], list[str]]:
    lines = text.splitlines()
    changes: list[str] = []
    created: list[str] = []
    for name, (want_cmd, managed) in WRAPPERS.items():
        # v64 RA1 idempotence FIX: FRESH parse per target. The v62 loop parsed
        # sections once and then mutated `lines` (insertions for earlier
        # programs shifted later sections' indices), so a single pass could
        # miss managed keys (second run was needed => not idempotent).
        sections = parse_sections("\n".join(lines))
        idx = None
        for sname, _sl, s0, s1 in sections:
            if sname == name:
                idx = (s0, s1)
                break
        if idx is None:
            if no_create:
                raise SystemExit("refusing: section [%s] missing and --no-create" % name)
            block = ["[program:%s]" % name,
                     "command=%s" % want_cmd]
            for key, val in VALUES.items():
                if key[0] == name and key[1] != "command":
                    block.append("%s=%s" % (key[1], val))
            block.append("")
            lines.extend(block)
            created.append(name)
            changes.append("created [%s]" % name)
            continue
        s0, s1 = idx
        if "command=" not in "".join(lines[s0:s1]):
            lines.insert(s0 + 1, "command=%s" % want_cmd)
            changes.append("[%s] set command (was missing)" % name)
            s1 += 1
        for j in range(s0, s1):
            m = re.match(r"^(\s*)([A-Za-z0-9_]+)\s*=\s*(.*)$", lines[j])
            if not m:
                continue
            key = m.group(2)
            if key == "command" and name in ("dbus", "slim", "x11vnc", "envstart",
                                             "metatrader", "v62_watchdog"):
                if m.group(3).strip() != want_cmd:
                    lines[j] = "%scommand=%s" % (m.group(1), want_cmd)
                    changes.append("[%s] command -> %s" % (name, want_cmd))
            elif (name, key) in VALUES and m.group(3).strip() != VALUES[(name, key)]:
                lines[j] = "%s%s=%s" % (m.group(1), key, VALUES[(name, key)])
                changes.append("[%s] %s -> %s" % (name, key, VALUES[(name, key)]))
        # ensure managed keys EXIST inside the section even if absent
        existing = set()
        for j in range(s0, s1):
            m = re.match(r"^\s*([A-Za-z0-9_]+)\s*=", lines[j])
            if m:
                existing.add(m.group(1))
        ins_at = s1
        add_lines = []
        for (pname, key), val in VALUES.items():
            if pname == name and key not in existing and not (
                    key == "command" and "command=" in "".join(lines[s0:s1])):
                add_lines.append("%s=%s" % (key, val))
                changes.append("[%s] added %s=%s" % (name, key, val))
        for k, al in enumerate(add_lines):
            lines.insert(ins_at + k, al)
    return "\n".join(lines) + ("\n" if text.endswith("\n") or lines else ""), changes, created


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--conf", default=str(CONF))
    ap.add_argument("--no-create", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    conf = pathlib.Path(a.conf)
    if not conf.exists():
        print("REFUSE: %s missing" % conf)
        return 2
    text = conf.read_text()
    new_text, changes, created = patch_text(text, a.no_create)
    if not changes:
        print("already compliant — no changes")
        return 0
    if a.dry_run:
        print("dry-run changes:")
        for c in changes:
            print("  ", c)
        return 0
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    bak = conf.with_name(conf.name + ".bak_v62rb1_" + stamp)
    shutil.copy2(conf, bak)
    os_chmod = None
    conf.write_text(new_text)
    if os_chmod is not None:
        os_chmod()
    print("backup: %s" % bak)
    for c in changes:
        print("APPLIED:", c)
    print("NEXT (caller): supervisorctl reread && supervisorctl update")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

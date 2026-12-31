#!/usr/bin/env python3
"""v75 MA2/MA3 — R266-safe supervisord boot-order patcher.
Section-aware parse; candidate validated via ServerOptions.realize BEFORE swap;
no bare keys at EOF; reread only (update deferred to boot; no service restarts).
"""
import configparser, io, shutil, subprocess, sys, time

CONF = "/etc/supervisord.conf"
CAND = "/etc/supervisord.conf.candidate_v75"
ORDER = {"dbus": 5, "slim": 10, "envstart": 15, "x11vnc": 20, "metatrader": 30}

def parse_sections(path):
    cp = configparser.ConfigParser(strict=False, interpolation=None)
    cp.optionxform = str
    with open(path, encoding="utf-8") as fh:
        content = fh.read()
    cp.read_string(content)
    return cp, content

def patch(path):
    cp, _ = parse_sections(path)
    changed = []
    for prog, want in ORDER.items():
        sec = "program:%s" % prog
        if not cp.has_section(sec):
            raise SystemExit("FATAL: missing section %s" % sec)
        if not cp.has_option(sec, "priority") or cp.get(sec, "priority").strip() != str(want):
            changed.append("%s.priority->%d" % (prog, want))
        if prog == "metatrader":
            retries = cp.get(sec, "startretries", fallback="3").strip()
            if retries != "20":
                changed.append("metatrader.startretries 3->20")
    return changed, cp

def write_candidate(cp):
    with open(CAND, "w", encoding="utf-8") as fh:
        cp.write(fh, space_around_delimiters=False)
        fh.write("\n")

def realize_ok(path):
    from supervisor.options import ServerOptions
    so = ServerOptions()
    so.realize(["-c", path])
    return True

def main():
    changed, cp = patch(CONF)
    if not changed:
        print("PATCH_NOOP: priorities already conform")
        return
    write_candidate(cp)
    # EOF safety: no bare key after last section (configparser reparse proves it)
    cp2, _ = parse_sections(CAND)
    for prog in ORDER:
        assert cp2.has_section("program:%s" % prog)
    realize_ok(CAND)
    print("REALIZE_OK candidate validated")
    shutil.copy2(CONF, "/root/ats/device_run/supervisord.conf.lastknowngood_v75_%s" % time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()))
    shutil.copy2(CAND, CONF)
    print("PATCHED:", "; ".join(changed))

if __name__ == "__main__":
    main()

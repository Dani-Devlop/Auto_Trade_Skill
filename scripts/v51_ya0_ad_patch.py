#!/usr/bin/env python3
"""v51.1 YA0 Track AD bind patch (device-side; owner word BIND CONFIRMATORY, v51.1
message effective 2026-12-24). S3 regime confirmatory cells TRACKAD-001/002 ->
R151 CONFIRMATORY-BIND: validated confirmatory edges (perm_p 0.0000 REJECT H0,
XB2, prereg sha16 619015974964c280 commit ae67bb3 BEFORE run R13) MAY bind as
forward tracks to accrue; promotion STILL requires forward gates (R142) on LIVE
counters. lesson-26 mechanical bind (Track E/F/G/K/H34/L2/M/N/P/R/AC/AJ/AK/AO/AQ
precedent). Every anchor must match EXACTLY once (fail-closed, no partial patch).
Usage: v51_ya0_ad_patch.py pin <ts>   -> Deploy B: pin bind ts (verbatim observed)
       v51_ya0_ad_patch.py compile    -> py_compile only"""
import pathlib
import py_compile
import sys

EX = pathlib.Path("/root/ats/scripts/v14_executor.py")
BACKUP_DIR = pathlib.Path("/root/forward_state/heal_backup_v51")

ANCHOR_SPEC = "_TRACK_AD_SPEC = json.loads(_TRACK_AD_SPEC_PATH.read_text())"
SHA_ASSERT = ('_TRACK_AD_SPEC = json.loads(_TRACK_AD_SPEC_PATH.read_text())\n'
              'assert _hashlib.sha256(_TRACK_AD_SPEC_PATH.read_bytes()).hexdigest()[:16] == "df66400fd5c96e27", "Track AD spec sha16 drift (fail-closed)"  # v51.1 YA0 hardening: same fail-closed pattern as Track AO bind')


def rep(src, old, new, label):
    n = src.count(old)
    assert n == 1, "anchor %s count=%d (must be 1)" % (label, n)
    print("PATCH_OK", label)
    return src.replace(old, new)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    src = EX.read_text()
    if mode == "compile":
        py_compile.compile(str(EX), doraise=True)
        print("COMPILE_OK")
        return
    if mode == "pin":
        ts = sys.argv[2]
        assert ts.endswith("Z") and len(ts) == 20, "ts must be %Y-%m-%dT%H:%M:%SZ"
        BACKUP_DIR.mkdir(parents=True, exist_ok=True)
        bak = BACKUP_DIR / ("v14_executor.py.pre_ad_bindB_" + ts.replace(":", ""))
        bak.write_text(src)
        print("backup saved", bak)
        old = 'TRACK_AD_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle (lesson-26)'
        new = ('TRACK_AD_FORWARD_START_UTC = "%s"  # v51.1 YA0 BIND CONFIRMATORY (owner word '
               'BIND CONFIRMATORY, v51.1 message 2026-12-24; R151): S3 regime confirmatory '
               'cells TRACKAD-001/002 (perm_p 0.0000 REJECT H0, XB2 validated; prereg '
               'docs/preregistration/v49_regime_prereg_nc.json sha16 8baf3e2a0a1ce901 commit '
               '6567a11 BEFORE run R13) bound as FORWARD-ACCRUAL-ONLY tracks; promotion still '
               'requires forward gates R142 on LIVE counters (R151); machinery UNBOUND since '
               'v46 (first post-owner-word executor cycle %s observed verbatim in executor.log '
               '"ad_bound=UNBOUND"); lesson-26 mechanical bind (Track '
               'E/F/G/K/H34/L2/M/N/P/R/AC/AJ/AK/AO/AQ precedent); trades counted ONLY from '
               'this instant (R114); counters monotonic; never retroactive' % (ts, ts))
        src = rep(src, old, new, "ad_bind_pin")
        src = rep(src, ANCHOR_SPEC, SHA_ASSERT, "ad_spec_sha_assert")
        EX.write_text(src)
        py_compile.compile(str(EX), doraise=True)
        print("DEPLOY_B_OK pinned", ts)
    else:
        print("usage: pin <ts> | compile")
        sys.exit(2)


if __name__ == "__main__":
    main()

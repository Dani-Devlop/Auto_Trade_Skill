#!/usr/bin/env python3
"""v53 AA1 hotfix #3 (R159; owner word AUTHORIZE DATA BACKFILL): the
_track_as_feature feature loads read with skip_header=True — the loader drops
the FIRST LINE of every store file (v43 KNOWN-ISSUE K-2, disclosed). d1 day
files hold exactly ONE bar each, so their entire content was unread at load:
XAUUSD/XAGUSD d1 had a 7-day hole (2026-12-11 -> 2026-12-18) -> _v52_gap_ok
False -> BA/BL/BP features dead for the metals cells even after the backfill.
Fix: skip_header=False on the _track_as_feature loads (Track T/T2 FEATURE-path
precedent, v43 EA1: header/malformed lines skipped individually with verbatim
logging; no data row lost). Zero counted impact: AS/CS counters are 0 (binds
today) — no retroactive replay change (R10/R16/R36 concern applies to tracks
with counted history). AU's identical-anchor loads get the same flag (benign:
series tail unchanged, depth only). NO feature semantics change."""
import pathlib, py_compile, shutil, sys, time
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/root/ats/scripts/v14_executor.py")
src = P.read_text(); orig = src
REPL = [
    ('load_forward_series(sym, "h1", 0, 2000)',
     'load_forward_series(sym, "h1", 0, 2000, skip_header=False)', 1),
    ('load_forward_series(sym, "h4", 0, 520)',
     'load_forward_series(sym, "h4", 0, 520, skip_header=False)', 1),
    ('load_forward_series(sym, "d1", 0, 260)',
     'load_forward_series(sym, "d1", 0, 260, skip_header=False)', 1),
    ('load_forward_series("XAUUSD", "h1", 0, 2000)',
     'load_forward_series("XAUUSD", "h1", 0, 2000, skip_header=False)', 1),
    ('load_forward_series("XAGUSD", "h1", 0, 2000)',
     'load_forward_series("XAGUSD", "h1", 0, 2000, skip_header=False)', 1),
    ('load_forward_series("XAUUSD", "d1", 0, 260)',
     'load_forward_series("XAUUSD", "d1", 0, 260, skip_header=False)', 1),
    ('load_forward_series("XAGUSD", "d1", 0, 260)',
     'load_forward_series("XAGUSD", "d1", 0, 260, skip_header=False)', 1),
]
REGION_MODE = True  # v53 AA1: apply ONLY inside _track_as_feature (R159 minimality; AT/AU feature paths untouched)
bak = P.parent / ("v14_executor.py.pre_v53aa1c_" + time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()))
shutil.copy2(P, bak); print("BACKUP:", bak.name)
start = src.find("def _track_as_feature(sym):")
if start < 0:
    print("FATAL: _track_as_feature region not found"); sys.exit(3)
end = src.find("\ndef ", start + 10)
if end < 0:
    print("FATAL: region end not found"); sys.exit(3)
region = src[start:end]
for old, new, want in REPL:
    n = region.count(old)
    if n != want:
        print("FAIL-CLOSED anchor (%d, expected %d): %s" % (n, want, old[:80])); sys.exit(3)
    region = region.replace(old, new)
src = src[:start] + region + src[end:]
tmp = P.with_suffix(".py.tmp_v53aa1c"); tmp.write_text(src); tmp.replace(P)
print("SKIP_HEADER_HOTFIX_APPLIED (%d -> %d bytes)" % (len(orig), len(src)))
py_compile.compile(str(P), doraise=True); print("PY_COMPILE_OK")

#!/usr/bin/env python3
"""v53 AA1 hotfix #2 (R159; owner word AUTHORIZE DATA BACKFILL): per-tf
feature-load warmup calibration in _track_as_feature.

WHY (verbatim): the ZB-era feature loads used warmup=2000 for h1/h4/d1 alike.
The loader returns None when len(arr) <= warmup. d1 stores hold ~250-700 rows
(FX pairs backfilled from 2025-12-28; XAU/XAG ctx ~700 unique sessions) and
h4 is DERIVED from h1 (2000 h4 bars would need 8000 h1 bars — unreachable),
so every BA/BL/BP (d1) and BJ/BN (h4) predicate was dead-closed (keep=None)
even with complete backfilled stores — defeating the authorized backfill.
Calibration: h1 stays 2000 (stores hold 5900+); h4 -> 520 (covers the 300-bar
rsi14 window of BJ + margin); d1 -> 260 (covers the 200-bar BL window, the
70-bar gap window and BP's 30+60 ATR window + margin). NO feature semantics
change (windows live INSIDE fam_cond and are unchanged); pure loader-gate
calibration; fail-closed None behavior preserved for genuinely short stores.
AU's d1 load (same anchor text, count=2) gets the same 260 — benign (AU uses
a 20-bar d1 mean). Fail-closed on anchor counts; backup + atomic swap.
"""
import pathlib
import py_compile
import shutil
import sys
import time

P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/root/ats/scripts/v14_executor.py")
src = P.read_text()
orig = src

REPL = [
    ('        h4 = load_forward_series(sym, "h4", 0, 2000)\n',
     '        h4 = load_forward_series(sym, "h4", 0, 520)  # v53 AA1 hotfix#2: h4 derived-from-h1 can never reach 2000 h4 bars (8000 h1 needed); 520 covers the 300-bar rsi window (BJ) + margin\n'),
    ('        d1 = load_forward_series(sym, "d1", 0, 2000)\n',
     '        d1 = load_forward_series(sym, "d1", 0, 260)  # v53 AA1 hotfix#2: d1 stores hold ~250-700 rows; 260 covers the 200-bar BL window + 70-bar gap window + margin (also AU benign)\n', 2),
    ('        xau_d1 = load_forward_series("XAUUSD", "d1", 0, 2000)\n',
     '        xau_d1 = load_forward_series("XAUUSD", "d1", 0, 260)  # v53 AA1 hotfix#2 (see sym d1 note)\n'),
    ('        xag_d1 = load_forward_series("XAGUSD", "d1", 0, 2000)\n',
     '        xag_d1 = load_forward_series("XAGUSD", "d1", 0, 260)  # v53 AA1 hotfix#2 (see sym d1 note)\n'),
]

bak = P.parent / ("v14_executor.py.pre_v53aa1b_" + time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()))
shutil.copy2(P, bak)
print("BACKUP:", bak.name)
for item in REPL:
    old, new = item[0], item[1]
    want = item[2] if len(item) > 2 else 1
    n = src.count(old)
    if n != want:
        print("FAIL-CLOSED anchor (%d occurrences, expected %d): %s" % (n, want, old[:90]))
        sys.exit(3)
    src = src.replace(old, new)
tmp = P.with_suffix(".py.tmp_v53aa1b")
tmp.write_text(src)
tmp.replace(P)
print("FEATURE_WARMUP_HOTFIX_APPLIED (%d -> %d bytes)" % (len(orig), len(src)))
py_compile.compile(str(P), doraise=True)
print("PY_COMPILE_OK")

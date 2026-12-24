#!/usr/bin/env python3
"""v53 AA1 hotfix (R159 discipline; owner word AUTHORIZE DATA BACKFILL):
weekend-aware _v52_gap_ok for ~24/5 FX/metals/indices feeds.

WHY (verbatim reasoning): the v52 ZB guard required inter-bar gap <= 3*dur on
the newest feature window. Any 320-bar h1 window of a 24/5 instrument spans
~2 weekends with ~51h structural Fri->Sun gaps (COMEX/FX) >> 3h, so the guard
would return False PERMANENTLY for every FX/metals/indices feature series —
defeating the owner-authorized backfill (the 8 AS + 17 CS FX/metals/indices
cells could never accrue). The guard's real target — the 11.5-month 2026
store gap — remains blocked: 53h (intraday) / 4d (d1) thresholds are << the
gap. No promotion gate touched; no strategy semantics changed (fail-closed
None behavior unchanged for genuinely gapped windows); pure data-continuity
guard calibration. Fail-closed on any anchor mismatch; backup + atomic swap.
"""
import pathlib
import py_compile
import shutil
import sys
import time

P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/root/ats/scripts/v14_executor.py")
src = P.read_text()
orig = src

OLD = '''def _v52_gap_ok(s, lookback, dur):
    """v52 ZB fail-closed continuity guard: the newest <lookback> bars must
    contain no inter-bar gap > 3*dur. FX/metals stores end 2025-12-31
    device-side; windows spanning the 2026 gap would be semantically invalid.
    False => feature series treated as unavailable (entry dropped, disclosed)."""
    if s is None or s.get("n", 0) < 2:
        return False
    ts = s["ts"][-min(lookback, s["n"]):]
    if len(ts) < 2:
        return False
    return bool((np.diff(ts) <= 3 * dur).all())'''

NEW = '''def _v52_gap_ok(s, lookback, dur):
    """v52 ZB fail-closed continuity guard: the newest <lookback> bars must
    contain no inter-bar gap > 3*dur. FX/metals stores end 2025-12-31
    device-side; windows spanning the 2026 gap would be semantically invalid.
    False => feature series treated as unavailable (entry dropped, disclosed).
    v53 AA1 weekend-aware calibration (R159 hotfix; owner word AUTHORIZE DATA
    BACKFILL): ~24/5 FX/metals/indices feeds have structural Fri->Sun close +
    COMEX maintenance (~51h worst case) that must not fail the guard, else
    every 320h h1 window (2 weekends) would fail PERMANENTLY and the
    authorized backfill could never resume FX/metals accrual. Intraday
    (dur < 86400): max_gap = max(3*dur, 53*3600); d1: max(3*dur, 4*86400)
    (absorbs one market holiday). The guard's real target — the 11.5-month
    2026 store gap — stays blocked (>> 53h / >> 4d). No promotion gate
    touched; no strategy semantics changed."""
    if s is None or s.get("n", 0) < 2:
        return False
    ts = s["ts"][-min(lookback, s["n"]):]
    if len(ts) < 2:
        return False
    max_gap = (max(3 * dur, 53 * 3600) if dur < 86400 else max(3 * dur, 4 * 86400))
    return bool((np.diff(ts) <= max_gap).all())'''

n = src.count(OLD)
if n != 1:
    print("FAIL-CLOSED anchor (%d occurrences, expected 1)" % n)
    sys.exit(3)
bak = P.parent / ("v14_executor.py.pre_v53aa1_" + time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()))
shutil.copy2(P, bak)
print("BACKUP:", bak.name)
src = src.replace(OLD, NEW, 1)
tmp = P.with_suffix(".py.tmp_v53aa1")
tmp.write_text(src)
tmp.replace(P)
print("GAP_GUARD_HOTFIX_APPLIED (%d -> %d bytes)" % (len(orig), len(src)))
py_compile.compile(str(P), doraise=True)
print("PY_COMPILE_OK")

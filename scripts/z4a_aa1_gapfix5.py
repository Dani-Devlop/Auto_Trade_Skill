#!/usr/bin/env python3
"""v53 AA1 hotfix #5 (R159; FINAL gap-guard calibration): d1 allowance raised
to max(3*dur, 7*86400). WHY (measured verbatim): JPXJPY (^N225) d1 newest-70
window contains a 6.00d structural gap 2026-09-18 -> 2026-09-24 (Fri -> Thu:
Sports Day Sep 22 + Autumnal Equinox Sep 23 + weekend = Japanese Silver Week);
any allowance < 6d permanently fails the d1 feature check for Nikkei cells.
7d covers the measured structural maximum with margin; it still blocks any
>= 8d d1 hole and the 11.5-month 2026 store gap. Intraday stays 96h
(hotfix#4). The previously-guarded 7.00d XAU/XAG d1 hole (2026-12-11 ->
2026-12-18) is CLOSED by the skip_header fix (709 continuous bars measured),
so the 7d threshold no longer endangers it. No feature semantics change."""
import pathlib, py_compile, shutil, sys, time
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/root/ats/scripts/v14_executor.py")
src = P.read_text()
OLD = "    max_gap = max(3 * dur, 4 * 86400)\n"
NEW = ("    # v53 AA1 hotfix#5: intraday 96h (hotfix#4); d1 7d — measured\n"
       "    # structural maximum for the Nikkei calendar (Silver Week 6.00d\n"
       "    # 2026-09-18->2026-09-24 verbatim); blocks >=8d d1 holes and the\n"
       "    # 11.5-month 2026 store gap.\n"
       "    max_gap = max(3 * dur, 4 * 86400) if dur < 86400 else max(3 * dur, 7 * 86400)\n")
n = src.count(OLD)
if n != 1:
    print("FAIL-CLOSED anchor (%d, expected 1)" % n); sys.exit(3)
bak = P.parent / ("v14_executor.py.pre_v53aa1e_" + time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()))
shutil.copy2(P, bak); print("BACKUP:", bak.name)
src = src.replace(OLD, NEW, 1)
tmp = P.with_suffix(".py.tmp_v53aa1e"); tmp.write_text(src); tmp.replace(P)
print("GAPFIX5_APPLIED")
py_compile.compile(str(P), doraise=True); print("PY_COMPILE_OK")

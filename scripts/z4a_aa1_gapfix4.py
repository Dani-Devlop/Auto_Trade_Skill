#!/usr/bin/env python3
"""v53 AA1 hotfix #4 (R159; owner word AUTHORIZE DATA BACKFILL): unify the
weekend-aware gap allowance to max_gap = max(3*dur, 4*86400) for intraday AND
daily series. WHY: hotfix#1's 53h intraday allowance fits FX (~51h weekend)
and COMEX (~50h) but NOT session-based indices — ^N225 trades ~6.25h/day so
its structural weekend gap is ~66h and Fri->Tue (holiday Monday) is ~90h,
which would permanently fail the 320-bar h1 window (spans ~10 weekends) and
defeat the authorized JPXJPY backfill. 96h covers weekend + single-holiday
adjacency for ANY session structure; it still blocks real outages >= 5 days
and the 11.5-month 2026 store gap (>> 96h). No feature semantics change; no
promotion gate touched; fail-closed None behavior preserved."""
import pathlib, py_compile, shutil, sys, time
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/root/ats/scripts/v14_executor.py")
src = P.read_text()
OLD = "    max_gap = (max(3 * dur, 53 * 3600) if dur < 86400 else max(3 * dur, 4 * 86400))\n"
NEW = ("    # v53 AA1 hotfix#4: unified 96h allowance — weekend + single-holiday\n"
       "    # adjacency for ANY session structure (FX ~51h, COMEX ~50h, Nikkei ~66h\n"
       "    # weekend / ~90h Fri->Tue holiday); blocks real outages >= 5d and the\n"
       "    # 11.5-month 2026 store gap.\n"
       "    max_gap = max(3 * dur, 4 * 86400)\n")
n = src.count(OLD)
if n != 1:
    print("FAIL-CLOSED anchor (%d, expected 1)" % n); sys.exit(3)
bak = P.parent / ("v14_executor.py.pre_v53aa1d_" + time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()))
shutil.copy2(P, bak); print("BACKUP:", bak.name)
src = src.replace(OLD, NEW, 1)
# docstring refresh
OLD2 = "    (absorbs one market holiday). The guard's real target — the 11.5-month"
if src.count(OLD2) == 1:
    src = src.replace(OLD2, "    — unified 96h allowance (hotfix#4) covers weekend + one holiday for any\n    session structure). The guard's real target — the 11.5-month", 1)
tmp = P.with_suffix(".py.tmp_v53aa1d"); tmp.write_text(src); tmp.replace(P)
print("GAPFIX4_APPLIED (%d -> %d bytes)" % (0, len(src)))
py_compile.compile(str(P), doraise=True); print("PY_COMPILE_OK")

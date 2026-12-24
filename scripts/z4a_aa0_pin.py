#!/usr/bin/env python3
"""v53 AA0 second deploy: PIN Track CS bind timestamp (lesson-26 mechanical
bind; first post-patch cycle observed verbatim 2026-12-24T14:01:14Z: 338
scenarios, CS 18, cs_bound=UNBOUND, no traceback). Trades counted ONLY from
this instant (R114); counters monotonic; never retroactive."""
import pathlib, py_compile, shutil, sys, time
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/root/ats/scripts/v14_executor.py")
src = P.read_text(); orig = src
n = src.count('TRACK_CS_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle observed verbatim (lesson-26)')
if n != 1:
    print("FAIL-CLOSED anchor (%d)" % n); sys.exit(3)
bak = P.parent / ("v14_executor.py.pre_v53aa0pin_" + time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()))
shutil.copy2(P, bak)
print("BACKUP:", bak.name)
src = src.replace(
    'TRACK_CS_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle observed verbatim (lesson-26)',
    'TRACK_CS_FORWARD_START_UTC = "2026-12-24T14:01:14Z"  # v53 AA0 BIND CS PINNED: first post-patch cycle observed verbatim (lesson-26; 338 scenarios CS 18 cs_bound=UNBOUND at this ts in device executor.log; R114/R158 accrual-only from this instant)')
tmp = P.with_suffix(".py.tmp_v53pin"); tmp.write_text(src); tmp.replace(P)
print("PIN_APPLIED (%d -> %d bytes)" % (len(orig), len(src)))
py_compile.compile(str(P), doraise=True)
print("PY_COMPILE_OK")

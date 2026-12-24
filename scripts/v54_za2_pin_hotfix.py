#!/usr/bin/env python3
"""v54.1 ZA2 HOTFIX (R159 discipline): restore composition pin 244->338 in
v33_production_check_ic2.py. ROOT CAUSE (disclosed verbatim): the v53.2 R163
pin fix (commit f9afa3e) was LOST in the pusher auto-heal rebase disclosed at
da4da94 ('device commit hashes rewritten by auto-heal rebase; content refs
authoritative') — HEAD re-carried the pre-fix 244 pin while the executor is
338 (AA0 bind 320+18=338). Fail-closed: every anchor at exact occurrence
count; backup -> patch -> py_compile -> production check 31/31 -> commit.
Owner-word evidence: v54.1 PRE-DEMO GATE EXHAUSTIVE; composition 338 verified
live from executor select_scenarios segments this cycle."""
import pathlib
import py_compile
import shutil
import sys
import time

TARGET = "/root/ats/scripts/v33_production_check_ic2.py"
P = pathlib.Path(TARGET)
src = P.read_text()

bak = P.parent / ("v33_production_check_ic2.py.pre_v54za2pin_" + time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()))
shutil.copy2(P, bak)
print("BACKUP:", bak.name)

OLD = '''        chk("composition:244", len(scens) == 244 and len(meta["track_w"]) == 37
            and len(meta["track_v"]) == 46 and len(meta["track_x"]) == 2
            and len(meta["track_ag"]) == 3 and len(meta["track_y"]) == 59
            and len(meta["track_aa"]) == 10 and len(meta["track_ab"]) == 1
            and len(meta["track_ac"]) == 25 and len(meta["track_ad"]) == 2,
            "executor %d scenarios (W37+V46+X2+AG3+Y59+AA10+AB1+AC25+Z2 counted-family set)" % len(scens))
    except Exception as e:  # noqa: BLE001
        chk("composition:244", False, str(e))'''

NEW = '''        segs = {"track_a": 3, "track_aa": 10, "track_ab": 1, "track_ac": 25, "track_ad": 2,
                "track_ag": 3, "track_aj": 9, "track_ak": 29, "track_ao": 19, "track_aq": 1,
                "track_as": 18, "track_at": 2, "track_au": 1, "track_b": 0, "track_c": 16,
                "track_cs": 18, "track_e": 5, "track_f": 5, "track_g": 2, "track_h34": 1,
                "track_k": 1, "track_l2": 1, "track_m": 1, "track_n": 1, "track_p": 1,
                "track_r": 1, "track_t": 5, "track_t2": 7, "track_u2": 4, "track_v": 46,
                "track_w": 37, "track_x": 2, "track_y": 59, "track_z": 2}
        bad = [k for k, n in segs.items() if len(meta.get(k, [])) != n]
        chk("composition:338", len(scens) == 338 and not bad and sum(len(meta.get(k, [])) for k in segs) == 338,
            "executor %d scenarios; segment drift: %s (v54.1 ZA2 R159 hotfix: v53.2 R163 pin "
            "244->338 lost in auto-heal rebase, restored w/ owner-word evidence; segments verified "
            "live from select_scenarios 2026-12-24T17:45Z)" % (len(scens), bad or "none"))
    except Exception as e:  # noqa: BLE001
        chk("composition:338", False, str(e))'''

n = src.count(OLD)
if n != 1:
    print("FAIL-CLOSED anchor occurrences=%d (expected 1)" % n)
    sys.exit(3)
src = src.replace(OLD, NEW, 1)
P.write_text(src)
py_compile.compile(TARGET, doraise=True)
print("PATCHED + py_compile OK")

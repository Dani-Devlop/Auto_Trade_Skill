#!/usr/bin/env python3
"""PHASE 7A-FULL (v55) — AB1 BIND 13 FORWARD-ONLY: activate Track TY (the
13 v56.1 RE1 Y-series BH-FDR survivors, staged tracky_cells_v561.json) per
the owner word ALL BINDS (v55 PHASE 7A-FULL mission AB1).

Pattern = v56.1 RB3 bind (AA0 exact): fail-closed anchors (abort WITHOUT
writing on any mismatch), backup -> patch -> py_compile. Track Y namespace
was ALREADY TAKEN by the v46-era Y cells (3L IB1, 59 cells), so the new track
is Track TY (track_ty; v56.1 RE1-Y) — collision disclosed (same naming
convention as Track TZ). Composition: 381 + 13 (TY) = 394. UNBOUND
(lesson-26): TRACK_TY_FORWARD_START_UTC=None until the first post-patch cycle
is observed verbatim in device executor.log, then pinned by the bind commit;
trades counted ONLY from that instant (R114). rc=7 LOCKED; promotion
forward-gated R142/R145; never_summed intact.

The 13 survivors were mined POST-I-54.6-fix with canonical completed-bar d1
semantics (v561_completed_bar; staging artifact states R221 re-qualification
NOT required — no forming-bar reads exist), so v55 mission AB0 re-qualification
is satisfied by the v56.1 RB1/RB2 artifacts plus this staging provenance.
"""
import pathlib
import py_compile
import shutil
import sys
import time

TARGET = sys.argv[1] if len(sys.argv) > 1 else \
    "/home/z/my-project/ats/scripts/v14_executor.py"
P = pathlib.Path(TARGET)
src = P.read_text()

bak = P.parent / ("v14_executor.py.pre_v55ab1_" +
                  time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()))
shutil.copy2(P, bak)
print("BACKUP:", bak.name)


def rep(old, new, count=1):
    global src
    n = src.count(old)
    if n != count:
        print("FAIL-CLOSED anchor (%d occurrences, expected %d): %s"
              % (n, count, old[:110]))
        sys.exit(3)
    src = src.replace(old, new, count)


# ---------------------------------------------------------- A0 import
rep("import v561_families_e_completed as fec  # noqa: E402 (v56.1 RB4: DA keep switches to the RB0 corrected copy — re-qualification semantics; predicates identical except completed-bar d1)\n",
    "import v561_families_e_completed as fec  # noqa: E402 (v56.1 RB4: DA keep switches to the RB0 corrected copy — re-qualification semantics; predicates identical except completed-bar d1)\n"
    "import v561_families_y as fy561  # noqa: E402 (v55 AB1: TY Y-series predicates, sha16 9aecea2d0d1b6309; completed-bar d1 semantics; mined POST-I-54.6-fix)\n")

# ---------------------------------------------------------- A1 spec block
rep("""_TRACK_TZ_IDS_SET = set(TRACK_TZ_IDS)
""",
    """_TRACK_TZ_IDS_SET = set(TRACK_TZ_IDS)

# =========================================================================
# v55 AB1 BIND TY (owner word ALL BINDS honest forward-only; R221/R142/R158):
# the 13 v56.1 RE1 Y-series BH-FDR survivors (N=5100 = 85 NEW zero-overlap
# bases x 16 YA..YP tags x tags mechanically free w/ pollution scan; prereg
# sha16 83072f599e4db882 frozen BEFORE run; staging spec
# tracky_cells_v561.json sha16 27a1f82b7db491b0; predicates v561_families_y
# sha16 9aecea2d0d1b6309 with canonical completed-bar d1 semantics — mined
# POST-I-54.6-fix, so NO re-qualification needed (staging artifact verbatim);
# gate passers 54 -> 13 BH survivors). FORWARD-ACCRUAL-ONLY shadow (rc=7, no
# orders; demo/live owner-gated).
# (track_ty). UNBOUND (lesson-26): TRACK_TY_FORWARD_START_UTC = None until
# the first post-patch cycle is observed verbatim in device executor.log
# (composition 394, ty_bound=UNBOUND), then pinned by the bind commit;
# trades counted ONLY from that instant (R114); never retroactive.
# Keeps reuse the Track AS feature cache (identical series needs); unknown
# tag/k => fam_cond None => entry DROPPED (fail-closed).
# =========================================================================
_TRACK_TY_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "tracky_cells_v561.json"
_TRACK_TY_SPEC = json.loads(_TRACK_TY_SPEC_PATH.read_text())
assert _hashlib.sha256(_TRACK_TY_SPEC_PATH.read_bytes()).hexdigest()[:16] == "27a1f82b7db491b0", "Track TY spec sha16 drift (fail-closed)"
assert _hashlib.sha256(pathlib.Path(__file__).resolve().parents[1].joinpath("scripts", "v561_families_y.py").read_bytes()).hexdigest()[:16] == "9aecea2d0d1b6309", "Track TY predicates module sha16 drift (fail-closed)"
TRACK_TY_IDS = [c["id"] for c in _TRACK_TY_SPEC["survivors"]]
TRACK_TY_CELL_BY_ID = {c["id"]: {"sid": c["base"], "tag": c["tag"], "k": c["k"]}
                       for c in _TRACK_TY_SPEC["survivors"]}
TRACK_TY_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle observed verbatim (lesson-26)
TRACK_TY_FWD_START = (calendar.timegm(time.strptime(TRACK_TY_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_TY_FORWARD_START_UTC else None)
_TRACK_TY_IDS_SET = set(TRACK_TY_IDS)
""")

# ---------------------------------------------------------- A2 derive set
rep("                       | set(TRACK_DB_IDS) | set(TRACK_TZ_IDS))  # v54.1 ZD2 + v56.1 RB3: DB/TZ m15 bases included (harmless: FX m15 uses direct m15 stores)\n",
    "                       | set(TRACK_DB_IDS) | set(TRACK_TZ_IDS) | set(TRACK_TY_IDS))  # v54.1 ZD2 + v56.1 RB3 + v55 AB1: DB/TZ/TY m15 bases included (harmless: FX m15 uses direct m15 stores)\n")

# ---------------------------------------------------------- A4 keep + scenarios fns
rep("""def _track_da_scenarios() -> list[dict]:
""",
    """def _track_ty_keep(cell: dict, sym: str, ts: int, side: int):
    \"\"\"v55 AB1 FROZEN entry-side filter: v561_families_y.fam_cond
    (Y-series YA..YP) — the IDENTICAL implementation the RE1 miner ran
    (parity by construction; module sha16 9aecea2d0d1b6309 asserted at spec
    load; completed-bar d1 semantics). Reuses the Track AS feature cache
    (identical series needs). None = feature unavailable -> entry DROPPED
    (fail-closed, disclosed).\"\"\"
    h1, h4, d1, xau, xag, xau_d1, xag_d1 = _track_as_feature(sym)
    return fy561.fam_cond(cell["tag"], cell["k"], ts, side, h1, h4, d1,
                          xau, xag, xau_d1, xag_d1)


def _track_ty_scenarios() -> list[dict]:
    \"\"\"v55 AB1 BIND TY: registry base scenario copied VERBATIM with ONLY
    the id changed (CS/DA/DB/TZ precedent). Missing base = cell SKIPPED and
    logged verbatim (no fabrication).\"\"\"
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_TY_IDS:
        cell = TRACK_TY_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK TY base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_da_scenarios() -> list[dict]:
""")

# ---------------------------------------------------------- A5 meta dict init
rep('"track_as": [], "track_at": [], "track_au": [], "track_cs": [], "track_be1": [], "track_da": [], "track_db": [], "track_tz": []}',
    '"track_as": [], "track_at": [], "track_au": [], "track_cs": [], "track_be1": [], "track_da": [], "track_db": [], "track_tz": [], "track_ty": []}')

# ---------------------------------------------------------- A6 scenarios loop
rep("""    for scen_tz in _track_tz_scenarios():  # v56.1 RB3 BIND TZ (own forward_start; own counters)
        if scen_tz["id"] not in seen:
            scens.append(scen_tz); meta["track_tz"].append(scen_tz["id"]); seen.add(scen_tz["id"])
""",
    """    for scen_tz in _track_tz_scenarios():  # v56.1 RB3 BIND TZ (own forward_start; own counters)
        if scen_tz["id"] not in seen:
            scens.append(scen_tz); meta["track_tz"].append(scen_tz["id"]); seen.add(scen_tz["id"])
    for scen_ty in _track_ty_scenarios():  # v55 AB1 BIND TY (own forward_start; own counters)
        if scen_ty["id"] not in seen:
            scens.append(scen_ty); meta["track_ty"].append(scen_ty["id"]); seen.add(scen_ty["id"])
""")

# ---------------------------------------------------------- A7 log format
rep('GC %d / TZ %d / T %d / T2 %d / U2 %d / C %d), "',
    'GC %d / TZ %d / TY %d / T %d / T2 %d / U2 %d / C %d), "')
rep('gc_bound=%s, tz_bound=%s, t_bound=%s',
    'gc_bound=%s, tz_bound=%s, ty_bound=%s, t_bound=%s')
rep("""           len(meta.get("track_db", [])), len(meta.get("track_gc", [])),
           len(meta.get("track_tz", [])),
""",
    """           len(meta.get("track_db", [])), len(meta.get("track_gc", [])),
           len(meta.get("track_tz", [])), len(meta.get("track_ty", [])),
""")
rep("""           TRACK_TZ_FORWARD_START_UTC or "UNBOUND",
""",
    """           TRACK_TZ_FORWARD_START_UTC or "UNBOUND",
           TRACK_TY_FORWARD_START_UTC or "UNBOUND",
""")

# ---------------------------------------------------------- A8 pools dict
rep('"track_db": [], "track_tz": [], "track_t": [],',
    '"track_db": [], "track_tz": [], "track_ty": [], "track_t": [],')

# ---------------------------------------------------------- A9 fwd ledger dict
rep("    track_tz_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track TZ ledger, v56.1 RB3)\n",
    "    track_tz_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track TZ ledger, v56.1 RB3)\n"
    "    track_ty_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track TY ledger, v55 AB1)\n")

# ---------------------------------------------------------- A10 filter block
rep("""            tz_fwd_trades = len(trades)
            track_tz_fwd[scen["id"]] = tz_fwd_trades
""",
    """            tz_fwd_trades = len(trades)
            track_tz_fwd[scen["id"]] = tz_fwd_trades
        ty_bound_row = None
        if scen["id"] in _TRACK_TY_IDS_SET:  # v55 AB1: bound Track TY to OWN forward_start
            if TRACK_TY_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                ty_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_TY_FWD_START]
                ty_bound_row = True
            ty_raw_fwd = len(trades)
            cell_ty = TRACK_TY_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_ty_keep(cell_ty, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            ty_fwd_trades = len(trades)
            track_ty_fwd[scen["id"]] = ty_fwd_trades
""")

# ---------------------------------------------------------- A11 m rows
rep("""        if scen["id"] in TRACK_TZ_IDS:
            m["track_tz_bound"] = tz_bound_row
            if TRACK_TZ_FWD_START is not None:
                m["track_tz_forward_start_utc"] = TRACK_TZ_FORWARD_START_UTC
                m["trades_forward_since_bind"] = tz_fwd_trades
                m["trades_forward_raw_pre_filter"] = tz_raw_fwd
""",
    """        if scen["id"] in TRACK_TZ_IDS:
            m["track_tz_bound"] = tz_bound_row
            if TRACK_TZ_FWD_START is not None:
                m["track_tz_forward_start_utc"] = TRACK_TZ_FORWARD_START_UTC
                m["trades_forward_since_bind"] = tz_fwd_trades
                m["trades_forward_raw_pre_filter"] = tz_raw_fwd
        if scen["id"] in TRACK_TY_IDS:
            m["track_ty_bound"] = ty_bound_row
            if TRACK_TY_FWD_START is not None:
                m["track_ty_forward_start_utc"] = TRACK_TY_FORWARD_START_UTC
                m["trades_forward_since_bind"] = ty_fwd_trades
                m["trades_forward_raw_pre_filter"] = ty_raw_fwd
""")

# ---------------------------------------------------------- A12 attribution
rep("""                     "track_tz" if scen["id"] in TRACK_TZ_IDS else "track_c")
""",
    """                     "track_tz" if scen["id"] in TRACK_TZ_IDS else
                     "track_ty" if scen["id"] in TRACK_TY_IDS else "track_c")
""")

# ---------------------------------------------------------- A13 counters out
rep("""                            "first post-patch cycle verbatim (lesson-26); never summed with historical 8,125,655")
""",
    """                            "first post-patch cycle verbatim (lesson-26); never summed with historical 8,125,655")
    out["track_ty_trades_forward"] = int(sum(track_ty_fwd.values()))
    out["track_ty_cells_forward"] = dict(track_ty_fwd)
    out["track_ty_note"] = ("Track TY cells (v55 AB1 BIND 13 honest forward-only, owner word ALL BINDS; R221/R142/R158): "
                            "the 13 v56.1 RE1 Y-series BH-FDR survivors (N=5100, prereg sha16 83072f599e4db882 "
                            "frozen BEFORE run; staging spec tracky_cells_v561.json sha16 27a1f82b7db491b0; "
                            "predicates v561_families_y sha16 9aecea2d0d1b6309 with canonical completed-bar d1 "
                            "semantics; mined POST-I-54.6-fix so R221 re-qualification not required per staging "
                            "artifact verbatim; gate passers 54 -> 13 BH survivors). FORWARD-ACCRUAL-ONLY shadow "
                            "(rc=7, no orders; demo/live owner-gated); promotion forward-gated R142/R145; UNBOUND "
                            "until first post-patch cycle verbatim (lesson-26); never summed with historical 8,125,655")
""")

P.write_text(src)
py_compile.compile(str(P), doraise=True)
print("PATCH_OK py_compile OK")

# ---------------------------------------------------------- verification
req = [
    "TRACK_TY_IDS = [c[\"id\"] for c in _TRACK_TY_SPEC[\"survivors\"]]",
    "TRACK_TY_FORWARD_START_UTC = None",
    "TRACK_TY_FWD_START is None:",
    '"27a1f82b7db491b0"',
    '"9aecea2d0d1b6309"',
    '"track_ty": []',
    "ty_bound=%s",
    'out["track_ty_trades_forward"]',
    'out["track_ty_cells_forward"]',
    '"track_ty" if scen["id"] in TRACK_TY_IDS else',
    'm["track_ty_bound"] = ty_bound_row',
    "for scen_ty in _track_ty_scenarios():",
]
post = P.read_text()
miss = [r for r in req if r not in post]
if miss:
    print("POSTCHECK MISSING:", miss)
    sys.exit(4)
print("POSTCHECK_OK (12/12 TY markers present)")

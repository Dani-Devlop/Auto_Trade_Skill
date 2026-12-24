#!/usr/bin/env python3
"""v54.1 ZC2 BIND BE1+DA (owner word BIND ALL SURVIVORS, v54.1 ZC2 verbatim;
R167 bind-immediately; AA0 bind pattern EXACT). Activates:
  - Track BE1: 3 staged v53.2 BE1 survivors (spec trackbe1_cells_v53_2.json
    sha16 a29a8c8393da89fa; v51_families_q.fam_cond Q-series BL keeps)
  - Track DA: 17 round-4 MASSIVE MINING survivors (spec trackda_cells_v54.json
    sha16 916126ff5dba4900; v54_families_e.fam_cond E-series keeps)
as FORWARD-ACCRUAL-ONLY tracks. Fail-closed: every anchor asserted at exact
occurrence count; aborts WITHOUT writing on any mismatch. R159 discipline:
backup -> patch -> py_compile -> deploy -> observe healthy cycle. Binds start
UNBOUND (lesson-26): first post-patch cycle observed verbatim in executor.log
(composition 338+20=358, be1_bound=UNBOUND, da_bound=UNBOUND), then bind
timestamps pinned by the second deploy. Zero impact on existing tracks."""
import pathlib
import py_compile
import shutil
import sys
import time

TARGET = sys.argv[1] if len(sys.argv) > 1 else "/root/ats/scripts/v14_executor.py"
P = pathlib.Path(TARGET)
src = P.read_text()
orig = src

bak = P.parent / ("v14_executor.py.pre_v54zc2_" + time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()))
shutil.copy2(P, bak)
print("BACKUP:", bak.name)


def rep(old, new, count=1):
    global src
    n = src.count(old)
    if n != count:
        print("FAIL-CLOSED anchor (%d occurrences, expected %d): %s" % (n, count, old[:110]))
        sys.exit(3)
    src = src.replace(old, new, count)


# ---------------------------------------------------------- B0 import
rep("import v51_families_q as ffq  # noqa: E402 (v52 ZB0: AS shared predicates)\n",
    "import v51_families_q as ffq  # noqa: E402 (v52 ZB0: AS shared predicates)\n"
    "import v54_families_e as fe54  # noqa: E402 (v54.1 ZC2: DA E-series predicates, sha16 3b4d889ea0322884)\n")

# ---------------------------------------------------------- B1 spec blocks + derive set
rep("_TRACK_CS_IDS_SET = set(TRACK_CS_IDS)\n"
    "\n"
    "_V52_DERIVE_M15_IDS = (set(TRACK_AS_IDS) | set(TRACK_AT_IDS) | set(TRACK_AU_IDS)\n"
    "                       | set(TRACK_CS_IDS))  # v53 AA0: CS m15 bases included (harmless: FX m15 uses direct m15 stores)\n",

    '_TRACK_CS_IDS_SET = set(TRACK_CS_IDS)\n'
    '\n'
    '# =========================================================================\n'
    '# v54.1 ZC2 BIND BE1+DA (owner word BIND ALL SURVIVORS, v54.1 PHASE 3X-FULL\n'
    '# message 2026-12-25 ZC2 verbatim; R167): the 3 v53.2 BE1 staged survivors\n'
    '# (round-3 N=1024, prereg sha16 7299a1db3f1afdb8, spec sha16 a29a8c8393da89fa)\n'
    '# and the 17 round-4 MASSIVE MINING survivors (N=5120, prereg sha16\n'
    '# c8a0dd78d4b602b2 committed 5abf5bc BEFORE run R13; spec sha16 916126ff5dba4900;\n'
    '# E-series module sha16 3b4d889ea0322884) activate as FORWARD-ACCRUAL-ONLY\n'
    '# Tracks BE1 and DA. Promotion STILL requires the frozen forward gates\n'
    '# R142/R145 on LIVE counters; SPA registered SERIES-PENDING per R158; no\n'
    '# backtest promotion; counters monotonic (idempotent recompute); never_summed\n'
    '# intact; kill-switch/halt-guard armed; rc=7 LOCKED. UNBOUND (lesson-26\n'
    '# mechanical bind): TRACK_BE1_FORWARD_START_UTC / TRACK_DA_FORWARD_START_UTC\n'
    '# = None until the first post-patch cycle is observed verbatim in device\n'
    '# executor.log (composition 358, be1_bound=UNBOUND, da_bound=UNBOUND), then\n'
    '# pinned by the bind commit; trades counted ONLY from that instant (R114);\n'
    '# never retroactive. Keeps reuse the Track AS feature cache (identical series\n'
    '# needs); unknown tag/k => fam_cond None => entry DROPPED (fail-closed).\n'
    '# Cells on symbols without live stores accrue zero fail-closed (disclosed).\n'
    '# R167 target >=50 survivors NOT MET: 17 (honest, verbatim disclosed).\n'
    '# =========================================================================\n'
    '_TRACK_BE1_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackbe1_cells_v53_2.json"\n'
    '_TRACK_BE1_SPEC = json.loads(_TRACK_BE1_SPEC_PATH.read_text())\n'
    'assert _hashlib.sha256(_TRACK_BE1_SPEC_PATH.read_bytes()).hexdigest()[:16] == "a29a8c8393da89fa", "Track BE1 spec sha16 drift (fail-closed)"\n'
    'TRACK_BE1_IDS = [c["id"] for c in _TRACK_BE1_SPEC["cells"]]\n'
    'TRACK_BE1_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}\n'
    '                        for c in _TRACK_BE1_SPEC["cells"]}\n'
    'TRACK_BE1_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle observed verbatim (lesson-26)\n'
    'TRACK_BE1_FWD_START = (calendar.timegm(time.strptime(TRACK_BE1_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))\n'
    '                       if TRACK_BE1_FORWARD_START_UTC else None)\n'
    '_TRACK_BE1_IDS_SET = set(TRACK_BE1_IDS)\n'
    '\n'
    '_TRACK_DA_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackda_cells_v54.json"\n'
    '_TRACK_DA_SPEC = json.loads(_TRACK_DA_SPEC_PATH.read_text())\n'
    'assert _hashlib.sha256(_TRACK_DA_SPEC_PATH.read_bytes()).hexdigest()[:16] == "916126ff5dba4900", "Track DA spec sha16 drift (fail-closed)"\n'
    'TRACK_DA_IDS = [c["id"] for c in _TRACK_DA_SPEC["cells"]]\n'
    'TRACK_DA_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}\n'
    '                       for c in _TRACK_DA_SPEC["cells"]}\n'
    'TRACK_DA_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle observed verbatim (lesson-26)\n'
    'TRACK_DA_FWD_START = (calendar.timegm(time.strptime(TRACK_DA_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))\n'
    '                      if TRACK_DA_FORWARD_START_UTC else None)\n'
    '_TRACK_DA_IDS_SET = set(TRACK_DA_IDS)\n'
    '\n'
    '_V52_DERIVE_M15_IDS = (set(TRACK_AS_IDS) | set(TRACK_AT_IDS) | set(TRACK_AU_IDS)\n'
    '                       | set(TRACK_CS_IDS) | set(TRACK_BE1_IDS) | set(TRACK_DA_IDS))  # v54.1 ZC2: BE1/DA m15 bases included (harmless: FX m15 uses direct m15 stores)\n')

# ---------------------------------------------------------- B2 keeps + scenarios (before _track_ad_scenarios)
rep("def _track_ad_scenarios() -> list[dict]:",

    'def _track_be1_keep(cell: dict, sym: str, ts: int, side: int):\n'
    '    """v54.1 ZC2 FROZEN entry-side filter: v51_families_q.fam_cond — the\n'
    '    IDENTICAL implementation the BE1 round-3 miner ran (parity by\n'
    '    construction; shared module). Reuses the Track AS feature cache\n'
    '    (identical series needs). None = feature unavailable -> entry DROPPED\n'
    '    (fail-closed, disclosed)."""\n'
    '    h1, h4, d1, xau, xag, xau_d1, xag_d1 = _track_as_feature(sym)\n'
    '    return ffq.fam_cond(cell["tag"], cell["k"], ts, side, h1, h4, d1,\n'
    '                        xau, xag, xau_d1, xag_d1)\n'
    '\n'
    '\n'
    'def _track_be1_scenarios() -> list[dict]:\n'
    '    """v54.1 ZC2 BIND BE1: registry base scenario copied VERBATIM with ONLY\n'
    '    the id changed (CS precedent). Missing base = cell SKIPPED and logged\n'
    '    verbatim (no fabrication)."""\n'
    '    reg = {s["id"]: s for s in vb.load_registry()}\n'
    '    out = []\n'
    '    for cid in TRACK_BE1_IDS:\n'
    '        cell = TRACK_BE1_CELL_BY_ID[cid]\n'
    '        base = reg.get(cell["sid"])\n'
    '        if base is None:\n'
    '            log("TRACK BE1 base %s MISSING from registry - cell %s skipped (verbatim)"\n'
    '                % (cell["sid"], cid))\n'
    '            continue\n'
    '        scen = dict(base)\n'
    '        scen["id"] = cid\n'
    '        out.append(scen)\n'
    '    return out\n'
    '\n'
    '\n'
    'def _track_da_keep(cell: dict, sym: str, ts: int, side: int):\n'
    '    """v54.1 ZC2 FROZEN entry-side filter: v54_families_e.fam_cond (E-series\n'
    '    EA..EP) — the IDENTICAL implementation the round-4 MASSIVE MINING miner\n'
    '    ran (parity by construction; module sha16 3b4d889ea0322884 asserted at\n'
    '    spec load). Reuses the Track AS feature cache (identical series needs).\n'
    '    None = feature unavailable -> entry DROPPED (fail-closed, disclosed)."""\n'
    '    h1, h4, d1, xau, xag, xau_d1, xag_d1 = _track_as_feature(sym)\n'
    '    return fe54.fam_cond(cell["tag"], cell["k"], ts, side, h1, h4, d1,\n'
    '                         xau, xag, xau_d1, xag_d1)\n'
    '\n'
    '\n'
    'def _track_da_scenarios() -> list[dict]:\n'
    '    """v54.1 ZC2 BIND DA: registry base scenario copied VERBATIM with ONLY\n'
    '    the id changed (CS precedent). Missing base = cell SKIPPED and logged\n'
    '    verbatim (no fabrication)."""\n'
    '    reg = {s["id"]: s for s in vb.load_registry()}\n'
    '    out = []\n'
    '    for cid in TRACK_DA_IDS:\n'
    '        cell = TRACK_DA_CELL_BY_ID[cid]\n'
    '        base = reg.get(cell["sid"])\n'
    '        if base is None:\n'
    '            log("TRACK DA base %s MISSING from registry - cell %s skipped (verbatim)"\n'
    '                % (cell["sid"], cid))\n'
    '            continue\n'
    '        scen = dict(base)\n'
    '        scen["id"] = cid\n'
    '        out.append(scen)\n'
    '    return out\n'
    '\n'
    '\n'
    'def _track_ad_scenarios() -> list[dict]:')

# ---------------------------------------------------------- B3 meta dict init
rep('                       "track_u2": [], "track_c": [], "track_aa": [], "track_ab": [], "track_ac": [], "track_ad": [], "track_aj": [], "track_ak": [], "track_ao": [], "track_aq": [], "track_as": [], "track_at": [], "track_au": [], "track_cs": []}',
    '                       "track_u2": [], "track_c": [], "track_aa": [], "track_ab": [], "track_ac": [], "track_ad": [], "track_aj": [], "track_ak": [], "track_ao": [], "track_aq": [], "track_as": [], "track_at": [], "track_au": [], "track_cs": [], "track_be1": [], "track_da": []}')

# ---------------------------------------------------------- B4 select_scenarios appends
rep('    for scen_cs in _track_cs_scenarios():  # v53 AA0 BIND CS (own forward_start; own counters)\n'
    '        if scen_cs["id"] not in seen:\n'
    '            scens.append(scen_cs); meta["track_cs"].append(scen_cs["id"]); seen.add(scen_cs["id"])\n',

    '    for scen_cs in _track_cs_scenarios():  # v53 AA0 BIND CS (own forward_start; own counters)\n'
    '        if scen_cs["id"] not in seen:\n'
    '            scens.append(scen_cs); meta["track_cs"].append(scen_cs["id"]); seen.add(scen_cs["id"])\n'
    '    for scen_be1 in _track_be1_scenarios():  # v54.1 ZC2 BIND BE1 (own forward_start; own counters)\n'
    '        if scen_be1["id"] not in seen:\n'
    '            scens.append(scen_be1); meta["track_be1"].append(scen_be1["id"]); seen.add(scen_be1["id"])\n'
    '    for scen_da in _track_da_scenarios():  # v54.1 ZC2 BIND DA (own forward_start; own counters)\n'
    '        if scen_da["id"] not in seen:\n'
    '            scens.append(scen_da); meta["track_da"].append(scen_da["id"]); seen.add(scen_da["id"])\n')

# ---------------------------------------------------------- B5 cycle-loop blocks (before CS block)
rep('        cs_bound_row = None\n'
    '        if scen["id"] in _TRACK_CS_IDS_SET:  # v53 AA0: bound Track CS to OWN forward_start\n',

    '        be1_bound_row = None\n'
    '        if scen["id"] in _TRACK_BE1_IDS_SET:  # v54.1 ZC2: bound Track BE1 to OWN forward_start\n'
    '            if TRACK_BE1_FWD_START is None:\n'
    '                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)\n'
    '                be1_bound_row = False\n'
    '            else:\n'
    '                trades = [t for t in trades if t[0] >= TRACK_BE1_FWD_START]\n'
    '                be1_bound_row = True\n'
    '            be1_raw_fwd = len(trades)\n'
    '            cell_be1 = TRACK_BE1_CELL_BY_ID[scen["id"]]\n'
    '            kept = []\n'
    '            for t in trades:\n'
    '                v = _track_be1_keep(cell_be1, scen["symbol"], t[0],\n'
    '                                    1 if t[1] == 1 else -1)\n'
    '                if bool(v) is True:\n'
    '                    kept.append(t)\n'
    '            trades = kept\n'
    '            be1_fwd_trades = len(trades)\n'
    '            track_be1_fwd[scen["id"]] = be1_fwd_trades\n'
    '        da_bound_row = None\n'
    '        if scen["id"] in _TRACK_DA_IDS_SET:  # v54.1 ZC2: bound Track DA to OWN forward_start\n'
    '            if TRACK_DA_FWD_START is None:\n'
    '                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)\n'
    '                da_bound_row = False\n'
    '            else:\n'
    '                trades = [t for t in trades if t[0] >= TRACK_DA_FWD_START]\n'
    '                da_bound_row = True\n'
    '            da_raw_fwd = len(trades)\n'
    '            cell_da = TRACK_DA_CELL_BY_ID[scen["id"]]\n'
    '            kept = []\n'
    '            for t in trades:\n'
    '                v = _track_da_keep(cell_da, scen["symbol"], t[0],\n'
    '                                   1 if t[1] == 1 else -1)\n'
    '                if bool(v) is True:\n'
    '                    kept.append(t)\n'
    '            trades = kept\n'
    '            da_fwd_trades = len(trades)\n'
    '            track_da_fwd[scen["id"]] = da_fwd_trades\n'
    '        cs_bound_row = None\n'
    '        if scen["id"] in _TRACK_CS_IDS_SET:  # v53 AA0: bound Track CS to OWN forward_start\n')

# ---------------------------------------------------------- B6 fwd dicts init
rep('    track_cs_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track CS ledger, v53 AA0)\n',
    '    track_cs_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track CS ledger, v53 AA0)\n'
    '    track_be1_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track BE1 ledger, v54.1 ZC2)\n'
    '    track_da_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track DA ledger, v54.1 ZC2)\n')

# ---------------------------------------------------------- B7 pools dict
rep('             "track_au": [], "track_cs": [], "track_t": [], "track_t2": [],\n',
    '             "track_au": [], "track_cs": [], "track_be1": [], "track_da": [], "track_t": [], "track_t2": [],\n')

# ---------------------------------------------------------- B8 attribution chain
rep('                     "track_cs" if scen["id"] in TRACK_CS_IDS else "track_c")',
    '                     "track_cs" if scen["id"] in TRACK_CS_IDS else\n'
    '                     "track_be1" if scen["id"] in TRACK_BE1_IDS else\n'
    '                     "track_da" if scen["id"] in TRACK_DA_IDS else "track_c")')

# ---------------------------------------------------------- B9 m-fields (after CS m-field block)
rep('        if scen["id"] in TRACK_CS_IDS:\n'
    '            m["track_cs_bound"] = cs_bound_row\n'
    '            if TRACK_CS_FWD_START is not None:\n'
    '                m["track_cs_forward_start_utc"] = TRACK_CS_FORWARD_START_UTC\n'
    '                m["trades_forward_since_bind"] = cs_fwd_trades\n'
    '                m["trades_forward_raw_pre_filter"] = cs_raw_fwd\n',

    '        if scen["id"] in TRACK_CS_IDS:\n'
    '            m["track_cs_bound"] = cs_bound_row\n'
    '            if TRACK_CS_FWD_START is not None:\n'
    '                m["track_cs_forward_start_utc"] = TRACK_CS_FORWARD_START_UTC\n'
    '                m["trades_forward_since_bind"] = cs_fwd_trades\n'
    '                m["trades_forward_raw_pre_filter"] = cs_raw_fwd\n'
    '        if scen["id"] in TRACK_BE1_IDS:\n'
    '            m["track_be1_bound"] = be1_bound_row\n'
    '            if TRACK_BE1_FWD_START is not None:\n'
    '                m["track_be1_forward_start_utc"] = TRACK_BE1_FORWARD_START_UTC\n'
    '                m["trades_forward_since_bind"] = be1_fwd_trades\n'
    '                m["trades_forward_raw_pre_filter"] = be1_raw_fwd\n'
    '        if scen["id"] in TRACK_DA_IDS:\n'
    '            m["track_da_bound"] = da_bound_row\n'
    '            if TRACK_DA_FWD_START is not None:\n'
    '                m["track_da_forward_start_utc"] = TRACK_DA_FORWARD_START_UTC\n'
    '                m["trades_forward_since_bind"] = da_fwd_trades\n'
    '                m["trades_forward_raw_pre_filter"] = da_raw_fwd\n')

# ---------------------------------------------------------- B10 counters (after CS note block end)
rep('                            "R142/R145; FX/metals/indices cells fail-closed zero-accrual until the 2026 store "\n'
    '                            "gap is repaired (owner word AUTHORIZE DATA BACKFILL v53, R161); never summed "\n'
    '                            "with historical 8,125,655")\n',

    '                            "R142/R145; FX/metals/indices cells fail-closed zero-accrual until the 2026 store "\n'
    '                            "gap is repaired (owner word AUTHORIZE DATA BACKFILL v53, R161); never summed "\n'
    '                            "with historical 8,125,655")\n'
    '    out["track_be1_trades_forward"] = int(sum(track_be1_fwd.values()))\n'
    '    out["track_be1_cells_forward"] = dict(track_be1_fwd)\n'
    '    out["track_be1_note"] = ("Track BE1 cells (v54.1 ZC2 BIND ALL SURVIVORS, owner word, R158 accrual-only): "\n'
    '                             "3 v53.2 BE1 staged BH-FDR survivors of round-3 N=1024 (prereg sha16 "\n'
    '                             "7299a1db3f1afdb8; spec sha16 a29a8c8393da89fa; shared v51_families_q.fam_cond "\n'
    '                             "parity by construction); promotion still forward-gated R142/R145; never "\n'
    '                             "summed with historical 8,125,655")\n'
    '    out["track_da_trades_forward"] = int(sum(track_da_fwd.values()))\n'
    '    out["track_da_cells_forward"] = dict(track_da_fwd)\n'
    '    out["track_da_note"] = ("Track DA cells (v54.1 ZC2 BIND ALL SURVIVORS, owner word, R158 accrual-only): "\n'
    '                            "17 BH-FDR survivors of round-4 MASSIVE MINING N=5120 (prereg sha16 "\n'
    '                            "c8a0dd78d4b602b2 commit 5abf5bc BEFORE run R13; spec sha16 916126ff5dba4900; "\n'
    '                            "v54_families_e.fam_cond E-series parity by construction; R167 target >=50 "\n'
    '                            "survivors NOT MET: 17 honest); promotion still forward-gated R142/R145; "\n'
    '                            "cells on symbols without live stores fail-closed zero-accrual; never summed "\n'
    '                            "with historical 8,125,655")\n')

# ---------------------------------------------------------- B11 log line (composition + binds + args)
rep('AU %d / CS %d / T %d / T2 %d / U2 %d / C %d), "',
    'AU %d / CS %d / BE1 %d / DA %d / T %d / T2 %d / U2 %d / C %d), "')
rep('as_bound=%s, at_bound=%s, au_bound=%s, cs_bound=%s, t_bound=%s, t2_bound=%s, u2_bound=%s"',
    'as_bound=%s, at_bound=%s, au_bound=%s, cs_bound=%s, be1_bound=%s, da_bound=%s, t_bound=%s, t2_bound=%s, u2_bound=%s"')
rep('           len(meta.get("track_as", [])), len(meta.get("track_at", [])), len(meta.get("track_au", [])),\n'
    '           len(meta.get("track_cs", [])),\n',
    '           len(meta.get("track_as", [])), len(meta.get("track_at", [])), len(meta.get("track_au", [])),\n'
    '           len(meta.get("track_cs", [])),\n'
    '           len(meta.get("track_be1", [])), len(meta.get("track_da", [])),\n')
rep('           TRACK_CS_FORWARD_START_UTC or "UNBOUND",\n',
    '           TRACK_CS_FORWARD_START_UTC or "UNBOUND",\n'
    '           TRACK_BE1_FORWARD_START_UTC or "UNBOUND",\n'
    '           TRACK_DA_FORWARD_START_UTC or "UNBOUND",\n')

# ---------------------------------------------------------------- write + compile (R159)
tmp = P.with_suffix(".py.tmp_v54zc2")
tmp.write_text(src)
tmp.replace(P)  # atomic swap: no partial-file window for the 60s cycle spawner
print("BIND_BE1_DA_PATCH_APPLIED (%d -> %d bytes)" % (len(orig), len(src)))
py_compile.compile(str(P), doraise=True)
print("PY_COMPILE_OK")

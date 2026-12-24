#!/usr/bin/env python3
"""v54.1 ZD2 BIND DB (R167 'bind immediately'; standing owner word BIND ALL
SURVIVORS; AA0 pattern EXACT). Activates Track DB: the 20 round-5 MASSIVE
MINING BH-FDR survivors (spec trackdb_cells_v54.json sha16 74a6778cf436ab8f;
L-series keeps via v54_families_l sha16 66b3dce6d02102e6) as
FORWARD-ACCRUAL-ONLY. Fail-closed anchors; backup -> patch -> py_compile;
UNBOUND lesson-26 then pin by second deploy."""
import pathlib
import py_compile
import shutil
import sys
import time

TARGET = sys.argv[1] if len(sys.argv) > 1 else "/root/ats/scripts/v14_executor.py"
P = pathlib.Path(TARGET)
src = P.read_text()
orig = src

bak = P.parent / ("v14_executor.py.pre_v54db_" + time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()))
shutil.copy2(P, bak)
print("BACKUP:", bak.name)


def rep(old, new, count=1):
    global src
    n = src.count(old)
    if n != count:
        print("FAIL-CLOSED anchor (%d occurrences, expected %d): %s" % (n, count, old[:110]))
        sys.exit(3)
    src = src.replace(old, new, count)


# D0 import
rep("import v54_families_e as fe54  # noqa: E402 (v54.1 ZC2: DA E-series predicates, sha16 3b4d889ea0322884)\n",
    "import v54_families_e as fe54  # noqa: E402 (v54.1 ZC2: DA E-series predicates, sha16 3b4d889ea0322884)\n"
    "import v54_families_l as fl54  # noqa: E402 (v54.1 ZD2: DB L-series predicates, sha16 66b3dce6d02102e6)\n")

# D1 spec block (after DA block, before derive set)
rep('_TRACK_DA_IDS_SET = set(TRACK_DA_IDS)\n'
    '\n'
    '_V52_DERIVE_M15_IDS = (set(TRACK_AS_IDS) | set(TRACK_AT_IDS) | set(TRACK_AU_IDS)\n'
    '                       | set(TRACK_CS_IDS) | set(TRACK_BE1_IDS) | set(TRACK_DA_IDS))  # v54.1 ZC2: BE1/DA m15 bases included (harmless: FX m15 uses direct m15 stores)\n',

    '_TRACK_DA_IDS_SET = set(TRACK_DA_IDS)\n'
    '\n'
    '# =========================================================================\n'
    '# v54.1 ZD2 BIND DB (owner words MASSIVE MINING N=5000+ + BIND ALL SURVIVORS\n'
    '# standing; R167 bind immediately): the 20 round-5 BH-FDR survivors (N=5504,\n'
    '# prereg sha16 86d46332f4ee452c w/ amendments 1+2 disclosed BEFORE run; spec\n'
    '# sha16 74a6778cf436ab8f; L-series module sha16 66b3dce6d02102e6) activate as\n'
    '# FORWARD-ACCRUAL-ONLY Track DB. Promotion STILL requires the frozen forward\n'
    '# gates R142/R145 on LIVE counters; SPA registered SERIES-PENDING per R158;\n'
    '# no backtest promotion; counters monotonic; never_summed intact; kill armed;\n'
    '# rc=7 LOCKED. UNBOUND (lesson-26): TRACK_DB_FORWARD_START_UTC=None until the\n'
    '# first post-patch cycle is observed verbatim in executor.log (composition\n'
    '# 378, db_bound=UNBOUND), then pinned by the bind commit; trades counted ONLY\n'
    '# from that instant (R114); never retroactive. R167 target >=50 survivors NOT\n'
    '# MET: round-4 17 + round-5 20 = 37 cumulative (honest, verbatim disclosed).\n'
    '# =========================================================================\n'
    '_TRACK_DB_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackdb_cells_v54.json"\n'
    '_TRACK_DB_SPEC = json.loads(_TRACK_DB_SPEC_PATH.read_text())\n'
    'assert _hashlib.sha256(_TRACK_DB_SPEC_PATH.read_bytes()).hexdigest()[:16] == "74a6778cf436ab8f", "Track DB spec sha16 drift (fail-closed)"\n'
    'TRACK_DB_IDS = [c["id"] for c in _TRACK_DB_SPEC["cells"]]\n'
    'TRACK_DB_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}\n'
    '                       for c in _TRACK_DB_SPEC["cells"]}\n'
    'TRACK_DB_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle observed verbatim (lesson-26)\n'
    'TRACK_DB_FWD_START = (calendar.timegm(time.strptime(TRACK_DB_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))\n'
    '                      if TRACK_DB_FORWARD_START_UTC else None)\n'
    '_TRACK_DB_IDS_SET = set(TRACK_DB_IDS)\n'
    '\n'
    '_V52_DERIVE_M15_IDS = (set(TRACK_AS_IDS) | set(TRACK_AT_IDS) | set(TRACK_AU_IDS)\n'
    '                       | set(TRACK_CS_IDS) | set(TRACK_BE1_IDS) | set(TRACK_DA_IDS)\n'
    '                       | set(TRACK_DB_IDS))  # v54.1 ZD2: DB m15 bases included (harmless: FX m15 uses direct m15 stores)\n')

# D2 keep + scenarios (before _track_ad_scenarios)
rep("def _track_ad_scenarios() -> list[dict]:",

    'def _track_db_keep(cell: dict, sym: str, ts: int, side: int):\n'
    '    """v54.1 ZD2 FROZEN entry-side filter: v54_families_l.fam_cond (L-series\n'
    '    LA..LP) — the IDENTICAL implementation the round-5 MASSIVE MINING miner\n'
    '    ran (parity by construction; module sha16 66b3dce6d02102e6 asserted at\n'
    '    spec load). Reuses the Track AS feature cache (identical series needs).\n'
    '    None = feature unavailable -> entry DROPPED (fail-closed, disclosed)."""\n'
    '    h1, h4, d1, xau, xag, xau_d1, xag_d1 = _track_as_feature(sym)\n'
    '    return fl54.fam_cond(cell["tag"], cell["k"], ts, side, h1, h4, d1,\n'
    '                         xau, xag, xau_d1, xag_d1)\n'
    '\n'
    '\n'
    'def _track_db_scenarios() -> list[dict]:\n'
    '    """v54.1 ZD2 BIND DB: registry base scenario copied VERBATIM with ONLY\n'
    '    the id changed (CS/DA precedent). Missing base = cell SKIPPED and logged\n'
    '    verbatim (no fabrication)."""\n'
    '    reg = {s["id"]: s for s in vb.load_registry()}\n'
    '    out = []\n'
    '    for cid in TRACK_DB_IDS:\n'
    '        cell = TRACK_DB_CELL_BY_ID[cid]\n'
    '        base = reg.get(cell["sid"])\n'
    '        if base is None:\n'
    '            log("TRACK DB base %s MISSING from registry - cell %s skipped (verbatim)"\n'
    '                % (cell["sid"], cid))\n'
    '            continue\n'
    '        scen = dict(base)\n'
    '        scen["id"] = cid\n'
    '        out.append(scen)\n'
    '    return out\n'
    '\n'
    '\n'
    'def _track_ad_scenarios() -> list[dict]:')

# D3 meta dict init
rep('"track_au": [], "track_cs": [], "track_be1": [], "track_da": []}',
    '"track_au": [], "track_cs": [], "track_be1": [], "track_da": [], "track_db": []}')

# D4 select_scenarios append
rep('    for scen_da in _track_da_scenarios():  # v54.1 ZC2 BIND DA (own forward_start; own counters)\n'
    '        if scen_da["id"] not in seen:\n'
    '            scens.append(scen_da); meta["track_da"].append(scen_da["id"]); seen.add(scen_da["id"])\n',

    '    for scen_da in _track_da_scenarios():  # v54.1 ZC2 BIND DA (own forward_start; own counters)\n'
    '        if scen_da["id"] not in seen:\n'
    '            scens.append(scen_da); meta["track_da"].append(scen_da["id"]); seen.add(scen_da["id"])\n'
    '    for scen_db in _track_db_scenarios():  # v54.1 ZD2 BIND DB (own forward_start; own counters)\n'
    '        if scen_db["id"] not in seen:\n'
    '            scens.append(scen_db); meta["track_db"].append(scen_db["id"]); seen.add(scen_db["id"])\n')

# D5 cycle-loop block (before DA block)
rep('        da_bound_row = None\n'
    '        if scen["id"] in _TRACK_DA_IDS_SET:  # v54.1 ZC2: bound Track DA to OWN forward_start\n',

    '        db_bound_row = None\n'
    '        if scen["id"] in _TRACK_DB_IDS_SET:  # v54.1 ZD2: bound Track DB to OWN forward_start\n'
    '            if TRACK_DB_FWD_START is None:\n'
    '                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)\n'
    '                db_bound_row = False\n'
    '            else:\n'
    '                trades = [t for t in trades if t[0] >= TRACK_DB_FWD_START]\n'
    '                db_bound_row = True\n'
    '            db_raw_fwd = len(trades)\n'
    '            cell_db = TRACK_DB_CELL_BY_ID[scen["id"]]\n'
    '            kept = []\n'
    '            for t in trades:\n'
    '                v = _track_db_keep(cell_db, scen["symbol"], t[0],\n'
    '                                   1 if t[1] == 1 else -1)\n'
    '                if bool(v) is True:\n'
    '                    kept.append(t)\n'
    '            trades = kept\n'
    '            db_fwd_trades = len(trades)\n'
    '            track_db_fwd[scen["id"]] = db_fwd_trades\n'
    '        da_bound_row = None\n'
    '        if scen["id"] in _TRACK_DA_IDS_SET:  # v54.1 ZC2: bound Track DA to OWN forward_start\n')

# D6 fwd dicts init
rep('    track_da_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track DA ledger, v54.1 ZC2)\n',
    '    track_da_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track DA ledger, v54.1 ZC2)\n'
    '    track_db_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track DB ledger, v54.1 ZD2)\n')

# D7 pools dict
rep('             "track_au": [], "track_cs": [], "track_be1": [], "track_da": [], "track_t": [], "track_t2": [],\n',
    '             "track_au": [], "track_cs": [], "track_be1": [], "track_da": [], "track_db": [], "track_t": [], "track_t2": [],\n')

# D8 attribution chain
rep('                     "track_da" if scen["id"] in TRACK_DA_IDS else "track_c")',
    '                     "track_da" if scen["id"] in TRACK_DA_IDS else\n'
    '                     "track_db" if scen["id"] in TRACK_DB_IDS else "track_c")')

# D9 m-fields (after DA m-field block)
rep('        if scen["id"] in TRACK_DA_IDS:\n'
    '            m["track_da_bound"] = da_bound_row\n'
    '            if TRACK_DA_FWD_START is not None:\n'
    '                m["track_da_forward_start_utc"] = TRACK_DA_FORWARD_START_UTC\n'
    '                m["trades_forward_since_bind"] = da_fwd_trades\n'
    '                m["trades_forward_raw_pre_filter"] = da_raw_fwd\n',

    '        if scen["id"] in TRACK_DA_IDS:\n'
    '            m["track_da_bound"] = da_bound_row\n'
    '            if TRACK_DA_FWD_START is not None:\n'
    '                m["track_da_forward_start_utc"] = TRACK_DA_FORWARD_START_UTC\n'
    '                m["trades_forward_since_bind"] = da_fwd_trades\n'
    '                m["trades_forward_raw_pre_filter"] = da_raw_fwd\n'
    '        if scen["id"] in TRACK_DB_IDS:\n'
    '            m["track_db_bound"] = db_bound_row\n'
    '            if TRACK_DB_FWD_START is not None:\n'
    '                m["track_db_forward_start_utc"] = TRACK_DB_FORWARD_START_UTC\n'
    '                m["trades_forward_since_bind"] = db_fwd_trades\n'
    '                m["trades_forward_raw_pre_filter"] = db_raw_fwd\n')

# D10 counters (after DA note block end)
rep('                            "cells on symbols without live stores fail-closed zero-accrual; never summed "\n'
    '                            "with historical 8,125,655")\n',

    '                            "cells on symbols without live stores fail-closed zero-accrual; never summed "\n'
    '                            "with historical 8,125,655")\n'
    '    out["track_db_trades_forward"] = int(sum(track_db_fwd.values()))\n'
    '    out["track_db_cells_forward"] = dict(track_db_fwd)\n'
    '    out["track_db_note"] = ("Track DB cells (v54.1 ZD2 BIND, R167 bind immediately + standing owner word "\n'
    '                            "BIND ALL SURVIVORS, R158 accrual-only): 20 BH-FDR survivors of round-5 MASSIVE "\n'
    '                            "MINING N=5504 (prereg sha16 86d46332f4ee452c w/ amendments 1+2 BEFORE run; spec "\n'
    '                            "sha16 74a6778cf436ab8f; v54_families_l.fam_cond L-series parity by construction; "\n'
    '                            "R167 target >=50 NOT MET: 37 cumulative honest); promotion still forward-gated "\n'
    '                            "R142/R145; cells on symbols without live stores fail-closed zero-accrual; never "\n'
    '                            "summed with historical 8,125,655")\n')

# D11 log line
rep('AU %d / CS %d / BE1 %d / DA %d / T %d / T2 %d / U2 %d / C %d), "',
    'AU %d / CS %d / BE1 %d / DA %d / DB %d / T %d / T2 %d / U2 %d / C %d), "')
rep('as_bound=%s, at_bound=%s, au_bound=%s, cs_bound=%s, be1_bound=%s, da_bound=%s, t_bound=%s, t2_bound=%s, u2_bound=%s"',
    'as_bound=%s, at_bound=%s, au_bound=%s, cs_bound=%s, be1_bound=%s, da_bound=%s, db_bound=%s, t_bound=%s, t2_bound=%s, u2_bound=%s"')
rep('           len(meta.get("track_be1", [])), len(meta.get("track_da", [])),\n',
    '           len(meta.get("track_be1", [])), len(meta.get("track_da", [])),\n'
    '           len(meta.get("track_db", [])),\n')
rep('           TRACK_DA_FORWARD_START_UTC or "UNBOUND",\n',
    '           TRACK_DA_FORWARD_START_UTC or "UNBOUND",\n'
    '           TRACK_DB_FORWARD_START_UTC or "UNBOUND",\n')

# write + compile
tmp = P.with_suffix(".py.tmp_v54db")
tmp.write_text(src)
tmp.replace(P)
print("BIND_DB_PATCH_APPLIED (%d -> %d bytes)" % (len(orig), len(src)))
py_compile.compile(str(P), doraise=True)
print("PY_COMPILE_OK")

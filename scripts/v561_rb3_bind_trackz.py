#!/usr/bin/env python3
"""PHASE 6C-FULL (v56.1) — RB3 BIND 10 FORWARD-ONLY: activate Track TZ (the
10 v54.3 TE1 Z-series BH-FDR survivors, staged trackz_cells_v543.json) AND
retire the 8 I-54.6-voided Track DA cells (RB1 re-qualification, R221).

Pattern = v54.1 ZC2 bind (AA0 exact): fail-closed anchors (abort WITHOUT
writing on any mismatch), backup -> patch -> py_compile. Track Z namespace was
ALREADY TAKEN by the v40-era GS2 cells (TRACKZ-001/002-GS2), so the new track
is Track TZ (track_tz; TE1-Z) — collision disclosed. Composition: 379 - 8 (DA
voids) + 10 (TZ) = 381. UNBOUND (lesson-26): TRACK_TZ_FORWARD_START_UTC=None
until the first post-patch cycle is observed verbatim in device executor.log,
then pinned by the bind commit; trades counted ONLY from that instant (R114).
rc=7 LOCKED; promotion forward-gated R142/R145; never_summed intact.
"""
import pathlib
import py_compile
import shutil
import sys
import time

TARGET = sys.argv[1] if len(sys.argv) > 1 else \
    "/home/z/my-project/repo-work/Auto_Trade_Skill/scripts/v14_executor.py"
P = pathlib.Path(TARGET)
src = P.read_text()

bak = P.parent / ("v14_executor.py.pre_v561rb3_" +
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
rep("import v54_families_l as fl54  # noqa: E402 (v54.1 ZD2: DB L-series predicates, sha16 66b3dce6d02102e6)\n",
    "import v54_families_l as fl54  # noqa: E402 (v54.1 ZD2: DB L-series predicates, sha16 66b3dce6d02102e6)\n"
    "import v543_families_z as fz543  # noqa: E402 (v56.1 RB3: TZ Z-series predicates, sha16 eabb3db61a62c224; completed-bar d1 semantics)\n"
    "import v561_families_e_completed as fec  # noqa: E402 (v56.1 RB4: DA keep switches to the RB0 corrected copy — re-qualification semantics; predicates identical except completed-bar d1)\n")

# ---------------------------------------------------------- A1 spec block + DA void list
rep("_TRACK_DB_IDS_SET = set(TRACK_DB_IDS)\n",
    "_TRACK_DB_IDS_SET = set(TRACK_DB_IDS)\n"
    "\n"
    "# =========================================================================\n"
    "# v56.1 RB3 BIND TZ (owner word BIND 10 honest forward-only; R221/R142/R158):\n"
    "# the 10 v54.3 TE1 Z-series BH-FDR survivors (N=5120 = 80 NEW zero-overlap\n"
    "# bases x 16 ZA..ZP tags x 4ks; prereg v2 sha16 f2e6a11951cc48cb frozen\n"
    "# BEFORE run; predicates v543_families_z sha16 eabb3db61a62c224 with the\n"
    "# CORRECTED completed-bar d1 semantics — mined post-I-54.6-fix, so NO\n"
    "# re-qualification needed (RB2 deterministic re-run 2026-12-28 reproduced\n"
    "# the identical 10 survivors; staging spec sha16 77a25d0aa0a1e7a5).\n"
    "# FORWARD-ACCRUAL-ONLY shadow (rc=7, no orders; demo/live owner-gated).\n"
    "# Namespace NOTE: 'track_z' was ALREADY TAKEN by the v40-era GS2 cells\n"
    "# (TRACKZ-001/002-GS2-XAUUSD/XAGUSD), so this track binds as TRACK TZ\n"
    "# (track_tz). UNBOUND (lesson-26): TRACK_TZ_FORWARD_START_UTC = None until\n"
    "# the first post-patch cycle is observed verbatim in device executor.log\n"
    "# (composition 381, tz_bound=UNBOUND), then pinned by the bind commit;\n"
    "# trades counted ONLY from that instant (R114); never retroactive.\n"
    "# Keeps reuse the Track AS feature cache (identical series needs); unknown\n"
    "# tag/k => fam_cond None => entry DROPPED (fail-closed).\n"
    "# =========================================================================\n"
    "_TRACK_TZ_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / \"data\" / \"preregistration\" / \"trackz_cells_v543.json\"\n"
    "_TRACK_TZ_SPEC = json.loads(_TRACK_TZ_SPEC_PATH.read_text())\n"
    "assert _hashlib.sha256(_TRACK_TZ_SPEC_PATH.read_bytes()).hexdigest()[:16] == \"77a25d0aa0a1e7a5\", \"Track TZ spec sha16 drift (fail-closed)\"\n"
    "TRACK_TZ_IDS = [c[\"id\"] for c in _TRACK_TZ_SPEC[\"survivors\"]]\n"
    "TRACK_TZ_CELL_BY_ID = {c[\"id\"]: {\"sid\": c[\"base\"], \"tag\": c[\"tag\"], \"k\": c[\"k\"]}\n"
    "                       for c in _TRACK_TZ_SPEC[\"survivors\"]}\n"
    "TRACK_TZ_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle observed verbatim (lesson-26)\n"
    "TRACK_TZ_FWD_START = (calendar.timegm(time.strptime(TRACK_TZ_FORWARD_START_UTC, \"%Y-%m-%dT%H:%M:%SZ\"))\n"
    "                      if TRACK_TZ_FORWARD_START_UTC else None)\n"
    "_TRACK_TZ_IDS_SET = set(TRACK_TZ_IDS)\n"
    "# v56.1 RB1 E-series re-qualification (R221): 8/17 Track DA cells VOID —\n"
    "# I-54.6 forming-daily-bar lookahead polluted their selection AND their\n"
    "# corrected-bar legs fail the VERBATIM frozen gates (artifact\n"
    "# data/battery/v561_rb01_eseries_requal.json, module pair\n"
    "# v54_families_e 3b4d889ea0322884 vs v561_families_e_completed\n"
    "# 7b48f1d579f9c877). Retire/freeze verbatim; forward accrual counters\n"
    "# unaffected (track_da_trades_forward=0 at void time); 9/17 REQUALIFIED.\n"
    "TRACKDA_VOID_IDS = [\"TRACKDA-001\", \"TRACKDA-003\", \"TRACKDA-004\", \"TRACKDA-005\", \"TRACKDA-007\", \"TRACKDA-010\", \"TRACKDA-011\", \"TRACKDA-016\"]\n"
    "TRACKDA_VOID_UTC = \"2026-12-28T07:57:28Z\"  # v561_rb01 requal run completion\n")

# ---------------------------------------------------------- A2 derive set
rep("                       | set(TRACK_DB_IDS))  # v54.1 ZD2: DB m15 bases included (harmless: FX m15 uses direct m15 stores)\n",
    "                       | set(TRACK_DB_IDS) | set(TRACK_TZ_IDS))  # v54.1 ZD2 + v56.1 RB3: DB/TZ m15 bases included (harmless: FX m15 uses direct m15 stores)\n")

# ---------------------------------------------------------- A3 TZ keep + scenarios (before DA scenarios fn)
rep("def _track_da_scenarios() -> list[dict]:\n",
    "def _track_tz_keep(cell: dict, sym: str, ts: int, side: int):\n"
    "    \"\"\"v56.1 RB3 FROZEN entry-side filter: v543_families_z.fam_cond\n"
    "    (Z-series ZA..ZP) — the IDENTICAL implementation the TE1 v2 miner ran\n"
    "    (parity by construction; module sha16 eabb3db61a62c224 asserted at spec\n"
    "    load; completed-bar d1 semantics). Reuses the Track AS feature cache\n"
    "    (identical series needs). None = feature unavailable -> entry DROPPED\n"
    "    (fail-closed, disclosed).\"\"\"\n"
    "    h1, h4, d1, xau, xag, xau_d1, xag_d1 = _track_as_feature(sym)\n"
    "    return fz543.fam_cond(cell[\"tag\"], cell[\"k\"], ts, side, h1, h4, d1,\n"
    "                          xau, xag, xau_d1, xag_d1)\n"
    "\n"
    "\n"
    "def _track_tz_scenarios() -> list[dict]:\n"
    "    \"\"\"v56.1 RB3 BIND TZ: registry base scenario copied VERBATIM with ONLY\n"
    "    the id changed (CS/DA/DB precedent). Missing base = cell SKIPPED and\n"
    "    logged verbatim (no fabrication).\"\"\"\n"
    "    reg = {s[\"id\"]: s for s in vb.load_registry()}\n"
    "    out = []\n"
    "    for cid in TRACK_TZ_IDS:\n"
    "        cell = TRACK_TZ_CELL_BY_ID[cid]\n"
    "        base = reg.get(cell[\"sid\"])\n"
    "        if base is None:\n"
    "            log(\"TRACK TZ base %s MISSING from registry - cell %s skipped (verbatim)\"\n"
    "                % (cell[\"sid\"], cid))\n"
    "            continue\n"
    "        scen = dict(base)\n"
    "        scen[\"id\"] = cid\n"
    "        out.append(scen)\n"
    "    return out\n"
    "\n"
    "\n"
    "def _track_da_scenarios() -> list[dict]:\n")

# ---------------------------------------------------------- A4 DA scenarios VOID skip
rep("    for cid in TRACK_DA_IDS:\n"
    "        cell = TRACK_DA_CELL_BY_ID[cid]\n"
    "        base = reg.get(cell[\"sid\"])\n",
    "    for cid in TRACK_DA_IDS:\n"
    "        if cid in TRACKDA_VOID_IDS:  # v56.1 RB1: VOID (I-54.6; R221) — retire/freeze\n"
    "            log(\"TRACK DA cell %s VOIDED by v56.1 RB1 re-qualification (I-54.6 forming-d1 lookahead; corrected legs failed frozen gates; R221) - skipped from composition (verbatim)\"\n"
    "                % cid)\n"
    "            continue\n"
    "        cell = TRACK_DA_CELL_BY_ID[cid]\n"
    "        base = reg.get(cell[\"sid\"])\n")

# ---------------------------------------------------------- A4b DA keep -> corrected module (RB4 parity)
rep("    return fe54.fam_cond(cell[\"tag\"], cell[\"k\"], ts, side, h1, h4, d1,\n"
    "                         xau, xag, xau_d1, xag_d1)\n",
    "    # v56.1 RB4 PARITY (R221): the 9 REQUALIFIED DA cells are bound with the\n"
    "    # SAME completed-bar semantics that re-qualified them (fe54 forming-bar\n" 
    "    # replay semantics differ from the re-qualification basis; miner==executor\n"
    "    # requires the corrected module). fe54 itself stays frozen/unused.\n"
    "    return fec.fam_cond(cell[\"tag\"], cell[\"k\"], ts, side, h1, h4, d1,\n"
    "                        xau, xag, xau_d1, xag_d1)\n")

# ---------------------------------------------------------- A5 meta dict init
rep(', "track_cs": [], "track_be1": [], "track_da": [], "track_db": []}',
    ', "track_cs": [], "track_be1": [], "track_da": [], "track_db": [], "track_tz": []}')

# ---------------------------------------------------------- A6 select_scenarios appends
rep("    for scen_db in _track_db_scenarios():  # v54.1 ZD2 BIND DB (own forward_start; own counters)\n"
    "        if scen_db[\"id\"] not in seen:\n"
    "            scens.append(scen_db); meta[\"track_db\"].append(scen_db[\"id\"]); seen.add(scen_db[\"id\"])\n",
    "    for scen_db in _track_db_scenarios():  # v54.1 ZD2 BIND DB (own forward_start; own counters)\n"
    "        if scen_db[\"id\"] not in seen:\n"
    "            scens.append(scen_db); meta[\"track_db\"].append(scen_db[\"id\"]); seen.add(scen_db[\"id\"])\n"
    "    for scen_tz in _track_tz_scenarios():  # v56.1 RB3 BIND TZ (own forward_start; own counters)\n"
    "        if scen_tz[\"id\"] not in seen:\n"
    "            scens.append(scen_tz); meta[\"track_tz\"].append(scen_tz[\"id\"]); seen.add(scen_tz[\"id\"])\n")

# ---------------------------------------------------------- A7 cycle-loop block (after DA, before CS)
rep("            da_fwd_trades = len(trades)\n"
    "            track_da_fwd[scen[\"id\"]] = da_fwd_trades\n"
    "        cs_bound_row = None\n",
    "            da_fwd_trades = len(trades)\n"
    "            track_da_fwd[scen[\"id\"]] = da_fwd_trades\n"
    "        tz_bound_row = None\n"
    "        if scen[\"id\"] in _TRACK_TZ_IDS_SET:  # v56.1 RB3: bound Track TZ to OWN forward_start\n"
    "            if TRACK_TZ_FWD_START is None:\n"
    "                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)\n"
    "                tz_bound_row = False\n"
    "            else:\n"
    "                trades = [t for t in trades if t[0] >= TRACK_TZ_FWD_START]\n"
    "                tz_bound_row = True\n"
    "            tz_raw_fwd = len(trades)\n"
    "            cell_tz = TRACK_TZ_CELL_BY_ID[scen[\"id\"]]\n"
    "            kept = []\n"
    "            for t in trades:\n"
    "                v = _track_tz_keep(cell_tz, scen[\"symbol\"], t[0],\n"
    "                                   1 if t[1] == 1 else -1)\n"
    "                if bool(v) is True:\n"
    "                    kept.append(t)\n"
    "            trades = kept\n"
    "            tz_fwd_trades = len(trades)\n"
    "            track_tz_fwd[scen[\"id\"]] = tz_fwd_trades\n"
    "        cs_bound_row = None\n")

# ---------------------------------------------------------- A8 fwd dicts init
rep("    track_db_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track DB ledger, v54.1 ZD2)\n",
    "    track_db_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track DB ledger, v54.1 ZD2)\n"
    "    track_tz_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track TZ ledger, v56.1 RB3)\n")

# ---------------------------------------------------------- A9 pools dict (kill-switch/halt coverage)
rep('             "track_au": [], "track_cs": [], "track_be1": [], "track_da": [], "track_db": [], "track_t": [], "track_t2": [],\n'
    '             "track_u2": [], "track_c": []}  # track -> (sid, sym, A)\n',
    '             "track_au": [], "track_cs": [], "track_be1": [], "track_da": [], "track_db": [], "track_tz": [], "track_t": [], "track_t2": [],\n'
    '             "track_u2": [], "track_c": []}  # track -> (sid, sym, A)\n')

# ---------------------------------------------------------- A10 attribution chain
rep('                     "track_db" if scen["id"] in TRACK_DB_IDS else "track_c")\n',
    '                     "track_db" if scen["id"] in TRACK_DB_IDS else\n'
    '                     "track_tz" if scen["id"] in TRACK_TZ_IDS else "track_c")\n')

# ---------------------------------------------------------- A11 m-fields
rep('        if scen["id"] in TRACK_DB_IDS:\n'
    '            m["track_db_bound"] = db_bound_row\n'
    '            if TRACK_DB_FWD_START is not None:\n'
    '                m["track_db_forward_start_utc"] = TRACK_DB_FORWARD_START_UTC\n'
    '                m["trades_forward_since_bind"] = db_fwd_trades\n'
    '                m["trades_forward_raw_pre_filter"] = db_raw_fwd\n',
    '        if scen["id"] in TRACK_DB_IDS:\n'
    '            m["track_db_bound"] = db_bound_row\n'
    '            if TRACK_DB_FWD_START is not None:\n'
    '                m["track_db_forward_start_utc"] = TRACK_DB_FORWARD_START_UTC\n'
    '                m["trades_forward_since_bind"] = db_fwd_trades\n'
    '                m["trades_forward_raw_pre_filter"] = db_raw_fwd\n'
    '        if scen["id"] in TRACK_TZ_IDS:\n'
    '            m["track_tz_bound"] = tz_bound_row\n'
    '            if TRACK_TZ_FWD_START is not None:\n'
    '                m["track_tz_forward_start_utc"] = TRACK_TZ_FORWARD_START_UTC\n'
    '                m["trades_forward_since_bind"] = tz_fwd_trades\n'
    '                m["trades_forward_raw_pre_filter"] = tz_raw_fwd\n')

# ---------------------------------------------------------- A12 counters
rep('    out["track_db_cells_forward"] = dict(track_db_fwd)\n',
    '    out["track_db_cells_forward"] = dict(track_db_fwd)\n'
    '    out["track_tz_trades_forward"] = int(sum(track_tz_fwd.values()))\n'
    '    out["track_tz_cells_forward"] = dict(track_tz_fwd)\n'
    '    out["track_tz_note"] = ("Track TZ cells (v56.1 RB3 BIND 10 honest forward-only, owner word; R221/R142/R158): "\n'
    '                            "the 10 v54.3 TE1 Z-series BH-FDR survivors (N=5120, prereg v2 sha16 f2e6a11951cc48cb "\n'
    '                            "frozen BEFORE run; spec sha16 77a25d0aa0a1e7a5; predicates v543_families_z sha16 "\n'
    '                            "eabb3db61a62c224 with CORRECTED completed-bar d1 semantics; RB2 deterministic re-run "\n'
    '                            "2026-12-28 reproduced the identical 10). FORWARD-ACCRUAL-ONLY shadow (rc=7, no "\n'
    '                            "orders; demo/live owner-gated); promotion forward-gated R142/R145; UNBOUND until "\n'
    '                            "first post-patch cycle verbatim (lesson-26); never summed with historical 8,125,655")\n'
    '    out["track_da_requal_note"] = ("v56.1 RB1 E-series re-qualification (R221): 9/17 Track DA cells REQUALIFIED "\n'
    '                                   "under canonical completed-bar d1 semantics (v561_families_e_completed sha16 "\n'
    '                                   "7b48f1d579f9c877; canonical v561_completed_bar); 8/17 VOID "\n'
    '                                   "(TRACKDA-001/003/004/005/007/010/011/016) — I-54.6 forming-d1 lookahead; "\n'
    '                                   "corrected legs failed the VERBATIM frozen gates; retire/freeze verbatim; "\n'
    '                                   "artifact data/battery/v561_rb01_eseries_requal.json; forward counters "\n'
    '                                   "unaffected (track_da_trades_forward=0 at void time)")\n')

# ---------------------------------------------------------- A13 composition log
rep("BE1 %d / DA %d / DB %d / GC %d / T %d / T2 %d / U2 %d / C %d), ",
    "BE1 %d / DA %d / DB %d / GC %d / TZ %d / T %d / T2 %d / U2 %d / C %d), ")
rep("da_bound=%s, db_bound=%s, gc_bound=%s,",
    "da_bound=%s, db_bound=%s, gc_bound=%s, tz_bound=%s,")
rep('           len(meta.get("track_db", [])), len(meta.get("track_gc", [])),\n',
    '           len(meta.get("track_db", [])), len(meta.get("track_gc", [])),\n'
    '           len(meta.get("track_tz", [])),\n')
rep('           TRACK_GC_FORWARD_START_UTC or "UNBOUND",\n',
    '           TRACK_GC_FORWARD_START_UTC or "UNBOUND",\n'
    '           TRACK_TZ_FORWARD_START_UTC or "UNBOUND",\n')

# ---------------------------------------------------------------- write + compile (R159)
P.write_text(src)
try:
    py_compile.compile(str(P), doraise=True)
    print("PY_COMPILE OK")
except Exception as e:
    P.write_text(bak.read_text())
    print("PY_COMPILE FAILED — RESTORED BACKUP:", e)
    sys.exit(4)

n_tz = src.count("TRACK_TZ_IDS")
print("PATCH APPLIED | track_tz anchors:", n_tz,
      "| voids:", src.count("TRACKDA_VOID_IDS"),
      "| bytes:", len(src))

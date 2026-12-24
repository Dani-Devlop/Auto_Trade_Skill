#!/usr/bin/env python3
"""v53 AA0 BIND CS patch (R162 CS BIND accrual-only; owner word BIND CS,
v53 PHASE 4A message 2026-12-24). Activates the 18 BH-FDR survivors of the
v52.1 ZG1 C-series mining (N=1024; prereg sha16 7d849fcaaf04ba03; spec sha16
8f0bb143e9fe5843) as FORWARD-ACCRUAL-ONLY Track CS.

Fail-closed: every anchor asserted at exact occurrence count; aborts WITHOUT
writing on any mismatch. R159 HOTFIX DISCIPLINE: backup -> patch -> py_compile
-> regression tests -> deploy -> observe healthy cycle. Binds start UNBOUND
(lesson-26 mechanical bind): first post-patch cycle observed verbatim in
device executor.log (composition 320+18=338, cs_bound=UNBOUND), then the bind
timestamp is pinned by a second deploy. Zero impact on existing tracks: the
CS keep reuses the Track AS feature cache (identical fam_cond series needs);
no loader changes; no other code paths touched.
"""
import pathlib
import py_compile
import shutil
import sys
import time

TARGET = sys.argv[1] if len(sys.argv) > 1 else "/root/ats/scripts/v14_executor.py"
P = pathlib.Path(TARGET)
src = P.read_text()
orig = src

# ---------------------------------------------------------------- backup (R159)
bak = P.parent / ("v14_executor.py.pre_v53aa0_" + time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()))
shutil.copy2(P, bak)
print("BACKUP:", bak.name)


def rep(old, new, count=1):
    global src
    n = src.count(old)
    if n != count:
        print("FAIL-CLOSED anchor (%d occurrences, expected %d): %s" % (n, count, old[:110]))
        sys.exit(3)
    src = src.replace(old, new, count)


# ---------------------------------------------------------- A1 spec block + derive set
rep("_TRACK_AU_IDS_SET = set(TRACK_AU_IDS)\n"
    "\n"
    "_V52_DERIVE_M15_IDS = set(TRACK_AS_IDS) | set(TRACK_AT_IDS) | set(TRACK_AU_IDS)\n",

    '_TRACK_AU_IDS_SET = set(TRACK_AU_IDS)\n'
    '\n'
    '# =========================================================================\n'
    '# v53 AA0 BIND CS (owner word BIND CS, v53 PHASE 4A message 2026-12-24;\n'
    '# R162 CS BIND accrual-only): the 18 v52.1 ZG1 INERT stagings activate as\n'
    '# FORWARD-ACCRUAL-ONLY Track CS. Promotion STILL requires the frozen forward\n'
    '# gates R142/R145 on LIVE counters; SPA-fail => SERIES-PENDING; no backtest\n'
    '# promotion; counters monotonic (idempotent recompute); never_summed intact;\n'
    '# kill-switch/halt-guard armed; rc=7 LOCKED. UNBOUND (lesson-26 mechanical\n'
    '# bind): TRACK_CS_FORWARD_START_UTC=None until the first post-patch cycle is\n'
    '# observed verbatim in device executor.log (composition 338, cs_bound=UNBOUND),\n'
    '# then pinned by the bind commit; trades counted ONLY from that instant (R114);\n'
    '# never retroactive. Shared predicate module v51_families_q.fam_cond = parity\n'
    '# by construction with the ZG1 miner (module sha16 7063dcdb844f4644 device==\n'
    '# sandbox); the keep reuses the Track AS feature cache (IDENTICAL series\n'
    '# needs: base h1/h4/d1 + XAUUSD/XAGUSD h1+d1 context). FX/metals/indices\n'
    '# cells fail-closed zero-accrual until the 2026 store gap is repaired (owner\n'
    '# word AUTHORIZE DATA BACKFILL, R161). rc=7 LOCKED.\n'
    '# =========================================================================\n'
    '_TRACK_CS_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackcs_cells_v52.json"\n'
    '_TRACK_CS_SPEC = json.loads(_TRACK_CS_SPEC_PATH.read_text())\n'
    'assert _hashlib.sha256(_TRACK_CS_SPEC_PATH.read_bytes()).hexdigest()[:16] == "8f0bb143e9fe5843", "Track CS spec sha16 drift (fail-closed)"\n'
    'TRACK_CS_IDS = [c["id"] for c in _TRACK_CS_SPEC["cells"]]\n'
    'TRACK_CS_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}\n'
    '                       for c in _TRACK_CS_SPEC["cells"]}\n'
    'TRACK_CS_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle observed verbatim (lesson-26)\n'
    'TRACK_CS_FWD_START = (calendar.timegm(time.strptime(TRACK_CS_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))\n'
    '                      if TRACK_CS_FORWARD_START_UTC else None)\n'
    '_TRACK_CS_IDS_SET = set(TRACK_CS_IDS)\n'
    '\n'
    '_V52_DERIVE_M15_IDS = (set(TRACK_AS_IDS) | set(TRACK_AT_IDS) | set(TRACK_AU_IDS)\n'
    '                       | set(TRACK_CS_IDS))  # v53 AA0: CS m15 bases included (harmless: FX m15 uses direct m15 stores)\n')

# ---------------------------------------------------------- A2 keep + scenarios (before _track_ad_scenarios)
rep("def _track_ad_scenarios() -> list[dict]:",

    'def _track_cs_keep(cell: dict, sym: str, ts: int, side: int):\n'
    '    """v53 AA0 FROZEN entry-side filter: v51_families_q.fam_cond — the\n'
    '    IDENTICAL implementation the ZG1 miner ran (parity by construction;\n'
    '    shared module sha16 7063dcdb844f4644). Reuses the Track AS feature\n'
    '    cache (identical series needs). None = feature unavailable -> entry\n'
    '    DROPPED (fail-closed, disclosed)."""\n'
    '    h1, h4, d1, xau, xag, xau_d1, xag_d1 = _track_as_feature(sym)\n'
    '    return ffq.fam_cond(cell["tag"], cell["k"], ts, side, h1, h4, d1,\n'
    '                        xau, xag, xau_d1, xag_d1)\n'
    '\n'
    '\n'
    'def _track_cs_scenarios() -> list[dict]:\n'
    '    """v53 AA0 BIND CS: registry base scenario copied VERBATIM with ONLY the\n'
    '    id changed (AS/AT/AU precedent). Missing base = cell SKIPPED and logged\n'
    '    verbatim (no fabrication)."""\n'
    '    reg = {s["id"]: s for s in vb.load_registry()}\n'
    '    out = []\n'
    '    for cid in TRACK_CS_IDS:\n'
    '        cell = TRACK_CS_CELL_BY_ID[cid]\n'
    '        base = reg.get(cell["sid"])\n'
    '        if base is None:\n'
    '            log("TRACK CS base %s MISSING from registry - cell %s skipped (verbatim)"\n'
    '                % (cell["sid"], cid))\n'
    '            continue\n'
    '        scen = dict(base)\n'
    '        scen["id"] = cid\n'
    '        out.append(scen)\n'
    '    return out\n'
    '\n'
    '\n'
    'def _track_ad_scenarios() -> list[dict]:')

# ---------------------------------------------------------- A3 meta dict
rep('"track_ao": [], "track_aq": [], "track_as": [], "track_at": [], "track_au": []}',
    '"track_ao": [], "track_aq": [], "track_as": [], "track_at": [], "track_au": [], "track_cs": []}')

# ---------------------------------------------------------- A4 select_scenarios appends
rep('    for scen_au in _track_au_scenarios():  # v52 ZB2 BIND AU (own forward_start; own counters)\n'
    '        if scen_au["id"] not in seen:\n'
    '            scens.append(scen_au); meta["track_au"].append(scen_au["id"]); seen.add(scen_au["id"])\n',

    '    for scen_au in _track_au_scenarios():  # v52 ZB2 BIND AU (own forward_start; own counters)\n'
    '        if scen_au["id"] not in seen:\n'
    '            scens.append(scen_au); meta["track_au"].append(scen_au["id"]); seen.add(scen_au["id"])\n'
    '    for scen_cs in _track_cs_scenarios():  # v53 AA0 BIND CS (own forward_start; own counters)\n'
    '        if scen_cs["id"] not in seen:\n'
    '            scens.append(scen_cs); meta["track_cs"].append(scen_cs["id"]); seen.add(scen_cs["id"])\n')

# ---------------------------------------------------------- A5 cycle-loop CS filter (before AS block)
rep('        as_bound_row = None\n'
    '        if scen["id"] in _TRACK_AS_IDS_SET:  # v52 ZB0: bound Track AS to OWN forward_start\n',

    '        cs_bound_row = None\n'
    '        if scen["id"] in _TRACK_CS_IDS_SET:  # v53 AA0: bound Track CS to OWN forward_start\n'
    '            if TRACK_CS_FWD_START is None:\n'
    '                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)\n'
    '                cs_bound_row = False\n'
    '            else:\n'
    '                trades = [t for t in trades if t[0] >= TRACK_CS_FWD_START]\n'
    '                cs_bound_row = True\n'
    '            cs_raw_fwd = len(trades)\n'
    '            cell_cs = TRACK_CS_CELL_BY_ID[scen["id"]]\n'
    '            kept = []\n'
    '            for t in trades:\n'
    '                v = _track_cs_keep(cell_cs, scen["symbol"], t[0],\n'
    '                                   1 if t[1] == 1 else -1)\n'
    '                if bool(v) is True:\n'
    '                    kept.append(t)\n'
    '            trades = kept\n'
    '            cs_fwd_trades = len(trades)\n'
    '            track_cs_fwd[scen["id"]] = cs_fwd_trades\n'
    '        as_bound_row = None\n'
    '        if scen["id"] in _TRACK_AS_IDS_SET:  # v52 ZB0: bound Track AS to OWN forward_start\n')

# ---------------------------------------------------------- A6 fwd dicts init
rep('    track_as_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AS ledger, v52 ZB0)\n',
    '    track_cs_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track CS ledger, v53 AA0)\n'
    '    track_as_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AS ledger, v52 ZB0)\n')

# ---------------------------------------------------------- A7 pools dict
rep('             "track_ao": [], "track_aq": [], "track_as": [], "track_at": [],\n'
    '             "track_au": [], "track_t": [], "track_t2": [],\n',
    '             "track_ao": [], "track_aq": [], "track_as": [], "track_at": [],\n'
    '             "track_au": [], "track_cs": [], "track_t": [], "track_t2": [],\n')

# ---------------------------------------------------------- A8 attribution chain
rep('                     "track_au" if scen["id"] in TRACK_AU_IDS else "track_c")',
    '                     "track_au" if scen["id"] in TRACK_AU_IDS else\n'
    '                     "track_cs" if scen["id"] in TRACK_CS_IDS else "track_c")')

# ---------------------------------------------------------- A9 m-fields (after AU m-field block)
rep('                m["trades_forward_raw_pre_filter"] = au_raw_fwd\n',
    '                m["trades_forward_raw_pre_filter"] = au_raw_fwd\n'
    '        if scen["id"] in TRACK_CS_IDS:\n'
    '            m["track_cs_bound"] = cs_bound_row\n'
    '            if TRACK_CS_FWD_START is not None:\n'
    '                m["track_cs_forward_start_utc"] = TRACK_CS_FORWARD_START_UTC\n'
    '                m["trades_forward_since_bind"] = cs_fwd_trades\n'
    '                m["trades_forward_raw_pre_filter"] = cs_raw_fwd\n')

# ---------------------------------------------------------- A10 counters
rep('    out["track_au_cells_forward"] = dict(track_au_fwd)\n',
    '    out["track_au_cells_forward"] = dict(track_au_fwd)\n'
    '    out["track_cs_trades_forward"] = int(sum(track_cs_fwd.values()))\n'
    '    out["track_cs_cells_forward"] = dict(track_cs_fwd)\n'
    '    out["track_cs_note"] = ("Track CS cells (v53 AA0 BIND CS, owner word, R158 accrual-only): 18 BH-FDR "\n'
    '                            "survivors of the v52.1 ZG1 C-series mining N=1024 (prereg sha16 7d849fcaaf04ba03 "\n'
    '                            "AMENDMENT-1 committed 49d077b BEFORE run; spec sha16 8f0bb143e9fe5843; shared "\n'
    '                            "v51_families_q.fam_cond parity by construction); promotion still forward-gated "\n'
    '                            "R142/R145; FX/metals/indices cells fail-closed zero-accrual until the 2026 store "\n'
    '                            "gap is repaired (owner word AUTHORIZE DATA BACKFILL v53, R161); never summed "\n'
    '                            "with historical 8,125,655")\n')

# ---------------------------------------------------------- A11 log line (composition + binds + args)
rep('AU %d / T %d / T2 %d / U2 %d / C %d), "',
    'AU %d / CS %d / T %d / T2 %d / U2 %d / C %d), "')
rep('as_bound=%s, at_bound=%s, au_bound=%s, t_bound=%s, t2_bound=%s, u2_bound=%s"',
    'as_bound=%s, at_bound=%s, au_bound=%s, cs_bound=%s, t_bound=%s, t2_bound=%s, u2_bound=%s"')
rep('           len(meta.get("track_as", [])), len(meta.get("track_at", [])), len(meta.get("track_au", [])),\n',
    '           len(meta.get("track_as", [])), len(meta.get("track_at", [])), len(meta.get("track_au", [])),\n'
    '           len(meta.get("track_cs", [])),\n')
rep('           TRACK_AU_FORWARD_START_UTC or "UNBOUND",\n',
    '           TRACK_AU_FORWARD_START_UTC or "UNBOUND",\n'
    '           TRACK_CS_FORWARD_START_UTC or "UNBOUND",\n')

# ---------------------------------------------------------------- write + compile (R159)
tmp = P.with_suffix(".py.tmp_v53aa0")
tmp.write_text(src)
tmp.replace(P)  # atomic swap: no partial-file window for the 60s cycle spawner
print("BIND_CS_PATCH_APPLIED (%d -> %d bytes)" % (len(orig), len(src)))
py_compile.compile(str(P), doraise=True)
print("PY_COMPILE_OK")

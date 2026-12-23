#!/usr/bin/env python3
"""v50.1 XA0 Track AO bind patch (device-side; owner word BIND AO 2026-12-24).
Usage: v50_xa0_ao_patch.py a          -> Deploy A: machinery UNBOUND (lesson-26)
       v50_xa0_ao_patch.py b <ts>     -> Deploy B: pin bind ts (verbatim observed)
       v50_xa0_ao_patch.py compile    -> py_compile only
Every anchor must match EXACTLY once (fail-closed, no partial patch)."""
import pathlib
import py_compile
import sys

EX = pathlib.Path("/root/ats/scripts/v14_executor.py")
BACKUP_DIR = pathlib.Path("/root/forward_state/heal_backup_v50")

AO_SPEC_BLOCK = '''
# v49.1 WH2 STAGING -> v50.1 XA0 BIND AO (owner word BIND AO, 2026-12-24; prereg
# docs/preregistration/v49_wh2_mining_prereg_m1.json sha16 cb66f2894ea04ad8,
# commit 7313d2c BEFORE run R13; N=1024 = 16 bases x 16 NEW O-series tags
# OA..OP x 4 ks; frozen gate set VERBATIM + shuffle 1234 + t-test + BH-FDR
# alpha 0.05 across ALL 1024 => 19 survivors >= target 10 MET). Cells loaded
# from the frozen spec file (single source of truth; fail-closed; spec sha16
# asserted at load). Predicates = v49_families_m.fam_cond SHARED with the miner
# (parity by construction). UNBOUND (lesson-26): TRACK_AO_FORWARD_START_UTC=None
# until the bind commit after device-deploy verification. Never retroactive;
# never summed with the historical 8,125,655 replays; per-cell n>=30 verdict
# gate + FULL B6 + C3 PBO-aware + R14 rider UNCHANGED at live cross;
# staging+bind != promotion (R25); kill-switch/halt-guard stay armed; rc=7 LOCKED.
_TRACK_AO_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackao_cells_v49.json"
assert _hashlib.sha256(_TRACK_AO_SPEC_PATH.read_bytes()).hexdigest()[:16] == "9a2171488842fd5b", "Track AO spec sha16 drift (fail-closed)"
_TRACK_AO_SPEC = json.loads(_TRACK_AO_SPEC_PATH.read_text())
TRACK_AO_IDS = [c["id"] for c in _TRACK_AO_SPEC["cells"]]
TRACK_AO_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}
                       for c in _TRACK_AO_SPEC["cells"]}
TRACK_AO_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle (lesson-26; deploy B pins the observed verbatim ts)
TRACK_AO_FWD_START = (calendar.timegm(time.strptime(TRACK_AO_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_AO_FORWARD_START_UTC else None)
_TRACK_AO_SERIES_CACHE: dict = {}  # per-cycle feature series cache (perf only)
_TRACK_AO_IDS_SET = set(TRACK_AO_IDS)
'''

AO_FUNCS = '''

def _track_ao_feature(sym: str, tf: str):
    """v50.1 XA0: cached feature series for Track AO filters (forward store on
    device, histdata-equivalent dict shape; indicators + _x superset computed
    once). Shares the same cache discipline as Track AK (separate namespace)."""
    key = "ao_%s_%s" % (sym, tf)
    if key not in _TRACK_AO_SERIES_CACHE:
        s = load_forward_series(sym, tf, 0, 2000)
        if s is not None and s.get("n", 0) >= 30:
            s["_ind"] = vb.indicators(s)
            cc.ensure_x(s)
        _TRACK_AO_SERIES_CACHE[key] = s
    return _TRACK_AO_SERIES_CACHE[key]


def _track_ao_keep(cell: dict, sym: str, ts: int, side: int):
    """v50.1 XA0 FROZEN entry-side filter: delegates to v49_families_m.fam_cond -
    the IDENTICAL implementation the miner ran (single source of truth, parity
    by construction; per-cell parity ALSO asserted by tests vs the committed
    run). None = feature unavailable -> entry DROPPED (conservative, disclosed)."""
    tag, k = cell["tag"], cell["k"]
    h1 = _track_ao_feature(sym, "h1")
    h4 = _track_ao_feature(sym, "h4")
    d1 = _track_ao_feature(sym, "d1")
    xau = _track_ao_feature("XAUUSD", "h1")
    xag = _track_ao_feature("XAGUSD", "h1")
    xau_d1 = _track_ao_feature("XAUUSD", "d1")
    xag_d1 = _track_ao_feature("XAGUSD", "d1")
    return ffm49.fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1)

'''

AO_SCEN = '''def _track_ao_scenarios() -> list[dict]:
    """v50.1 XA0 AO BIND (owner word BIND AO, 2026-12-24): Track AO cells =
    registry base scenario copied VERBATIM with ONLY the id changed (Track
    AJ/AK/AD/AC/V/Y/AA/AB pattern); the FROZEN entry-side filter is applied in
    the cycle loop via _track_ao_keep (predicates SHARED with the miner via
    v49_families_m.fam_cond, parity by construction). Missing base = cell
    SKIPPED and logged verbatim (no fabrication). 19 BH-FDR survivors of the
    v49.1 WH2 N=1024 O-grid mining (prereg sha16 cb66f2894ea04ad8 commit 7313d2c
    BEFORE run R13; target >=10 => 19 MET; spec
    data/preregistration/trackao_cells_v49.json sha16 9a2171488842fd5b,
    asserted fail-closed at load). staging+bind != promotion (R25);
    kill-switch/halt-guard stay armed; never summed with historical 8,125,655."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_AO_IDS:
        cell = TRACK_AO_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK AO base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


'''

AO_CYCLE_BLOCK = '''        ao_bound_row = None
        if scen["id"] in _TRACK_AO_IDS_SET:  # v50.1 XA0: bound Track AO to OWN forward_start
            if TRACK_AO_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                ao_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_AO_FWD_START]
                ao_bound_row = True
            ao_raw_fwd = len(trades)
            # FROZEN entry-side filter (v49.1 WH2 mining survivor, R15): predicate
            # per cell via the SHARED v49_families_m.fam_cond implementation (parity
            # by construction). truthiness (NOT `is True`): numpy comparisons
            # return np.bool_ - the 3L np.bool_ identity trap lesson carried
            # verbatim.
            cell_ao = TRACK_AO_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_ao_keep(cell_ao, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            ao_fwd_trades = len(trades)
            track_ao_fwd[scen["id"]] = ao_fwd_trades
'''

AO_COUNTERS = '''    out["track_ao_trades_forward"] = int(sum(track_ao_fwd.values()))
    out["track_ao_cells_forward"] = dict(track_ao_fwd)
    out["track_ao_bound_utc"] = TRACK_AO_FORWARD_START_UTC or None
    out["track_ao_note"] = ("Track AO cells (v49.1 WH2 STAGING + v50.1 XA0 BIND, owner word "
                           "BIND AO; prereg docs/preregistration/v49_wh2_mining_prereg_m1.json "
                           "sha16 cb66f2894ea04ad8 commit 7313d2c BEFORE run R13; N=1024 = 16 "
                           "bases x 16 NEW O-series tags OA..OP x 4 ks; frozen gates + shuffle "
                           "+ t-test + BH-FDR alpha 0.05 => 19 survivors >= target 10 MET; "
                           "spec data/preregistration/trackao_cells_v49.json sha16 "
                           "9a2171488842fd5b asserted fail-closed at executor load; "
                           "predicates v49_families_m.fam_cond SHARED with miner "
                           "(parity by construction); FULL B6 + C3 PBO-aware + R14 rider "
                           "UNCHANGED; own forward_start UNBOUND until first post-patch "
                           "cycle observed verbatim (lesson-26); never summed with "
                           "historical 8,125,655")
'''

ANCHOR_IMPORT = ("import v48_families_k as ffk48  # noqa: E402 (v48 VE1 K-series 16 families, "
                 "prereg 23f43a0aa70454d3, commit 98da4f5 BEFORE run; v49.1 WA0 BIND AK)")
NEW_IMPORT = (ANCHOR_IMPORT + "\nimport v49_families_m as ffm49  # noqa: E402 (v49.1 WH2 O-series "
              "16 families, prereg v49_wh2_mining_prereg_m1.json sha16 cb66f2894ea04ad8 commit "
              "7313d2c BEFORE run; v50.1 XA0 BIND AO)")
ANCHOR_SPEC = "_TRACK_AK_IDS_SET = set(TRACK_AK_IDS)"
ANCHOR_KEEPRET = "    return ffk48.fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1)"
ANCHOR_ADFEAT = "def _track_ad_feature(sym: str, tf: str):"
ANCHOR_META = '"track_aj": [], "track_ak": []}'
ANCHOR_META_NEW = '"track_aj": [], "track_ak": [], "track_ao": []}'
ANCHOR_ASSEMBLY = ('''    for scen_ak in _track_ak_scenarios():  # v49.1 WA0 AK BIND (own forward_start; own counters)
        if scen_ak["id"] not in seen:
            scens.append(scen_ak); meta["track_ak"].append(scen_ak["id"]); seen.add(scen_ak["id"])''')
AO_ASSEMBLY = ANCHOR_ASSEMBLY + '''
    for scen_ao in _track_ao_scenarios():  # v50.1 XA0 AO BIND (own forward_start; own counters)
        if scen_ao["id"] not in seen:
            scens.append(scen_ao); meta["track_ao"].append(scen_ao["id"]); seen.add(scen_ao["id"])'''
ANCHOR_COMP1 = "/ AJ %d / AK %d / T %d / T2 %d / U2 %d / C %d), "
ANCHOR_COMP1_NEW = "/ AJ %d / AK %d / AO %d / T %d / T2 %d / U2 %d / C %d), "
ANCHOR_COMP2 = "aj_bound=%s, ak_bound=%s, t_bound=%s"
ANCHOR_COMP2_NEW = "aj_bound=%s, ak_bound=%s, ao_bound=%s, t_bound=%s"
ANCHOR_ARGS1 = '''           len(meta.get("track_ak", [])),
           len(meta.get("track_t", [])),'''
ANCHOR_ARGS1_NEW = '''           len(meta.get("track_ak", [])),
           len(meta.get("track_ao", [])),
           len(meta.get("track_t", [])),'''
ANCHOR_ARGS2 = '''           TRACK_AK_FORWARD_START_UTC or "UNBOUND",
           TRACK_T_FORWARD_START_UTC or "UNBOUND",'''
ANCHOR_ARGS2_NEW = '''           TRACK_AK_FORWARD_START_UTC or "UNBOUND",
           TRACK_AO_FORWARD_START_UTC or "UNBOUND",
           TRACK_T_FORWARD_START_UTC or "UNBOUND",'''
ANCHOR_FWD = "    track_ak_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AK ledger, v49.1 WA0)"
ANCHOR_FWD_NEW = (ANCHOR_FWD + "\n    track_ao_fwd: dict[str, int] = {}  # sid -> forward trades this cycle "
                  "(Track AO ledger, v50.1 XA0)")
ANCHOR_LOOP = '''            ak_fwd_trades = len(trades)
            track_ak_fwd[scen["id"]] = ak_fwd_trades
'''
ANCHOR_LOOP_NEW = ANCHOR_LOOP + AO_CYCLE_BLOCK
ANCHOR_CNTRS = '''    out["track_ak_trades_forward"] = int(sum(track_ak_fwd.values()))
    out["track_ak_cells_forward"] = dict(track_ak_fwd)
    out["track_ak_bound_utc"] = TRACK_AK_FORWARD_START_UTC or None
'''
ANCHOR_CNTRS_NEW = ANCHOR_CNTRS + AO_COUNTERS


def rep(src, old, new, label):
    n = src.count(old)
    assert n == 1, "anchor %s count=%d (must be 1)" % (label, n)
    print("PATCH_OK", label)
    return src.replace(old, new)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    src = EX.read_text()
    if mode == "compile":
        py_compile.compile(str(EX), doraise=True)
        print("COMPILE_OK")
        return
    if mode == "a":
        BACKUP_DIR.mkdir(parents=True, exist_ok=True)
        bak = BACKUP_DIR / "v14_executor.py.pre_ao_bindA"
        bak.write_text(src)
        print("backup saved", bak, len(src), "bytes")
        src = rep(src, ANCHOR_IMPORT, NEW_IMPORT, "import_ffm49")
        src = rep(src, ANCHOR_SPEC, ANCHOR_SPEC + AO_SPEC_BLOCK, "ao_spec_block")
        src = rep(src, ANCHOR_KEEPRET, ANCHOR_KEEPRET + AO_FUNCS, "ao_funcs")
        src = rep(src, ANCHOR_ADFEAT, AO_SCEN + ANCHOR_ADFEAT, "ao_scenarios")
        src = rep(src, ANCHOR_META, ANCHOR_META_NEW, "meta_init")
        src = rep(src, ANCHOR_ASSEMBLY, AO_ASSEMBLY, "ao_assembly")
        src = rep(src, ANCHOR_COMP1, ANCHOR_COMP1_NEW, "composition_count")
        src = rep(src, ANCHOR_COMP2, ANCHOR_COMP2_NEW, "composition_bound")
        src = rep(src, ANCHOR_ARGS1, ANCHOR_ARGS1_NEW, "composition_args_count")
        src = rep(src, ANCHOR_ARGS2, ANCHOR_ARGS2_NEW, "composition_args_bound")
        src = rep(src, ANCHOR_FWD, ANCHOR_FWD_NEW, "fwd_dict")
        src = rep(src, ANCHOR_LOOP, ANCHOR_LOOP_NEW, "cycle_block")
        src = rep(src, ANCHOR_CNTRS, ANCHOR_CNTRS_NEW, "counters")
        EX.write_text(src)
        py_compile.compile(str(EX), doraise=True)
        print("DEPLOY_A_OK bytes %d -> %d" % (len(src), len(EX.read_text())))
    elif mode == "b":
        ts = sys.argv[2]
        assert ts.endswith("Z") and len(ts) == 20, "ts must be %%Y-%%m%%dT%%H:%%M:%%SZ"
        bak = BACKUP_DIR / ("v14_executor.py.pre_ao_bindB_" + ts.replace(":", ""))
        bak.write_text(src)
        print("backup saved", bak)
        old = 'TRACK_AO_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle (lesson-26; deploy B pins the observed verbatim ts)'
        new = ('TRACK_AO_FORWARD_START_UTC = "%s"  # v50.1 XA0 bind: first post-patch cycle '
               'observed verbatim in device executor.log at %s ("298 scenarios (... AK 29 / '
               'AO 19 / T 5 ...) ... ao_bound=UNBOUND"; lesson-26 mechanical bind, Track '
               'E/F/G/K/H34/L2/M/N/P/R/AC/AD/AJ/AK precedent); trades counted ONLY from this '
               'instant (R114); counters monotonic; never retroactive' % (ts, ts))
        src = rep(src, old, new, "ao_bind_pin")
        EX.write_text(src)
        py_compile.compile(str(EX), doraise=True)
        print("DEPLOY_B_OK pinned", ts)
    else:
        print("usage: a | b <ts> | compile")
        sys.exit(2)


if __name__ == "__main__":
    main()

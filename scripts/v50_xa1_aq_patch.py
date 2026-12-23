#!/usr/bin/env python3
"""v50.1 XA1 Track AQ bind patch (device-side; owner word BIND AQ 2026-12-24).
Track AQ = WH5 seasonality entry-time filter (UTC hour-band x dow-class),
ts-derived only, base V10-024378, 1 BH-FDR survivor (98 tested, exploratory-
grade flag carried). Spec sha16 a196cc8b38f78f2a = corrected trackaq spec
(base_sid truncation defect fixed BEFORE bind, disclosure field inside spec;
old sha16 c0c05035a5248197). Usage: a | b <ts> | compile."""
import pathlib
import py_compile
import sys

EX = pathlib.Path("/root/ats/scripts/v14_executor.py")
BACKUP_DIR = pathlib.Path("/root/forward_state/heal_backup_v50")

AQ_SPEC_BLOCK = '''
# v49.1 WH5 STAGING -> v50.1 XA1 BIND AQ (owner word BIND AQ, 2026-12-24; prereg
# docs/preregistration/v49_wh5_seasonality_prereg.json commit 8ecb870 BEFORE run
# R13; N=98 = 7 AK bases x 7 hour-bands x 2 dow-classes; frozen gate set
# VERBATIM + shuffle 1234 + t-test + BH-FDR alpha 0.05 => 1 survivor
# SEAS-11_15-weekday-V10-024378 n=86 PF 5.80 exp_R 1.42 dd 1.21 p_t 0.0000;
# single-survivor class = exploratory-grade flag carried, R113 discipline;
# WH8-style confirmatory carry: seasonality hypothesis = theory-driven
# deterministic entry-time filter, no learned weights). Cells loaded from the
# frozen spec file (fail-closed; spec sha16 asserted at load). Spec defect
# disclosed: base_sid was authored truncated "V10", corrected to "V10-024378"
# BEFORE bind (trace: source_results wh5 survivors[0]; stats untouched; old
# sha16 c0c05035a5248197 -> new a196cc8b38f78f2a). Predicate = pure ts-derived
# (deterministic, no features, no learned weights; computability field
# "device-computable (ts-derived only)"). UNBOUND (lesson-26):
# TRACK_AQ_FORWARD_START_UTC=None until the bind commit after device-deploy
# verification. Never retroactive; never summed with the historical 8,125,655
# replays; per-cell n>=30 verdict gate + FULL B6 + C3 PBO-aware + R14 rider
# UNCHANGED at live cross; staging+bind != promotion (R25); kill-switch/
# halt-guard stay armed; rc=7 LOCKED.
_TRACK_AQ_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackaq_cells_v49.json"
assert _hashlib.sha256(_TRACK_AQ_SPEC_PATH.read_bytes()).hexdigest()[:16] == "a196cc8b38f78f2a", "Track AQ spec sha16 drift (fail-closed)"
_TRACK_AQ_SPEC = json.loads(_TRACK_AQ_SPEC_PATH.read_text())
TRACK_AQ_IDS = [c["id"] for c in _TRACK_AQ_SPEC["cells"]]
TRACK_AQ_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "hour_band_utc": c["hour_band_utc"],
                                 "dow_class": c["dow_class"]}
                       for c in _TRACK_AQ_SPEC["cells"]}
TRACK_AQ_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle (lesson-26; deploy B pins the observed verbatim ts)
TRACK_AQ_FWD_START = (calendar.timegm(time.strptime(TRACK_AQ_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_AQ_FORWARD_START_UTC else None)
_TRACK_AQ_IDS_SET = set(TRACK_AQ_IDS)


def _track_aq_keep(cell: dict, sym: str, ts: int, side: int):
    """v50.1 XA1 FROZEN entry-time filter (v49.1 WH5 seasonality survivor,
    R15): UTC hour-band x dow-class membership at entry ts - the IDENTICAL
    implementation the miner ran (v49_wh_runs.py wh5 loop: hr=(ts//3600)%24,
    dow=gmtime(ts).tm_wday<5 => weekday; inb=(hr>=lo and hr<hi) if hi>lo else
    (hr>=lo or hr<hi); parity by construction). Pure ts-derived: deterministic,
    no features, no learned weights. Malformed band/ts => None -> entry DROPPED
    (conservative, disclosed; band format guaranteed by spec sha16 assert)."""
    try:
        ts = int(ts)
        lo, hi = (int(x) for x in cell["hour_band_utc"].split("-"))
    except Exception:
        return None
    hr = (ts // 3600) % 24
    dow = time.gmtime(ts).tm_wday
    cls = "weekday" if dow < 5 else "weekend"
    inb = (hr >= lo and hr < hi) if hi > lo else (hr >= lo or hr < hi)
    return bool(inb and cls == cell["dow_class"])


def _track_aq_scenarios() -> list[dict]:
    """v50.1 XA1 AQ BIND (owner word BIND AQ, 2026-12-24): Track AQ cells =
    registry base scenario copied VERBATIM with ONLY the id changed (Track
    AJ/AK/AO/AD/AC pattern); the FROZEN entry-time filter is applied in the
    cycle loop via _track_aq_keep (ts-derived; identical to the WH5 miner
    loop, parity by construction). Missing base = cell SKIPPED and logged
    verbatim (no fabrication). 1 BH-FDR survivor of the v49.1 WH5 N=98
    seasonality grid (prereg commit 8ecb870 BEFORE run R13; spec
    data/preregistration/trackaq_cells_v49.json sha16 a196cc8b38f78f2a,
    asserted fail-closed at load). staging+bind != promotion (R25);
    kill-switch/halt-guard stay armed; never summed with historical 8,125,655."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_AQ_IDS:
        cell = TRACK_AQ_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK AQ base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out

'''

AQ_META_NEW = '"track_aj": [], "track_ak": [], "track_ao": [], "track_aq": []}'
AQ_ASSEMBLY = '''    for scen_aq in _track_aq_scenarios():  # v50.1 XA1 AQ BIND (own forward_start; own counters)
        if scen_aq["id"] not in seen:
            scens.append(scen_aq); meta["track_aq"].append(scen_aq["id"]); seen.add(scen_aq["id"])'''
AQ_COMP1_NEW = "/ AK %d / AO %d / AQ %d / T %d / T2 %d / U2 %d / C %d), "
AQ_COMP2_NEW = "aj_bound=%s, ak_bound=%s, ao_bound=%s, aq_bound=%s, t_bound=%s"
AQ_ARGS1_NEW = '''           len(meta.get("track_ao", [])),
           len(meta.get("track_aq", [])),
           len(meta.get("track_t", [])),'''
AQ_ARGS2_NEW = '''           TRACK_AO_FORWARD_START_UTC or "UNBOUND",
           TRACK_AQ_FORWARD_START_UTC or "UNBOUND",
           TRACK_T_FORWARD_START_UTC or "UNBOUND",'''
AQ_FWD_NEW = '''    track_aq_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AQ ledger, v50.1 XA1)
'''
AQ_CYCLE_BLOCK = '''        aq_bound_row = None
        if scen["id"] in _TRACK_AQ_IDS_SET:  # v50.1 XA1: bound Track AQ to OWN forward_start
            if TRACK_AQ_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                aq_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_AQ_FWD_START]
                aq_bound_row = True
            aq_raw_fwd = len(trades)
            # FROZEN entry-time filter (v49.1 WH5 seasonality survivor, R15):
            # ts-derived predicate (hour-band x dow-class), IDENTICAL to the
            # miner loop (parity by construction). truthiness (NOT `is True`):
            # the np.bool_ identity trap lesson carried verbatim (kept for
            # uniformity even though this predicate returns plain bool).
            cell_aq = TRACK_AQ_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_aq_keep(cell_aq, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            aq_fwd_trades = len(trades)
            track_aq_fwd[scen["id"]] = aq_fwd_trades
'''
AQ_COUNTERS = '''    out["track_aq_trades_forward"] = int(sum(track_aq_fwd.values()))
    out["track_aq_cells_forward"] = dict(track_aq_fwd)
    out["track_aq_bound_utc"] = TRACK_AQ_FORWARD_START_UTC or None
    out["track_aq_note"] = ("Track AQ cell (v49.1 WH5 STAGING + v50.1 XA1 BIND, owner word "
                           "BIND AQ; prereg docs/preregistration/v49_wh5_seasonality_prereg.json "
                           "commit 8ecb870 BEFORE run R13; N=98 = 7 AK bases x 7 hour-bands x 2 "
                           "dow-classes; frozen gates + shuffle + t-test + BH-FDR alpha 0.05 => "
                           "1 survivor SEAS-11_15-weekday-V10-024378 (base V10-024378) n=86 PF "
                           "5.80 exp_R 1.42 dd 1.21 p_t 0.0000; single-survivor class "
                           "exploratory-grade flag carried R113; spec sha16 a196cc8b38f78f2a "
                           "= CORRECTED spec (base_sid truncation defect fixed BEFORE bind, "
                           "disclosure inside spec; old sha16 c0c05035a5248197); predicate "
                           "pure ts-derived (identical to miner loop, parity by construction); "
                           "FULL B6 + C3 PBO-aware + R14 rider UNCHANGED; own forward_start "
                           "UNBOUND until first post-patch cycle observed verbatim (lesson-26); "
                           "never summed with historical 8,125,655")
'''

ANCHOR_SPEC = "_TRACK_AO_IDS_SET = set(TRACK_AO_IDS)"
ANCHOR_META = '"track_aj": [], "track_ak": [], "track_ao": []}'
ANCHOR_ASSEMBLY = '''    for scen_ao in _track_ao_scenarios():  # v50.1 XA0 AO BIND (own forward_start; own counters)
        if scen_ao["id"] not in seen:
            scens.append(scen_ao); meta["track_ao"].append(scen_ao["id"]); seen.add(scen_ao["id"])'''
ANCHOR_COMP1 = "/ AK %d / AO %d / T %d / T2 %d / U2 %d / C %d), "
ANCHOR_COMP2 = "aj_bound=%s, ak_bound=%s, ao_bound=%s, t_bound=%s"
ANCHOR_ARGS1 = '''           len(meta.get("track_ao", [])),
           len(meta.get("track_t", [])),'''
ANCHOR_ARGS2 = '''           TRACK_AO_FORWARD_START_UTC or "UNBOUND",
           TRACK_T_FORWARD_START_UTC or "UNBOUND",'''
ANCHOR_FWD = '    track_ao_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AO ledger, v50.1 XA0)'
ANCHOR_LOOP = '''            ao_fwd_trades = len(trades)
            track_ao_fwd[scen["id"]] = ao_fwd_trades
'''
ANCHOR_CNTRS = '''    out["track_ao_trades_forward"] = int(sum(track_ao_fwd.values()))
    out["track_ao_cells_forward"] = dict(track_ao_fwd)
    out["track_ao_bound_utc"] = TRACK_AO_FORWARD_START_UTC or None
'''
ANCHOR_SCENFN = "def _track_ao_scenarios() -> list[dict]:"
ANCHOR_SCENFN_NEW = AQ_SPEC_BLOCK.lstrip("\n").rstrip() + "\n\n\n" + ANCHOR_SCENFN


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
        bak = BACKUP_DIR / "v14_executor.py.pre_aq_bindA"
        bak.write_text(src)
        print("backup saved", bak, len(src), "bytes")
        src = rep(src, ANCHOR_SCENFN, ANCHOR_SCENFN_NEW, "aq_spec_keep_scen")
        src = rep(src, ANCHOR_META, AQ_META_NEW, "meta_init")
        src = rep(src, ANCHOR_ASSEMBLY, ANCHOR_ASSEMBLY + "\n" + AQ_ASSEMBLY, "aq_assembly")
        src = rep(src, ANCHOR_COMP1, AQ_COMP1_NEW, "composition_count")
        src = rep(src, ANCHOR_COMP2, AQ_COMP2_NEW, "composition_bound")
        src = rep(src, ANCHOR_ARGS1, AQ_ARGS1_NEW, "composition_args_count")
        src = rep(src, ANCHOR_ARGS2, AQ_ARGS2_NEW, "composition_args_bound")
        src = rep(src, ANCHOR_FWD, ANCHOR_FWD + "\n" + AQ_FWD_NEW.rstrip("\n"), "fwd_dict")
        src = rep(src, ANCHOR_LOOP, ANCHOR_LOOP + AQ_CYCLE_BLOCK, "cycle_block")
        src = rep(src, ANCHOR_CNTRS, ANCHOR_CNTRS + AQ_COUNTERS, "counters")
        EX.write_text(src)
        py_compile.compile(str(EX), doraise=True)
        print("DEPLOY_A_OK bytes %d" % len(src))
    elif mode == "b":
        ts = sys.argv[2]
        assert ts.endswith("Z") and len(ts) == 20, "ts must be %%Y-%%m%%dT%%H:%%M:%%SZ"
        bak = BACKUP_DIR / ("v14_executor.py.pre_aq_bindB_" + ts.replace(":", ""))
        bak.write_text(src)
        print("backup saved", bak)
        old = 'TRACK_AQ_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle (lesson-26; deploy B pins the observed verbatim ts)'
        new = ('TRACK_AQ_FORWARD_START_UTC = "%s"  # v50.1 XA1 bind: first post-patch cycle '
               'observed verbatim in device executor.log at %s ("299 scenarios (... AK 29 / '
               'AO 19 / AQ 1 / T 5 ...) ... aq_bound=UNBOUND"; lesson-26 mechanical bind, '
               'Track E/F/G/K/H34/L2/M/N/P/R/AC/AD/AJ/AK/AO precedent); trades counted ONLY '
               'from this instant (R114); counters monotonic; never retroactive' % (ts, ts))
        src = rep(src, old, new, "aq_bind_pin")
        EX.write_text(src)
        py_compile.compile(str(EX), doraise=True)
        print("DEPLOY_B_OK pinned", ts)
    else:
        print("usage: a | b <ts> | compile")
        sys.exit(2)


if __name__ == "__main__":
    main()

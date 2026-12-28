#!/usr/bin/env python3
"""v57.3 WA5 BIND PASSERS (R224; owner word BIND PASSERS/WA5): stage + register
Track VWA (4 BH-FDR walk-forward survivors) INERT->FORWARD-ACCRUAL-ONLY in the
executor (ZB0/ZC2 pattern). Idempotent: exits 0 no-op if already patched.
- spec data/preregistration/trackvwa_cells_v573.json (sha-pinned, fail-closed)
- executor: spec load + scenario retarget + per-bar filter dispatch + counters
- TRACK_VWA_FORWARD_START_UTC=None (lesson-26 UNBOUND until first observed cycle)
"""
import hashlib, json, pathlib, sys

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
EX = ROOT / "scripts/v14_executor.py"
SPEC_PATH = ROOT / "data/preregistration/trackvwa_cells_v573.json"

CELLS = [
    {"id": "TRACKVWA-001", "src_track": "AS", "src_cell": "TRACKAS-013",
     "base_sid": "V10-000582", "symbol": "USDJPY", "thin_n": False},
    {"id": "TRACKVWA-002", "src_track": "AK", "src_cell": "TRACKAK-015",
     "base_sid": "V10-024378", "symbol": "XAUUSD", "thin_n": False},
    {"id": "TRACKVWA-003", "src_track": "AS", "src_cell": "TRACKAS-007",
     "base_sid": "V10-000507", "symbol": "XAGUSD", "thin_n": False},
    {"id": "TRACKVWA-004", "src_track": "AK", "src_cell": "TRACKAK-005",
     "base_sid": "V10-017850", "symbol": "XAUUSD", "thin_n": True},
]


def build_spec():
    src = {
        "AS": ("trackas_cells_v51.json", "c8939121535e2e80"),
        "AK": ("trackak_cells_v48.json", "b44ee00f9d619f2e"),
    }
    cells = []
    for c in CELLS:
        fn, sha = src[c["src_track"]]
        p = ROOT / "data/preregistration" / fn
        assert hashlib.sha256(p.read_bytes()).hexdigest()[:16] == sha, "src spec drift %s" % fn
        d = json.loads(p.read_text())
        sc = [x for x in d["cells"] if x["id"] == c["src_cell"]]
        assert len(sc) == 1, "src cell missing %s" % c["src_cell"]
        sc = sc[0]
        cell = dict(c)
        for k in ("tag", "k"):
            assert k in sc, "%s missing %s" % (c["src_cell"], k)
            cell[k] = sc[k]
        cell["wf_legs"] = sc.get("filt_oos")
        cells.append(cell)
    spec = {
        "schema": "v573-wa5-trackvwa-cells",
        "phase": "4C-FULL-MASSIVE+WF (v57.3)",
        "generated_utc": "2026-12-28T23:06:00Z",
        "source": "data/battery/v573_wa_run.json (prereg sha16 b7f1691b70023fe0; "
                  "anchored WF train40/test20/step20/max8/embargo24; gates R224 VERBATIM "
                  "exp>0 PF>1.5 DD<15 wr>0.5 Sharpe>1.0; BH-FDR alpha 0.05 across 5460-combo grid)",
        "gates": "R224 VERBATIM (5 gates) + BH-FDR alpha 0.05; NO n>=30 added (no bar change); "
                 "forward n>=30 verdict gates R142/R145 UNCHANGED at live cross",
        "n_declared": 4, "n_survivors": 4,
        "binding": "INERT->FORWARD-ACCRUAL-ONLY (ZB0/ZC2 pattern; R158); lesson-26 UNBOUND "
                   "until first post-patch cycle observed verbatim; staging+bind != promotion (R25)",
        "disclosures": [
            "TRACKAK-005 x XAUUSD thin n=15 (WF test pool) — flagged, disclosed; forward n>=30 gate UNCHANGED",
            "FX/metals symbols fail-closed zero-accrual until the 2026 store gap is repaired (owner fork; AS-note precedent)",
            "retarget = registry base VERBATIM symbol-swap ONLY; filters SHARED modules v51_families_q / v48_families_k (parity by construction)",
            "crypto bar-test shortfall 1.23M vs 250M target disclosed in WA6 (never faked)"],
        "cells": cells,
    }
    SPEC_PATH.write_text(json.dumps(spec, indent=1))
    return hashlib.sha256(SPEC_PATH.read_bytes()).hexdigest()[:16]


def patch_executor(sha16):
    txt = EX.read_text()
    if "_TRACK_VWA_IDS_SET" in txt:
        print("already patched (idempotent no-op)")
        return False
    spec_block = '''
# =========================================================================
# v57.3 WA5 BIND PASSERS (owner word BIND PASSERS / WA5, R224+R162):
# Track VWA = 4 BH-FDR walk-forward survivors (v57.3 MASSIVE WALK-FORWARD,
# prereg docs/preregistration/v573_wa_walkforward_prereg.json sha16
# b7f1691b70023fe0 commit BEFORE run R13; run artifact data/battery/v573_wa_run.json
# 5460/5460 combos bar_tests=14,380,660; anchored purged+embargo WF train40/
# test20/step20/max8folds; NO-LOOKAHEAD regression v573_wa1_regression.json
# R1/R2/R3 PASS). Cells = (bound-cell x retargeted-symbol) pairs; registry base
# copied VERBATIM with ONLY id+symbol changed (AD/AJ/AK/AO/AQ/AS/AT/AU pattern);
# entry-side filters SHARED modules v51_families_q (AS) / v48_families_k (AK)
# parity by construction. Gates R224 VERBATIM + BH-FDR alpha 0.05; NO n>=30
# added at WF-verdict level (no bar change); forward per-cell n>=30 verdict
# gates R142/R145 UNCHANGED at live cross; R158 accrual-ONLY; kill-switch/
# halt-guard armed; rc=7 LOCKED; never summed with historical 8,125,655.
# TRACK_VWA_FORWARD_START_UTC=None (lesson-26 mechanical bind: UNBOUND until
# the first post-patch cycle is observed verbatim in device executor.log, then
# pinned by the bind commit; trades counted ONLY from that instant (R114);
# counters monotonic; never retroactive). FX/metals symbols fail-closed
# zero-accrual until the 2026 store gap is repaired (owner fork; AS-note
# precedent). TRACKAK-005 x XAUUSD thin n=15 WF pool flagged + disclosed.
# =========================================================================
_TRACK_VWA_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackvwa_cells_v573.json"
_TRACK_VWA_SPEC = json.loads(_TRACK_VWA_SPEC_PATH.read_text())
assert _hashlib.sha256(_TRACK_VWA_SPEC_PATH.read_bytes()).hexdigest()[:16] == "__SHA16__", "Track VWA spec sha16 drift (fail-closed)"
TRACK_VWA_IDS = [c["id"] for c in _TRACK_VWA_SPEC["cells"]]
TRACK_VWA_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "symbol": c["symbol"],
                                  "src_track": c["src_track"], "tag": c["tag"], "k": c["k"],
                                  "thin_n": c.get("thin_n", False)}
                        for c in _TRACK_VWA_SPEC["cells"]}
_TRACK_VWA_IDS_SET = set(TRACK_VWA_IDS)
TRACK_VWA_FORWARD_START_UTC = None  # UNBOUND (lesson-26) until first observed post-patch cycle
'''
    txt = txt.replace("_TRACK_AK_IDS_SET = set(TRACK_AK_IDS)",
                      "_TRACK_AK_IDS_SET = set(TRACK_AK_IDS)\n" + spec_block.replace("__SHA16__", sha16), 1)

    scen_fn = '''
def _track_vwa_scenarios() -> list[dict]:
    """v57.3 WA5 BIND VWA: registry base scenario copied VERBATIM with ONLY id
    AND symbol changed (retarget pair per cell). Missing base = cell SKIPPED
    and logged verbatim (no fabrication)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_VWA_IDS:
        cell = TRACK_VWA_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK VWA base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        scen["symbol"] = cell["symbol"]
        out.append(scen)
    return out


'''
    anchor = "def select_scenarios(trackb: dict)"
    assert anchor in txt
    txt = txt.replace(anchor, scen_fn + anchor, 1)

    sel_anchor = '''    for scen_as in _track_as_scenarios():  # v52 ZB0 BIND AS (own forward_start; own counters)
        if scen_as["id"] not in seen:
            scens.append(scen_as); meta["track_as"].append(scen_as["id"]); seen.add(scen_as["id"])
'''
    assert sel_anchor in txt
    txt = txt.replace(sel_anchor, sel_anchor + '''    for scen_vwa in _track_vwa_scenarios():  # v57.3 WA5 BIND VWA (own forward_start; own counters)
        if scen_vwa["id"] not in seen:
            scens.append(scen_vwa); meta["track_vwa"].append(scen_vwa["id"]); seen.add(scen_vwa["id"])
''', 1)

    fwd_anchor = "    track_ak_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AK ledger, v49.1 WA0)"
    assert fwd_anchor in txt
    txt = txt.replace(fwd_anchor, fwd_anchor + "\n    track_vwa_fwd: dict[str, int] = {}  # cid -> forward trades this cycle (Track VWA ledger, v57.3 WA5)", 1)

    wire_anchor = '''            ak_fwd_trades = len(trades)
            track_ak_fwd[scen["id"]] = ak_fwd_trades
'''
    assert wire_anchor in txt
    vwa_block = '''        vwa_bound_row = None
        if scen["id"] in _TRACK_VWA_IDS_SET:  # v57.3 WA5: bound Track VWA to OWN forward_start
            if TRACK_VWA_FORWARD_START_UTC is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                vwa_bound_row = False
            else:
                import datetime as _dt
                _fs = _dt.datetime.strptime(TRACK_VWA_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=_dt.timezone.utc)
                _t0 = _dt.datetime.fromtimestamp(int(trades[0][0]) if trades else 0, _dt.timezone.utc) if trades else None
                trades = [t for t in trades if _dt.datetime.fromtimestamp(int(t[0]), _dt.timezone.utc) >= _fs]
                vwa_bound_row = True
            vwa_raw_fwd = len(trades)
            cell_vwa = TRACK_VWA_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                if cell_vwa["src_track"] == "AS":
                    v = _track_as_keep({"tag": cell_vwa["tag"], "k": cell_vwa["k"]},
                                       scen["symbol"], t[0], 1 if t[1] == 1 else -1)
                else:
                    v = _track_ak_keep({"tag": cell_vwa["tag"], "k": cell_vwa["k"]},
                                       scen["symbol"], t[0], 1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            vwa_fwd_trades = len(trades)
            track_vwa_fwd[scen["id"]] = vwa_fwd_trades
'''
    txt = txt.replace(wire_anchor, wire_anchor + vwa_block, 1)

    cnt_anchor = '''    out["track_as_cells_forward"] = dict(track_as_fwd)
'''
    assert cnt_anchor in txt
    txt = txt.replace(cnt_anchor, cnt_anchor + '''    out["track_vwa_trades_forward"] = int(sum(track_vwa_fwd.values()))
    out["track_vwa_cells_forward"] = dict(track_vwa_fwd)
    out["track_vwa_bound_utc"] = TRACK_VWA_FORWARD_START_UTC
    out["track_vwa_note"] = ("Track VWA cells (v57.3 WA5 BIND PASSERS, owner word, R224+R162 accrual-only): "
                             "4 BH-FDR walk-forward survivors of the v57.3 MASSIVE WALK-FORWARD (prereg sha16 "
                             "b7f1691b70023fe0 commit BEFORE run R13; run data/battery/v573_wa_run.json = 5460/5460 "
                             "combos, bar_tests 14,380,660, gate-passers 6, BH survivors 4; gates R224 VERBATIM "
                             "exp>0/PF>1.5/DD<15/wr>0.5/Sharpe>1.0 + BH-FDR alpha 0.05 across the full grid; "
                             "anchored purged+embargo WF train40/test20/step20/max8; NO-LOOKAHEAD regression "
                             "R1/R2/R3 PASS; retarget = registry base VERBATIM symbol-swap ONLY; filters SHARED "
                             "v51_families_q/v48_families_k parity by construction); cells: TRACKVWA-001 = "
                             "TRACKAS-013 x USDJPY (n_test 58 PF 7.54 exp_R 1.86 dd 0.62 sharpe 1.03), "
                             "TRACKVWA-002 = TRACKAK-015 x XAUUSD (n_test 56 PF 15.40 exp_R 1.49 dd 0.27 "
                             "sharpe 1.05), TRACKVWA-003 = TRACKAS-007 x XAGUSD (n_test 59 PF 16.35 exp_R 2.28 "
                             "dd 0.50 sharpe 1.74), TRACKVWA-004 = TRACKAK-005 x XAUUSD (n_test 15 THIN PF "
                             "367.58 exp_R 3.84 dd 0.02 sharpe 1.01 — thin-n flagged disclosed); promotion "
                             "still forward-gated R142/R145 (live n>=30 verdict UNCHANGED); FX/metals symbols "
                             "fail-closed zero-accrual until the 2026 store gap is repaired (owner fork); "
                             "own forward_start UNBOUND until first post-patch cycle observed verbatim "
                             "(lesson-26); never summed with historical 8,125,655")
''', 1)

    EX.write_text(txt)
    return True


def main():
    sha16 = build_spec()
    print("VWA spec written; sha16 =", sha16)
    changed = patch_executor(sha16)
    print("executor patched:", changed)
    sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
    import importlib
    import v14_executor as ex  # noqa: E402
    importlib.reload(ex)
    scens, meta = ex.select_scenarios({})
    print("composition:", len(scens), "| track_vwa:", meta.get("track_vwa"))
    assert meta.get("track_vwa") == TRACK_IDS_EXPECT, meta.get("track_vwa")
    print("BIND PATCH OK")


TRACK_IDS_EXPECT = ["TRACKVWA-001", "TRACKVWA-002", "TRACKVWA-003", "TRACKVWA-004"]

if __name__ == "__main__":
    main()

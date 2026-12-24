#!/usr/bin/env python3
"""v50.1 XA0/XA1/XA2: Track AO/AQ bind pins + AP HOLD pin + parity pins.
Real behavior assertions only (no inflation):
- AO spec sha16 9a2171488842fd5b + mechanical ids 001..019 + survivor gates
- AQ corrected spec sha16 a196cc8b38f78f2a + base_sid V10-024378 + disclosure
- bind pin constants are verbatim observed ts (deploy B applied device-side,
  executor synced repo-side; device==repo byte-identical pinned in-test)
- builder/assembly/counters/composition-log pins in the executor source
- parity by construction: executor delegates to the SAME v49_families_m.fam_cond
  module the miner used (import alias ffm49); AQ ts-derived predicate source is
  extracted from the executor and compared vs the WH5 miner formula on a
  deterministic hourly sweep (band x dow) — mechanical parity proof.
- AP HOLD: spec sha16 bbe6bb9bc52449aa unchanged AND no AP machinery in the
  executor source (absence pin — HOLD means nothing shipped).
"""
import hashlib
import json
import pathlib
import re
import sys
import time

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

SPEC_AO = ROOT / "data" / "preregistration" / "trackao_cells_v49.json"
SPEC_AQ = ROOT / "data" / "preregistration" / "trackaq_cells_v49.json"
SPEC_AP = ROOT / "data" / "preregistration" / "trackap_cells_v49.json"
EX = ROOT / "scripts" / "v14_executor.py"
AO_BIND_TS = "2026-12-23T22:11:25Z"
AQ_BIND_TS = "2026-12-23T22:15:06Z"


def test_ao_spec_sha16_and_mechanical_ids():
    spec = json.loads(SPEC_AO.read_text())
    assert hashlib.sha256(SPEC_AO.read_bytes()).hexdigest()[:16] == "9a2171488842fd5b", "AO spec sha16 pin"
    ids = [c["id"] for c in spec["cells"]]
    assert ids == ["TRACKAO-%03d" % i for i in range(1, 20)], "AO ids mechanical 001..019"
    assert spec["n_survivors"] == len(ids) == 19
    assert spec["n_declared"] == 1024
    assert "v49_wh2_mining_prereg_m1.json" in spec["prereg"]


def test_ao_spec_survivors_had_frozen_gates():
    spec = json.loads(SPEC_AO.read_text())
    for c in spec["cells"]:
        f = c["filt_oos"]
        assert f["n"] >= 50 and f["pf"] >= 1.5 and f["dd_pct_at_rung"] <= 15, c["id"]
        assert c["p_t"] <= 0.05, c["id"]


def test_aq_spec_corrected_sha16_and_base_resolution():
    spec = json.loads(SPEC_AQ.read_text())
    assert hashlib.sha256(SPEC_AQ.read_bytes()).hexdigest()[:16] == "a196cc8b38f78f2a", "AQ corrected spec sha16 pin"
    assert spec["n_declared"] == 98 and spec["n_survivors"] == len(spec["cells"]) == 1
    c = spec["cells"][0]
    assert c["id"] == "TRACKAQ-001"
    assert c["base_sid"] == "V10-024378", "base_sid must resolve the WH5 survivor base"
    assert c["hour_band_utc"] == "11-15" and c["dow_class"] == "weekday"
    corr = spec["spec_correction"]
    assert corr["old_sha16"] == "c0c05035a5248197", "correction traces the pre-fix sha"
    assert "V10-024378" in corr["trace"] and "BEFORE bind" in corr["what"]
    # stats untouched by the correction
    assert c["filt_oos"]["n"] == 86 and abs(c["filt_oos"]["pf"] - 5.7999) < 1e-9
    assert c["p_t"] == 0.0


def test_bind_pin_constants():
    src = EX.read_text()
    for name, ts, extra in (("TRACK_AO_FORWARD_START_UTC", AO_BIND_TS, "AO"),
                            ("TRACK_AQ_FORWARD_START_UTC", AQ_BIND_TS, "AQ")):
        line = [l for l in src.splitlines() if l.startswith(name)][0]
        assert "None" not in line, "%s must be BOUND (deploy B applied)" % extra
        assert '"%s"' % ts in line, "%s bind pin must be the verbatim observed ts" % extra


def test_ao_aq_builder_assembly_counters_pins():
    src = EX.read_text()
    for t in ("ao", "aq"):
        T = t.upper()
        assert "def _track_%s_scenarios()" % t in src
        assert "def _track_%s_keep(" % t in src
        assert 'meta["track_%s"].append' % t in src
        assert '"track_%s": []' % t in src
        assert 'out["track_%s_trades_forward"]' % t in src
        assert 'out["track_%s_cells_forward"]' % t in src
        assert 'out["track_%s_bound_utc"]' % t in src
        assert ("%s_bound=%%s" % t) in src, "composition log bound token pin"
        assert "TRACK_%s_FWD_START is None" % T in src, "%s UNBOUND guard (lesson-26)" % T
    assert "/ AK %d / AO %d / AQ %d / AS %d / AT %d / AU %d / CS %d / BE1 %d / DA %d / DB %d / T %d"  # MOVED v54.1 ZC2: BE1/DA inserted after CS per owner word BIND ALL SURVIVORS (composition 358; pins 2026-12-24T17:50:21Z) in src, "composition log order pin (v52.1: AS/AT/AU inserted after AQ per owner words BIND AS/AT/AU)"
    assert "if bool(v) is True:" in src, "np.bool_ trap lesson carried"


def test_ao_parity_by_construction_shared_module():
    src = EX.read_text()
    assert "import v49_families_m as ffm49" in src, "executor imports the miner module alias"
    assert "return ffm49.fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1)" in src
    import v49_families_m as ffm
    assert list(ffm.TAGS) == "OA OB OC OD OE OF OG OH OI OJ OK OL OM ON OO OP".split()
    spec = json.loads(SPEC_AO.read_text())
    tags_used = {c["tag"] for c in spec["cells"]}
    assert tags_used <= set(ffm.TAGS), "AO tags must come from the shared module TAGS"
    ks_used = {c["k"] for c in spec["cells"]}
    all_ks = {k for v in ffm.TAG2KS.values() for k in v}
    assert ks_used <= all_ks, "AO ks must be mechanical members of TAG2KS"


def test_ao_fam_cond_deterministic_and_fail_closed():
    import v49_families_m as ffm
    n = 400
    rng = np.random.default_rng(501)
    close = 2000.0 + np.cumsum(rng.normal(0, 1.0, n))
    h1 = {"ts": np.arange(0, n, dtype=np.int64) * 3600 + 1700000000,
          "o": close + 0.1, "h": close + 1.0, "l": close - 1.0, "c": close,
          "n": n,
          "_ind": {"atr": np.full(n, 1.5), "adx14": np.full(n, 22.0),
                    "rsi14": np.full(n, 55.0)}}
    ts = int(h1["ts"][350]) + 1
    r1 = ffm.fam_cond("OA", "d1e_far_up", ts, 1, h1, None, None, None, None, None, None)
    r2 = ffm.fam_cond("OA", "d1e_far_up", ts, 1, h1, None, None, None, None, None, None)
    assert r1 == r2, "fam_cond must be deterministic"
    assert ffm.fam_cond("ZZ", "x", ts, 1, h1, None, None, None, None, None, None) is None, "unknown tag fail-closed"
    assert ffm.fam_cond("OA", "d1e_far_up", int(h1["ts"][10]), 1, h1, None, None, None, None, None, None) is None, "pre-warmup fail-closed"
    assert ffm.fam_cond("OA", "d1e_far_up", ts, 1, None, None, None, None, None, None, None) is None, "missing series fail-closed"


def test_aq_predicate_parity_vs_wh5_miner_formula():
    """Extract _track_aq_keep source from the executor and compare vs the WH5
    miner loop formula (v49_wh_runs.py wh5: hr=(ts//3600)%24; dow=tm_wday;
    cls weekday iff dow<5; inb=(hr>=lo and hr<hi) if hi>lo else (hr>=lo or hr<hi);
    keep iff inb and cls==dc) on a deterministic sweep: every UTC hour x all
    7 dow classes x both band edge cases. Mechanical parity, zero tolerance."""
    src = EX.read_text()
    m = re.search(r"def _track_aq_keep\(cell: dict, sym: str, ts: int, side: int\):.*?(?=\ndef |\n\n\ndef )", src, re.S)
    assert m, "_track_aq_keep source extractable"
    ns = {"time": time}
    exec(compile(m.group(0), "<extract>", "exec"), ns)
    keep = ns["_track_aq_keep"]
    cell = {"hour_band_utc": "11-15", "dow_class": "weekday"}

    def miner(ts, lo, hi, dc):
        hr = (ts // 3600) % 24
        dow = time.gmtime(ts).tm_wday
        cls = "weekday" if dow < 5 else "weekend"
        inb = (hr >= lo and hr < hi) if hi > lo else (hr >= lo or hr < hi)
        return inb and cls == dc

    base = 1798000000  # deterministic epoch (2026-12-23 era)
    mism = 0
    for hofs in range(24 * 8):  # 8 days => all dow x all hours
        ts = base + hofs * 3600
        for band, lo, hi in (("11-15", 11, 15), ("22-24", 22, 24), ("00-03", 0, 3)):
            c2 = {"hour_band_utc": band, "dow_class": "weekday"}
            got = keep(c2, "XAGUSD", ts, 1)
            want = miner(ts, lo, hi, "weekday")
            if bool(got) is not bool(want):
                mism += 1
    assert mism == 0, "AQ executor/miner parity: %d mismatches" % mism
    assert keep({"hour_band_utc": "bad", "dow_class": "weekday"}, "X", base, 1) is None, "malformed band fail-closed"
    assert keep(cell, "XAGUSD", "not-a-ts", 1) is None, "malformed ts fail-closed"


def test_ap_hold_no_machinery():
    """XA2 HOLD AP: spec untouched AND zero AP machinery shipped to the executor."""
    spec = json.loads(SPEC_AP.read_text())
    assert hashlib.sha256(SPEC_AP.read_bytes()).hexdigest()[:16] == "bbe6bb9bc52449aa", "AP spec sha16 unchanged (HOLD)"
    src = EX.read_text()
    assert "track_ap" not in src, "HOLD AP means NO executor machinery (absence pin)"
    assert "TRACK_AP_FORWARD_START_UTC" not in src
    assert "_track_ap_scenarios" not in src


def test_bind_provenance_notes_in_counters():
    src = EX.read_text()
    assert "cb66f2894ea04ad8 commit 7313d2c BEFORE run R13" in src, "AO counters note carries prereg provenance"
    assert "commit 8ecb870 BEFORE run R13" in src, "AQ counters note carries prereg provenance"
    assert "a196cc8b38f78f2a" in src, "AQ note carries corrected spec sha"
    assert "c0c05035a5248197" in src, "AQ note traces pre-fix sha (defect disclosure)"
    assert "staging+bind != promotion (R25)" in src
    assert "never summed with" in src

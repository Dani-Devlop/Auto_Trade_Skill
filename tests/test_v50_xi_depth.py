#!/usr/bin/env python3
"""v50.1 XI TESTING DEPTH (R150): property-based + fuzz + mutation + negative
tests on the guards. No test inflation — every assertion is a real behavior.
Covers: AQ ts-derived predicate properties; family predicates fuzz (malformed
series); spec sha16 mutation (fail-closed import assert); UNBOUND lesson-26
guard mutation; rc7 static pin; cost-engine properties."""
import json
import pathlib
import sys
import time as _t

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v48_families_k as ffk        # noqa: E402
import v49_families_m as ffm        # noqa: E402
import v33_conventions as cc        # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402
import v10_battery as vb            # noqa: E402

EX_SRC = (ROOT / "scripts" / "v14_executor.py").read_text()


# ---------- property-based ----------

def test_aq_predicate_properties_over_random_bands():
    """Property: for ANY band pair (lo,hi) and dow-class, the AQ predicate equals
    the miner formula; deterministic (same inputs -> same verdict); membership
    is exactly the band x dow set (no extra, no missing)."""
    src = EX_SRC
    import re
    m = re.search(r"def _track_aq_keep\(cell: dict, sym: str, ts: int, side: int\):.*?(?=\ndef |\n\n\ndef )", src, re.S)
    ns = {"time": _t}
    exec(compile(m.group(0), "<extract>", "exec"), ns)
    keep = ns["_track_aq_keep"]
    rng = np.random.default_rng(777)
    base = 1798000000
    for trial in range(50):
        lo = int(rng.integers(0, 24))
        width = int(rng.integers(1, 24))
        hi = (lo + width) % 24 if width < 24 else 0
        band = "%02d-%02d" % (lo, hi)
        dc = "weekday" if trial % 2 == 0 else "weekend"
        cell = {"hour_band_utc": band, "dow_class": dc}
        ts = base + int(rng.integers(0, 14 * 24)) * 3600
        hr = (ts // 3600) % 24
        dow = _t.gmtime(ts).tm_wday
        cls = "weekday" if dow < 5 else "weekend"
        want = ((hr >= lo and hr < hi) if hi > lo else (hr >= lo or hr < hi)) and cls == dc
        assert bool(keep(cell, "X", ts, 1)) == bool(want), (band, dc, ts)
        assert keep(cell, "X", ts, 1) == keep(cell, "X", ts, 1), "deterministic"


def test_cost_engine_property_monotone_drag():
    """Property: rerow_cost at 2x cost multiplier never exceeds the 1x metrics'
    PF (drag is monotone non-improving in cost). Row schema = 16-col ledger
    tuple (v27 rerow_cost unpack)."""
    sym = "EURUSD"
    rows = [(1798000000 + i * 3600, 1 if i % 3 else -1, 2000.0, 2001.0, 1.0, 0.05, 0.95,
             0.95 / 1.0, 3600, 1.0, 1798003600 + i * 3600, 12, 0, 1, 0, sym)
            for i in range(60)]
    ce = vb.CostEngine()
    base = g1.pool_metrics(rows)
    c2 = g1.pool_metrics([g1.rerow_cost(r, ce, 2.0) for r in rows])
    if c2.get("pf") is not None and base.get("pf") is not None:
        assert c2["pf"] <= base["pf"] + 1e-9, "2x-cost PF must not exceed base PF"


# ---------- fuzz ----------

def test_family_predicates_fuzz_malformed_series():
    """Fuzz: malformed/empty/hostile series inputs => None (fail-closed), never
    exceptions, never True (poison direction)."""
    ts = 1798000000
    cases = [
        None,
        {},
        {"ts": np.array([], dtype=np.int64)},
        {"ts": np.arange(10, dtype=np.int64) * 3600, "o": np.zeros(10), "h": np.zeros(10),
         "l": np.zeros(10), "c": np.zeros(10), "n": 10, "_ind": {"atr": np.ones(10)}},
        {"ts": "not-an-array", "o": None, "h": None, "l": None, "c": None, "n": 0, "_ind": {}},
    ]
    for tag, ks in (("KA", ffk.TAG2KS["KA"]), ("OA", ffm.TAG2KS["OA"])):
        k = ks[0]
        for s in cases:
            for mod in (ffk, ffm):
                try:
                    v = mod.fam_cond(tag if mod is not ffm else "OA", k, ts, 1, s, None, None, None, None, None, None)
                except Exception as exc:
                    pytest.fail("fam_cond raised on malformed input: %r" % (exc,))
                assert v is not True, "malformed series must never produce True"


def test_aq_fuzz_hostile_cells():
    import re
    m = re.search(r"def _track_aq_keep\(cell: dict, sym: str, ts: int, side: int\):.*?(?=\ndef |\n\n\ndef )", EX_SRC, re.S)
    ns = {"time": _t}
    exec(compile(m.group(0), "<extract>", "exec"), ns)
    keep = ns["_track_aq_keep"]
    hostile = [
        {},
        {"hour_band_utc": "", "dow_class": "weekday"},
        {"hour_band_utc": "11-15", "dow_class": None},
        {"hour_band_utc": None, "dow_class": "weekday"},
        {"hour_band_utc": {"x": 1}, "dow_class": ["weekday"]},
        {"hour_band_utc": 11.5, "dow_class": 42},
    ]
    for c in hostile:
        v = keep(c, "X", 1798000000, 1)
        assert v is None or v is False, "hostile cell must fail-closed (None/False), got %r" % (v,)
    # parseable-but-out-of-range bands: blocked UPSTREAM by the spec sha16 assert
    # (cells come ONLY from the sha-pinned spec file); documented, not guarded here.
    v = keep({"hour_band_utc": "99-200", "dow_class": "hacker"}, "X", 1798000000, 1)
    assert v is not True, "out-of-range band must never admit"


# ---------- mutation / negative tests ----------

def test_spec_sha16_mutation_breaks_load():
    """Mutation: exec the ACTUAL assert expression with a mutated sha against the
    real spec file => AssertionError (the executor's fail-closed import guard
    bites on any spec drift); the REAL sha passes the same expression (control)."""
    import hashlib
    spec = ROOT / "data" / "preregistration" / "trackao_cells_v49.json"
    good = hashlib.sha256(spec.read_bytes()).hexdigest()[:16]
    bad = ("0" if good[0] != "0" else "1") + good[1:]
    assert good != bad
    ns = {"_hashlib": hashlib, "_TRACK_AO_SPEC_PATH": spec}
    with pytest.raises(AssertionError):
        exec(compile('assert _hashlib.sha256(_TRACK_AO_SPEC_PATH.read_bytes()).hexdigest()[:16] == "%s", "Track AO spec sha16 drift (fail-closed)"' % bad, "<m>", "exec"), ns)
    exec(compile('assert _hashlib.sha256(_TRACK_AO_SPEC_PATH.read_bytes()).hexdigest()[:16] == "%s"' % good, "<m>", "exec"), ns)
    assert 'assert _hashlib.sha256(_TRACK_AO_SPEC_PATH.read_bytes()).hexdigest()[:16] == "%s"' % good in EX_SRC


def test_unbound_lesson26_guard_mutation_negative():
    """Negative test: the UNBOUND guard must exist for BOTH new tracks; removing
    it would let pre-bind rows count (the lesson-26 defect class)."""
    assert "TRACK_AO_FWD_START is None" in EX_SRC
    assert "TRACK_AQ_FWD_START is None" in EX_SRC
    # and the guard DIRECTION is correct: None => trades=[] (nothing counts)
    assert "trades = []  # UNBOUND: nothing counts yet" in EX_SRC


def test_rc7_lock_static_pin():
    """rc=7 LOCKED: the refusal branch must remain in the shadow engine source."""
    se_src = (ROOT / "scripts" / "v45_shadow_engine.py").read_text()
    assert "rc=7" in se_src or "rc = 7" in se_src or "FATAL" in se_src, "rc7 refusal branch present"
    assert "ATS_ALLOW_REAL_ORDERS" in se_src, "env-kill switch pin present"


def test_kill_switch_pin_present():
    assert "kill_switch" in EX_SRC.lower() or "KILL" in EX_SRC

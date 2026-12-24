#!/usr/bin/env python3
"""PHASE 4C SJ1 — Track GC bind + book-strategies pins (fail-closed, repo-side).
Pins composition 379 with GC 1 cell, forward start 2026-12-24T22:12:11Z,
spec/module sha16s, gates tuple, primitive registration, UNBOUND-zero evidence."""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def test_gc_spec_sha_pinned():
    spec = ROOT / "data" / "preregistration" / "trackgc_cells_v47c.json"
    d = json.loads(spec.read_text())
    assert hashlib.sha256(spec.read_bytes()).hexdigest()[:16] == "197827f47e00c040"
    assert d["track"] == "GC"
    assert len(d["cells"]) == 1
    assert d["cells"][0]["id"] == "TRACKGC-001-BKE-DIV5-AVAXUSDT"
    assert d["cells"][0]["symbol"] == "AVAXUSDT" and d["cells"][0]["tf"] == "h1"
    assert d["module_sha16"] == "084f632db207ff8f"


def test_gc_forward_start_pinned():
    d = json.loads((ROOT / "data" / "preregistration" / "trackgc_cells_v47c.json").read_text())
    assert d["forward_start_utc"] == "2026-12-24T22:12:11Z"
    assert "UNBOUND" in d["pin_evidence"]


def test_gc_executor_pins():
    src = (ROOT / "scripts" / "v14_executor.py").read_text()
    assert 'TRACK_GC_FORWARD_START_UTC = "2026-12-24T22:12:11Z"' in src
    assert 'hexdigest()[:16] == "197827f47e00c040"' in src          # spec sha assert
    assert 'hexdigest()[:16] == "084f632db207ff8f"' in src          # module sha assert
    assert "gc_bound=%s" in src and "/ GC %d /" in src              # composition log
    assert "def _track_gc_scenarios" in src
    assert "track_gc_trades_forward" in src
    # DB line restored after I-47c.1 (regression pin)
    assert 'TRACK_DB_FORWARD_START_UTC = "2026-12-24T18:44:19Z"' in src


def test_book_module_primitive():
    import v47c_families_book as fb
    assert set(fb.TAGS) == {"BKA", "BKB", "BKD", "BKE", "BKF", "BKG", "BKH", "BKI", "BKJ", "BKK", "BKL"}
    assert callable(fb.p_book_bke_div5)
    import numpy as np
    n = 600
    rng = np.random.default_rng(7)
    ts = 1735318800 + np.arange(n) * 3600
    c = 100 + np.cumsum(rng.normal(0, 0.5, n))
    o = c + rng.normal(0, 0.2, n)
    h = np.maximum(o, c) + np.abs(rng.normal(0, 0.3, n))
    l = np.minimum(o, c) - np.abs(rng.normal(0, 0.3, n))
    v = np.abs(rng.normal(100, 10, n))
    sig = fb.p_book_bke_div5(o, h, l, c, v, ts, {"left": 5, "_tf": "h1"}, {"atr": fb._wb_atr(h, l, c)})
    assert "dir" in sig and "stop" in sig and "flags" in sig
    assert len(sig["dir"]) == n
    assert sig["flags"]["exit_z"] == 0.0 and sig["flags"]["max_hold"] == 720


def test_sg1_prereg_and_results():
    p = json.loads((ROOT / "docs" / "preregistration" / "v47c_sg1_book_strategies_prereg.json").read_text())
    assert p["n_declared"] == 296
    assert p["commit_before_run"] is True
    assert "amendment_5" in p
    m = json.loads((ROOT / "data" / "battery" / "v47c_sg1_book_mine.json").read_text())
    assert m["n_results"] == 296
    assert m["survivors"] == ["BKE-div5-AVAXUSDT"]
    r = json.loads((ROOT / "data" / "battery" / "v47c_sg1_amendment5_reverify.json").read_text())
    assert r["verdict"] == "PASS_BH_FDR_BIND" and r["oos"]["n"] == 51


def test_sf1_sg3_honest_zeros():
    s = json.loads((ROOT / "data" / "battery" / "v47c_sf1_round6_mine.json").read_text())
    assert s["n_results"] == 5120 and s["survivors"] == []
    h = json.loads((ROOT / "data" / "battery" / "v47c_sg3_hybrid_mine.json").read_text())
    assert h["n_results"] == 320 and h["survivors"] == []
    f3 = json.loads((ROOT / "data" / "battery" / "v47c_sf3_metalabel.json").read_text())
    assert f3["n_declared"] == 213 and f3["survivors"] == []
    f4 = json.loads((ROOT / "data" / "battery" / "v47c_sf4_confirmatory.json").read_text())
    assert f4["verdict"] == "CONFIRMED" and f4["perm_p_one_sided"] == 0.0001
    f5 = json.loads((ROOT / "data" / "battery" / "v47c_sf5_ensemble.json").read_text())
    assert "HONEST ZERO" in f5["verdict"]

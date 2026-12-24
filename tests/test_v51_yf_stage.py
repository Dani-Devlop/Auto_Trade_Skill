"""PHASE 3Y (v51.1) YF STAGING PINS (INERT; R55/R25/lesson-26): spec sha16s,
mechanical ids, shared-module predicates, prereg sha16, composition UNCHANGED
299 (INERT staging adds NO executor cells), executor-absence pins, honest
zeros (YF3/YF4/YF5/YF8), meta-label determinism, RVOL drift disclosure."""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def _sha16(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()[:16]


def test_as_spec_frozen_inert():
    p = ROOT / "data/preregistration/trackas_cells_v51.json"
    assert _sha16(p) == "c8939121535e2e80"
    spec = json.loads(p.read_text())
    assert spec["n_survivors"] == 18 and len(spec["cells"]) == 18
    assert [c["id"] for c in spec["cells"]] == ["TRACKAS-%03d" % i for i in range(1, 19)]
    assert spec["prereg_sha16"] == "8f46abb730d4d64c"
    import v51_families_q as ffq
    for c in spec["cells"]:
        assert c["tag"] in ffq.TAGS and c["k"] in ffq.TAG2KS[c["tag"]]


def test_at_spec_frozen_inert_with_drift_disclosure():
    p = ROOT / "data/preregistration/trackat_cells_v51.json"
    assert _sha16(p) == "e9ce7255136a4c21"
    spec = json.loads(p.read_text())
    assert spec["n_survivors"] == 2 and len(spec["cells"]) == 2
    assert "COMPUTABILITY ZERO" in spec["drift_disclosure"]
    import v51_regime_rvol as rv
    import v10_battery as vb
    s = vb.load_series("XAGUSD", "h1")
    s["_ind"] = vb.indicators(s)
    st, fr = rv.vol_state(s, int(s["ts"][600]))
    assert st in ("vol_lo", "vol_mid", "vol_hi") and fr in ("fresh", "stale")


def test_au_spec_frozen_deterministic_weights():
    p = ROOT / "data/preregistration/trackau_cells_v51.json"
    assert _sha16(p) == "2ecb5b40d776eafe"
    spec = json.loads(p.read_text())
    assert len(spec["weights_w6_plus_bias"]) == 7
    assert spec["cells"][0]["threshold"] == 0.5
    assert spec["gate"] == "PASS" and spec["auc_cv"] >= 0.60
    assert sum(1 for a in spec["folds_auc"] if a >= 0.55) >= 3


def test_executor_inert_absence_pins():
    src = (ROOT / "scripts/v14_executor.py").read_text()
    for needle in ("TRACK_AS", "TRACKAS", "TRACK_AT", "TRACKAT", "TRACK_AU", "TRACKAU"):
        assert needle not in src, "INERT violation: %s found in executor" % needle
    # composition unchanged
    import v14_executor as ex
    scens, meta = ex.select_scenarios({})
    assert len(scens) == 299  # composition 299 verbatim (staging INERT)


def test_yf_honest_zeros_verbatim():
    run = json.loads((ROOT / "data/battery/v51_yf_research_runs.json").read_text())
    assert run["sections"]["yf3"]["survivors"] == []
    assert run["sections"]["yf4"]["survivors"] == []
    assert run["sections"]["yf5"]["survivors"] == []
    yf8 = run["sections"]["yf8"]
    assert yf8["pass"] is False and yf8["gates"]["n"] > 0  # honest verdict on real rows

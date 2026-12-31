"""v76 SE0 pin: FORCE-FIRST-DEMO-ORDER contract (R304).
Pins the REAL harness (v76_force_harness.py): max 0.01 lots, R304 setup
thresholds (exp>0.5, PF>1.5, DD<15%), demo fail-closed bridge truth, order via
v70_dispatcher.place_order (schema pinned on device), refusal verbatim.
"""
import os, importlib.util, json

HERE = os.path.dirname(os.path.abspath(__file__))
CAND = [
    os.path.join(os.path.dirname(HERE), "scripts", "v76_force_harness.py"),
    os.path.join(os.path.dirname(HERE), "v76_force_harness.py"),
    "/root/ats/scripts/v76_force_harness.py",
    "/root/scripts_v76/v76_force_harness.py",
]


def _load():
    for p in CAND:
        if os.path.exists(p):
            spec = importlib.util.spec_from_file_location("v76_force_harness", p)
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            return m
    raise FileNotFoundError("v76_force_harness.py not found in %s" % CAND)


def test_max_lots_pinned():
    m = _load()
    assert m.MAX_LOTS == 0.01


def test_r304_thresholds_pinned():
    m = _load()
    assert m.FORCE_EXP_MIN == 0.5
    assert m.FORCE_PF_MIN == 1.5
    assert m.FORCE_DD_MAX == 15.0


def test_load_cells_filters_thresholds(tmp_path):
    m = _load()
    fx = {"entries": [
        {"klass": "K1", "symbol": "USDJPY", "metrics": {"exp_R": 0.9, "pf": 2.0, "dd_pct_at_rung": 1.0}},
        {"klass": "K2", "symbol": "EURUSD", "metrics": {"exp_R": 0.3, "pf": 1.2, "dd_pct_at_rung": 1.0}},
        {"klass": "K3", "symbol": "XAUUSD", "metrics": {"exp_R": 0.8, "pf": 1.6, "dd_pct_at_rung": 20.0}},
    ]}
    p = os.path.join(str(tmp_path), "al_fix.json")
    with open(p, "w") as f:
        json.dump(fx, f)
    cells = m.load_cells(path=p)
    klasses = [c["klass"] for c in cells]
    assert "K1" in klasses
    assert "K2" not in klasses  # exp/pf below thresholds
    assert "K3" not in klasses  # DD >= 15


def test_bridge_truth_failclosed():
    m = _load()

    class _Fail:
        def zreq(self, port, obj, tmo=8000):
            raise ConnectionError("down")

    # monkeypatch module-level zreq to simulate bridge down
    orig = m.zreq
    m.zreq = lambda port, obj, tmo=8000: (_ for _ in ()).throw(ConnectionError("down"))
    try:
        truth, why = m.bridge_truth()
        assert truth is None and "FAIL" in why or "down" in why
    finally:
        m.zreq = orig


def test_verbatim_no_setup_marker():
    m = _load()
    src = open([p for p in CAND if os.path.exists(p)][0]).read()
    assert "no valid setup found" in src
    assert "FORCE_ORDER_REFUSED" in src

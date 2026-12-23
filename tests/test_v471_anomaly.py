"""v47.1 UA4 — anomaly monitor rules (A4.1-A4.4) pin real behavior."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def _load_mon():
    """Extract the pure monitor functions without executing the artifact script."""
    src = (ROOT / "scripts" / "v471_ua4_ub4.py").read_text()
    cut = src.index("def parse_ts")
    end = src.index("def np_med")
    body = "import datetime as dt\nimport json\n" + src[cut:end] + "def np_med(xs):\n    xs = sorted(xs)\n    n = len(xs)\n    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2.0\n\n\ndef np_mad(xs):\n    m = np_med(xs)\n    return np_med([abs(x - m) for x in xs])\n"
    ns = {}
    exec(compile(body, "v471_ua4_monitor", "exec"), ns)
    return ns["detect_anomalies"]


detect_anomalies = _load_mon()


def _ev(**kw):
    base = {"event": "EXIT", "symbol": "XAUUSD", "exit_label": "SL",
            "quotes_label": "BROKER_DEMO_M1", "utc": "2026-12-23T00:00:00Z"}
    base.update(kw)
    return base


BASE = [-1.2, -1.0, -0.9, -1.1, -0.8, -1.3]  # nonzero MAD spread


def test_a41_real_quote_outlier_fires():
    real = [_ev(pnl_r=BASE[i], utc="2026-12-23T00:0%d:00Z" % i) for i in range(6)]
    real.append(_ev(pnl_r=8.0, exit_label="TP", utc="2026-12-23T00:10:00Z"))
    anoms, mock = detect_anomalies(real)
    assert any(a["rule"] == "A4.1_slippage_outlier" for a in anoms)
    assert mock == 0


def test_a41_mock_label_not_alerted():
    # same outlier pattern but labeled EXCHANGE_M1 (sandbox arm) -> disclosed count, not alert
    evs = [_ev(pnl_r=BASE[i], quotes_label="EXCHANGE_M1", utc="2026-12-23T00:0%d:00Z" % i)
           for i in range(6)]
    evs.append(_ev(pnl_r=8.0, quotes_label="EXCHANGE_M1", exit_label="TP",
                   utc="2026-12-23T00:10:00Z"))
    anoms, mock = detect_anomalies(evs)
    assert not any(a["rule"] == "A4.1_slippage_outlier" for a in anoms)
    assert mock == 1


def test_a41_no_fire_below_threshold():
    real = [_ev(pnl_r=BASE[i], utc="2026-12-23T00:0%d:00Z" % i) for i in range(6)]
    real.append(_ev(pnl_r=-1.5, exit_label="TP", utc="2026-12-23T00:10:00Z"))  # ~3 MAD
    anoms, _mock = detect_anomalies(real)
    assert not any(a["rule"] == "A4.1_slippage_outlier" for a in anoms)


def test_a42_fill_rate_drift():
    baseline = [_ev(event="SKIP", reason="DAILY_CAP") for _ in range(40)]
    baseline += [_ev(event="SKIP", reason="NO_FILL_DATA") for _ in range(8)]  # 16.7% baseline
    recent = [_ev(event="SKIP", reason="NO_FILL_DATA") for _ in range(50)]    # 100% recent
    anoms, _mock = detect_anomalies(baseline + recent)
    assert any(a["rule"] == "A4.2_fill_rate_drift" for a in anoms)


def test_a42_no_drift_when_stable():
    evs = [_ev(event="SKIP", reason="NO_FILL_DATA") for _ in range(25)]
    evs += [_ev(event="SKIP", reason="DAILY_CAP") for _ in range(25)]
    anoms, _mock = detect_anomalies(evs)
    assert not any(a["rule"] == "A4.2_fill_rate_drift" for a in anoms)


def test_a43_dd_spike():
    eqs = [10000.0] * 5 + [9700.0, 9400.0, 9100.0, 8800.0, 8600.0]  # 14% off peak
    evs = [_ev(equity_after=e) for e in eqs]
    anoms, _mock = detect_anomalies(evs)
    assert any(a["rule"] == "A4.3_dd_spike" for a in anoms)


def test_a43_no_spike_small_dd():
    eqs = [10000.0] * 5 + [9900.0, 9850.0]  # 1.5% dd
    evs = [_ev(equity_after=e) for e in eqs]
    anoms, _mock = detect_anomalies(evs)
    assert not any(a["rule"] == "A4.3_dd_spike" for a in anoms)


def test_a44_signal_drought():
    evs = [_ev(event="SIGNAL_SEEN", quotes_label="BROKER_DEMO_M1",
               utc="2026-12-23T00:00:00Z")]
    evs.append(_ev(event="EXIT", utc="2026-12-23T07:30:00Z"))  # 7.5h later
    anoms, _mock = detect_anomalies(evs)
    assert any(a["rule"] == "A4.4_signal_drought" for a in anoms)


def test_a44_no_drought_when_flow_continuous():
    evs = [_ev(event="SIGNAL_SEEN", quotes_label="BROKER_DEMO_M1",
               utc="2026-12-23T00:00:00Z")]
    evs.append(_ev(event="SIGNAL_SEEN", quotes_label="BROKER_DEMO_M1",
                   utc="2026-12-23T02:00:00Z"))
    evs.append(_ev(event="EXIT", utc="2026-12-23T02:30:00Z"))
    anoms, _mock = detect_anomalies(evs)
    assert not any(a["rule"] == "A4.4_signal_drought" for a in anoms)


def test_committed_artifact_structure():
    p = ROOT / "data" / "battery" / "v471_ua4_ub4.json"
    assert p.exists(), "UA4 artifact missing"
    d = json.loads(p.read_text())
    assert d["schema"] == "v471-UA4-UB4"
    assert set(d["ua4_rules"]) == {
        "A4.1 slippage outlier >4 MAD (SL/TP fills, per-symbol)",
        "A4.2 fill-rate drift NO_FILL_DATA >0.5 and >2x baseline (last-50 skips)",
        "A4.3 DD spike >12% pre-kill-switch warning",
        "A4.4 real-quote signal drought >=6h"}
    assert isinstance(d["ua4_anomalies"], list)
    # the live-device run found the genuine crypto NO_FILL_DATA drift
    assert any(a["rule"] == "A4.2_fill_rate_drift" for a in d["ua4_anomalies"])

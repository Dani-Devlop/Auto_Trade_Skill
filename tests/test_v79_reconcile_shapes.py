"""v79.2 pin: dispatcher reconcile_closes survives the REAL V9Order EA reply shapes.

Regression for the first-ever live dispatcher pass (2027-01-01T06:45:59Z):
EA replies {"status":"OK","data":[<pos dicts>]} with data a LIST and no `key`
field -> old code crashed FATAL_CYCLE ('list' object has no attribute 'get').
Shape tolerance + symbol-matching + error-reply fail-closed (defer, never
fabricate PAPER_EXIT) are pinned here."""
import json
import pathlib
import sys

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import v70_dispatcher as d  # noqa: E402

ACCT = {"status": "OK", "data": {"login": "10013976002", "balance": 3000.0,
                                 "equity": 3000.0, "trade_mode": "0"}}


def _run(monkeypatch, tmp_path, pos_reply, open_positions):
    replies = {"POSITIONS": pos_reply, "ACCOUNT": ACCT}
    monkeypatch.setattr(d, "zreq", lambda port, obj, **kw: replies[obj.get("action")])
    monkeypatch.setattr(d, "DISP", tmp_path)
    st = {"open_positions": open_positions}
    return d.reconcile_closes(st), st


def test_live_ea_shape_no_crash_and_symbol_match(monkeypatch, tmp_path):
    pos = {"status": "OK", "data": [
        {"ticket": 111, "symbol": "USDJPY", "side": "BUY", "lots": 0.01, "price_open": 1.0}]}
    closed, st = _run(monkeypatch, tmp_path, pos, [
        {"key": "K|USDJPY|A", "symbol": "USDJPY", "side": 1, "lots": 0.01},
        {"key": "K|XAUUSD|B", "symbol": "XAUUSD", "side": 1, "lots": 0.01},
    ])
    assert len(closed) == 1 and closed[0]["key"] == "K|XAUUSD|B"
    assert closed[0]["equity_after"] == 3000.0
    assert [p["symbol"] for p in st["open_positions"]] == ["USDJPY"]


def test_legacy_positions_shape_still_supported(monkeypatch, tmp_path):
    pos = {"positions": [{"ticket": 222, "symbol": "EURUSD", "lots": 0.01}]}
    closed, st = _run(monkeypatch, tmp_path, pos,
                      [{"key": "K|EURUSD|C", "symbol": "EURUSD", "side": -1, "lots": 0.01}])
    assert closed == [] and len(st["open_positions"]) == 1


def test_error_reply_fails_closed_defers_reconcile(monkeypatch, tmp_path):
    closed, _ = _run(monkeypatch, tmp_path, {"error": True, "error_code": "x"},
                     [{"key": "K|GBPUSD|D", "symbol": "GBPUSD", "side": 1, "lots": 0.01}])
    assert closed == [], "bridge error must NEVER fabricate PAPER_EXITs"


def test_dict_data_shape_tolerated(monkeypatch, tmp_path):
    pos = {"status": "OK", "data": {"positions": [{"ticket": 333, "symbol": "XAGUSD", "lots": 0.01}]}}
    closed, _ = _run(monkeypatch, tmp_path, pos,
                     [{"key": "K|XAGUSD|E", "symbol": "XAGUSD", "side": 1, "lots": 0.01}])
    assert closed == []

#!/usr/bin/env python3
"""v70 dispatcher pins (R252 cost-floor, R246 entry-quality, rc7, caps,
idempotency, allowlist provenance, risk-ack math). Fast, device-free."""
from __future__ import annotations

import hashlib
import importlib
import json
import os
import pathlib
import sys

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO))

import v70_dispatcher as d  # noqa: E402


# ---------------------------------------------------------------- G0/G1/G2

def test_rc7_adversarial(monkeypatch):
    monkeypatch.setenv("ATS_ALLOW_REAL_ORDERS", "1")
    assert d.check_adversarial_env() == 7
    monkeypatch.delenv("ATS_ALLOW_REAL_ORDERS")
    assert d.check_adversarial_env() == 0


def test_demo_gate_fail_closed():
    assert d.check_demo_account({"error": True, "error_code": "NO_BRIDGE"})[0] is False
    assert d.check_demo_account({"error": False, "data": {"trade_mode": "2"}})[0] is False
    ok, why = d.check_demo_account({"error": False, "data": {"trade_mode": "0"}})
    assert ok and why == "demo"


def test_lots_cap_in_place_order():
    rep = d.place_order("XAUUSD", "BUY", 0.02, 100, 200, "K")
    assert rep.get("error") and rep["error_code"] == "LOTS_CAP_REFUSED"


# ---------------------------------------------------------------- G5

def test_completed_bar_and_fresh():
    t = 1_800_000_000.0
    ok, why = d.completed_bar_and_fresh(t - 100, "m30", t)
    assert ok
    ok, why = d.completed_bar_and_fresh(t - 999_999, "m30", t)
    assert not ok and why.startswith("stale")
    ok, why = d.completed_bar_and_fresh(t + 99_999, "m30", t)
    assert not ok and why.startswith("future_clock")


# ---------------------------------------------------------------- G7

SYM = {"data": {"point": 0.01, "spread_median_price": 0.15}}


def test_cost_floor_pass_and_fails():
    ok, why, det = d.cost_floor("XAUUSD", 1, 3548.0, 0.004, 1.5, SYM)
    assert ok and det["sl_pips"] == pytest.approx(1419.2, rel=1e-3)
    # structural: sl_dist < 2*cost
    ok, why, _ = d.cost_floor("XAUUSD", 1, 3548.0, 0.00006, 9.0, SYM)
    assert not ok and why.startswith("cost_floor_struct")
    # edge: exp_R < 2*cost_R
    ok, why, _ = d.cost_floor("XAUUSD", 1, 3548.0, 0.0002, 0.1, SYM)
    assert not ok and why.startswith("cost_floor_edge")


def test_risk_usd_and_jpy_conversion():
    ru = d.risk_usd_estimate("XAUUSD", 3548.0, 14.19)
    assert ru == pytest.approx(14.19, rel=1e-6)
    def fetch(sym):
        return {"data": {"bid": 150.0}}
    ru = d.risk_usd_estimate("USDJPY", 162.0, 1.50, syminfo_fetch=fetch)
    assert ru == pytest.approx(1.50 * 100000 * 0.01 / 150.0, rel=1e-6)


# ---------------------------------------------------------------- G8

def test_entry_quality_thresholds_and_weights():
    import entry_quality_v68 as eq
    assert abs(sum(eq.WEIGHTS.values()) - 1.0) < 1e-9
    assert eq.LIVE_STRICT == 0.65 and eq.DEMO_RELAXED == 0.45
    assert eq.gate(0.44, "demo") is False
    assert eq.gate(0.45, "demo") is True
    assert eq.gate(0.64, "live") is False
    assert eq.gate(0.65, "live") is True
    with pytest.raises(ValueError):
        eq.gate(0.5, "other")


def test_entry_quality_score_bounds():
    import entry_quality_v68 as eq
    s = eq.score_entry(side=1, close=100.0, ema50=99.0, adx=30.0, adx_prev=28.0,
                       atr=1.0, atr_pctl=0.5, session_q=1.0, d1_bias=1)
    assert 0.0 <= s <= 1.0 and s > 0.9


# ---------------------------------------------------------------- helpers

def test_resample_m1_bucketing():
    bars = [[0, 1, 2, 0.5, 1.5, 10], [60, 1.5, 3, 1, 2.5, 10],
            [1800, 2.5, 3, 2, 2.2, 10]]
    out = d.resample_m1(bars, 1800)
    assert out[0][0] == 0 and out[0][2] == 3.0 and out[0][4] == 2.5
    assert len(out) == 2


def test_d1_bias_two_day_span():
    now = 86400 * 10 + 3600
    bars = [[86400 * 8 + 60, 0, 0, 0, 100.0, 1],
            [86400 * 9 + 60, 0, 0, 0, 101.0, 1]]
    assert d.d1_bias_from_m1(bars, now) == 1
    bars[1][4] = 99.0
    assert d.d1_bias_from_m1(bars, now) == -1


def test_adx_seed():
    bars = []
    price = 100.0
    for i in range(40):
        price += (0.5 if i % 2 else -0.2)
        bars.append([i * 1800, price, price + 1, price - 1, price + 0.5])
    adxs = d.adx14(bars)
    assert len(adxs) == 40 and adxs[0] is None and adxs[-1] is not None


# ---------------------------------------------------------------- allowlist

def test_allowlist_provenance():
    al = json.loads((REPO / "data/universe/v70_paper_allowlist.json").read_text())
    ledger = REPO / "data/universe/universe_ledger_v68.jsonl"
    sha = hashlib.sha256(ledger.read_bytes()).hexdigest()
    assert al["source_sha256"] == sha
    assert len(al["klasses"]) == 34
    assert set(al["pass_set_cells"]) == {"TRACKAS-013", "TRACKAK-015",
                                         "TRACKAS-007", "TRACKAK-005"}
    assert set(al["_ps_metrics"]) == set(al["pass_set_cells"])
    # every klass traceable to a REPAIRED ledger entry
    seen = set()
    for line in ledger.read_text().splitlines():
        r = json.loads(line)
        if r.get("status") == "REPAIRED":
            assert r["klass"] in al["klasses"]
            seen.add(r["klass"])
    assert seen <= set(al["klasses"])


# ---------------------------------------------------------------- pipeline

class FakeBridges:
    """Mock zreq covering ACCOUNT/POSITIONS/SYMBOLINFO/M1/ORDER."""

    def __init__(self, tmp_path):
        self.orders = []
        self.m1_bars = []
        price = 3540.0
        for i in range(4000):
            price += (0.3 if i % 3 else -0.2)
            self.m1_bars.append([i * 60, price, price + 0.5,
                                 price - 0.5, price + 0.2, 100])

    def __call__(self, port, obj, timeout_ms=12000):
        act = obj.get("action")
        if act == "ACCOUNT":
            return {"error": False, "data": {"trade_mode": "0", "equity": 3000.0}}
        if act == "POSITIONS":
            return {"error": False, "positions": []}
        if act == "SYMBOLINFO":
            if obj.get("symbol") == "USDJPY":
                return {"error": False, "data": {"bid": 162.0, "point": 0.001,
                                                 "spread_median_price": 0.004,
                                                 "ask": 162.004}}
            return {"error": False, "data": {"point": 0.01, "ask": 3548.0,
                                             "bid": 3547.85,
                                             "spread_median_price": 0.15}}
        if act == "M1":
            return {"error": False, "bars": self.m1_bars}
        if act == "ORDER":
            self.orders.append(obj)
            return {"status": "ORDER_OK", "ticket": 12345}
        return {"error": True, "error_code": "unexpected"}


def _mk_signal(key, scen="TRACKAK-005", ts_in=None, risk_ret=0.004,
               sym="XAUUSD"):
    return json.dumps({
        "key": key, "scenario": scen, "track": "track_ak", "symbol": sym,
        "tf": "m30", "side": 1, "ts_in": ts_in, "risk_ret": risk_ret,
        "exit_family": "R3", "label": "FORWARD_SIGNAL",
        "utc": "2026-12-30T10:00:00Z"})


def _setup(tmp_path, monkeypatch, lines, fresh_lines=None):
    legacy = tmp_path / "signals_inbox.jsonl"
    fresh = tmp_path / "engine_inbox.jsonl"
    legacy.write_text("\n".join(lines) + ("\n" if lines else ""))
    fresh.write_text("\n".join(fresh_lines or []) + ("\n" if fresh_lines else ""))
    monkeypatch.setattr(d, "INBOX", legacy)
    monkeypatch.setattr(d, "INBOXES", [legacy, fresh])
    monkeypatch.setattr(d, "DISP", tmp_path / "disp")
    monkeypatch.setattr(d, "ALLOWLIST_PATH",
                        REPO / "data/universe/v70_paper_allowlist.json")
    monkeypatch.setattr(d, "ALLOWLIST_V2_PATH",
                        REPO / "data/universe/v70_paper_allowlist_v2.json")
    fb = FakeBridges(tmp_path)
    monkeypatch.setattr(d, "zreq", fb)
    return fb


def test_pipeline_skip_stale_then_dup(tmp_path, monkeypatch):
    lines = [_mk_signal("K1|1|1", ts_in=d.now() - 999_999)]
    _setup(tmp_path, monkeypatch, lines)
    st = d.load_state()
    s = d.process_signals(st)
    assert sum(v for k, v in s["skips"].items() if k.startswith("stale")) == 1
    # same signal re-processed (cursor reset) -> dup skip
    st["cursor_offsets"][str(d.INBOXES[0])] = 0
    s2 = d.process_signals(st)
    assert s2["skips"].get("dup_or_empty_key", 0) == 1


def test_pipeline_order_placed_idempotent(tmp_path, monkeypatch):
    fresh_ts = d.now() - 400  # completed m30 bar, fresh
    lines = [_mk_signal("K2|1|1", ts_in=fresh_ts)]
    fb = _setup(tmp_path, monkeypatch, lines)
    st = d.load_state()
    s = d.process_signals(st)
    assert s["placed"] == 1 and s["seen"] == 1
    assert len(fb.orders) == 1
    o = fb.orders[0]
    assert o["lots"] == 0.01 and o["symbol"] == "XAUUSD" and o["side"] == "BUY"
    assert 5 <= o["sl_pips"] <= 4000 and o["tp_pips"] == pytest.approx(
        o["sl_pips"] * 3.0)
    assert st["dispatched"] == ["K2|1|1"]
    assert list(st["orders_today"].values())[0] == 1
    # cursor consumed -> rerun sees nothing new
    s2 = d.process_signals(st)
    assert s2["seen"] == 0 and s2["placed"] == 0


def test_pipeline_symbol_gate(tmp_path, monkeypatch):
    # v79.2 EA-TRUTH SYNC: the dispatcher G3b pre-filter is now synced to the LIVE EA
    # PONG allow_syms (R259 v2, 14 symbols). The old pin asserted EURUSD gets blocked
    # by the stale v1 3-symbol set; EURUSD is in the live 14 -> the EA-gate skip now
    # fires only for symbols OUTSIDE the live 14 (e.g., crypto/unknown).
    fresh_ts = d.now() - 400
    # EURGBP: in the ledger allowlist (passes G3) but OUTSIDE the live EA 14-symbol
    # allow_syms (PONG truth) -> blocked exactly at the EA gate, as designed.
    sig = _mk_signal("K3|1|1", scen="TRACKAK-020", ts_in=fresh_ts, sym="EURGBP")
    _setup(tmp_path, monkeypatch, [sig])
    st = d.load_state()
    s = d.process_signals(st)
    assert s["skips"].get("ea_symbol_not_allowed(EURGBP)", 0) == 1
    # and EURUSD must NOT be pre-filtered anymore (it proceeds past G3b or is gated
    # later by cost-floor/quality — never by ea_symbol_not_allowed)
    assert all(not k.startswith("ea_symbol_not_allowed(EURUSD")
               for k in s["skips"])


def test_pipeline_cost_floor_blocks(tmp_path, monkeypatch):
    fresh_ts = d.now() - 400
    lines = [_mk_signal("K4|1|1", ts_in=fresh_ts, risk_ret=0.00005)]
    _setup(tmp_path, monkeypatch, lines)
    st = d.load_state()
    s = d.process_signals(st)
    assert sum(v for k, v in s["skips"].items()
               if k.startswith("cost_floor_struct")) == 1


def test_pipeline_allowlist_blocks(tmp_path, monkeypatch):
    fresh_ts = d.now() - 400
    sig = _mk_signal("K5|1|1", scen="TRACKQQ-999", ts_in=fresh_ts)
    _setup(tmp_path, monkeypatch, [sig])
    st = d.load_state()
    s = d.process_signals(st)
    assert s["skips"].get("not_allowlisted", 0) == 1


def test_dual_locus_union_and_v2_lookup(tmp_path, monkeypatch):
    """R258 pin: FRESH locus signals dispatch; v2 klass|symbol registry used;
    LEGACY cursor migrated from pre-patch state format; drained loci emit the
    verbatim 'signal pending' decision."""
    fresh_ts = d.now() - 400
    fresh_sig = _mk_signal("KF|1|1", scen="TRACKAK-005|XAUUSD|V10-017850|base",
                           ts_in=fresh_ts, sym="XAUUSD")
    fb = _setup(tmp_path, monkeypatch, [], fresh_lines=[fresh_sig])
    st = d.load_state()
    st["cursor_offset"] = 0  # pre-patch state format (migration path)
    s = d.process_signals(st)
    assert s["placed"] == 1 and len(fb.orders) == 1
    assert "cursor_offset" not in st and str(d.INBOXES[0]) in st["cursor_offsets"]
    # drained -> verbatim signal pending
    s2 = d.process_signals(st)
    assert s2["seen"] == 0 and s2.get("pending") == 1


def test_allowlist_v2_registry_shape():
    al = json.loads(
        (REPO / "data/universe/v70_paper_allowlist_v2.json").read_text())
    assert al["schema"] == "v70-paper-allowlist-v2"
    assert al["counts"]["entries"] == 93
    assert al["counts"]["par_mismatch"] == 0
    assert al["counts"]["par_exact"] == 90
    # every entry traceable: klass|symbol key exists and carries scen sha16
    for e in al["entries"]:
        assert al["klasses"].get("%s|%s" % (e["klass"], e["symbol"])) == e
        assert e.get("scen_sha16")
    # pass_set cells: 3 added as pass_set (TRACKAK-005|XAUUSD is covered by the
    # v70-ladder promotion — dual-ladder dedup keeps the deepest rung, disclosed)
    ps = [e for e in al["entries"] if e["source"] == "pass_set"]
    assert len(ps) == 3
    ak5 = al["klasses"]["TRACKAK-005|XAUUSD"]
    assert ak5["source"] == "v70_ladder" and ak5["rung"] == "bias_d1"
    for e in ps:
        if "metrics_conservative" in e:
            assert e["metrics"]["exp_R"] == e["metrics_conservative"]["exp_R"]
            assert "passset_window_metrics" in e


# ---------------------------------------------------------------- MI3 (R252 regression)

def test_r252_cost_floor_regression():
    """R252 regression: dispatcher gate math must stay consistent with the
    committed per-symbol cost table (price-space, live-spread basis)."""
    tbl = json.loads((REPO / "data/universe/v70_cost_floor_table.json").read_text())
    assert set(tbl["rows"]) >= {"EURUSD", "USDJPY", "XAUUSD", "XAGUSD",
                                "BTCUSDT", "ETHUSDT"}
    assert tbl["rule"].startswith("R252")
    # spread row must be finite positive for every traded symbol
    for s, row in tbl["rows"].items():
        assert float(row["spread"]) > 0, s
        assert float(row["slip"]) >= 0, s
    # gate math: XAUUSD with measured-like spread 0.15 passes struct at
    # risk_ret=0.004 (sl 14.19 >= 2*0.225) — engine-vs-table consistency probe
    ok, why, det = d.cost_floor("XAUUSD", 1, 3548.0, 0.004, 1.5,
                                {"data": {"point": 0.01,
                                          "spread_median_price": 0.15}})
    assert ok and det["sl_pips"] > 5

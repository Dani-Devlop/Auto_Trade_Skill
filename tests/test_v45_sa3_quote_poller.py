"""v45 SA3 REAL-QUOTE POLLER pins (offline: injectable req_fn, no sockets).

Covers R102 wiring: engine-compatible snapshot schema, true-UTC wire rows,
server-offset conversion, dedupe, universe resolution, per-symbol error
tolerance, EA-capped backfill, and the pipeline_loop shadow-child patch order.
"""
import importlib.util
import io
import json
import pathlib
import tokenize

REPO = pathlib.Path(__file__).resolve().parents[1]
SRC = REPO / "scripts" / "bridge" / "v45_sa3_quote_poller.py"

SI_EURUSD = {"bid": 1.06884, "ask": 1.06887, "digits": 5, "point": 1e-05,
             "spread_median_points": 2.0, "spread_median_price": 2e-05,
             "spread_samples_used": 50, "median_fallback": False,
             "spread_current_points": 3}
M1_EURUSD = {"error": False, "action": "M1", "symbol": "EURUSD", "count": 2,
             "server_gmt_offset_s": -7199,
             "bars": [[1798025400, 1.06872, 1.06872, 1.0685, 1.06858, 111],
                      [1798025460, 1.06858, 1.06863, 1.0685, 1.06852, 98]]}


def load_mod():
    spec = importlib.util.spec_from_file_location("v45_sa3_quote_poller", SRC)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def make_req(si_map, m1_map):
    calls = []

    def req_fn(payload):
        calls.append(dict(payload))
        act = payload["action"]
        if act == "PING":
            return json.dumps({"status": "PONG", "ea": "ATS_Bridge"}).encode()
        if act == "SYMBOLINFO":
            if payload.get("symbol") not in si_map:
                return json.dumps({"error": True, "message": "unknown symbol"}).encode()
            return json.dumps({"error": False, "action": "SYMBOLINFO",
                               "symbol": payload["symbol"],
                               "data": si_map[payload["symbol"]]}).encode()
        if act == "M1":
            return json.dumps(m1_map[payload["symbol"]]).encode()
        raise AssertionError("unexpected action %r" % act)

    req_fn.calls = calls
    return req_fn


def strip_strings(src):
    out = []
    for tok in tokenize.generate_tokens(io.StringIO(src).readline):
        if tok.type == tokenize.STRING:
            continue
        out.append(tok.string)
    return " ".join(out)


def test_no_order_actions_pinned():
    src = SRC.read_text()
    mod = load_mod()
    assert mod.ALLOWED_ACTIONS == ["PING", "SYMBOLINFO", "M1"]
    stripped = strip_strings(src)
    for ident in ("OrderSend", "ORDER_", "TRADE_ACTION", "PositionOpen",
                  "PositionsTotal", "Buy(", "Sell(", "TradeRequest"):
        assert ident not in stripped, ident
    # strings-intact scan: no order-like literal anywhere
    for lit in ("TRADE", "OrderSend"):
        assert lit not in src, lit


def test_spread_row_engine_schema(tmp_path):
    mod = load_mod()
    req = make_req({"EURUSD": SI_EURUSD}, {"EURUSD": M1_EURUSD})
    s = mod.poll_once(tmp_path, ["EURUSD"], req)
    assert s["ok"] == ["EURUSD"] and s["snap_rows"] == 1
    line = (tmp_path / "data/forward/broker/broker_spread_snapshots.jsonl"
            ).read_text().strip().splitlines()[-1]
    row = json.loads(line)
    assert row["kind"] == "SYMBOLINFO" and row["name"] == "EURUSD"
    assert row["derived"]["spread_price_units"] == 2e-05
    assert row["derived"]["spread_median_points"] == 2.0
    assert row["derived"]["spread_samples_used"] == 50
    assert row["derived"]["median_fallback"] is False
    assert row["source"] == "ATS_Bridge_v45_sa3_R102"
    assert row["utc"].endswith("Z")


def test_wire_true_utc_offset_and_shape(tmp_path):
    mod = load_mod()
    req = make_req({"EURUSD": SI_EURUSD}, {"EURUSD": M1_EURUSD})
    mod.poll_once(tmp_path, ["EURUSD"], req)
    p = tmp_path / "data/forward/broker/wire/M1_EURUSD.csv"
    rows = [r.strip().split(",") for r in p.read_text().strip().splitlines()]
    assert len(rows) == 2
    # ts = server epoch + server_gmt_offset_s (-7199) => TRUE UTC epoch
    assert int(rows[0][0]) == 1798025400 - 7199
    assert int(rows[1][0]) == 1798025460 - 7199
    for r in rows:
        assert len(r) == 6
        floats = [float(x) for x in r[1:5]]
        assert floats == [1.06872, 1.06872, 1.0685, 1.06858] or \
               floats == [1.06858, 1.06863, 1.0685, 1.06852]
    assert int(rows[0][5]) == 111


def test_dedupe_and_steady_count(tmp_path):
    mod = load_mod()
    req = make_req({"EURUSD": SI_EURUSD}, {"EURUSD": M1_EURUSD})
    s1 = mod.poll_once(tmp_path, ["EURUSD"], req)
    assert s1["wire_rows"] == 2
    # first poll used EA-capped backfill
    m1_reqs = [c for c in req.calls if c["action"] == "M1"]
    assert m1_reqs[0]["count"] == mod.BACKFILL_BARS == 512
    wire = tmp_path / "data/forward/broker/wire/M1_EURUSD.csv"
    n_before = len(wire.read_text().strip().splitlines())
    s2 = mod.poll_once(tmp_path, ["EURUSD"], req)
    assert s2["wire_rows"] == 0
    m1_reqs2 = [c for c in req.calls if c["action"] == "M1"]
    assert m1_reqs2[-1]["count"] == mod.STEADY_BARS == 5
    assert len(wire.read_text().strip().splitlines()) == n_before


def test_explicit_backfill_override(tmp_path):
    mod = load_mod()
    req = make_req({"EURUSD": SI_EURUSD}, {"EURUSD": M1_EURUSD})
    mod.poll_once(tmp_path, ["EURUSD"], req, backfill=100)
    m1_reqs = [c for c in req.calls if c["action"] == "M1"]
    assert m1_reqs[0]["count"] == 100


def test_error_symbol_tolerated(tmp_path):
    mod = load_mod()
    req = make_req({"EURUSD": SI_EURUSD}, {"EURUSD": M1_EURUSD})  # XAGUSD ERR
    s = mod.poll_once(tmp_path, ["EURUSD", "XAGUSD"], req)
    assert s["ok"] == ["EURUSD"]
    assert "XAGUSD" in s["failed"]
    lines = (tmp_path / "data/forward/broker/broker_spread_snapshots.jsonl"
             ).read_text().strip().splitlines()
    assert len(lines) == 1  # only EURUSD snapshot row


def test_universe_resolution(tmp_path, monkeypatch):
    mod = load_mod()
    # CLI wins
    assert mod.resolve_universe(tmp_path, "aapl, eurusd") == ["AAPL", "EURUSD"]
    # env wins over inbox/default
    monkeypatch.setenv("ATS_QUOTE_UNIVERSE", "usdjpy")
    assert mod.resolve_universe(tmp_path) == ["USDJPY"]
    monkeypatch.delenv("ATS_QUOTE_UNIVERSE")
    # inbox union default
    sh = tmp_path / "data/forward/shadow"
    sh.mkdir(parents=True)
    (sh / "signals_inbox.jsonl").write_text(
        json.dumps({"symbol": "XAGUSD"}) + "\n" +
        json.dumps({"symbol": "gbpusd"}) + "\n")
    uni = mod.resolve_universe(tmp_path)
    assert "XAGUSD" in uni and "GBPUSD" in uni and "EURUSD" in uni  # union default


def test_pipeline_shadow_line_order_pinned():
    src = (REPO / "scripts" / "pipeline_loop.sh").read_text()
    line = next(l for l in src.splitlines()
                if "child shadow" in l and "sh -c" in l)
    i_poller = line.find("v45_sa3_quote_poller.py --once")
    i_engine = line.find("v45_shadow_engine.py --run")
    assert i_poller != -1, "poller missing from shadow child"
    assert i_engine != -1, "engine missing from shadow child"
    assert i_poller < i_engine, "poller must run BEFORE the engine each cycle"
    assert "$LOGD/quote_poller.log" in line

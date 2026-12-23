"""2I-v14 contract tests (offline, no network).

Pins: prereg-v14 forward-window contract, Track A/B/C selection rules,
collector forward-window/backfill/manifest behavior, h4 derivation rule,
executor entry-filter + portfolio limits + counter separation, pusher
whitelist, MT5-attempt honesty (M7 fallback, never faked).
"""
import gzip
import json
import pathlib
import shutil
import subprocess
import sys
import time

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v14_collector as v14c  # noqa: E402
import v14_executor as v14x  # noqa: E402
import v14_mt5_attempt as v14m  # noqa: E402
import v14_pusher as v14p  # noqa: E402

PR = ROOT / "data" / "preregistration" / "prereg_v14.json"
PR13 = ROOT / "data" / "preregistration" / "prereg_v13.json"


# --------------------------- prereg contract --------------------------------

def test_prereg_v14_structure():
    import calendar
    d = json.loads(PR.read_text())
    assert d["version"] == "2I-v14"
    assert d["committed_before_any_forward_bar_used"] is True
    t = time.strptime(d["forward_start_utc"], "%Y-%m-%dT%H:%M:%SZ")
    assert d["forward_start_epoch_s"] == calendar.timegm(t)


def test_track_a_reaffirmed_unchanged_from_v13():
    d14 = json.loads(PR.read_text())["track_a"]
    d13 = json.loads(PR13.read_text())["track_a"]
    assert d14["K"] == d13["K"] == 1
    assert d14["family_id"] == d13["family_id"] == "pullback_ma__p1__be1r_t__long"
    assert d14["rung_frac"] == d13["rung_frac"] == 0.001
    assert d14["cells"] == ["V10-017850", "V10-017900", "V10-017853"]
    assert set(d14["cells"]) == {c["id"] for c in d13["cells"]}
    assert d14["N_confirm"] == 1
    assert "FORWARD" in d14["dsr_rule"].upper()
    assert "UNCHANGED" in d14["bar"]


def test_track_b_awaits_owner_words_with_preauthorized_rule():
    tb = json.loads(PR.read_text())["track_b"]
    assert tb["status"] == "AWAITING-OWNER-WORDS"
    assert tb["candidates"] == []
    assert "USE DEFAULTS" in tb["owner_preauthorized_rule_verbatim"]
    assert "top-2 by PF among the 38 v11 candidates" in tb["owner_preauthorized_rule_verbatim"]
    assert "no retroactive pre-registration" in tb["window_note"]
    assert "BEFORE any forward bar is used" in tb["window_note"]
    tbr = json.loads((ROOT / "data" / "preregistration" / "trackb_registry.json").read_text())
    # owner word 'USE DEFAULTS' arrived 2026-12-13 (v15 §0.2): registry
    # activated MECHANICALLY; prereg text above never edited (AD-017).
    # v41.1 CA1 TEST-DEBT FIX (disclosed in docs/bridge/v41_checkpoints/CA1_track_t_enqueue.md):
    # this test still asserted the v15-era status ACTIVE; the registry has been RETIRED
    # since the owner word 'RETIRE B' (v38 AD1, effective 2026-12-18T08:30:00Z —
    # executor 53 -> 39 scenarios, C re-absorption blocked, counters frozen n=35).
    # The two stale assertions failed identically at HEAD 1a45033 BEFORE any v41.1
    # change (verified by stash-rerun) — aligning the test with the committed
    # owner-word state; the pre-registered bar/N_confirm/candidates assertions are
    # PRESERVED verbatim (no retroactive pre-reg edit, AD-017).
    assert tbr["version"] == "trackb-2I-v14-defaults"
    assert tbr["status"] == "RETIRED"  # owner word RETIRE B (v38 AD1, 2026-12-18)
    assert tbr["retired_utc"] == "2026-12-18T08:30:00Z"
    assert tbr["slots_filled"] == 2
    assert tbr["candidates"] == ["squeeze_break__p1__mm__long",
                                 "vol_breakout_lowvol__p0__R3__long"]
    assert tbr["forward_demo_trades"] == 0
    assert "RETIRE B" in tbr["retirement_record"]


def test_track_c_and_counter_separation():
    d = json.loads(PR.read_text())
    assert d["track_c"]["never_enters_pass_set"] is True
    c = d["counters"]
    assert c["forward_demo_trades"] == 0
    assert c["forward_and_historical_never_summed"] is True
    assert c["historical_replays_total_all_phases"] == 8125655
    assert "OWNER-BOOTSTRAP" == d["mt5_route"]["v0_mode"]


def test_universe_matches_p2b_constants():
    uni = json.loads((ROOT / "data" / "forward" / "v14_universe.json").read_text())
    import p2b_universe as pu
    assert uni["binance_1m"]["t1_always"] == pu.CRYPTO_T1
    assert uni["binance_1m"]["t2_always"] == pu.CRYPTO_T2
    # MOVED 5->13 owner word ACCRUAL-ACCELERATION v50.1 XA3 (8 T3 candidates added;
    #  $5M gate UNCHANGED; live admission 3/13 2026-12-23T22:33:39Z verbatim collector.log;
    #  p2b module constants left untouched as historical phase-2B provenance)
    assert uni["binance_1m"]["t3_liquidity_gated"] == ["PEPEUSDT", "WIFUSDT", "SHIBUSDT", "BONKUSDT", "FLOKIUSDT",
                                                       "UNIUSDT", "AAVEUSDT", "HBARUSDT", "XLMUSDT", "FILUSDT",
                                                       "ATOMUSDT", "SEIUSDT", "ETCUSDT"]
    assert uni["yahoo"]["mapping"]["GC=F"]["engine_symbol"] == "XAUUSD"
    assert uni["yahoo"]["mapping"]["SI=F"]["engine_symbol"] == "XAGUSD"
    assert uni["yahoo"]["mapping"]["CHFJPY=X"]["engine_symbol"] == "CHFJPY"


# --------------------------- collector --------------------------------------

@pytest.fixture()
def tmp_root(tmp_path):
    for sub in ("data/preregistration", "data/forward/bars", "data/forward/context",
                "data/forward/cot"):
        (tmp_path / sub).mkdir(parents=True)
    return tmp_path


def _setup(tmp_root):
    v14c.ROOT = tmp_root
    v14c.FWD = tmp_root / "data" / "forward"
    v14c.BARS = v14c.FWD / "bars"
    v14c.CTX = v14c.FWD / "context"
    v14c.COTD = v14c.FWD / "cot"
    v14c.MANIFEST = v14c.FWD / "manifest.json"
    v14c.CHECKPOINTS = v14c.FWD / "checkpoints.json"
    v14c.BACKFILL_LOG = v14c.FWD / "backfill_log.jsonl"
    v14c.HEARTBEAT = v14c.FWD / "collector_heartbeat.json"


def test_collector_forward_window_manifest_backfill(tmp_root, monkeypatch):
    _setup(tmp_root)
    # v43 EA1: minute-ALIGNED base (real feeds emit aligned ts; the closed_aligned_rows
    # guard drops non-aligned rows by design - see tests/test_v43_t2.py)
    fwd_start = 1_700_000_000 - (1_700_000_000 % 60)
    rows = [(fwd_start - 3600 + i * 60, 1.0, 1.1, 0.9, 1.05, 10) for i in range(70)]
    monkeypatch.setattr(v14c, "fetch_binance", lambda *args, **kw: list(rows))
    backfills = []
    v14c.collect_pair("bnc", "BTCUSDT", "m1", fwd_start, fwd_start + 4000,
                      None, backfills)
    files = list((v14c.BARS).glob("bnc_BTCUSDT_m1_*.csv.gz"))
    assert files, "day file must be created"
    stored = []
    with gzip.open(files[0], "rt") as fh:
        next(fh) is None
        for line in fh:
            stored.append(float(line.split(",")[0]))
    assert min(stored) >= fwd_start, "pre-forward bars must NEVER be stored"
    m = json.loads(v14c.MANIFEST.read_text())
    key = str(files[0].relative_to(v14c.FWD))
    assert m[key]["sha256_12"] == v14c.sha12(files[0])
    cp = json.loads(v14c.CHECKPOINTS.read_text())["bnc:BTCUSDT:m1"]
    assert cp["last_ts"] == max(stored)
    # resume: same last_ts -> fetch window starts after last bar (idempotent)
    seen = {}
    def fake(sym, tf, s, e):
        seen["start"] = s
        return []
    monkeypatch.setattr(v14c, "fetch_binance", fake)
    v14c.collect_pair("bnc", "BTCUSDT", "m1", fwd_start, fwd_start + 5000,
                      max(stored), backfills)
    assert seen["start"] == max(stored) + 60


def test_collector_pause_gap_backfill_logged(tmp_root, monkeypatch):
    _setup(tmp_root)
    # v43 EA1: minute-ALIGNED base (see tests/test_v43_t2.py guard rationale)
    fwd_start = 1_700_000_000 - (1_700_000_000 % 60)
    last = fwd_start + 3600
    gap_rows = [(last + 7200 + i * 60, 1.0, 1.1, 0.9, 1.05, 10) for i in range(10)]
    monkeypatch.setattr(v14c, "fetch_binance", lambda *a, **k: list(gap_rows))
    backfills = []
    v14c.collect_pair("bnc", "BTCUSDT", "m1", fwd_start, last + 9000, last, backfills)
    assert backfills, "gap must be flagged"
    entries = [json.loads(l) for l in v14c.BACKFILL_LOG.read_text().splitlines()]
    e = entries[-1]
    assert e["kind"] == "pause_gap_backfill" and e["still_forward"] is True
    assert e["rows"] == len(gap_rows)
    assert e["from_ts"] == gap_rows[0][0] and e["to_ts"] == gap_rows[-1][0]


# --------------------------- executor ---------------------------------------

def test_load_forward_series_h4_derivation_and_forward_filter(tmp_root):
    v14x.ROOT = tmp_root
    v14x.FWD = tmp_root / "data" / "forward"
    (v14x.FWD / "context").mkdir(parents=True, exist_ok=True)
    (v14x.FWD / "bars").mkdir(parents=True, exist_ok=True)
    fwd_start = 1_700_000_000 - (1_700_000_000 % 14400)  # aligned to h4 buckets
    # 2450 h1 context bars -> 612 h4 buckets (>= 600 warmup) + 50 forward h1 bars
    def mk(start, n):
        return [(start + i * 3600, 1.0, 2.0, 0.5, 1.5, 7) for i in range(n)]
    pc = v14x.FWD / "context" / "yah_XAUUSD_h1_context.csv.gz"
    with gzip.open(pc, "wt") as fh:
        fh.write("ts,open,high,low,close,volume\n")
        for ts, o, h, l, c, v in mk(fwd_start - 2450 * 3600, 2450):
            fh.write("%.0f,%.10g,%.10g,%.10g,%.10g,%.10g\n" % (ts, o, h, l, c, v))
    pf = v14x.FWD / "bars" / "yah_XAUUSD_h1_20260101.csv.gz"
    with gzip.open(pf, "wt") as fh:
        fh.write("ts,open,high,low,close,volume\n")
        for ts, o, h, l, c, v in mk(fwd_start, 50):
            fh.write("%.0f,%.10g,%.10g,%.10g,%.10g,%.10g\n" % (ts, o, h, l, c, v))
    s = v14x.load_forward_series("XAUUSD", "h4", fwd_start, 600)
    assert s is not None
    assert s["n_forward"] == 13, "50 h1 bars -> 13 UTC 4h buckets"
    assert s["ts"][0] < fwd_start <= s["ts"][-1], "warmup context precedes forward"
    assert all(np.diff(s["ts"]) > 0), "strictly increasing ts"
    assert all(t % 14400 == 0 for t in s["ts"]), "h4 bucket alignment"


def test_portfolio_sim_limits_and_kill_switch():
    rung = 0.001
    base = int(time.time()) // 86400 * 86400
    rows = []
    sids = []
    for i in range(12):
        rows.append((base + i * 600, 1, 100.0, 0, 0, 0.0004, 0,
                     -0.5 if i % 2 else 0.6, 30, 0.01, base + i * 600 + 3000, 0, 1, 1))
        sids.append("S")
    A = np.array(rows, dtype=np.float64)
    sym_by_sid = {"S": "XAUUSD"}
    r = v14x.portfolio_sim(A, sym_by_sid, sids, rung)
    pm = r["portfolio"]
    assert pm["n"] == 7, "daily cap 7: 12 same-day entries -> 7 accepted"
    assert pm["rejected"] == 5
    assert pm["rejection_reasons"].get("daily_cap") == 5
    assert pm["limits"]["max_concurrent_symbols"] == 3
    assert pm["limits"]["pause_after_consecutive_losses"] == 3
    # kill-switch must trip on a catastrophic loss (verified math:
    # 3000*(1+0.001*-200) = 2400 -> DD 20% > 15% on the FIRST accepted loss;
    # pause-after-3-losses never fires because the kill trips first)
    rows2 = [(base + i * 600, 1, 100, 0, 0, 0.0004, 0, -200.0, 30, 0.01,
              base + i * 600 + 3000, 0, 1, 1) for i in range(20)]
    sids2 = ["S%d" % (i % 5) for i in range(20)]
    r2 = v14x.portfolio_sim(np.array(rows2), {"S%d" % k: "XAUUSD" for k in range(5)},
                            sids2, rung)
    assert r2["portfolio"]["kill_switch"] is True
    assert r2["portfolio"]["kill_switch_ts"] is not None


def test_pool_metrics_math():
    rung = 0.001
    pnl = np.array([1.0, -0.5, 2.0, -1.0])
    A = np.zeros((4, 14)); A[:, 7] = pnl
    m = v14x.pool_metrics(A, rung)
    eq = 3000.0
    for x in pnl:
        eq *= (1 + rung * x)
    assert abs(m["final_equity_3k"] - round(eq, 2)) < 0.02
    assert m["n"] == 4 and m["wr"] == 0.5


def test_counters_file_never_summed(tmp_root):
    v14x.ROOT = tmp_root
    v14x.FWD = tmp_root / "data" / "forward"
    # executor subprocess reads prereg/universe/trackb from --root: copy them
    (tmp_root / "data" / "preregistration").mkdir(parents=True, exist_ok=True)
    (tmp_root / "data" / "forward" / "cot").mkdir(parents=True, exist_ok=True)
    shutil.copy(PR, tmp_root / "data" / "preregistration" / "prereg_v14.json")
    shutil.copy(ROOT / "data" / "preregistration" / "trackb_registry.json",
                tmp_root / "data" / "preregistration" / "trackb_registry.json")
    shutil.copy(ROOT / "data" / "forward" / "v14_universe.json",
                tmp_root / "data" / "forward" / "v14_universe.json")
    # empty forward stores -> executor writes zero counters honestly
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "v14_executor.py"),
                        "--once", "--root", str(tmp_root)],
                       capture_output=True, text=True, timeout=300, cwd=str(ROOT))
    assert r.returncode == 0, r.stdout[-400:] + r.stderr[-400:]
    c = json.loads((v14x.FWD / "counters.json").read_text())
    assert c["forward_demo_trades"] == 0
    assert c["forward_paper_trades"] == 0
    assert c["forward_and_historical_never_summed"] is True
    assert c["historical_replays_total_all_phases"] == 8125655


# --------------------------- pusher / mt5 -----------------------------------

def test_pusher_whitelist_never_stages_raw_or_env():
    joined = " ".join(v14p.WHITELIST)
    assert "data/forward/bars" not in joined
    assert "data/forward/trades" not in joined
    assert ".env" not in joined
    assert "manifest.json" in joined and "counters.json" in joined


def test_mt5_attempt_honest_fallback(tmp_root, monkeypatch):
    # no wine on host -> BLOCKED-M7 verbatim, log written, nothing faked
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "v14_mt5_attempt.py"),
                        "--root", str(tmp_root)], capture_output=True, text=True,
                       timeout=300, cwd=str(ROOT))
    assert r.returncode == 0
    doc = (tmp_root / "docs" / "reports" / "phase2i_mt5_vps.md").read_text()
    assert "BLOCKED-M7" in doc or "PARTIAL-LOGGED" in doc
    assert "NOTHING faked" in doc
    assert "cost_model_broker.json NOT created" in doc


def test_prereg_doc_exists():
    md = (ROOT / "docs" / "preregistration_2I_v14.md").read_text()
    d = json.loads(PR.read_text())
    assert d["forward_start_utc"] in md
    assert "USE DEFAULTS = top-2 by PF among the 38 v11 candidates" in md
    assert "OWNER-BOOTSTRAP" in md

"""PHASE 5A (v52) OB1/OB2/OB4 — ON-CHAIN CONFLUENCE + WALK-FORWARD + PARITY TESTS.

Pins (R201 stricter-only, R196 bind semantics, R199 walk-forward, OB4 parity):
  1. Confluence gate is SIDE-ALIGNED and FAIL-CLOSED: missing/stale/unknown-side
     -> confirmed=False; long needs whale_net>0; short needs whale_net<0.
  2. Journaler verdicts == direct library verdicts on identical inputs (OB4
     miner==journaler parity).
  3. Journaler is IDEMPOTENT: re-run with same offset state appends nothing.
  4. Torn-read: a trailing line without newline is NOT consumed (R193).
  5. walk_forward_split: equal-to-split belongs to EVAL never train; purge and
     embargo remove leakage windows (R199).
  6. Stricter-only: confluence layer NEVER flips a verdict to True on missing
     data (no relaxation path exists in code shape)."""
import json
import os
import sys
import tempfile
import time

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import v52_confluence_journaler as cj  # noqa: E402
import v52_onchain_features as of  # noqa: E402

NOW = 1798272000  # 2026-12-26T08:00:00Z epoch (fixed for determinism)


def _mk_feat_csv(path, rows):
    with open(path, "w") as f:
        f.write("ts_utc,feature,symbol,value,source,unit\n")
        for ts_iso, val in rows:
            f.write("%s,hl_whale_net,BTC,%s,hyperliquid-clearinghouse,USD\n" % (ts_iso, val))


@pytest.fixture()
def env(monkeypatch):
    d = tempfile.mkdtemp()
    inbox = os.path.join(d, "signals_inbox.jsonl")
    out = os.path.join(d, "onchain_confluence.jsonl")
    off = os.path.join(d, "offset.json")
    feats = os.path.join(d, "features_hourly.csv")
    # feature at 07:00 (USABLE for signals >= 07:00 within 5400s; usable for
    # a 07:30 signal: age 1800 <= 5400 OK) and at 04:00
    _mk_feat_csv(feats, [
        ("2026-12-26T04:00:00Z", "-500000.0"),   # whales net short
        ("2026-12-26T07:00:00Z", "+750000.0"),   # whales net long
    ])
    rows = [
        # long signal at 07:30 -> feature 07:00 +750k -> SIDE_ALIGNED True
        {"key": "K1", "symbol": "BTCUSDT", "side": 1, "ts_in": NOW + 1800,
         "scenario": "S1", "track": "t", "risk_ret": 0.01, "exit_family": "R2", "label": "LIVE"},
        # short signal at 07:30 -> whale net LONG -> SIDE_MISMATCH False
        {"key": "K2", "symbol": "BTCUSDT", "side": -1, "ts_in": NOW + 1800,
         "scenario": "S2", "track": "t", "risk_ret": 0.01, "exit_family": "R2", "label": "LIVE"},
        # long signal at 03:30 -> latest usable 04:00?? no: 04:00 > 03:30 not usable;
        # nothing before 03:30 -> MISSING_OR_STALE False
        {"key": "K3", "symbol": "BTCUSDT", "side": 1, "ts_in": NOW - 16200,
         "scenario": "S3", "track": "t", "risk_ret": 0.01, "exit_family": "R2", "label": "LIVE"},
        # FX symbol -> NO confluence row at all (crypto-only constraint)
        {"key": "K4", "symbol": "XAGUSD", "side": 1, "ts_in": NOW + 1800,
         "scenario": "S4", "track": "t", "risk_ret": 0.01, "exit_family": "R2", "label": "LIVE"},
    ]
    with open(inbox, "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    monkeypatch.setattr(cj, "INBOX", inbox)
    monkeypatch.setattr(cj, "OUT", out)
    monkeypatch.setattr(cj, "OFFSET", off)
    monkeypatch.setattr(cj, "FEATS_CSV", feats)
    return {"inbox": inbox, "out": out, "off": off, "feats": feats, "rows": rows}


def _read_out(path):
    if not os.path.exists(path):
        return []
    with open(path) as f:
        return [json.loads(x) for x in f if x.strip()]


def test_gate_side_aligned_fail_closed(env):
    cj.main()
    rows = _read_out(env["out"])
    by_key = {r["source_row"]: r for r in rows}
    assert "K4" not in by_key                     # crypto-only: FX row skipped
    assert len(rows) == 3
    assert by_key["K1"]["confirmed"] is True and by_key["K1"]["reason"] == "SIDE_ALIGNED"
    assert by_key["K2"]["confirmed"] is False and by_key["K2"]["reason"] == "SIDE_MISMATCH"
    assert by_key["K3"]["confirmed"] is False and by_key["K3"]["reason"] == "MISSING_OR_STALE"


def test_parity_journaler_equals_lib(env):
    # OB4: for each crypto signal the journaler verdict must equal a direct
    # library join on identical inputs.
    cj.main()
    rows = _read_out(env["out"])
    feats, _m = of.load_features(env["feats"])
    for r in rows:
        sig_epoch = float(r["ts_in"])
        lib = of.last_feature_before(feats, "hl_whale_net", r["coin"], sig_epoch, cj.MAX_AGE_S)
        side = r["side"]
        if lib is None:
            expect = False
        elif side == "long":
            expect = float(lib[1]) > 0
        else:
            expect = float(lib[1]) < 0
        assert r["confirmed"] == expect, r


def test_idempotent_no_double_append(env):
    cj.main()
    n1 = len(_read_out(env["out"]))
    cj.main()
    n2 = len(_read_out(env["out"]))
    assert n1 == 3 and n2 == 3


def test_torn_line_not_consumed(env):
    with open(env["inbox"], "a") as f:
        f.write(json.dumps({"key": "K5-TORN", "symbol": "BTCUSDT", "side": 1,
                            "ts_in": NOW + 3600}) )          # NO trailing newline
    cj.main()
    rows = _read_out(env["out"])
    assert all(r["source_row"] != "K5-TORN" for r in rows)   # torn row deferred
    # completing the line (newline appended) makes it processable next cycle
    with open(env["inbox"], "a") as f:
        f.write("\n")
    cj.main()
    rows = _read_out(env["out"])
    assert any(r["source_row"] == "K5-TORN" for r in rows)


def test_stale_feature_quarantined_in_gate(env):
    # signal 30 min AFTER the last feature -> usable (age 1800 <= 5400);
    # signal 95 min after -> stale -> fail-closed
    feats, _ = of.load_features(env["feats"])
    sig_ok = of.parse_ts_utc("2026-12-26T07:30:00Z")
    sig_stale = of.parse_ts_utc("2026-12-26T08:35:00Z")
    assert of.last_feature_before(feats, "hl_whale_net", "BTC", sig_ok, cj.MAX_AGE_S) is not None
    assert of.last_feature_before(feats, "hl_whale_net", "BTC", sig_stale, cj.MAX_AGE_S) is None


def test_walk_forward_split_pins():
    ts = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    train, ev = of.walk_forward_split(ts, split_epoch=5, embargo_s=1, purge_s=1)
    assert train == [1, 2, 3]          # 4 removed by purge (5-1=4 -> <4 means <=3)
    assert ev == [6, 7, 8, 9, 10]      # 5 removed by embargo (>=5+1)
    # equal-to-split NEVER in train
    train2, ev2 = of.walk_forward_split(ts, split_epoch=5, embargo_s=0, purge_s=0)
    assert 5 not in train2 and 5 in ev2


def test_stricter_only_no_relaxation_path():
    # code-shape pin: confirmed can only be assigned True from an explicit
    # side-aligned comparison of a PRESENT feature value; every failure path
    # leaves confirmed=False (structural assertion over the source text).
    src = open(cj.__file__).read()
    assert 'confirmed = False' in src
    assert 'verdict["confirmed"] = bool(confirmed)' in src
    assert 'confirmed = True' not in src  # no unconditional True assignment exists

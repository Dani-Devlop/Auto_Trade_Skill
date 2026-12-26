"""PHASE 5A (v52) OA3 — ON-CHAIN FEATURE INTEGRITY TESTS.

Pins the no-lookahead contract of v52_onchain_features.py (R202):
  strict `feature_ts < signal_ts`, staleness quarantine, fail-closed ts parsing,
  no zero-fill for missing features, provenance audit aggregation.
These tests are part of the canonical suite (OH1: >=724/0 + v52 pins)."""
import json
import os
import sys
import tempfile
import time

import pytest

ROOT = __file__ and os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from v52_onchain_features import (  # noqa: E402
    last_feature_before, load_features, parse_ts_utc, provenance_summary,
    staleness_report,
)

FIX = """ts_utc,feature,symbol,value,source,unit
2026-12-26T09:00:00Z,cex_eth_stables_netflow_proxy_usd,ETH,100.0,publicnode-erc20-balance-delta,USD
2026-12-26T10:00:00Z,cex_eth_stables_netflow_proxy_usd,ETH,-250.5,publicnode-erc20-balance-delta,USD
2026-12-26T10:00:00Z,hl_whale_net,BTC,123456.0,hyperliquid-clearinghouse,USD
2026-12-26T11:00:00Z,cex_eth_stables_netflow_proxy_usd,ETH,42.0,publicnode-erc20-balance-delta,USD
"""


@pytest.fixture()
def feats():
    d = tempfile.mkdtemp()
    p = os.path.join(d, "features_hourly.csv")
    with open(p, "w") as f:
        f.write(FIX)
    out, meta = load_features(p)
    assert meta["rows"] == 4 and meta["skipped"] == 0
    return out


def ts(s):
    return parse_ts_utc(s)


def test_no_lookahead_equal_ts_is_never_returned(feats):
    # THE pin: signal AT 10:00 must join the 09:00 row, NEVER the 10:00 row.
    r = last_feature_before(feats, "cex_eth_stables_netflow_proxy_usd", "ETH", ts("2026-12-26T10:00:00Z"))
    assert r is not None and r[0] == ts("2026-12-26T09:00:00Z")
    assert r[1] == "100.0"


def test_strictly_before_picks_latest_usable(feats):
    r = last_feature_before(feats, "cex_eth_stables_netflow_proxy_usd", "ETH", ts("2026-12-26T10:30:00Z"))
    assert r[0] == ts("2026-12-26T10:00:00Z") and r[1] == "-250.5"


def test_stale_quarantine_returns_none(feats):
    # signal 10:30, newest usable row 10:00 -> age exactly 1800s.
    # Quarantine triggers when age > max_age (fail-open at the exact boundary):
    assert last_feature_before(feats, "cex_eth_stables_netflow_proxy_usd", "ETH",
                               ts("2026-12-26T10:30:00Z"), max_age_s=1800) is not None
    assert last_feature_before(feats, "cex_eth_stables_netflow_proxy_usd", "ETH",
                               ts("2026-12-26T10:30:00Z"), max_age_s=1799) is None
    # with 2h allowance it IS usable
    r = last_feature_before(feats, "cex_eth_stables_netflow_proxy_usd", "ETH",
                            ts("2026-12-26T10:30:00Z"), max_age_s=7200)
    assert r is not None


def test_missing_feature_is_none_never_zero(feats):
    assert last_feature_before(feats, "nonexistent_feature", "ETH", ts("2026-12-26T10:30:00Z")) is None
    assert last_feature_before(feats, "hl_whale_net", "SOL", ts("2026-12-26T10:30:00Z")) is None


def test_before_first_row_returns_none(feats):
    assert last_feature_before(feats, "cex_eth_stables_netflow_proxy_usd", "ETH",
                               ts("2026-12-26T08:00:00Z")) is None


def test_ts_parse_fails_closed():
    for bad in ("2026-12-26T10:00:00", "2026-12-26 10:00:00Z", "not-a-ts", "", None):
        with pytest.raises((ValueError, TypeError)):
            parse_ts_utc(bad)
    assert parse_ts_utc("2026-12-26T10:00:00Z") < time.time()


def test_loader_skips_malformed_rows_and_counts():
    d = tempfile.mkdtemp()
    p = os.path.join(d, "f.csv")
    with open(p, "w") as f:
        f.write(FIX)
        f.write("BAD-ts,cex_eth_stables_netflow_proxy_usd,ETH,1.0,x,USD\n")       # no Z
        f.write("2026-12-26T12:00:00Z,ok_feat,ETH,9.9,x,USD\n")
    out, meta = load_features(p)
    assert meta["rows"] == 6 and meta["skipped"] == 1
    assert ("ok_feat", "ETH") in out


def test_staleness_report_flags_old_rows(feats):
    now = ts("2026-12-26T13:00:00Z")
    rep = staleness_report(feats, now, max_age_s=3600)
    flagged = {(f, s) for f, s, _t, _a in rep}
    assert ("hl_whale_net", "BTC") in flagged          # last 10:00, 3h old
    assert ("cex_eth_stables_netflow_proxy_usd", "ETH") in flagged  # last 11:00, 2h old


def test_provenance_summary_aggregates():
    d = tempfile.mkdtemp()
    p = os.path.join(d, "prov.jsonl")
    rows = [
        {"source": "hl-leaderboard", "status": 200, "bytes": 100, "latency_ms": 10.0},
        {"source": "hl-leaderboard", "status": 500, "bytes": 0, "latency_ms": 40.0},
        {"source": "binance-price", "status": 200, "bytes": 44, "latency_ms": 5.0},
    ]
    with open(p, "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    s = provenance_summary(p)
    assert s["hl-leaderboard"]["calls"] == 2 and s["hl-leaderboard"]["ok"] == 1
    assert s["hl-leaderboard"]["max_latency_ms"] == 40.0
    assert s["binance-price"]["ok"] == 1

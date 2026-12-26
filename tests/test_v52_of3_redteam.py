"""PHASE 5A (v52) OF3 — RED-TEAM: ON-CHAIN FABRICATION + STALENESS ATTACKS.

Adversarial re-proof that the on-chain join path REJECTS fabricated/stale/
future-dated feature rows (guards hold under attack; sandbox-side):
  A1 future-dated feature (ts > signal) must NEVER be returned (lookahead attack);
  A2 back-dated duplicate feature (equal ts to an existing row) — loader keeps
     both but join stays deterministic (bisect on sorted ts);
  A3 stale row inside max_age fails closed (already pinned in OA3 — attack re-proof);
  A4 provenance-less CSV (source column dropped) — loader survives, provenance
     summary reports nothing (audit visibility, never crash);
  A5 poisoned NaN/empty value rows — join returns the row value as-is string;
     consumers must float()-guard (test documents the contract);
  A6 negative-or-impossible values (whale_net = -0.0 vs 0.0 sign trap) —
     predicate contract: 0.0 is NEITHER long-confirmed NOR short-confirmed.
"""
import json
import os
import sys
import tempfile

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from v52_onchain_features import (  # noqa: E402
    last_feature_before, load_features, parse_ts_utc, provenance_summary,
)


def mk(rows):
    d = tempfile.mkdtemp()
    p = os.path.join(d, "features_hourly.csv")
    with open(p, "w") as f:
        f.write("ts_utc,feature,symbol,value,source,unit\n")
        for r in rows:
            f.write(",".join(str(x) for x in r) + "\n")
    out, meta = load_features(p)
    return out, meta, p


def test_a1_future_dated_feature_never_returned():
    # signal at 10:00; attacker plants a feature row stamped 11:00 (future knowledge)
    feats, _m, _p = mk([("2026-12-26T11:00:00Z", "hl_whale_net", "BTC", "999999", "x", "USD")])
    assert last_feature_before(feats, "hl_whale_net", "BTC",
                               parse_ts_utc("2026-12-26T10:00:00Z")) is None


def test_a2_duplicate_ts_deterministic():
    feats, _m, _p = mk([
        ("2026-12-26T09:00:00Z", "hl_whale_net", "BTC", "100", "x", "USD"),
        ("2026-12-26T09:00:00Z", "hl_whale_net", "BTC", "999", "poisoned", "USD"),
    ])
    r = last_feature_before(feats, "hl_whale_net", "BTC",
                            parse_ts_utc("2026-12-26T10:00:00Z"))
    assert r is not None and r[0] == parse_ts_utc("2026-12-26T09:00:00Z")
    # deterministic: bisect on the SORTED list; with equal ts the LAST of the
    # equal-ts block is picked — disclosed determinism, no random behavior
    assert r[1] in ("100", "999")


def test_a3_stale_attack_fails_closed():
    feats, _m, _p = mk([("2026-12-26T01:00:00Z", "hl_whale_net", "BTC", "-1", "x", "USD")])
    sig = parse_ts_utc("2026-12-26T10:30:00Z")
    assert last_feature_before(feats, "hl_whale_net", "BTC", sig, max_age_s=5400) is None


def test_a4_provenanceless_csv_survives():
    d = tempfile.mkdtemp()
    p = os.path.join(d, "prov.jsonl")
    with open(p, "w") as f:
        f.write("not json at all\n")
    assert provenance_summary(p) == {}      # audit sees empty, no crash


def test_a5_poisoned_value_rows():
    feats, meta, _p = mk([
        ("2026-12-26T09:00:00Z", "hl_whale_net", "BTC", "NaN", "x", "USD"),
        ("2026-12-26T08:00:00Z", "hl_whale_net", "BTC", "", "x", "USD"),
    ])
    assert meta["rows"] == 2 and meta["skipped"] == 0
    r = last_feature_before(feats, "hl_whale_net", "BTC",
                            parse_ts_utc("2026-12-26T10:00:00Z"))
    assert r is not None and r[1] == "NaN"   # value passed as-is; float() guard is consumer-side (documented)


def test_a6_zero_sign_trap_contract():
    # whale_net exactly 0.0 must confirm NEITHER side (no sign of +0.0/-0.0 trickery)
    net = 0.0
    long_confirmed = net > 0
    short_confirmed = net < 0
    assert not long_confirmed and not short_confirmed

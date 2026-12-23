#!/usr/bin/env python3
"""v49.1 WD5: execution-realism pins (fill semantics + artifact disclosures).
Real behavior assertions only; no inflation; no orders."""
import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
WD = ROOT / "data" / "forward" / "reports" / "v49_wd_execution_realism.json"
ENGINE = ROOT / "scripts" / "v45_shadow_engine.py"


def test_wd_artifact_schema_and_disclosures():
    d = json.loads(WD.read_text())
    assert d["wd2_market_impact"]["verdict"] == "MODEL-BOUND-EXCLUDED", "impact un-calibratable without volume/OBI (R45)"
    assert "volume" in d["wd2_market_impact"]["reason"]
    for k in ("commission", "swap", "partial_fill"):
        assert ("NOT observable" in d["wd1_cost_calibration"][k]) or ("NOT in" in d["wd1_cost_calibration"][k]), k
    assert d["wd6_tca"]["attribution"].startswith("spread-dominated")


def test_wd1_spread_calibration_is_real_demo_evidence():
    d = json.loads(WD.read_text())
    syms = d["wd1_cost_calibration"]["symbols"]
    assert len(syms) >= 10, "must cover the polled FX/metals universe"
    assert syms["XAUUSD"]["n_snapshots"] > 0
    assert syms["XAUUSD"]["spread_units"]["p50"] > 0
    lat = syms["XAUUSD"]["latency_ms"]
    assert lat["n"] > 0 and lat["p50"] > 0


def test_wd4_latency_bounds_locked_and_observed_within():
    d = json.loads(WD.read_text())
    b = d["wd4_latency_budget"]["proposed_live_bounds_LOCKED"]
    assert b["symbolinfo_rtt_p99_max_ms"] == 500
    assert b["signal_to_order_rtt_p99_max_ms"] == 250
    assert "fail-closed" in b["on_breach"] and "CONNECT LIVE" in b["on_breach"]
    obs = d["wd1_cost_calibration"]["symbols"]
    worst = max(v["latency_ms"]["p99"] or 0 for v in obs.values())
    assert worst < b["symbolinfo_rtt_p99_max_ms"], "observed p99 must sit inside the proposed bound (else the bound is fiction)"


def test_engine_fill_model_pins():
    src = ENGINE.read_text()
    assert "long fills at ask = mid + spread/2 + slip" in src, "conservative cross documented"
    assert "slip = max(0.25 * spread, 0.0001 * mid)" in src, "fixed-slip model pinned"
    assert "entry bar = first M1 bar with ts > signal ts_in (next-bar entry)" in src
    assert "same-bar SL/TP conflict -> SL first (conservative)" in src
    assert "MODEL_DEFAULT_SPREAD" in src and "MODEL_DEFAULT_EXIT" in src
    assert '"reason": "NO_FILL_DATA"' in src, "missing fill data = fail-closed skip"


def test_engine_has_no_partial_fill_path():
    src = ENGINE.read_text()
    fill_section = src[src.find("FILL MODEL"):src.find("FILL MODEL") + 1600]
    assert "partial" not in fill_section.lower(), "full-fill simulator semantics (partial fills NOT modeled — disclosed)"


def test_wd3_wd6_counterfactual_present():
    d = json.loads(WD.read_text())
    assert d["wd3_shadow_cost_drag"]["n_real_quote_trades"] > 0
    assert "approximation" in d["wd3_shadow_cost_drag"]["method"] or "DISCLOSED" in d["wd3_shadow_cost_drag"]["method"]
    assert d["wd6_tca"]["n_total"] > 0
    t = d["wd6_tca"]["trades"][0]
    for k in ("key", "symbol", "entry", "exit", "pnl_usd", "spread_cost_rel_entry", "quotes_label"):
        assert k in t, k

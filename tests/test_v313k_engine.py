"""PHASE 3K (v31) IA5/IA8 — ENGINE v313k TESTS (parity + edge cases + audit guard).

Covers: bit-identical parity vs v10 (real fixtures), missing/malformed inputs,
Kahan accuracy vs math.fsum, equity/drawdown sanity, parallel_map determinism +
serial fallback + exception propagation + concurrency (repeat pool creation),
audit record() fail-closed on unchained tails, audit repair scheme.
"""
import json
import math
import pathlib
import sys

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb  # noqa: E402
import v313k_engine as en  # noqa: E402
import v36k_audit as aud  # noqa: E402
import v313k_audit_repair as rep  # noqa: E402

PARITY_FIXTURES = [("XAUUSD", "m15"), ("EURUSD", "h1")]


# ------------------------------------------------------------ parity -------
@pytest.mark.parametrize("symbol,tf", PARITY_FIXTURES)
def test_parity_bit_identical_vs_v10(symbol, tf):
    out = en.parity_check_series(symbol, tf)
    assert out["ok"] is True, out
    assert out["parity"] == "exact"
    a = vb.load_series(symbol, tf)
    b = en.load_series_cached(symbol, tf)
    for k in ("ts", "o", "h", "l", "c", "v"):
        assert np.array_equal(np.asarray(a[k]), np.asarray(b[k]))
    assert a["n"] == b["n"] == out["detail"]["n"][0]


def test_parity_missing_symbol_both_none():
    out = en.parity_check_series("NOSUCH", "m15")
    assert out["parity"] == "both_none" and out["ok"] is True


# ------------------------------------------------------ safe loader --------
def test_safe_loader_missing_files_reports_issue():
    s, issues = en.load_series_safe("NOSUCH", "m15", report=True)
    assert s is None and "missing_files" in issues


def test_safe_loader_cached_path_reports_fallback():
    s, issues = en.load_series_safe("XAUUSD", "m15", report=True)
    assert s is not None
    assert "cached_fallback" in issues  # cache was warmed by parity tests


def test_safe_loader_matches_v10_semantics_on_fixture():
    a = vb.load_series("AUDJPY", "m30")
    s, issues = en.load_series_safe("AUDJPY", "m30", report=True)
    assert not any(i.startswith("parse_failed") for i in issues)
    for k in ("ts", "o", "h", "l", "c", "v"):
        assert np.array_equal(np.asarray(a[k]), np.asarray(s[k]))


def test_npy_cache_fingerprint_invalidates_on_source_change(tmp_path):
    d = tmp_path / "series"
    d.mkdir()
    arr = np.arange(20, dtype=np.float64).reshape(10, 2)
    np.save(d / "a.npy", arr)
    np.save(d / "b.npy", arr + 1.0)
    fp1 = en._fingerprint([d / "a.npy"])
    fp2 = en._fingerprint([d / "b.npy"])
    assert fp1 != fp2
    fp1b = en._fingerprint([d / "a.npy"])
    assert fp1 == fp1b  # deterministic


# ------------------------------------------------------- accuracy ----------
def test_kahan_sum_beats_naive_on_cancellation():
    # classic large-accumulator case: naive fp loop loses the 1e4 tail, Kahan keeps it
    x = [1e16] + [1.0] * 10000 + [-1e16]
    exact = math.fsum(x)  # 10000.0
    assert en.kahan_sum(x) == pytest.approx(exact, rel=1e-9)
    acc = 0.0
    for v in x:            # explicitly naive accumulation (py3.12 builtin sum is
        acc += float(v)    # itself compensated — disclosed, not a valid "naive")
    assert abs(acc) < abs(exact) / 2  # naive demonstrably fails


def test_kahan_sum_matches_fsum_on_random_batches():
    rng = np.random.RandomState(20261219)
    for _ in range(20):
        x = rng.normal(0, 1, size=500).tolist()
        assert en.kahan_sum(x) == pytest.approx(math.fsum(x), rel=1e-12, abs=1e-12)


def test_equity_curve_kahan_single_trade_and_determinism():
    curve, final = en.equity_curve_kahan([1.0, 1.0], risk_frac=0.01, start_equity=1.0)
    assert len(curve) == 3
    assert final == pytest.approx(1.01 * 1.01, rel=1e-15)
    curve2, final2 = en.equity_curve_kahan([1.0, 1.0], risk_frac=0.01, start_equity=1.0)
    assert curve == curve2 and final == final2


def test_equity_curve_kahan_vs_exp_sum_identity_large_batch():
    rng = np.random.RandomState(20261219)
    rs = rng.normal(0.0, 0.5, size=2000)
    curve, final = en.equity_curve_kahan(rs, 0.01, 1.0)
    ref = math.exp(math.fsum(math.log1p(0.01 * float(r)) for r in rs))
    assert final == pytest.approx(ref, rel=1e-12)


def test_max_drawdown_known_values():
    assert en.max_drawdown([1.0, 1.2, 0.9, 1.1]) == pytest.approx(0.25)
    assert en.max_drawdown([1.0, 1.0, 1.0]) == 0.0


# ------------------------------------------------------- parallel ----------
def _sq(x):
    return x * x


def test_parallel_map_deterministic_order():
    items = list(range(97))
    assert en.parallel_map(_sq, items, workers=2) == [_sq(i) for i in items]


def test_parallel_map_concurrency_races_repeat_pools():
    # create/destroy pools repeatedly (race surface) — results must stay exact
    for _ in range(5):
        out = en.parallel_map(_sq, list(range(50)), workers=2)
        assert out == [i * i for i in range(50)]


def test_parallel_map_serial_fallback_unpicklable_fn():
    lam = lambda x: x + 1  # noqa: E731  (unpicklable local fn)
    assert en.parallel_map(lam, [1, 2, 3], workers=2) == [2, 3, 4]


def test_parallel_map_empty_and_single():
    assert en.parallel_map(_sq, [], workers=2) == []
    assert en.parallel_map(_sq, [7], workers=2) == [49]


def test_parallel_map_exception_propagates():
    def boom(x):
        if x == 3:
            raise ValueError("boom")
        return x
    with pytest.raises(ValueError):
        en.parallel_map(boom, [1, 2, 3, 4], workers=2)


def _get_omp(_):
    import os
    return os.environ.get("OMP_NUM_THREADS")


def test_worker_init_pins_blas_threads():
    ctx = __import__("multiprocessing").get_context("fork")
    with ctx.Pool(1, initializer=en._worker_init) as pool:
        vals = pool.map(_get_omp, [0])
    assert vals == ["1"]


# ------------------------------------------------- audit fail-closed -------
def test_audit_record_fail_closed_on_plain_tail(tmp_path, monkeypatch):
    ledger = tmp_path / "led.jsonl"
    # plain entry without chain fields (3J defect pattern)
    ledger.write_text(json.dumps({"action": "plain_tail", "note": "no chain"}) + "\n")
    monkeypatch.setattr(aud, "LEDGER", ledger)
    with pytest.raises(SystemExit, match="chain fields"):
        aud.record("test_action", "note", [])


def test_audit_record_appends_chained_entry(tmp_path, monkeypatch):
    ledger = tmp_path / "led.jsonl"
    ledger.write_text("")
    monkeypatch.setattr(aud, "LEDGER", ledger)
    aud.record("a1", "n1", ["r1"])
    aud.record("a2", "n2", [])
    entries = [json.loads(l) for l in ledger.read_text().splitlines() if l.strip()]
    assert [e["seq"] for e in entries] == [0, 1]
    assert entries[1]["prev"] == entries[0]["sha"]
    ok = aud.verify()
    assert ok["ok"] is True and ok["lines"] == 2


# ------------------------------------------------- audit repair scheme -----
def test_rechain_preserves_core_fields_verbatim():
    entries = [
        {"action": "x", "note": "n", "refs": ["r"], "commit": "abc",
         "utc": "2026-01-01T00:00:00Z", "actor": "a"},
        {"action": "y", "note": "m", "refs": [], "commit": ""},
    ]
    out = rep.rechain(entries)
    assert [o["seq"] for o in out] == [0, 1]
    assert out[1]["prev"] == out[0]["sha"]
    for orig, new in zip(entries, out):
        core_o = {k: v for k, v in orig.items() if k not in rep.CHAIN_KEYS}
        core_n = {k: v for k, v in new.items() if k not in rep.CHAIN_KEYS}
        assert core_o == core_n
        assert rep._sha(new["prev"], core_n) == new["sha"]


def test_plain_indices_detects_defect_pattern():
    entries = [{"seq": 0, "prev": "0" * 64, "sha": "s", "action": "ok"},
               {"action": "plain"}]
    assert rep.plain_indices(entries) == [1]


def test_repair_produces_verifiable_chain(tmp_path):
    lines = [
        json.dumps({"seq": 0, "prev": "0" * 64,
                    "sha": rep._sha("0" * 64, {"action": "a"}),
                    "action": "a"}) + "\n",
        json.dumps({"action": "b_plain"}) + "\n",
    ]
    entries = [json.loads(l) for l in lines]
    out = rep.rechain(entries)
    prev = rep.GENESIS
    for i, r in enumerate(out):
        assert r["seq"] == i and r["prev"] == prev
        core = {k: v for k, v in r.items() if k not in rep.CHAIN_KEYS}
        assert rep._sha(prev, core) == r["sha"]
        prev = r["sha"]

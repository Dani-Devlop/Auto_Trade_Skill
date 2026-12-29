"""v65 SF0 — NEW TESTS: v14_retarget signal engine (R233) contract + parity pin
on SYNTHETIC forward stores (deterministic, no device data needed).

Covers:
  T1 evaluate() no-signal path on a synthetic random-walk store: fail-closed
     diag contract (side/bias/fam_cond fields present; bias plane LOADED).
  T2 evaluate() emission contract: with the rule gates monkeypatched to a
     deterministic PASS, the signal JSON carries the A6 contract fields
     (engine=v14_retarget, entry_ts, side/symbol) + engine risk constants.
  T3 parity(): miner path (vg.run_rows) == executor path (inline chain) on the
     SAME synthetic stores — identification tuples byte-identical (R233).
  T4 EA pip formula pin (documented contract: pip = 10*point when digits in
     {3,5} else point).
"""
from __future__ import annotations
import gzip
import json
import pathlib
import sys

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb  # noqa: E402
import v14_retarget as rt  # noqa: E402
import v14_executor as ex  # noqa: E402

TF = 900
DAY = 86400


def _write(path: pathlib.Path, rows, header=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt") as fh:
        if header:
            fh.write(header + "\n")
        for r in rows:
            fh.write("%.0f,%.10g,%.10g,%.10g,%.10g,%.10g\n" % tuple(r))


@pytest.fixture(scope="module")
def synth_tree(tmp_path_factory):
    root = tmp_path_factory.mktemp("fwd_root")
    fwd = root / "data" / "forward"
    (fwd / "bars").mkdir(parents=True)
    (fwd / "context").mkdir(parents=True)
    (fwd / "v14_universe.json").write_text(json.dumps(
        {"warmup_context": {"bars": 600, "d1_warmup_days": 600,
                            "h1_multiplier": 4}}))

    rng = np.random.default_rng(20261229)
    bind = 1798000000 - (1798000000 % TF)          # synthetic bind (bucket-aligned)
    n_ctx, n_fwd = 700, 60
    # --- m15: ctx then fwd, continuous, random walk around 40 ---
    ts0 = bind - n_ctx * TF
    price = 40.0
    rows_m15 = []
    for i in range(n_ctx + n_fwd):
        ts = ts0 + i * TF
        o = price
        c = price + float(rng.normal(0, 0.05))
        h = max(o, c) + abs(float(rng.normal(0, 0.03)))
        l = min(o, c) - abs(float(rng.normal(0, 0.03)))
        v = abs(float(rng.normal(100, 20)))
        rows_m15.append((ts, o, h, l, c, v))
        price = c
    last_bar_ts = ts0 + (n_ctx + n_fwd - 1) * TF
    eval_bucket = last_bar_ts + TF                  # live bucket = entry bucket
    # ctx file: bars strictly before bind; bars file: rows >= bind
    ctx_rows = [r for r in rows_m15 if r[0] < bind][-620:]
    fwd_rows = [r for r in rows_m15 if r[0] >= bind]
    _write(fwd / "context" / "syn_XAGUSD_m15_context.csv.gz", ctx_rows, None)
    _write(fwd / "bars" / ("syn_XAGUSD_m15_%d.csv.gz" % (fwd_rows[0][0] // DAY)),
           fwd_rows, None)
    # --- d1: 620 ctx rows (6-field, WITH header) + yah65-style fwd file ---
    ts_d0 = bind - 620 * DAY
    drows = []
    p = 40.0
    for i in range(620):
        ts = ts_d0 + i * DAY
        o = p
        c = p + float(rng.normal(0, 0.2))
        h = max(o, c) + 0.1
        l = min(o, c) - 0.1
        drows.append((ts, o, h, l, c, 0.0))
        p = c
    _write(fwd / "context" / "syn_XAGUSD_d1_context.csv.gz", drows,
           "ts,open,high,low,close,volume")
    dfwd = [(bind + DAY, drows[-1][1], drows[-1][2], drows[-1][3], drows[-1][4], 0.0),
            (bind + 2 * DAY, drows[-1][1], drows[-1][2], drows[-1][3], drows[-1][4], 0.0),
            (bind + 3 * DAY, drows[-1][1], drows[-1][2], drows[-1][3], drows[-1][4], 0.0)]
    _write(fwd / "bars" / ("syn65_XAGUSD_d1_%d.csv.gz" % (dfwd[0][0] // DAY)), dfwd,
           "ts,open,high,low,close,volume")
    # --- h1 ctx: 400 continuous hourly bars ending before bind ---
    ts_h0 = bind - 400 * 3600
    hrows = []
    p = 40.0
    for i in range(400):
        ts = ts_h0 + i * 3600
        o = p
        c = p + float(rng.normal(0, 0.08))
        hrows.append((ts, o, max(o, c) + 0.05, min(o, c) - 0.05, c, 1.0))
        p = c
    _write(fwd / "context" / "syn_XAGUSD_h1_context.csv.gz", hrows, None)
    return {"root": str(root), "fwd": fwd, "bind": bind,
            "eval_bucket": eval_bucket, "last_bar_ts": last_bar_ts}


def test_t1_evaluate_no_signal_failclosed_contract(synth_tree, monkeypatch):
    st = synth_tree
    monkeypatch.setattr(ex, "TRACK_AS_FWD_START", st["bind"])
    rt.configure(st["root"])
    signal, diag = rt.evaluate(st["root"], entry_price=40.05,
                               ref_ts=st["eval_bucket"] + 30)
    assert signal is None
    # bias plane LOADED (the defect this cycle fixed must stay fixed)
    assert diag.get("bias_at_bar") is not None
    # fail-closed fields present
    for k in ("side", "fam_cond", "warm_ok", "block", "series_n"):
        assert k in diag
    assert diag["side"] in (0, 1)
    assert "no long signal" in diag["block"] or diag["side"] == 1


def test_t2_evaluate_signal_contract(synth_tree, monkeypatch):
    st = synth_tree
    monkeypatch.setattr(ex, "TRACK_AS_FWD_START", st["bind"])
    rt.configure(st["root"])
    dirr_keep = lambda *a, **k: _patched_dirr(a, k)  # noqa: E731

    def _patched_dirr(args, kwargs):
        s = args[0]
        d = np.zeros(s["n"], dtype=np.int8)
        d[-1] = 1                      # deterministic long signal on the last bar
        return d

    monkeypatch.setattr(vb, "apply_masks",
                        lambda s, scen, sig, ind, ce, bias: _patched_dirr((s,), {}))
    monkeypatch.setattr(ex, "_track_as_keep", lambda *a, **k: True)
    signal, diag = rt.evaluate(st["root"], entry_price=40.05,
                               ref_ts=st["eval_bucket"] + 30)
    assert signal is not None
    # A6 contract (phase7_tiny_order.py): engine + entry_ts + symbol/side match
    assert signal["engine"] == "v14_retarget"
    assert signal["symbol"] == "XAGUSD"
    assert signal["side"] == "BUY"
    assert signal["entry_ts"] == st["eval_bucket"]
    assert signal["cell"] == "TRACKAS-007"
    # R3 exit family: tp_dist == 3 * sl_dist exactly
    assert abs(signal["tp_dist_store"] - 3.0 * signal["sl_dist_store"]) < 1e-9
    assert signal["completed_bar"] is True
    assert signal["risk_ret"] > 0


def test_t3_parity_miner_equals_executor(synth_tree, monkeypatch):
    st = synth_tree
    monkeypatch.setattr(ex, "TRACK_AS_FWD_START", st["bind"])
    rt.configure(st["root"])
    out = rt.parity(st["root"])
    assert out["pass"] is True
    assert out["miner_sha16"] == out["executor_sha16"]
    assert out["n_miner"] == out["n_executor"]


def test_t4_ea_pip_formula_pin():
    # mt5/ATS_BridgeV9Order.mq5: pip = 10*point when digits in {3,5} else point
    for digits, point, expect in ((3, 0.001, 0.01), (5, 0.00001, 0.0001),
                                  (2, 0.01, 0.01), (0, 1.0, 1.0)):
        pip = 10 * point if digits in (3, 5) else point
        assert pip == pytest.approx(expect)


def test_t5_poison_nan_failclosed(synth_tree, monkeypatch):
    """SF5 red-team: NaN/inf-poisoned bars at the eval edge => NO signal
    (fail-closed), never a fabricated entry."""
    st = synth_tree
    monkeypatch.setattr(ex, "TRACK_AS_FWD_START", st["bind"])
    rt.configure(st["root"])
    # poison the LAST m15 rows (the signal bar) with NaN/inf
    bars_dir = st["fwd"] / "bars"
    target = sorted(bars_dir.glob("syn_XAGUSD_m15_*.csv.gz"))[-1]
    rows = []
    with gzip.open(target, "rt") as fh:
        for ln in fh:
            a = ln.strip().split(",")
            rows.append([float(x) for x in a[:6]])
    rows[-1] = [rows[-1][0], float("nan"), float("inf"), float("nan"),
                rows[-1][4], 0.0]
    _write(target, rows, None)
    signal, diag = rt.evaluate(st["root"], entry_price=40.05,
                               ref_ts=st["eval_bucket"] + 30)
    assert signal is None, "poisoned bar must never emit a signal"
    assert signal is None and diag.get("block")

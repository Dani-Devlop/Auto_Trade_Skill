#!/usr/bin/env python3
"""v49.1 WE1-WE4+WE6: red-team pins (lookahead/label-leak/data-poison/rc7/
mirror-corruption). Real adversarial behavior, no inflation."""
import json
import pathlib
import sys
from inspect import signature

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def _mk_h1(n=400, seed=491, poison_from=None):
    rng = np.random.default_rng(seed)
    close = 2000.0 + np.cumsum(rng.normal(0, 1.0, n))
    h = close + np.abs(rng.normal(0.5, 0.2, n))
    l = close - np.abs(rng.normal(0.5, 0.2, n))
    o = close + rng.normal(0, 0.3, n)
    ts = np.arange(n, dtype=np.int64) * 3600 + 1700000000
    s = {"ts": ts, "o": o, "h": h, "l": l, "c": close, "n": n,
         "_ind": {"atr": np.full(n, 1.5), "adx14": np.full(n, 22.0),
                  "rsi14": np.full(n, 55.0)}}
    if poison_from is not None:
        s["c"] = s["c"].copy()
        s["c"][poison_from:] = np.nan
        s["h"] = s["h"].copy(); s["h"][poison_from:] = np.inf
    return s


CASES = [("KA", "e100_far_up"), ("KB", "stack_bull"), ("KK", "e100_steep_up"),
         ("KP", "rsi50_old_up"), ("KJ", "ext_between"), ("KM", "rng_q3")]


def test_we1_lookahead_injection_rejected():
    """Mutating FUTURE bars must not change the decision at the entry bar
    (C1 completed-bar semantics; causal indicators only)."""
    import v48_families_k as ff
    ts = 1700000000 + 300 * 3600 + 1
    for tag, k in CASES:
        s1 = _mk_h1(seed=7)
        s2 = _mk_h1(seed=7)
        s2["c"] = s2["c"].copy(); s2["c"][301:] += 100.0
        s2["h"] = s2["h"].copy(); s2["h"][301:] += 100.0
        a = ff.fam_cond(tag, k, ts, 1, s1, None, None, None, None, None, None)
        b = ff.fam_cond(tag, k, ts, 1, s2, None, None, None, None, None, None)
        assert a == b, "%s/%s decision changed under future-bar mutation (lookahead leak)" % (tag, k)


def test_we2_label_leakage_rejected():
    """The entry filter is a pure function of (tag,k,ts,side,series): outcomes
    never enter the predicate; identical series+ts+side => identical decision."""
    import v48_families_k as ff
    src = (ROOT / "scripts" / "v48_mine_k1.py").read_text()
    assert "r[7]" not in src.split("def main()")[0], "miner evaluation must not read outcome column into the filter"
    ts = 1700000000 + 300 * 3600 + 1
    s = _mk_h1(seed=11)
    row_a = (ts, 1, 0, 0, 0, 0, 0, 2.5, 0, 0, 0, 0, 1, 0, 1, 0)   # WIN outcome
    row_b = (ts, 1, 0, 0, 0, 0, 0, -1.0, 0, 0, 0, 0, 1, 0, 1, 0)  # LOSS outcome
    for tag, k in CASES:
        a = ff.fam_cond(tag, k, row_a[0], row_a[1], s, None, None, None, None, None, None)
        b = ff.fam_cond(tag, k, row_b[0], row_b[1], s, None, None, None, None, None, None)
        assert a == b, "%s/%s decision flipped under outcome mutation (label leak)" % (tag, k)
    # executor passes ONLY (ts, side) from trades into the keep function
    ex = (ROOT / "scripts" / "v14_executor.py").read_text()
    assert "_track_ak_keep(cell_ak, scen[\"symbol\"], t[0]," in ex
    assert "1 if t[1] == 1 else -1" in ex


def test_we3_data_poison_fail_closed():
    """NaN/inf-poisoned series must NEVER produce a filter-pass (entry blocked
    via None or False), not garbage True.
    DEFECT DISCLOSED (red-team finding, pinned): KJ's 4-state ext logic
    (ext_between = NOT(...)) evaluates NaN/inf comparisons to False and can
    return True on poisoned bars. Handling: predicate FROZEN (miner parity,
    changing it = owner fork R16); production exposure requires NaN/inf rows
    in forward stores — prevented upstream by WI2 collector quarantine (R135);
    defect pinned in data/forward/reports/v49_we_redteam_findings.json."""
    import v48_families_k as ff
    ts = 1700000000 + 300 * 3600 + 1
    s = _mk_h1(seed=13, poison_from=250)
    blocked = ["KA", "KB", "KK", "KP", "KM"]
    for tag in blocked:
        k = dict(CASES)[tag] if False else next(k for t, k in CASES if t == tag)
        v = ff.fam_cond(tag, k, ts, 1, s, None, None, None, None, None, None)
        assert v is not True, "%s/%s passed on a poisoned series (not fail-closed)" % (tag, k)
    # KJ defect: pinned as DISCLOSED (frozen predicate; owner fork required to change)
    fj = ff.fam_cond("KJ", "ext_between", ts, 1, s, None, None, None, None, None, None)
    findings = ROOT / "data" / "forward" / "reports" / "v49_we_redteam_findings.json"
    fd = json.loads(findings.read_text())
    kj = [f for f in fd["findings"] if f["id"] == "WE3-KJ-POISON-PASS"]
    assert kj, "KJ poisoning defect must be pinned in the findings artifact"
    assert kj[0]["handling"].startswith("predicate FROZEN"), "no silent fix of frozen predicates"
    # missing series entirely -> None (propagated fail-closed, executor drops)
    assert ff.fam_cond("KA", "e100_far_up", ts, 1, None, None, None, None, None, None, None) is None


def test_we4_rc7_bypass_locked():
    """Order-enabling env vars are refused in BOTH services; no order code."""
    svc = (ROOT / "scripts" / "forward_execution.py").read_text()
    assert "BANNED_ENV = (\"ATS_ALLOW_ORDERS\", \"ATS_FORCE_ORDERS\", \"ATS_REAL_DEMO\",\n              \"ATS_CONNECT_LIVE\", \"ATS_CONNECT_MT5\")" in svc
    eng = (ROOT / "scripts" / "v45_shadow_engine.py").read_text()
    assert 'os.environ.get("ATS_ALLOW_REAL_ORDERS")' in eng and "exit 7" in eng
    assert "FATAL rc=7" in eng
    ex = (ROOT / "scripts" / "v14_executor.py").read_text()
    for banned in ("order_send(", "OrderSend", "mt5.order_send"):
        assert banned not in ex, "executor must contain no order code (%s)" % banned
    # union of the two guards covers the real-orders env var
    covered = ("ATS_ALLOW_REAL_ORDERS" in eng) and ("ATS_ALLOW_ORDERS" in svc)
    assert covered, "rc=7 guard union must cover order-env bypass attempts"


def test_we6_mirror_corruption_refuses_newer():
    """Deployed mirror v2 _append_sync semantics: longer-dst => stale-src
    (refuse newer from stale); tampered prefix => diverged; clean => append."""
    src = (ROOT / "scripts" / "v46_mirror_v2.py").read_text()
    i = src.find("new_fn = '''")
    assert i >= 0, "mirror v2 patch (deployed) must define _append_sync"
    fn_src = src[i + len("new_fn = '''"):src.find("'''", i + 12)]
    ns = {}
    exec(compile("import pathlib\nimport hashlib\n" + fn_src, "mirror_v2", "exec"), ns)
    fn = ns["_append_sync"]
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tdp = pathlib.Path(td)
        src_f = tdp / "src.jsonl"; dst_f = tdp / "dst.jsonl"
        src_f.write_bytes(b"AAAABBBBCCCC")
        dst_f.write_bytes(b"AAAABBBB")
        assert fn(src_f, dst_f).startswith("appended"), "clean byte-prefix must append the tail"
        dst_f.write_bytes(b"AAAABBBBCCCCDDDD")  # dst LONGER than src
        assert fn(src_f, dst_f) == "stale-src", "must refuse to clobber a newer dst from a stale src"
        dst_f.write_bytes(b"XXXXBBBB")  # same length, corrupted prefix
        assert fn(src_f, dst_f) == "diverged", "must refuse on prefix hash mismatch (corruption)"

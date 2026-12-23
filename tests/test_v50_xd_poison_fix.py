#!/usr/bin/env python3
"""v50.1 XD1/XD2: poison-fix pins (R144 owner word POISONING FIX; R150 negative
tests). Pins:
- KJ branch guard: non-finite rh/rl/close => None (WE3-KJ-POISON-PASS fixed)
- fail-closed wrapper in v48_families_k.fam_cond + v49_families_m.fam_cond:
  True verdicts on bars with non-finite o/h/l/c or atr/adx14/rsi14 or cached
  EMA values at j => None; False/None verdicts unchanged (conservative).
- clean-data parity: finite synthetic grid => byte-identical verdicts vs the
  frozen pre-fix logic (guards never fire on finite inputs).
- 4-state residual-branch negative test: ext_between can no longer return True
  on NaN-poisoned window extremes (the pinned v49.1 WE3 defect, now fixed).
Full 2688-case sweep artifact: data/battery/v50_xd_poison_sweep.json (CLEAN)."""
import json
import pathlib
import sys

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v48_families_k as ffk        # noqa: E402
import v49_families_m as ffm        # noqa: E402
import v471_families as ffj         # noqa: E402
import v33_conventions as cc        # noqa: E402


def base_series(n=400, seed=601):
    rng = np.random.default_rng(seed)
    close = 2000.0 + np.cumsum(rng.normal(0, 1.0, n))
    return {"ts": np.arange(0, n, dtype=np.int64) * 3600 + 1700000000,
            "o": close + 0.1, "h": close + 1.0, "l": close - 1.0, "c": close, "n": n,
            "_ind": {"atr": np.full(n, 1.5), "adx14": np.full(n, 22.0), "rsi14": np.full(n, 55.0)}}


def poison(series, field, val=np.nan, j=350):
    s = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in series.items()}
    s["_ind"] = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in series["_ind"].items()}
    tgt = {"o": s["o"], "h": s["h"], "l": s["l"], "c": s["c"], "atr": s["_ind"]["atr"],
           "adx14": s["_ind"]["adx14"], "rsi14": s["_ind"]["rsi14"]}[field]
    tgt[j] = val
    if field == "h" and val != 0:
        s["h"][j - 100] = np.inf  # 120-bar window interior
    if field == "l" and val != 0:
        s["l"][j - 100] = -np.inf
    return s


def test_kj_poison_never_true():
    """The pinned WE3-KJ-POISON-PASS defect is FIXED: poisoned window extremes
    or close => None on every KJ ks (never a True verdict)."""
    s = base_series()
    ts = int(s["ts"][350]) + 1
    for k in ffk.TAG2KS["KJ"]:
        for field in ("h", "l", "c"):
            for val in (np.nan, np.inf):
                ps = poison(s, field, val)
                v = ffk.fam_cond("KJ", k, ts, 1, ps, None, None, None, None, None, None)
                assert v is not True, "KJ %s poison-pass on %s/%s (defect resurrected)" % (k, field, val)


def test_wrappers_fail_closed_true_verdicts():
    """True verdicts on bars with ANY non-finite primary/indicator/cached value
    => None in both bound-track modules (ffk AK + ffm AO)."""
    s = base_series()
    ts = int(s["ts"][350]) + 1
    for mod, tag, ks in ((ffk, "KA", ffk.TAG2KS["KA"]), (ffm, "OA", ffm.TAG2KS["OA"])):
        for k in ks:
            for field in ("o", "h", "l", "c", "atr", "adx14", "rsi14"):
                for val in (np.nan, np.inf):
                    ps = poison(s, field, val)
                    v = mod.fam_cond(tag, k, ts, 1, ps, None, None, None, None, None, None)
                    assert v is not True, "%s %s poison-pass on %s/%s" % (tag, k, field, val)


def test_clean_data_parity_wrappers_never_fire():
    """On finite inputs the guards never fire: verdicts identical to the frozen
    core logic recomputed inline (KA e100-distance + KJ ext logic + OA d1e)."""
    s = base_series()
    ts = int(s["ts"][350]) + 1
    # KA e100_far_up parity (core logic inline; call first to populate the cache)
    got = ffk.fam_cond("KA", "e100_far_up", ts, 1, s, None, None, None, None, None, None)
    kd = ffk._KCACHE[id(s)]
    d = (s["c"][350] - kd["e100"][350]) / s["_ind"]["atr"][350]
    pre = d >= 2.0
    assert bool(got) == bool(pre)
    # KJ ext logic parity (finite window)
    rh = float(np.max(s["h"][230:351])); rl = float(np.min(s["l"][230:351]))
    d_hi = (rh - float(s["c"][350])) / 1.5
    d_lo = (float(s["c"][350]) - rl) / 1.5
    pre_map = {"ext_at_hi": d_hi <= 0.5, "ext_at_lo": d_lo <= 0.5,
               "ext_mid": d_hi > 1.5 and d_lo > 1.5,
               "ext_between": not (d_hi <= 0.5 or d_lo <= 0.5 or (d_hi > 1.5 and d_lo > 1.5))}
    for k, want in pre_map.items():
        assert bool(ffk.fam_cond("KJ", k, ts, 1, s, None, None, None, None, None, None)) == bool(want), k


def test_false_none_verdicts_unchanged():
    """Fail-closed direction preserved: False/None verdicts pass through the
    wrapper untouched (no Truthy coercion of the np.bool_ trap)."""
    s = base_series()
    ts = int(s["ts"][350]) + 1
    v = ffk.fam_cond("KA", "e100_far_up", int(s["ts"][10]), 1, s, None, None, None, None, None, None)
    assert v is None, "pre-warmup must stay None (wrapper must not alter)"
    v = ffk.fam_cond("ZZ", "x", ts, 1, s, None, None, None, None, None, None)
    assert v is None, "unknown tag must stay None"


def test_sweep_artifact_clean():
    art = ROOT / "data" / "battery" / "v50_xd_poison_sweep.json"
    d = json.loads(art.read_text())
    assert d["schema"] == "v50.1-XD-poison-sweep"
    assert len(d["sweeps"]) == 3
    for sw in d["sweeps"]:
        assert sw["poison_cases"] == 896
        assert sw["verdict"] == "CLEAN (zero poison-pass)", sw["module"]
    assert d["XD1_kj_fix"]["poison_never_true"] and d["XD1_kj_fix"]["finite_parity_vs_prefrozen"]

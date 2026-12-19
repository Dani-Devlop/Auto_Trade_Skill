#!/usr/bin/env python3
"""PHASE 3K (v31) IA5 — ENGINE v313k: PARALLEL + MEMORY + ACCURACY (opt-in fast path).

The v10 engine (scripts/v10_battery.py) is UNTOUCHED — every committed research
result traces to it. This module is the opt-in 3K fast path for future harnesses:
  1. PARALLEL:  parallel_map() — fork-pool map preserving order (deterministic),
                chunked, serial fallback for tiny workloads. nproc=2 in this
                sandbox => honest ceiling ~2x (Amdahl), measured in benchmarks.
  2. MEMORY:    npy-cache + memmap lazy loading. First parse of a histdata
                series writes float64 .npy parts (cache key = sha256 of source
                bytes); later loads are np.load(..., mmap_mode='r') views —
                no re-parse, no full-array copies.
  3. ACCURACY:  kahan_sum() / equity_curve_kahan() — compensated accumulation
                for per-TRADE equity paths (small n, bit-exactness checkable vs
                math.fsum); load_series_safe() — explicit issue reporting for
                malformed/edge inputs instead of silent None.
PARITY CONTRACT (F-3 precedent): load_series_safe + the npy-cache path produce
BIT-IDENTICAL arrays to v10_battery.load_series (stable sort, diff>0 dedupe,
v-clip >=0, identical None cases). Proven by tests/test_v313k_engine.py on real
fixture series and enforced before any harness may adopt the fast path.
ENGINEERING-ONLY: benchmarks committed to data/battery/v313k_engine_bench.json
carry NO research verdicts, NO enqueue implications, NO counters.
"""
from __future__ import annotations

import gzip
import hashlib
import math
import multiprocessing
import pathlib
import sys
from typing import Any, Callable, Iterable, Sequence

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb  # noqa: E402  (semantics source of truth)

NPAR = pathlib.Path(ROOT / "data" / "universe" / "npy_cache")


# --------------------------------------------------------------- parallel ---
def _worker_init() -> None:
    """Pin BLAS/OpenMP threads to 1 inside pool workers.

    Prevents oversubscription (workers x BLAS-threads) which collapsed the
    GMM-EM benchmark to 1.0x in the first 3K run — disclosed in the bench JSON.
    """
    import os
    for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
                "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        os.environ[var] = "1"
    try:
        from threadpoolctl import threadpool_limits  # type: ignore
        threadpool_limits(1)
    except Exception:  # noqa: BLE001  (optional dep)
        pass


def parallel_map(fn: Callable, items: Sequence, workers: int = 0,
                 chunksize: int = 0, desc: str = "") -> list:
    """Deterministic ordered map over fork-pool workers.

    - workers<=1 or len(items)<=1 => serial (identical order).
    - unpicklable fn (lambda/local) => serial fallback (documented contract;
      picklability probed once with pickle.dumps before pool creation).
    - chunksize auto = max(1, ceil(n / (workers*8))).
    - Order preserved exactly (pool.map semantics); exceptions propagate.
    """
    import pickle
    n = len(items)
    if n == 0:
        return []
    if workers <= 1 or n <= 1:
        return [fn(x) for x in items]
    try:
        pickle.dumps(fn)
    except Exception:  # noqa: BLE001  (local/lambda fn -> serial, same order)
        return [fn(x) for x in items]
    workers = min(workers or multiprocessing.cpu_count(), n)
    if chunksize <= 0:
        chunksize = max(1, math.ceil(n / (workers * 8)))
    ctx = multiprocessing.get_context("fork")
    with ctx.Pool(processes=workers, initializer=_worker_init) as pool:
        return list(pool.map(fn, items, chunksize=chunksize))


# ----------------------------------------------------- npy-cache + memmap ---
def _series_dir(symbol: str, tf: str) -> pathlib.Path:
    return NPAR / ("%s_%s" % (symbol, tf))


def _source_files(symbol: str, tf: str) -> list[pathlib.Path]:
    """Same glob order/priority as v10_battery.load_series (source of truth)."""
    if tf == "d1" or symbol.endswith("USDT"):
        paths = sorted(vb.BNV.glob("%s_%s_full.csv.gz" % (symbol, tf))) or \
            sorted(vb.HIST.glob("%s_%s_*.csv.gz" % (symbol, tf)))
    else:
        paths = sorted(vb.HIST.glob("%s_%s_*.csv.gz" % (symbol, tf)))
    return list(paths)


def _fingerprint(paths: list[pathlib.Path]) -> str:
    h = hashlib.sha256()
    for p in paths:
        h.update(p.name.encode())
        h.update(hashlib.sha256(p.read_bytes()).digest())
    return h.hexdigest()[:32]


def _parse_and_cache(symbol: str, tf: str) -> dict | None:
    """Parse ONCE via v10 semantics, write .npy parts, return memmap-backed series.

    Bit-identical contract with vb.load_series: _read_csv_gz per part (None on
    <300 rows or NaN), skip None parts, vstack, argsort(ts, stable), keep
    diff(ts)>0, clip v>=0.
    """
    paths = _source_files(symbol, tf)
    if not paths:
        return None
    fp = _fingerprint(paths)
    d = _series_dir(symbol, tf)
    meta_p = d / "meta.json"
    if meta_p.exists() and json_load(meta_p).get("fingerprint") == fp:
        return _memmap_series(d, symbol, tf)
    parts = []
    for p in paths:
        a = vb._read_csv_gz(p)
        if a is not None:
            parts.append(a)
    if not parts:
        return None
    arr = np.vstack(parts) if len(parts) > 1 else parts[0]
    arr = arr[np.argsort(arr[:, 0], kind="stable")]
    o, h, l, c, v, ts = arr[:, 1], arr[:, 2], arr[:, 3], arr[:, 4], arr[:, 5], arr[:, 0]
    keep = np.ones(len(ts), dtype=bool)
    keep[1:] = np.diff(ts) > 0
    d.mkdir(parents=True, exist_ok=True)
    np.save(d / "ts.npy", ts[keep].astype(np.int64))
    for nm, a in (("o", o), ("h", h), ("l", l), ("c", c), ("v", v)):
        np.save(d / (nm + ".npy"), a[keep])
    meta_p.write_text(json_dump({
        "fingerprint": fp, "n": int(keep.sum()),
        "sources": [p.name for p in paths], "float64": True}))
    return _memmap_series(d, symbol, tf)


def _memmap_series(d: pathlib.Path, symbol: str, tf: str) -> dict:
    ts = np.load(d / "ts.npy", mmap_mode="r")
    o = np.load(d / "o.npy", mmap_mode="r")
    h = np.load(d / "h.npy", mmap_mode="r")
    l = np.load(d / "l.npy", mmap_mode="r")
    c = np.load(d / "c.npy", mmap_mode="r")
    v = np.load(d / "v.npy", mmap_mode="r")
    return {"ts": ts, "o": o, "h": h, "l": l, "c": c,
            "v": np.maximum(v, 0.0),  # same clip as v10 (idempotent on cached v)
            "n": int(ts.shape[0]), "symbol": symbol, "tf": tf}


def load_series_cached(symbol: str, tf: str, allow_memmap: bool = True) -> dict | None:
    """v10-identical output; first call parses+writes npy cache, later calls memmap."""
    if not allow_memmap:
        return vb.load_series(symbol, tf)
    return _parse_and_cache(symbol, tf)


def load_series_safe(symbol: str, tf: str, report: bool = False):
    """v10.load_series with explicit issue reporting instead of silent None.

    Returns series (or None) — identical None semantics as v10; when report=True
    also returns an issues list: missing_files / parse_failed:<file> / cached_fallback.
    """
    issues: list[str] = []
    paths = _source_files(symbol, tf)
    if not paths:
        issues.append("missing_files")
        return (None, issues) if report else None
    d = _series_dir(symbol, tf)
    if (d / "meta.json").exists():
        issues.append("cached_fallback")
        s = _parse_and_cache(symbol, tf)
        return (s, issues) if report else s
    parts = []
    for p in paths:
        a = vb._read_csv_gz(p)
        if a is None:
            issues.append("parse_failed:%s" % p.name)
        else:
            parts.append(a)
    if not parts:
        issues.append("all_parts_invalid")
        return (None, issues) if report else None
    arr = np.vstack(parts)
    arr = arr[np.argsort(arr[:, 0], kind="stable")]
    ts, o, h, l, c, v = (arr[:, 0], arr[:, 1], arr[:, 2], arr[:, 3],
                         arr[:, 4], arr[:, 5])
    keep = np.ones(len(ts), dtype=bool)
    keep[1:] = np.diff(ts) > 0
    s = {"ts": ts[keep].astype(np.int64), "o": o[keep], "h": h[keep],
         "l": l[keep], "c": c[keep], "v": np.maximum(v[keep], 0.0),
         "n": int(keep.sum()), "symbol": symbol, "tf": tf}
    return (s, issues) if report else s


# -------------------------------------------------------------- accuracy ---
def validate_features(Z: np.ndarray, min_var: float = 1e-12) -> None:
    """Pre-fit guard for EM models (3K IA5/IA8 accuracy hardening).

    DISCLOSED FINDING: the IC1-lineage DiagGMM EM silently propagates NaN
    weights when fed constant (zero-variance) features — a latent edge case
    never triggered in committed runs (all committed fits used real features).
    v313k harnesses call this BEFORE fit; it raises instead of propagating NaN.
    """
    Z = np.asarray(Z, dtype=np.float64)
    if Z.ndim != 2 or Z.shape[0] < 3:
        raise ValueError("features must be 2-D with >=3 rows, got %s" % (Z.shape,))
    if not np.isfinite(Z).all():
        raise ValueError("features contain NaN/inf — EM would propagate NaN")
    if float(Z.var(axis=0).min()) < min_var:
        raise ValueError("zero-variance feature column — EM would collapse (NaN)")


def kahan_sum(x: Sequence[float]) -> float:
    """Kahan-compensated summation (per-TRADE scale: n ~ 1e2-1e4, fast enough)."""
    s = 0.0
    comp = 0.0
    for v in x:
        y = float(v) - comp
        t = s + y
        comp = (t - s) - y
        s = t
    return s


def equity_curve_kahan(rs: Sequence[float], risk_frac: float = 0.01,
                       start_equity: float = 1.0) -> tuple[list[float], float]:
    """Compounded equity from per-trade R multiples with Kahan log-accumulation.

    log-equity accumulated with compensation; exp at the end. Deterministic.
    Returns (equity_curve_incl_start, final_equity).
    """
    curve = [start_equity]
    acc = 0.0
    comp = 0.0
    for r in rs:
        y = math.log1p(risk_frac * float(r)) - comp
        t = acc + y
        comp = (t - acc) - y
        acc = t
        curve.append(math.exp(acc) * start_equity)
    return curve, curve[-1]


def max_drawdown(equity: Sequence[float]) -> float:
    """Max peak-to-trough drawdown fraction (>=0)."""
    peak = -math.inf
    mdd = 0.0
    for e in equity:
        peak = max(peak, float(e))
        if peak > 0:
            mdd = max(mdd, (peak - float(e)) / peak)
    return mdd


# ----------------------------------------------------------------- utils ---
def json_load(p: pathlib.Path):
    import json
    return json.loads(p.read_text())


def json_dump(obj) -> str:
    import json
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def parity_check_series(symbol: str, tf: str) -> dict:
    """BIT-IDENTICAL check: v10.load_series vs load_series_cached vs safe path."""
    a = vb.load_series(symbol, tf)
    b = load_series_cached(symbol, tf)
    c = load_series_safe(symbol, tf)
    if a is None:
        return {"symbol": symbol, "tf": tf, "parity": "both_none",
                "ok": b is None and c is None}
    keys = ("ts", "o", "h", "l", "c", "v")
    ok = True
    detail = {}
    for k in keys:
        aa = np.asarray(a[k])
        eq = (np.array_equal(aa, np.asarray(b[k])) and
              np.array_equal(aa, np.asarray(c[k])))
        detail[k] = bool(eq)
        ok = ok and eq
    detail["n"] = (a["n"], b["n"], c["n"])
    return {"symbol": symbol, "tf": tf, "parity": "exact" if ok else "MISMATCH",
            "ok": bool(ok), "detail": detail}

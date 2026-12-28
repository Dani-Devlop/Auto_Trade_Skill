#!/usr/bin/env python3
"""v57.3 WA1 — WALK-FORWARD ENGINE (R224): anchored roll, purged+embargo,
NO lookahead, regression-tested. Engine-exact: registry scenario retarget
(symbol swap ONLY) + sha-pinned predicate modules. Frozen cells: train-side
metrics diagnostic-only (NO refit, NO selection).

Units: bar_test = test-window bars evaluated OOS (maps to R224 'tests');
fold_test = one (cell, symbol, fold) evaluation.
Prereg: docs/preregistration/v573_wa_walkforward_prereg.json (sha16 asserted).
"""
import hashlib, json, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402
import v35_ab1_walkforward as ab1   # noqa: E402 (SCENS/FAMS/registry_rows)
import v33_conventions as cc        # noqa: E402
import v471_families as ff471       # noqa: E402 (AJ)
import v48_families_k as ffk48      # noqa: E402 (AK)
import v49_families_m as ffm49      # noqa: E402 (AO)
import v51_families_q as ffq        # noqa: E402 (AS/BE1)
import v49_regime_nc as rnc         # noqa: E402 (AD)
import v51_regime_rvol as rvol      # noqa: E402 (AT)

PREREG_PATH = ROOT / "docs/preregistration/v573_wa_walkforward_prereg.json"
PREREG_SHA_FILE = ROOT / "scripts/v573_wa_prereg_sha.txt"
TRAIN_FRAC, TEST_FRAC, STEP_FRAC, MAX_FOLDS, EMBARGO_BARS = 0.4, 0.2, 0.2, 8, 24



_BNV_WA = ROOT / "data/universe/binance_vision"
_ORIG_LOAD = vb.load_series


def _wa_load_series(symbol, tf):
    """WA-scoped loader: wa_<SYM>_<TF>_full.csv.gz first (v57.3 WA0 fetch,
    non-colliding namespace), else the canonical loader (committed stores /
    histdata) — parity-test data plane untouched."""
    import gzip as _gzip
    if symbol.endswith("USDT"):
        pth = _BNV_WA / ("wa_%s_%s_full.csv.gz" % (symbol, tf))
        if pth.exists():
            arr = vb._read_csv_gz(pth)
            if arr is not None and len(arr):
                arr = arr[np.argsort(arr[:, 0], kind="stable")]
                o, h, l, c, v, ts = arr[:, 1], arr[:, 2], arr[:, 3], arr[:, 4], arr[:, 5], arr[:, 0]
                keep = np.ones(len(ts), dtype=bool)
                keep[1:] = np.diff(ts) > 0
                return {"ts": ts[keep].astype(np.int64), "o": o[keep], "h": h[keep],
                        "l": l[keep], "c": c[keep], "v": np.maximum(v[keep], 0.0),
                        "n": int(keep.sum()), "symbol": symbol, "tf": tf}
    return _ORIG_LOAD(symbol, tf)


vb.load_series, _WA_LOAD = _wa_load_series, True  # WA scripts run under the WA loader

def prereg():
    sha = hashlib.sha256(PREREG_PATH.read_bytes()).hexdigest()[:16]
    assert sha == PREREG_SHA_FILE.read_text().strip(), "prereg drift: %s" % sha
    return json.loads(PREREG_PATH.read_text()), sha


def wf_folds(n_bars):
    """Anchored walk-forward folds on bar indices -> list of
    (train_lo, train_hi, test_lo, test_hi) with embargo + purge bounds.
    Fold boundaries strictly increasing by construction (asserted)."""
    train_len = int(n_bars * TRAIN_FRAC)
    test_len = int(n_bars * TEST_FRAC)
    if train_len < 200 or test_len < 100:
        return []
    folds = []
    lo = 0
    while len(folds) < MAX_FOLDS:
        train_hi = lo + train_len
        test_lo = train_hi + EMBARGO_BARS
        test_hi = test_lo + test_len
        if test_hi > n_bars:
            break
        folds.append((lo, train_hi, test_lo, test_hi))
        lo += test_len
    for a, b in zip(folds, folds[1:]):
        assert b[2] >= a[3] >= a[2], "fold overlap"  # contiguous half-open allowed
    return folds


def rows_for(sid, symbol):
    """Engine-exact rows for registry scenario sid RETARGETED to symbol
    (symbol swap ONLY; primitive/params/exit_family/session/regime/bias/dir
    verbatim from the registry family). None if series missing."""
    sreg = dict(ab1.SCENS[sid])
    fam = ab1.FAMS[sreg["family_id"]]
    sreg.update({"primitive": fam["primitive"], "params": fam["params"],
                 "exit_family": fam["exit_family"], "dir": fam["dir"],
                 "bias": fam["bias"], "klass": fam["klass"]})
    sreg["symbol"] = symbol
    s = vb.load_series(symbol, sreg["tf"])
    if s is None:
        return None, "series_missing_%s_%s" % (symbol, sreg["tf"])
    d1 = vb.load_series(symbol, "d1")
    ind = vb.indicators(s)
    try:
        rows, _dirr, _sig, _ind = vg_run_rows(s, sreg, ind, d1)
    except Exception as e:  # noqa: BLE001
        return None, "%s: %s" % (type(e).__name__, str(e)[:120])
    return sorted(rows, key=lambda r: r[0]), None


def vg_run_rows(s, sreg, ind, d1):
    """Mirror ab1.registry_rows engine path with explicit symbol (vg.run_rows
    is the canonical rows builder; bias handled internally from scen['symbol'])."""
    import v32_ghij_gates as vg
    return vg.run_rows(s, sreg, vb.CostEngine(), ind)


_SER = {}


def ctx_series(symbol):
    """h1/h4/d1 (+XAU/XAG cross-refs) context for fam_cond, cached."""
    if symbol not in _SER:
        d = {}
        for tf in ("h1", "h4", "d1"):
            s = vb.load_series(symbol, tf)
            if s is not None and s["n"] > 0:
                s["_ind"] = vb.indicators(s)
                cc.ensure_x(s)
            d[tf] = s
        if d["h1"] is not None and d["h1"].get("_ind") is None:
            d["h1"]["_ind"] = vb.indicators(d["h1"])
        _SER[symbol] = d
    return _SER[symbol]


_XAU = {}


def xau_ctx():
    if "x" not in _XAU:
        d = {}
        for tf in ("h1", "d1"):
            s = vb.load_series("XAUUSD", tf)
            if s is not None:
                s["_ind"] = vb.indicators(s)
                cc.ensure_x(s)
            d[tf] = s
        ag = vb.load_series("XAGUSD", tf="h1")
        if ag is not None:
            ag["_ind"] = vb.indicators(ag)
            cc.ensure_x(ag)
        _XAU["x"] = (d["h1"], ag, d["d1"], vb.load_series("XAGUSD", "d1"))
    return _XAU["x"]


def fidx(ts_arr, ts):
    i = int(np.searchsorted(ts_arr, ts, side="right")) - 1
    return max(i, 0)


def filter_rows(track, cell, rows, symbol):
    """Apply the sha-pinned per-track entry-side predicate to base rows.
    Returns kept rows; None-result => row dropped (fail-closed, disclosed)."""
    if track in ("AJ", "AK", "AO", "AS", "BE1"):
        d = ctx_series(symbol)
        xau, xag, xau_d1, xag_d1 = xau_ctx()
        mod = {"AJ": ff471, "AK": ffk48, "AO": ffm49, "AS": ffq, "BE1": ffq}[track]
        tag, k = cell["tag"], cell["k"]
        kept = []
        for r in rows:
            c = mod.fam_cond(tag, k, int(r[0]), (1 if r[1] == 1 else -1),
                             d["h1"], d["h4"], d["d1"], xau, xag, xau_d1, xag_d1)
            if c:
                kept.append(r)
        return kept
    if track == "AQ":
        lo, hi = (int(x) for x in cell["hour_band_utc"].split("-"))
        kept = []
        for r in rows:
            ts = int(r[0])
            hr = (ts // 3600) % 24
            dow = time.gmtime(ts).tm_wday
            cls = "weekday" if dow < 5 else "weekend"
            inb = (hr >= lo and hr < hi) if hi > lo else (hr >= lo or hr < hi)
            if inb and cls == cell["dow_class"]:
                kept.append(r)
        return kept
    if track == "AD":
        s = vb.load_series(symbol, ab1.SCENS[cell["base_sid"]]["tf"])
        if s is None:
            return []
        state, age = rnc.state_age_cache(s)
        kept = []
        for r in rows:
            j = fidx(s["ts"], int(r[0]))
            if rnc.keep(state, age, j, cell["state"], cell.get("mode"),
                        cell.get("F") or {}):
                kept.append(r)
        return kept
    if track == "AT":
        s = vb.load_series(symbol, ab1.SCENS[cell["base_sid"]]["tf"])
        if s is None:
            return []
        kept = []
        for r in rows:
            st, fr = rvol.vol_state(s, int(r[0]))
            if st is not None and st == cell["state"] and fr == cell["fresh"]:
                kept.append(r)
        return kept
    if track == "AU":
        w = cell["_weights_w6_plus_bias"]
        thr = float(cell["threshold"])
        d = ctx_series(symbol)
        h1, d1s = d["h1"], d["d1"]
        if h1 is None or d1s is None:
            return []
        ind = h1["_ind"]
        kept = []
        for r in rows:
            ts = int(r[0])
            j = cc.fidx_bisect(h1["ts"], ts, cc.DUR["h1"])
            if j < 30:
                continue
            jd = int(np.searchsorted(d1s["ts"], ts, side="right")) - 1
            if jd < 20:
                continue
            f1, f2, f3 = float(ind["vol_pct_rank"][j]), float(ind["adx14"][j]), float(ind["rsi14"][j])
            if not (np.isfinite(f1) and np.isfinite(f2) and np.isfinite(f3)):
                continue
            hr = (ts // 3600) % 24
            f6 = 1.0 if float(d1s["c"][jd]) >= float(np.mean(d1s["c"][max(0, jd - 19): jd + 1])) else 0.0
            feats = [f1, f2, f3, float(np.sin(2 * np.pi * hr / 24)),
                     float(np.cos(2 * np.pi * hr / 24)), f6]
            z = w[-1] + sum(wi * fi for wi, fi in zip(w[:-1], feats))
            p = 1.0 / (1.0 + np.exp(-min(max(z, -30.0), 30.0)))
            if p >= thr:
                kept.append(r)
        return kept
    raise ValueError("unknown track %s" % track)


def sharpe_pt(rows):
    pnl = np.array([r[7] for r in rows], dtype=np.float64)
    if len(pnl) < 2:
        return None
    sd = float(np.std(pnl, ddof=1))
    return float(np.mean(pnl) / sd) if sd > 0 else None


def fold_eval(rows, folds, ts_sorted_bar_bounds):
    """Partition rows into folds by ENTRY ts (purge: entry must be inside
    [test_lo_ts, test_hi_ts)). Returns per-fold test metrics + pooled."""
    per_fold, pooled = [], []
    for (lo, thi, tlo, thi_hi) in folds:
        ts_lo, ts_hi = ts_sorted_bar_bounds[tlo], ts_sorted_bar_bounds[thi_hi - 1] + 1
        tr = [r for r in rows if ts_lo <= int(r[0]) < ts_hi]
        m = g1.pool_metrics(tr)
        m.update({"train_hi": int(thi), "test_lo": int(tlo), "test_hi": int(thi_hi),
                  "bar_tests": int(thi_hi - tlo)})
        per_fold.append(m)
        pooled.extend(tr)
    return per_fold, pooled


def aggregate(rows_all, rows_test, foldrecs):
    m = g1.pool_metrics(rows_test)
    sp = sharpe_pt(rows_test)
    return {"n": m.get("n", 0), "wr": m.get("wr"), "pf": m.get("pf"),
            "exp_R": m.get("exp_R"), "dd_pct_at_rung": m.get("dd_pct_at_rung"),
            "sharpe_pt": sp, "folds": len(foldrecs)}

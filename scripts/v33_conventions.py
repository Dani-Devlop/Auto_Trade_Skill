#!/usr/bin/env python3
"""PHASE 3M (v33) 3M_IA0 — CORRECTED CONVENTION LIBRARY (prereg 1a448c0, R13).

Implements the corrected feature-completion conventions disclosed in
docs/bridge/v33_checkpoints/3M_00_phase_open.md:
  C1 completed-bar index: for OPEN-stamped series with bar duration D,
     idx(T) = searchsorted(stamps, T - D + 1, side="right") - 1
     (includes exactly the bars whose close time stamp+D-1 <= T).
  C2 bias-at-entry: per signal bar i, d1 bias = last COMPLETED d1 day at the
     ENTRY instant (C1 evaluated at s.ts[i+1]).
  C3 Track Z ref-state mapping uses C1 on the reference d1 series.
All 16 v313l (3L) mining family predicates are reproduced here with C1 indexes —
math VERBATIM from v313l_mine_ie3.py, ONLY the index convention corrected (R10).
"""
from __future__ import annotations

import bisect

import numpy as np

DUR = {"m5": 300, "m15": 900, "m30": 1800, "h1": 3600, "h4": 14400, "d1": 86400}
DOW = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def fidx(stamps: np.ndarray, ts: int, dur: int) -> int:
    """C1: last bar whose CLOSE time <= ts (-1 if none)."""
    return int(np.searchsorted(stamps, ts - dur + 1, side="right")) - 1


def fidx_bisect(stamps, ts, dur):
    """C1, bisect variant (matches v313l code shape)."""
    return bisect.bisect_right(stamps, ts - dur + 1) - 1


def bias_map_at_entry(s: dict, d1: dict, trade_dur: int = 3600) -> np.ndarray:
    """C2: bias per signal bar i = last COMPLETED d1 day at the entry instant
    (entry of signal bar i = open of bar i+1). +1 if that day closed above its
    ema20 else -1; 0 where unavailable (mirrors vb.d1_bias_map contract)."""
    n = s["n"]
    out = np.zeros(n, dtype=np.int8)
    if d1 is None or d1["n"] < 25:
        return out
    ema20 = ema(d1["c"], 20)
    up = d1["c"] > ema20
    for i in range(n):
        ts_entry = s["ts"][i + 1] if i + 1 < n else (s["ts"][i] + trade_dur)
        j = fidx_bisect(d1["ts"], int(ts_entry), DUR["d1"])
        if j >= 0 and np.isfinite(ema20[j]):
            out[i] = 1 if up[j] else -1
    return out


def corrected_bias_rows(sid: str, ab1, vb, g1):
    """Engine-exact rows for a registry scenario, with C2 bias when the family is
    bias=d1; otherwise identical to ab1.registry_rows. Self-parity: with the
    ORIGINAL vb.d1_bias_map the replication must reproduce registry_rows EXACTLY
    (asserted inside) before the corrected bias is substituted."""
    sreg = dict(ab1.SCENS[sid])
    fam = ab1.FAMS[sreg["family_id"]]
    sreg.update({"primitive": fam["primitive"], "params": fam["params"],
                 "exit_family": fam["exit_family"], "dir": fam["dir"],
                 "bias": fam["bias"], "klass": fam["klass"]})
    rows_ref = ab1.registry_rows(sid)
    if sreg.get("bias") != "d1":
        return rows_ref, False
    ce = vb.CostEngine()
    s = vb.load_series(sreg["symbol"], sreg["tf"])
    ind = vb.indicators(s)

    def _rows(bias_map):
        P = dict(sreg["params"]); P["_tf"] = sreg["tf"]
        fn = vb.prim.PRIMITIVES[sreg["primitive"]]
        sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
        sig.setdefault("flags", {})["primitive"] = sreg["primitive"]
        dirr = vb.apply_masks(s, sreg, sig, ind, ce, bias_map)
        tr = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])),
                            sig.get("flags", {}), sreg["exit_family"], ind, None)
        rows = g1.trades_to_rows(vb.gate_filter(ce, sreg, tr), s, ind, ce, sreg["symbol"])
        return sorted(rows, key=lambda r: r[0])

    # self-parity first: replication with the ORIGINAL bias map must be EXACT
    d1 = vb.load_series(sreg["symbol"], "d1")
    rows_orig = _rows(vb.d1_bias_map(s, d1))
    assert len(rows_orig) == len(rows_ref), "self-parity n drift %s" % sid
    assert all(a[7] == b[7] and a[0] == b[0] for a, b in zip(rows_orig, rows_ref)), \
        "self-parity pnl drift %s" % sid
    return _rows(bias_map_at_entry(s, d1)), True


# ---- corrected family predicates (math VERBATIM v313l_mine_ie3; index C1) ----

def ret_cond_c1(series, ts, k, side, dur=3600):
    """O1/H4/R6/LLX/LLA: side*ret(k) > 0 with bars fully closed at ts."""
    if series is None:
        return None
    j = fidx_bisect(series["ts"], ts, dur)
    i = j - k
    if j < 0 or i < 0:
        return None
    c0, c1 = series["c"][i], series["c"][j]
    if c0 == 0:
        return None
    return side * float(c1 / c0 - 1.0) > 0


def vp_cond_c1(h1, ts, which):
    ind = h1["_ind"]
    j = fidx_bisect(h1["ts"], ts, DUR["h1"])
    if j < 300:
        return None
    vol = ind["atr"][j - 300: j + 1] / h1["c"][j - 300: j + 1]
    v = ind["atr"][j] / h1["c"][j]
    if not np.isfinite(v):
        return None
    pct = float((vol[~np.isnan(vol)] < v).mean())
    if which == "p<33":
        return pct < 0.33
    if which == "p33-66":
        return 0.33 <= pct <= 0.66
    return pct > 0.66


def session_cond(ts, which):
    h = (ts % 86400) // 3600
    if which == "asia":
        return 0 <= h < 7
    if which == "london":
        return 7 <= h < 13
    return 13 <= h < 21


def adx_cond_c1(series, ts, which, dur=3600):
    ind = series["_ind"]
    j = fidx_bisect(series["ts"], ts, dur)
    if j < 0:
        return None
    a = ind["adx14"][j]
    if not np.isfinite(a):
        return None
    return (a >= 25) if which == "trend" else (a < 20)


def ema(x, n):
    out = np.full(len(x), np.nan)
    if len(x) < n:
        return out
    a = 2.0 / (n + 1.0)
    out[n - 1] = x[:n].mean()
    for i in range(n, len(x)):
        out[i] = a * x[i] + (1 - a) * out[i - 1]
    return out


def slope_sign_c1(series_ts, series_v, ts, ema_n, span, dur):
    j = fidx_bisect(series_ts, ts, dur)
    if j < span or j < ema_n:
        return None
    e = ema(series_v[max(0, j - span - ema_n): j + 1], ema_n)
    if len(e) < span + 1 or not np.isfinite(e[-1]) or not np.isfinite(e[-1 - span]):
        return None
    return 1 if e[-1] > e[-1 - span] else (-1 if e[-1] < e[-1 - span] else 0)


def slope_aligned_c1(series, ts, ema_n, span, side):
    ss = slope_sign_c1(series["ts"], series["c"], ts, ema_n, span, 3600)
    return None if ss is None else (side * ss > 0)


def slope_sign_mode_c1(series, ts, ema_n, span, which):
    ss = slope_sign_c1(series["ts"], series["c"], ts, ema_n, span, 14400)
    if ss is None:
        return None
    return ss > 0 if which == "aligned" else ss < 0


def donchian_cond_c1(series, ts, win, which):
    j = fidx_bisect(series["ts"], ts, DUR["h1"])
    if j < win:
        return None
    w = series["c"][j - win: j + 1]
    pos = (series["c"][j] - w.min()) / (w.max() - w.min()) if w.max() > w.min() else 0.5
    return pos < 0.3 if which == "low" else pos > 0.7


def gap_cond_verbatim(d1, ts, which):
    """GP: entry-day d1 OPEN vs prior-day CLOSE — SAFE verbatim (the entry-day
    open is known from the day's 00:00; the prior close is completed). Kept
    UNCHANGED per prereg (S1: only the leaky conventions are corrected)."""
    j = bisect.bisect_right(d1["ts"], ts) - 2  # the COMPLETED d1 bar before entry day
    if j < 1:
        return None
    gap = d1["o"][j + 1] - d1["c"][j] if j + 1 < d1["n"] else None
    if gap is None or not np.isfinite(gap):
        return None
    return gap > 0 if which == "up" else gap < 0


def dow_cond(ts, which):
    d = DOW[__import__("time").gmtime(ts).tm_wday]
    return d == ("Mon" if which == "mon" else "Fri")


def mom_cond_d1_c1(d1, ts, k, which, side):
    """M2 corrected (C1 on d1): last d1 bar with close time <= entry ts."""
    j = fidx_bisect(d1["ts"], ts, DUR["d1"])
    if j < k:
        return None
    ret = d1["c"][j] / d1["c"][j - k] - 1.0
    if which == "aligned":
        return side * ret > 0
    return side * ret < 0


def vol_cond_c1(h1, ts, which):
    j = fidx_bisect(h1["ts"], ts, DUR["h1"])
    if j < 20:
        return None
    v = h1["v"][j]
    ma = h1["v"][j - 20: j].mean()
    if ma <= 0 or not np.isfinite(v):
        return None
    r = v / ma
    return r > 1.5 if which == "surge" else r < 0.7


def atrma_cond_c1(h1, ts, which):
    ind = h1["_ind"]
    j = fidx_bisect(h1["ts"], ts, DUR["h1"])
    if j < 50:
        return None
    vol = ind["atr"][j - 50: j + 1] / h1["c"][j - 50: j + 1]
    v = ind["atr"][j] / h1["c"][j]
    if not np.isfinite(v):
        return None
    ma = np.nanmean(vol)
    if not np.isfinite(ma):
        return None
    return v > ma if which == "above" else v < ma

#!/usr/bin/env python3
"""PHASE 5G-FULL (v58) — VB1 MASSIVE MINING F-series predicates (FA..FJ).

10 NEW zero-overlap constructions (v58; FA..FJ block chosen AFTER collision-proof assert rejected WA..WJ (taken by prior module); amend committed BEFORE run per R13; construction semantics unchanged) asserted in runner
against ALL prior families modules' TAGS). Volume-FREE (metals/FX stores carry
no volume, R45). Higher-TF reads use the CANONICAL completed-bar helper
(v561_completed_bar.d1_completed_index; R220). All constructions arithmetically
DISTINCT from every prior family set (B*/E*/H*/J*/K*/L*/M*/N*/O*/Q*/R/S*/T*/
U*/V/W-tracks/X/Y/Z series — module docstrings of those sets):

  FA h1 streak of bars fully inside ema20+-0.5*atr14 band (coiling streak)
     — location-based streak (ZE was sign run-length; YM was same-color count)
  FB d1 ema20-ema50 spread z-score, rolling 60 d1 closes (trend spread regime)
     — statistical z normalization (YN/YP were ATR-unit cross distances, YK was atr ratio slope)
  FC h4 two-window range-energy ratio: sum(range,5) / sum(range,20) buckets
     — sum-over-sum (YH was single-bar rng/rng_mean20; EL was 1-lag ratio)
  FD d1 up-close fraction over last 12 completed d1 closes EXCLUDING current
     — windowed exclusion fraction (ZE run-length, YM in-day h1 count, EP majority)
  FE h1 same-UTC-hour return std over trailing 5 same-hour occurrences
     — hour-seasonal vol regime (KM was d1 range rank raw; no prior hour-seasonal)
  FF d1 atr14/close level percentile, trailing 250 (price-normalized vol level)
     — price-normalized ATR level (ZM was atr5/atr20 ratio; KM raw range rank)
  FG h4 RSI14 3-bar slope buckets (momentum-of-momentum)
     — indicator slope on RSI (no prior RSI-slope family; EA session-typed)
  FH d1 log-return skewness, trailing 20 completed d1 closes (asymmetry regime)
     — third-moment statistic (YO median|jump|, ZI std/mean|ret|, YE autocorr)
  FI h1 atr14 relative acceleration: atr[j]/atr[j-3] - 1 buckets
     — relative vol acceleration (YK was d1 atr5/atr20 slope LEVEL ratio)
  FJ d1 close distance to trailing 250-bar high, percentile buckets
     — DISTANCE percentile to 250-bar extreme (YJ was AGE-since 20-bar extreme)

fam_cond: True/False/None (None = feature unavailable => row dropped,
fail-closed). Side-agnostic. NO volume reads. NO orders (rc=7-compatible).
"""
from __future__ import annotations

import numpy as np
from v33_conventions import fidx_bisect, DUR  # noqa: F401
import v561_completed_bar as cb

EPS = 1e-12

TAGS = ("FA FB FC FD FE FF FG FH FI FJ").split()

KS_GRID = {
    "FA": ["coil_lo", "coil_midlo", "coil_midhi", "coil_hi"],
    "FB": ["spread_lo", "spread_midlo", "spread_midhi", "spread_hi"],
    "FC": ["ren_lo", "ren_midlo", "ren_midhi", "ren_hi"],
    "FD": ["upfrac_lo", "upfrac_midlo", "upfrac_midhi", "upfrac_hi"],
    "FE": ["hourvol_lo", "hourvol_midlo", "hourvol_midhi", "hourvol_hi"],
    "FF": ["vollevel_lo", "vollevel_midlo", "vollevel_midhi", "vollevel_hi"],
    "FG": ["rsislope_dn", "rsislope_flat", "rsislope_up", "rsislope_hot"],
    "FH": ["skew_neg", "skew_flatneg", "skew_flatpos", "skew_pos"],
    "FI": ["acc_cool", "acc_flat", "acc_warm", "acc_hot"],
    "FJ": ["dist_lo", "dist_midlo", "dist_midhi", "dist_hi"],
}


def _ind(s, name, j):
    try:
        v = s["_ind"][name][j]
    except Exception:
        return None
    return None if not np.isfinite(v) else float(v)


def _tf_state(s, ts, dur, min_n):
    if s is None or s.get("n", 0) < min_n:
        return None
    j = fidx_bisect(s["ts"], ts, dur)
    if j < 0:
        return None
    return j, (np.asarray(s["o"], dtype=float), np.asarray(s["c"], dtype=float),
               np.asarray(s["h"], dtype=float), np.asarray(s["l"], dtype=float))


def _d1_state(d1, ts):
    """COMPLETED-bar d1 state (canonical helper; fail-closed)."""
    if d1 is None:
        return None
    jd = cb.d1_completed_index(d1, ts)
    if jd is None or jd < 1:
        return None
    return jd, (np.asarray(d1["o"], dtype=float), np.asarray(d1["c"], dtype=float),
                np.asarray(d1["h"], dtype=float), np.asarray(d1["l"], dtype=float))


def _bucket(table, k):
    if k not in table:
        return None
    return bool(table[k])


def fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1):
    """Frozen entry-side filter for the W-series (v58 VB1)."""
    if h1 is None or h1.get("n", 0) < 30:
        return None
    j1, (o1, c1, hi1, lo1) = _tf_state(h1, ts, DUR["h1"], 30)
    if j1 is None:
        return None
    a1 = _ind(h1, "atr", j1)

    # ---------------- FA h1 coiling streak inside ema20+-0.5atr band -------
    if tag == "FA":
        e = _ind(h1, "ema20", j1)
        if a1 is None or e is None or a1 <= EPS or j1 < 25:
            return None
        n = 0
        for i in range(j1, max(j1 - 25, 0), -1):
            band = 0.5 * float(_ind(h1, "atr", i) or EPS)
            em = float(_ind(h1, "ema20", i) or np.nan)
            if not np.isfinite(em):
                break
            if hi1[i] <= em + band and lo1[i] >= em - band:
                n += 1
            else:
                break
        return _bucket({"coil_lo": n <= 1, "coil_midlo": 2 <= n <= 4,
                        "coil_midhi": 5 <= n <= 8, "coil_hi": n >= 9}, k)

    # ---------------- FB d1 ema20-ema50 spread z-score, rolling 60 ---------
    if tag == "FB":
        st = _d1_state(d1, ts)
        if st is None:
            return None
        jd, (od, cd, hid, lod) = st
        if jd < 60:
            return None
        e20 = _ind(d1, "ema20", jd)
        e50 = _ind(d1, "ema50", jd)
        a = _ind(d1, "atr", jd)
        if e20 is None or e50 is None or a is None or a <= EPS:
            return None
        # rolling spread z via 60-close window approximated by ema spread / atr z
        sprd = (e20 - e50) / a
        wins = []
        for i in range(jd - 59, jd + 1):
            s20 = _ind(d1, "ema20", i)
            s50 = _ind(d1, "ema50", i)
            sa = _ind(d1, "atr", i)
            if s20 is None or s50 is None or sa is None or sa <= EPS:
                continue
            wins.append((s20 - s50) / sa)
        if len(wins) < 40:
            return None
        w = np.array(wins)
        z = (sprd - w.mean()) / (w.std() + EPS)
        return _bucket({"spread_lo": z < -1.0, "spread_midlo": -1.0 <= z < -0.25,
                        "spread_midhi": -0.25 <= z < 0.75, "spread_hi": z >= 0.75}, k)

    # ---------------- FC h4 two-window range-energy ratio ------------------
    if tag == "FC":
        st4 = _tf_state(h4, ts, DUR["h4"], 40)
        if st4 is None:
            return None
        j4, (o4, c4, hi4, lo4) = st4
        if j4 < 25:
            return None
        rng4 = hi4 - lo4
        s5 = float(rng4[j4 - 4:j4 + 1].sum())
        s20 = float(rng4[j4 - 24:j4 - 4].sum())
        if s20 <= EPS:
            return None
        ratio = s5 / s20
        return _bucket({"ren_lo": ratio < 0.15, "ren_midlo": 0.15 <= ratio < 0.25,
                        "ren_midhi": 0.25 <= ratio < 0.40, "ren_hi": ratio >= 0.40}, k)

    # ---------------- FD d1 up-close fraction, last 12 excl current --------
    if tag == "FD":
        st = _d1_state(d1, ts)
        if st is None:
            return None
        jd, (od, cd, hid, lod) = st
        if jd < 13:
            return None
        seg = cd[jd - 12:jd]  # excludes current bar
        ups = float((seg[1:] > seg[:-1]).sum()) / max(1, len(seg) - 1)
        return _bucket({"upfrac_lo": ups < 0.25, "upfrac_midlo": 0.25 <= ups < 0.45,
                        "upfrac_midhi": 0.45 <= ups < 0.65, "upfrac_hi": ups >= 0.65}, k)

    # ---------------- FE h1 same-UTC-hour vol, trailing 5 occurrences ------
    if tag == "FE":
        if j1 < 200 or a1 is None or a1 <= EPS:
            return None
        hr = int((int(ts) // 3600) % 24)
        same = [i for i in range(max(0, j1 - 200), j1)
                if int(int(h1["ts"][i]) // 3600) % 24 == hr]
        if len(same) < 5:
            return None
        rets = []
        for i in same[-5:]:
            if i < 1:
                continue
            r = (c1[i] / max(c1[i - 1], EPS)) - 1.0
            rets.append(r)
        if len(rets) < 3:
            return None
        sd = float(np.std(rets))
        z = sd / (a1 / float(c1[j1]) + EPS)
        return _bucket({"hourvol_lo": z < 0.4, "hourvol_midlo": 0.4 <= z < 0.8,
                        "hourvol_midhi": 0.8 <= z < 1.4, "hourvol_hi": z >= 1.4}, k)

    # ---------------- FF d1 atr14/close level percentile, trailing 250 -----
    if tag == "FF":
        st = _d1_state(d1, ts)
        if st is None:
            return None
        jd, (od, cd, hid, lod) = st
        if jd < 250:
            return None
        ratios = []
        for i in range(jd - 249, jd + 1):
            aa = _ind(d1, "atr", i)
            if aa is None or aa <= EPS or cd[i] <= EPS:
                continue
            ratios.append(aa / cd[i])
        if len(ratios) < 150:
            return None
        arr = np.array(ratios)
        pct = float((arr <= arr[-1]).mean())
        return _bucket({"vollevel_lo": pct < 0.25, "vollevel_midlo": 0.25 <= pct < 0.5,
                        "vollevel_midhi": 0.5 <= pct < 0.75, "vollevel_hi": pct >= 0.75}, k)

    # ---------------- FG h4 RSI14 3-bar slope ------------------------------
    if tag == "FG":
        st4 = _tf_state(h4, ts, DUR["h4"], 40)
        if st4 is None:
            return None
        j4, (o4, c4, hi4, lo4) = st4
        r3 = _ind(h4, "rsi14", j4)
        r0 = _ind(h4, "rsi14", j4 - 3)
        if r3 is None or r0 is None:
            return None
        slope = r3 - r0
        return _bucket({"rsislope_dn": slope < -8.0, "rsislope_flat": -8.0 <= slope < -1.0,
                        "rsislope_up": -1.0 <= slope < 6.0, "rsislope_hot": slope >= 6.0}, k)

    # ---------------- FH d1 log-return skewness, trailing 20 ---------------
    if tag == "FH":
        st = _d1_state(d1, ts)
        if st is None:
            return None
        jd, (od, cd, hid, lod) = st
        if jd < 21:
            return None
        seg = cd[jd - 20:jd + 1]
        with np.errstate(divide="ignore", invalid="ignore"):
            r = np.diff(np.log(np.maximum(seg, EPS)))
        r = r[np.isfinite(r)]
        if len(r) < 15:
            return None
        mu = r.mean()
        sd = r.std()
        if sd <= EPS:
            return None
        sk = float(((r - mu) ** 3).mean() / (sd ** 3))
        return _bucket({"skew_neg": sk < -0.8, "skew_flatneg": -0.8 <= sk < -0.1,
                        "skew_flatpos": -0.1 <= sk < 0.5, "skew_pos": sk >= 0.5}, k)

    # ---------------- FI h1 atr relative acceleration -----------------------
    if tag == "FI":
        a0 = _ind(h1, "atr", j1)
        a3 = _ind(h1, "atr", j1 - 3)
        if a0 is None or a3 is None or a3 <= EPS or a0 <= EPS:
            return None
        acc = a0 / a3 - 1.0
        return _bucket({"acc_cool": acc < -0.10, "acc_flat": -0.10 <= acc < 0.02,
                        "acc_warm": 0.02 <= acc < 0.15, "acc_hot": acc >= 0.15}, k)

    # ---------------- FJ d1 close distance to 250-bar high -----------------
    if tag == "FJ":
        st = _d1_state(d1, ts)
        if st is None:
            return None
        jd, (od, cd, hid, lod) = st
        if jd < 250:
            return None
        hi250 = float(hid[jd - 249:jd + 1].max())
        dist = 1.0 - float(cd[jd]) / max(hi250, EPS)
        return _bucket({"dist_lo": dist < 0.02, "dist_midlo": 0.02 <= dist < 0.06,
                        "dist_midhi": 0.06 <= dist < 0.15, "dist_hi": dist >= 0.15}, k)

    return None

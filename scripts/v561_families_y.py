#!/usr/bin/env python3
"""PHASE 6C-FULL (v56.1) — RE1 MASSIVE MINING G-series predicates (YA..YP).

15 NEW zero-overlap constructions (v56.1; grep-collision proof in
scripts/v561_re1_tag_scan.py). Volume-FREE (metals/FX stores carry no volume,
R45). Higher-TF reads use the CANONICAL completed-bar helper
(v561_completed_bar.d1_completed_index; R220) — mined post-I-54.6, so no
re-qualification is needed (disclosed). All constructions arithmetically
DISTINCT from every prior family set (B*/E*/H*/J*/K*/L*/M*/N*/O*/Q*/R/S*/
T*/U*/V/W/X/Y/Z series — see module docstrings of those sets):

  YA h1 typical-price deviation z-score, rolling 48          (EG was session-typed)
  YB h4 body-to-range percentile rank, rolling 20            (EE ranked RANGE not body)
  YC d1 overnight gap vs prior-day range ratio               (ZN was h1 o-c gap/ATR)
  YD h1 rolling upper/lower wick mean ratio, 12              (EO was per-bar difference)
  YE d1 close-close lag-1 autocorr estimate, last 10         (ZE run-length, EF majority)
  YG h4 close vs typical-price mean20 distance, ATR units    (EM was hi/lo channel)
  YH h1 range expansion rng/rng_mean20 buckets               (EL was 1-lag ratio)
  YI d1 Kauffman efficiency ratio, 5-day                     (ZE/ZP are sign-based)
  YJ h1 bars since 20-bar high/low extreme buckets           (EA was since day open)
  YK d1 atr5/atr20 SLOPE buckets                              (ZM was ratio LEVEL)
  YL h4 close position in sma20±2sd band, percentile         (EK was h1 z-score)
  YM h1 same-color bar count within UTC day buckets          (ZP used c-c[-1] signs)
  YN h4 typical-MA fast/slow cross distance, ATR (BM/EI were streak/side)
  YO h1 median |close-jump| / atr over 12                    (ZI was std/mean|ret|)
  YP h4 typical-MA fast(10)/slow(40) cross distance, ATR     (BM/EI were streak/side)
  YP d1 range percentile conditioned on UTC weekday          (KM was d1 range rank raw)

fam_cond: True/False/None (None = feature unavailable => row dropped,
fail-closed). Side-agnostic. NO volume reads. NO orders (rc=7-compatible).
"""
from __future__ import annotations

import numpy as np
from v33_conventions import fidx_bisect, DUR  # noqa: F401
import v561_completed_bar as cb

EPS = 1e-12

TAGS = ("YA YB YC YD YE YG YH YI YJ YK YL YM YN YO YP").split()

KS_GRID = {
    "YA": ["tpz_low", "tpz_midlo", "tpz_midhi", "tpz_high"],
    "YB": ["bodypct_lo", "bodypct_midlo", "bodypct_midhi", "bodypct_hi"],
    "YC": ["gap_dn", "gap_flat", "gap_up", "gap_big"],
    "YD": ["wick_dn", "wick_bal", "wick_up", "wick_ext"],
    "YE": ["ac_neg", "ac_zero", "ac_pos", "ac_strong"],
    "YG": ["tpd_below", "tpd_near", "tpd_above", "tpd_far"],
    "YH": ["rex_calm", "rex_norm", "rex_exp", "rex_ext"],
    "YI": ["er_chop", "er_weak", "er_trend", "er_strong"],
    "YJ": ["age_newhigh", "age_mid", "age_old", "age_veryold"],
    "YK": ["atrslope_cool", "atrslope_flat", "atrslope_warm", "atrslope_hot"],
    "YL": ["band_lo", "band_midlo", "band_midhi", "band_hi"],
    "YM": ["col_0_2", "col_3_5", "col_6_8", "col_9p"],
    "YO": ["mj_calm", "mj_norm", "mj_jump", "mj_ext"],
    "YN": ["ma_cross_dn", "ma_cross_flat", "ma_cross_up", "ma_cross_far"],
    "YP": ["wd_lo", "wd_mid", "wd_hi", "wd_ext"],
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
    """Frozen entry-side filter for the G-series (v56.1 RE1)."""
    if h1 is None or h1.get("n", 0) < 30:
        return None
    j1, (o1, c1, hi1, lo1) = _tf_state(h1, ts, DUR["h1"], 30)
    if j1 is None:
        return None
    a1 = _ind(h1, "atr", j1)
    r1 = hi1 - lo1

    # ---------------- YA h1 typical-price deviation z-score, rolling 48 -----
    if tag == "YA":
        if j1 < 48 or a1 is None or a1 <= EPS:
            return None
        tp = (o1[j1 - 47:j1 + 1] + c1[j1 - 47:j1 + 1] + hi1[j1 - 47:j1 + 1]
              + lo1[j1 - 47:j1 + 1]) / 4.0
        z = (tp[-1] - tp.mean()) / (tp.std() + EPS)
        return _bucket({"tpz_low": z < -1.0, "tpz_midlo": -1.0 <= z < -0.25,
                        "tpz_midhi": -0.25 <= z < 0.75, "tpz_high": z >= 0.75}, k)

    # ---------------- YB h4 body-to-range percentile, rolling 20 ------------
    if tag == "YB":
        st4 = _tf_state(h4, ts, DUR["h4"], 40)
        if st4 is None:
            return None
        j4, (o4, c4, hi4, lo4) = st4
        if j4 < 20:
            return None
        rng4 = hi4[j4 - 19:j4 + 1] - lo4[j4 - 19:j4 + 1]
        body4 = np.abs(c4[j4 - 19:j4 + 1] - o4[j4 - 19:j4 + 1])
        with np.errstate(divide="ignore", invalid="ignore"):
            frac = np.where(rng4 > EPS, body4 / np.maximum(rng4, EPS), np.nan)
        cur = frac[-1]
        if not np.isfinite(cur):
            return None
        pct = float(np.nanmean(frac < cur)) * 100.0
        return _bucket({"bodypct_lo": pct < 25.0, "bodypct_midlo": 25.0 <= pct < 50.0,
                        "bodypct_midhi": 50.0 <= pct < 75.0,
                        "bodypct_hi": pct >= 75.0}, k)

    # ---------------- YC d1 overnight gap vs prior-day range ----------------
    if tag == "YC":
        std = _d1_state(d1, ts)
        if std is None or std[0] < 1:
            return None
        jd, (od, cd, hid, lod) = std
        rng_prev = float(hid[jd - 1] - lod[jd - 1])
        if rng_prev <= EPS:
            return None
        gap = (float(od[jd]) - float(cd[jd - 1])) / rng_prev
        return _bucket({"gap_dn": gap < -0.15, "gap_flat": -0.15 <= gap < 0.0,
                        "gap_up": 0.0 <= gap < 0.15, "gap_big": gap >= 0.15}, k)

    # ---------------- YD h1 rolling wick asymmetry ratio, 12 ----------------
    if tag == "YD":
        if j1 < 13:
            return None
        rng1 = np.maximum(r1[j1 - 11:j1 + 1], EPS)
        uw = (hi1[j1 - 11:j1 + 1]
              - np.maximum(o1[j1 - 11:j1 + 1], c1[j1 - 11:j1 + 1])) / rng1
        lw = (np.minimum(o1[j1 - 11:j1 + 1], c1[j1 - 11:j1 + 1])
              - lo1[j1 - 11:j1 + 1]) / rng1
        ratio = float(np.mean(uw) / (np.mean(lw) + EPS))
        return _bucket({"wick_dn": ratio < 0.75, "wick_bal": 0.75 <= ratio < 1.15,
                        "wick_up": 1.15 <= ratio < 1.8, "wick_ext": ratio >= 1.8}, k)

    # ---------------- YE d1 lag-1 autocorr estimate, last 10 ----------------
    if tag == "YE":
        std = _d1_state(d1, ts)
        if std is None or std[0] < 11:
            return None
        jd, (_od, cd, _hid, _lod) = std
        rets = np.diff(np.log(np.maximum(cd[jd - 10:jd + 1], EPS)))
        if rets.std() <= EPS:
            return None
        ac = float(np.corrcoef(rets[:-1], rets[1:])[0, 1])
        return _bucket({"ac_neg": ac < -0.35, "ac_zero": -0.35 <= ac < -0.05,
                        "ac_pos": -0.05 <= ac < 0.3, "ac_strong": ac >= 0.3}, k)

    # ---------------- YG h4 close vs typical mean20, ATR units --------------
    if tag == "YG":
        st4 = _tf_state(h4, ts, DUR["h4"], 40)
        if st4 is None:
            return None
        j4, (o4, c4, hi4, lo4) = st4
        if j4 < 20:
            return None
        a4 = _ind(h4, "atr", j4)
        if a4 is None or a4 <= EPS:
            return None
        tp = (o4[j4 - 19:j4 + 1] + c4[j4 - 19:j4 + 1] + hi4[j4 - 19:j4 + 1]
              + lo4[j4 - 19:j4 + 1]) / 4.0
        dist = float((c4[j4] - tp.mean()) / a4)
        return _bucket({"tpd_below": dist < -1.5, "tpd_near": -1.5 <= dist < -0.25,
                        "tpd_above": -0.25 <= dist < 1.5, "tpd_far": dist >= 1.5}, k)

    # ---------------- YH h1 range expansion rng/rng_mean20 ------------------
    if tag == "YH":
        if j1 < 21 or a1 is None:
            return None
        m20 = float(np.mean(r1[j1 - 20:j1]))
        if m20 <= EPS:
            return None
        rex = float(r1[j1] / m20)
        return _bucket({"rex_calm": rex < 0.6, "rex_norm": 0.6 <= rex < 1.1,
                        "rex_exp": 1.1 <= rex < 2.0, "rex_ext": rex >= 2.0}, k)

    # ---------------- YI d1 Kauffman efficiency ratio, 5-day ----------------
    if tag == "YI":
        std = _d1_state(d1, ts)
        if std is None or std[0] < 6:
            return None
        jd, (_od, cd, _hid, _lod) = std
        seg = cd[jd - 5:jd + 1]
        net = abs(float(seg[-1] - seg[0]))
        path = float(np.abs(np.diff(seg)).sum())
        if path <= EPS:
            return None
        er = net / path
        return _bucket({"er_chop": er < 0.15, "er_weak": 0.15 <= er < 0.35,
                        "er_trend": 0.35 <= er < 0.6, "er_strong": er >= 0.6}, k)

    # ---------------- YJ h1 bars since 20-bar extreme ------------------------
    if tag == "YJ":
        if j1 < 21:
            return None
        hi20 = hi1[j1 - 20:j1 + 1]
        lo20 = lo1[j1 - 20:j1 + 1]
        age = min(j1 - int(np.argmax(hi20)) - 1 + j1 - 20,
                  j1 - int(np.argmin(lo20)) - 1 + j1 - 20)
        age = j1 - max(int(np.argmax(hi20)) + j1 - 20, int(np.argmin(lo20)) + j1 - 20)
        return _bucket({"age_newhigh": age <= 3, "age_mid": 4 <= age <= 9,
                        "age_old": 10 <= age <= 15, "age_veryold": age >= 16}, k)

    # ---------------- YK d1 atr5/atr20 slope ---------------------------------
    if tag == "YK":
        std = _d1_state(d1, ts)
        if std is None or std[0] < 21:
            return None
        jd, (od, cd, hid, lod) = std
        tr = np.maximum(hid[jd - 20:jd + 1] - lod[jd - 20:jd + 1],
                        np.abs(hid[jd - 20:jd + 1] - cd[jd - 21:jd]))
        a5 = float(np.mean(tr[-5:]))
        a20 = float(np.mean(tr))
        if a20 <= EPS:
            return None
        r = a5 / a20
        return _bucket({"atrslope_cool": r < 0.85, "atrslope_flat": 0.85 <= r < 1.0,
                        "atrslope_warm": 1.0 <= r < 1.2, "atrslope_hot": r >= 1.2}, k)

    # ---------------- YL h4 close position in sma20±2sd band -----------------
    if tag == "YL":
        st4 = _tf_state(h4, ts, DUR["h4"], 40)
        if st4 is None:
            return None
        j4, (_o4, c4, _hi4, _lo4) = st4
        if j4 < 20:
            return None
        seg = c4[j4 - 19:j4 + 1]
        mu, sd = float(seg.mean()), float(seg.std())
        if sd <= EPS:
            return None
        z = (float(c4[j4]) - mu) / (2.0 * sd)
        pct = 50.0 * (1.0 + max(-1.0, min(1.0, z)))
        return _bucket({"band_lo": pct < 20.0, "band_midlo": 20.0 <= pct < 45.0,
                        "band_midhi": 45.0 <= pct < 75.0, "band_hi": pct >= 75.0}, k)

    # ---------------- YM h1 same-color count within UTC day ------------------
    if tag == "YM":
        if j1 < 25:
            return None
        day_open = (int(ts) // 86400) * 86400
        start = int(np.searchsorted(h1["ts"], day_open, side="left"))
        if j1 - start < 1:
            return None
        colors = np.sign(c1[start:j1 + 1] - o1[start:j1 + 1])
        colors = colors[colors != 0]
        if colors.size == 0:
            return None
        # longest same-sign streak within the day
        best = cur = 1
        for i in range(1, colors.size):
            cur = cur + 1 if colors[i] == colors[i - 1] else 1
            best = max(best, cur)
        return _bucket({"col_0_2": best <= 2, "col_3_5": 3 <= best <= 5,
                        "col_6_8": 6 <= best <= 8, "col_9p": best >= 9}, k)

    # ---------------- YO h1 median |close-jump| / atr over 12 ----------------
    if tag == "YO":
        if j1 < 13 or a1 is None or a1 <= EPS:
            return None
        jumps = np.abs(np.diff(c1[j1 - 12:j1 + 1]))
        mj = float(np.median(jumps)) / a1
        return _bucket({"mj_calm": mj < 0.15, "mj_norm": 0.15 <= mj < 0.35,
                        "mj_jump": 0.35 <= mj < 0.6, "mj_ext": mj >= 0.6}, k)

    # ---------------- YP h4 typical-MA fast/slow cross distance, ATR --------
    if tag == "YN":
        st4 = _tf_state(h4, ts, DUR["h4"], 60)
        if st4 is None:
            return None
        j4, (o4, c4, hi4, lo4) = st4
        if j4 < 40:
            return None
        a4 = _ind(h4, "atr", j4)
        if a4 is None or a4 <= EPS:
            return None
        tp4 = (o4 + c4 + hi4 + lo4) / 4.0
        fast = float(tp4[j4 - 9:j4 + 1].mean())
        slow = float(tp4[j4 - 39:j4 + 1].mean())
        d_atr = float((fast - slow) / a4)
        return _bucket({"ma_cross_dn": d_atr < -1.0,
                        "ma_cross_flat": -1.0 <= d_atr < 0.25,
                        "ma_cross_up": 0.25 <= d_atr < 1.5,
                        "ma_cross_far": d_atr >= 1.5}, k)

    # ---------------- YP d1 range percentile by UTC weekday ------------------
    if tag == "YP":
        std = _d1_state(d1, ts)
        if std is None or std[0] < 12:
            return None
        jd, (_od, _cd, hid, lod) = std
        rngs = hid[max(0, jd - 60):jd] - lod[max(0, jd - 60):jd]
        wd_hist = {}
        for i in range(len(rngs)):
            wd = ((int(d1["ts"][jd - len(rngs) + i]) // 86400) + 4) % 7
            wd_hist.setdefault(wd, []).append(float(rngs[i]))
        cur_wd = ((int(d1["ts"][jd]) // 86400) + 4) % 7
        hist = wd_hist.get(cur_wd, [])
        if len(hist) < 5:
            return None
        cur_rng = float(hid[jd] - lod[jd])
        pct = 100.0 * float(np.mean(np.asarray(hist) < cur_rng))
        return _bucket({"wd_lo": pct < 25.0, "wd_mid": 25.0 <= pct < 55.0,
                        "wd_hi": 55.0 <= pct < 80.0, "wd_ext": pct >= 80.0}, k)

    return None


layer_invariants_note = "G-series: volume-free, completed-bar d1 (canonical), no orders"

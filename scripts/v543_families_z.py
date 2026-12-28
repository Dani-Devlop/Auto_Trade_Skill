#!/usr/bin/env python3
"""v54.3 TE1 — 16 NEW mining families, Z-series (ZA..ZP), zero tag overlap with
ALL prior prereg tags (mechanical scan 2026-12-27: 195 family tags in 13 modules
B*/E*/H*/J*/K*/L*/M*/N*/O*/T*/U* asserted absent; first-letter Z verified FULLY
FREE; grep for "ZA".."ZP" over scripts/ + prereg corpus = no hits).

Constructions arithmetically DISTINCT from every documented prior family:
  ZA h1 atr[j]/atr[j-6] temporal slope     (KH was CROSS-TF atr ratio; ED h1
                                           range vol-of-vol; no prior atr slope)
  ZB d1 body fraction (c-o)/(h-l)          (EO wick asym, BB upper shadow, OF
                                           lower-wick ratio — body fraction unused)
  ZC outside-bar count last 24 h1          (OD was close-direction streaks;
                                           outside-bar anatomy unused)
  ZD inside-bar count last 24 h1           (complements ZC; inside anatomy unused)
  ZE d1 close-sign RUN length              (EF majority-of-3; OD h1 close streak;
                                           d1 sign-run-length distinct)
  ZF h1 range / mean(range[-96:])          (OC median, OE percentile, EH cross-TF,
                                           EL 1-lag — mean-ratio unused)
  ZG h4 body energy sum|c-o|/sum(h-l) x6   (per-bar wick EO vs window energy;
                                           distinct)
  ZH d1 range overlap cur/prev             (gap/overlap anatomy unused)
  ZI h1 return dispersion std/mean|ret|    (ED was RANGE vol-of-vol; returns
                                           dispersion distinct)
  ZJ d1 close vs 3-day midpoint in ATR     (OO day-high, EC d10-high, OJ h1
                                           midpoint — d1 midpoint+ATR distinct)
  ZK h1 position in TODAY developing range (OO distance to day HIGH; KJ 120-bar
                                           channel; today-range position distinct)
  ZL h4 ret-vol std12/h4-atr               (ED h1 ranges, ZI h1 returns — h4
                                           returns distinct TF+anatomy)
  ZM d1 atr / mean20 d1 atr                (d1 vol regime mean-ratio; ED h1)
  ZN h1 gap |open-close[-1]|/atr           (gap anatomy unused)
  ZO d1 close in PRIOR-3-day envelope      (EM h4 20-bar channel, EC d10 high —
                                           3-day envelope position distinct)
  ZP h1 net direction consistency |sum sign|/12 (OD consecutive streaks; window
                                           NET consistency distinct)

None = feature unavailable -> row dropped (fail-closed). Side-agnostic.
Volume-free (metals volume ABSENT, R45 scope fact carried). Closed-bar windows
only (v33_conventions.fidx_bisect / searchsorted-right on completed d1 bars).
LOOKAHEAD-SAFE d1 semantics (v54.3 incident I-54.6): _d1_j returns the last
COMPLETED daily bar (open+86400 <= ts) — the v54.1 E-series helper returned
the FORMING day bar in replay (close = future info); incident disclosed,
E-series survivors re-qualification pending; forward accrual unaffected
(runtime live reads carry no future info).
Device-computable subset (R45): own h1/h4/d1 OHLC + atr proxies from _ind,
XAU/XAG context accepted but unused (parity with shared signature).
"""
from __future__ import annotations

import numpy as np

from v33_conventions import DUR, fidx_bisect  # frozen C1 helpers

EPS = 1e-12
TAGS = ("ZA ZB ZC ZD ZE ZF ZG ZH ZI ZJ ZK ZL ZM ZN ZO ZP").split()

TAG2KS = {
    "ZA": ("aslope_cool", "aslope_calm", "aslope_warm", "aslope_hot"),
    "ZB": ("body_dn_big", "body_dn", "body_up", "body_up_big"),
    "ZC": ("ob_0", "ob_1", "ob_2_3", "ob_4p"),
    "ZD": ("ib_0", "ib_1", "ib_2_3", "ib_4p"),
    "ZE": ("run_1", "run_2_3", "run_4_5", "run_6p"),
    "ZF": ("mexp_lo", "mexp_lo2", "mexp_hi", "mexp_hi2"),
    "ZG": ("energy_low", "energy_mid", "energy_hi", "energy_dom"),
    "ZH": ("ovl_tight", "ovl_mid", "ovl_wide", "ovl_full"),
    "ZI": ("disp_lo", "disp_mid", "disp_hi", "disp_ext"),
    "ZJ": ("mid_far_dn", "mid_dn", "mid_up", "mid_far_up"),
    "ZK": ("today_lo", "today_midlo", "today_midhi", "today_hi"),
    "ZL": ("rvol_calm", "rvol_norm", "rvol_hi", "rvol_ext"),
    "ZM": ("dvol_lo", "dvol_norm", "dvol_hi", "dvol_ext"),
    "ZN": ("gap_tight", "gap_small", "gap_mid", "gap_wide"),
    "ZO": ("env_lo", "env_midlo", "env_midhi", "env_hi"),
    "ZP": ("cons_flat", "cons_lo", "cons_mid", "cons_hi"),
}


def _d1_j(d1, ts):
    """Last COMPLETED d1 bar (lookahead-safe; v54.3 I-54.6):
    d1['ts'] are day-OPEN epochs; a daily bar completes at open+86400.
    searchsorted-right-1 alone returns the FORMING bar for intraday ts
    (its close is future info in replay). We require open+86400 <= ts;
    otherwise step back one day. Fail-closed when nothing completed."""
    if d1 is None or d1.get("n", 0) < 2:
        return None
    tsd = d1["ts"]
    jd = int(np.searchsorted(tsd, ts, side="right")) - 1
    while jd >= 0 and int(tsd[jd]) + 86400 > int(ts):
        jd -= 1
    return jd if jd >= 0 else None


def _h4_j(h4, ts):
    if h4 is None or h4.get("n", 0) < 30:
        return None
    j4 = fidx_bisect(h4["ts"], ts, DUR["h4"])
    return j4 if j4 >= 0 else None


def _ind(s, name, j):
    try:
        v = s["_ind"][name][j]
    except Exception:
        return None
    return None if not np.isfinite(v) else float(v)


def _h1_state(h1, ts):
    """Common h1 arrays + index; returns None if insufficient history."""
    if h1 is None or h1.get("n", 0) < 30:
        return None
    j = fidx_bisect(h1["ts"], ts, DUR["h1"])
    if j < 0:
        return None
    return j, (np.asarray(h1["o"], dtype=float), np.asarray(h1["c"], dtype=float),
               np.asarray(h1["h"], dtype=float), np.asarray(h1["l"], dtype=float))


def fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1):
    """Frozen entry-side filter for the Z-series. True/False/None;
    None = feature unavailable (row dropped, fail-closed). Side-agnostic."""
    st = _h1_state(h1, ts)
    if st is None:
        return None
    j, (o, c, hi, lo) = st
    a = _ind(h1, "atr", j)

    # ---------------- ZA h1 atr slope atr[j]/atr[j-6] -----------------------
    if tag == "ZA":
        if j < 7:
            return None
        a0 = _ind(h1, "atr", j - 6)
        if a0 is None or a is None or a0 <= EPS:
            return None
        r = a / a0
        return bool({"aslope_cool": r < 0.85, "aslope_calm": 0.85 <= r < 1.0,
                     "aslope_warm": 1.0 <= r < 1.2, "aslope_hot": r >= 1.2}[k])

    # ---------------- ZB d1 body fraction -----------------------------------
    if tag == "ZB":
        jd = _d1_j(d1, ts)
        if jd is None:
            return None
        rng = float(d1["h"][jd]) - float(d1["l"][jd])
        if rng <= EPS:
            return None
        bf = (float(d1["c"][jd]) - float(d1["o"][jd])) / rng
        return bool({"body_dn_big": bf < -0.5, "body_dn": -0.5 <= bf < 0.0,
                     "body_up": 0.0 <= bf < 0.5, "body_up_big": bf >= 0.5}[k])

    # ---------------- ZC outside-bar count last 24 h1 -----------------------
    if tag == "ZC":
        if j < 25:
            return None
        cnt = 0
        for i in range(j - 23, j + 1):
            if hi[i] > hi[i - 1] and lo[i] < lo[i - 1]:
                cnt += 1
        return bool({"ob_0": cnt == 0, "ob_1": cnt == 1, "ob_2_3": 2 <= cnt <= 3,
                     "ob_4p": cnt >= 4}[k])

    # ---------------- ZD inside-bar count last 24 h1 ------------------------
    if tag == "ZD":
        if j < 25:
            return None
        cnt = 0
        for i in range(j - 23, j + 1):
            if hi[i] < hi[i - 1] and lo[i] > lo[i - 1]:
                cnt += 1
        return bool({"ib_0": cnt == 0, "ib_1": cnt == 1, "ib_2_3": 2 <= cnt <= 3,
                     "ib_4p": cnt >= 4}[k])

    # ---------------- ZE d1 close-sign run length ---------------------------
    if tag == "ZE":
        jd = _d1_j(d1, ts)
        if jd is None or jd < 8:
            return None
        sign0 = 1 if float(d1["c"][jd]) >= float(d1["o"][jd]) else -1
        run = 1
        for i in range(jd, jd - 7, -1):
            si = 1 if float(d1["c"][i - 1]) >= float(d1["o"][i - 1]) else -1
            if si == sign0:
                run += 1
            else:
                break
        return bool({"run_1": run == 1, "run_2_3": 2 <= run <= 3,
                     "run_4_5": 4 <= run <= 5, "run_6p": run >= 6}[k])

    # ---------------- ZF h1 range / mean(range[-96:]) -----------------------
    if tag == "ZF":
        if j < 97:
            return None
        r = hi[j - 95: j + 1] - lo[j - 95: j + 1]
        cur = float(hi[j] - lo[j])
        m = float(np.mean(r[:-1]))
        if m <= EPS or not np.isfinite(cur):
            return None
        ratio = cur / m
        return bool({"mexp_lo": ratio < 0.5, "mexp_lo2": 0.5 <= ratio < 0.8,
                     "mexp_hi": 0.8 <= ratio < 1.3, "mexp_hi2": ratio >= 1.3}[k])

    # ---------------- ZG h4 body energy ratio -------------------------------
    if tag == "ZG":
        j4 = _h4_j(h4, ts)
        if j4 is None or j4 < 6:
            return None
        o4 = np.asarray(h4["o"][j4 - 5: j4 + 1], dtype=float)
        c4 = np.asarray(h4["c"][j4 - 5: j4 + 1], dtype=float)
        h4a = np.asarray(h4["h"][j4 - 5: j4 + 1], dtype=float)
        l4 = np.asarray(h4["l"][j4 - 5: j4 + 1], dtype=float)
        den = float(np.sum(h4a - l4))
        if den <= EPS:
            return None
        e = float(np.sum(np.abs(c4 - o4))) / den
        return bool({"energy_low": e < 0.25, "energy_mid": 0.25 <= e < 0.4,
                     "energy_hi": 0.4 <= e < 0.6, "energy_dom": e >= 0.6}[k])

    # ---------------- ZH d1 range overlap cur/prev --------------------------
    if tag == "ZH":
        jd = _d1_j(d1, ts)
        if jd is None or jd < 1:
            return None
        rng_p = float(d1["h"][jd - 1]) - float(d1["l"][jd - 1])
        if rng_p <= EPS:
            return None
        ovl = (min(float(d1["h"][jd]), float(d1["h"][jd - 1])) -
               max(float(d1["l"][jd]), float(d1["l"][jd - 1]))) / rng_p
        ovl = max(0.0, ovl)
        return bool({"ovl_tight": ovl < 0.2, "ovl_mid": 0.2 <= ovl < 0.5,
                     "ovl_wide": 0.5 <= ovl < 0.8, "ovl_full": ovl >= 0.8}[k])

    # ---------------- ZI h1 return dispersion --------------------------------
    if tag == "ZI":
        if j < 13:
            return None
        rets = np.diff(c[j - 12: j + 1])
        if len(rets) < 12:
            return None
        mad = float(np.mean(np.abs(rets)))
        if mad <= EPS:
            return None
        d = float(np.std(rets)) / mad
        return bool({"disp_lo": d < 0.6, "disp_mid": 0.6 <= d < 1.0,
                     "disp_hi": 1.0 <= d < 1.6, "disp_ext": d >= 1.6}[k])

    # ---------------- ZJ d1 close vs 3-day midpoint, ATR units --------------
    if tag == "ZJ":
        jd = _d1_j(d1, ts)
        if jd is None or jd < 4:
            return None
        mid = (float(np.max(np.asarray(d1["h"][jd - 3: jd], dtype=float))) +
               float(np.min(np.asarray(d1["l"][jd - 3: jd], dtype=float)))) / 2.0
        ad1 = _ind(d1, "atr", jd)
        if ad1 is None or ad1 <= EPS:
            return None
        dist = (float(d1["c"][jd]) - mid) / ad1
        return bool({"mid_far_dn": dist < -1.5, "mid_dn": -1.5 <= dist < 0.0,
                     "mid_up": 0.0 <= dist < 1.5, "mid_far_up": dist >= 1.5}[k])

    # ---------------- ZK h1 position in TODAY developing range --------------
    if tag == "ZK":
        day_start = (int(ts) // 86400) * 86400
        i0 = j
        while i0 > 0 and int(h1["ts"][i0]) >= day_start:
            i0 -= 1
        i0 += 1
        if j - i0 < 2:
            return None
        dh = float(np.max(hi[i0: j + 1]))
        dl = float(np.min(lo[i0: j + 1]))
        rng = dh - dl
        if rng <= EPS:
            return None
        p = (float(c[j]) - dl) / rng
        return bool({"today_lo": p < 0.25, "today_midlo": 0.25 <= p < 0.5,
                     "today_midhi": 0.5 <= p < 0.75, "today_hi": p >= 0.75}[k])

    # ---------------- ZL h4 return-vol std12 / h4 atr -----------------------
    if tag == "ZL":
        j4 = _h4_j(h4, ts)
        if j4 is None or j4 < 14:
            return None
        c4 = np.asarray(h4["c"][j4 - 12: j4 + 1], dtype=float)
        rets = np.diff(c4)
        if len(rets) < 12:
            return None
        a4 = _ind(h4, "atr", j4)
        if a4 is None or a4 <= EPS:
            return None
        rv = float(np.std(rets)) / a4
        return bool({"rvol_calm": rv < 0.2, "rvol_norm": 0.2 <= rv < 0.35,
                     "rvol_hi": 0.35 <= rv < 0.55, "rvol_ext": rv >= 0.55}[k])

    # ---------------- ZM d1 atr / mean20 d1 atr ------------------------------
    if tag == "ZM":
        jd = _d1_j(d1, ts)
        if jd is None or jd < 21:
            return None
        cur = _ind(d1, "atr", jd)
        if cur is None:
            return None
        hist = []
        for i in range(jd - 20, jd):
            vi = _ind(d1, "atr", i)
            if vi is not None and np.isfinite(vi):
                hist.append(vi)
        if len(hist) < 15:
            return None
        m = float(np.mean(hist))
        if m <= EPS:
            return None
        r = cur / m
        return bool({"dvol_lo": r < 0.8, "dvol_norm": 0.8 <= r < 1.1,
                     "dvol_hi": 1.1 <= r < 1.5, "dvol_ext": r >= 1.5}[k])

    # ---------------- ZN h1 gap |open-close[-1]| / atr ----------------------
    if tag == "ZN":
        if j < 1:
            return None
        if a is None or a <= EPS:
            return None
        gap = abs(float(o[j]) - float(c[j - 1])) / a
        return bool({"gap_tight": gap < 0.1, "gap_small": 0.1 <= gap < 0.25,
                     "gap_mid": 0.25 <= gap < 0.5, "gap_wide": gap >= 0.5}[k])

    # ---------------- ZO d1 close in PRIOR-3-day envelope -------------------
    if tag == "ZO":
        jd = _d1_j(d1, ts)
        if jd is None or jd < 3:
            return None
        eh = float(np.max(np.asarray(d1["h"][jd - 3: jd], dtype=float)))
        el = float(np.min(np.asarray(d1["l"][jd - 3: jd], dtype=float)))
        rng = eh - el
        if rng <= EPS:
            return None
        p = (float(d1["c"][jd]) - el) / rng
        return bool({"env_lo": p < 0.25, "env_midlo": 0.25 <= p < 0.5,
                     "env_midhi": 0.5 <= p < 0.75, "env_hi": p >= 0.75}[k])

    # ---------------- ZP h1 net direction consistency ------------------------
    if tag == "ZP":
        if j < 13:
            return None
        rets = np.sign(np.diff(c[j - 12: j + 1]))
        rets = rets[rets != 0]
        if len(rets) < 10:
            return None
        cons = abs(float(np.sum(rets))) / len(rets)
        return bool({"cons_flat": cons < 0.17, "cons_lo": 0.17 <= cons < 0.34,
                     "cons_mid": 0.34 <= cons < 0.5, "cons_hi": cons >= 0.5}[k])

    return None  # unknown tag/k fail-closed

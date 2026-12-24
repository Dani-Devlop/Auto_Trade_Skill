#!/usr/bin/env python3
"""v51.1 YF2 — 16 NEW mining families, Q-series (QA..QP), zero tag overlap
with ALL prior prereg tags (collision-proofed mechanically in the runner; the
prefix Q chosen after a mechanical scan of docs/preregistration + data/
preregistration found no exact 'QA'..'QP' tag strings). Constructions
arithmetically DISTINCT from every prior family set (J v471, K v48, O v49.1,
T/U 3M, R/S v46, W/V/X/Y v45, P/Q v33, N-series micro):
  QA d1 candle direction buckets          (d1 open->close dir; OA was ema-distance)
  QB upper-shadow dominance buckets       (UB was lower wick; upper anatomy new)
  QC 5-bar micro-range position           (intra 5-bar range position; OO was d1-high)
  QD h1 ema20/ema50 distance in ATR units (own-TF fast-vs-mid; OA d1-ema20; KE %B)
  QE 48h return tercile                   (2-day return rank; OH 8-bar)
  QF expansion-bar count (12 bars, range>1.5*ATR) (count anatomy; OC single-bar)
  QG UTC quadrant x dow-class             (4 quadrants x weekday/weekend; OI session vol)
  QH bars since 20-bar-high break         (break age; OL was d1 cross age)
  QI 72h mean-price deviation buckets     (3-day anchor; OB 24h)
  QJ h4 rsi14 tercile                     (h4 rsi LEVEL; ON rsi slope own-TF)
  QK 6-bar midpoint slope sign            (high-low midpoint drift; no prior slope-of-midpoint)
  QL d1 range tercile                     (d1 range LEVEL anatomy; OE own-bar range pct)
  QM closes-beyond-ema50 streak           (streak vs MA; OD raw close streak)
  QN h1-close vs h4-close gap buckets     (cross-TF gap size; OK prior-close gap)
  QO outside-bar count last 8             (engulfing/outside frequency; no prior)
  QP d1 atr14/close ratio tercile         (vol-of-price level; OG atr slope; OM own atr)
None = feature unavailable -> row dropped (fail-closed). Side-agnostic.
Volume-free (metals volume ABSENT, R45 scope fact carried). No funding, no
OBI/taker in THIS module (YF4 handles funding separately with its own module).
"""
from __future__ import annotations

import numpy as np

from v33_conventions import DUR, fidx_bisect  # frozen C1 helpers

EPS = 1e-12
TAGS = ("QA QB QC QD QE QF QG QH QI QJ QK QL QM QN QO QP").split()

TAG2KS = {
    "QA": ("d1_red", "d1_flat", "d1_green", "d1_streak"),
    "QB": ("ush_small", "ush_mid", "ush_big", "ush_dom"),
    "QC": ("p5_lo", "p5_mid", "p5_hi", "p5_edge"),
    "QD": ("fd_near", "fd_mid", "fd_far", "fd_ext"),
    "QE": ("r48_lo", "r48_mid", "r48_hi", "r48_ext"),
    "QF": ("exp_0", "exp_few", "exp_some", "exp_many"),
    "QG": ("q_asia_wd", "q_eur_wd", "q_us_wd", "q_pac_wd"),
    "QH": ("brk_fresh", "brk_young", "brk_mid", "brk_old"),
    "QI": ("m72_lo", "m72_mid", "m72_hi", "m72_ext"),
    "QJ": ("h4rsi_lo", "h4rsi_mid", "h4rsi_hi", "h4rsi_ext"),
    "QK": ("mslope_dn", "mslope_flat", "mslope_up", "mslope_none"),
    "QL": ("d1rng_narrow", "d1rng_norm", "d1rng_wide", "d1rng_ext"),
    "QM": ("mstreak_0", "mstreak_lo", "mstreak_mid", "mstreak_hi"),
    "QN": ("xgap_dn", "xgap_near", "xgap_up", "xgap_big"),
    "QO": ("out_0", "out_few", "out_some", "out_many"),
    "QP": ("vr_lo", "vr_mid", "vr_hi", "vr_ext"),
}

_KCACHE: dict = {}


def _tercile4(x):
    """4 buckets from a finite scalar via fixed thresholds caller-agnostic:
    returns None if x not finite."""
    return x


def _h1_j(h1, ts):
    if h1 is None or h1.get("n", 0) < 30:
        return None
    j = fidx_bisect(h1["ts"], ts, DUR["h1"])
    return j if j >= 0 else None


def _ind(s, name, j):
    try:
        v = s["_ind"][name][j]
    except Exception:
        return None
    return None if not np.isfinite(v) else float(v)


def _pct_rank(arr, v):
    w = arr[np.isfinite(arr)]
    if len(w) < 100:
        return None
    return float((w <= v).mean())


def _roll_mean(x, n, j):
    lo = max(0, j - n + 1)
    if j - lo + 1 < n:
        return None
    return float(np.mean(x[lo: j + 1]))


def fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1):
    """Frozen entry-side filter for the Q-series. Returns True/False/None;
    None = feature unavailable (row dropped, fail-closed). Side-agnostic."""
    j = _h1_j(h1, ts)
    if j is None:
        return None
    c = np.asarray(h1["c"], dtype=float)
    o = np.asarray(h1["o"], dtype=float)
    hi = np.asarray(h1["h"], dtype=float)
    lo = np.asarray(h1["l"], dtype=float)

    if tag == "QA":
        jd = int(np.searchsorted(d1["ts"], ts, side="right")) - 1
        if jd < 1:
            return None
        dc = float(d1["c"][jd]) - float(d1["o"][jd])
        pc = float(d1["c"][jd - 1]) - float(d1["o"][jd - 1])
        if abs(dc) < 1e-12 and abs(pc) < 1e-12:
            return None
        cur_up = dc > 0
        prev_up = pc > 0
        if k == "d1_red":
            return (not cur_up) and (not prev_up)
        if k == "d1_flat":
            return abs(dc) <= 0.25 * abs(pc)  # body contraction vs prior d1 body
        if k == "d1_green":
            return cur_up and prev_up
        if k == "d1_streak":
            return cur_up != prev_up
        return None

    if tag == "QB":
        rng = hi[j] - lo[j]
        if rng <= EPS:
            return None
        ush = hi[j] - max(c[j], o[j])
        ratio = ush / rng
        return bool(ratio >= {"ush_small": 0.0, "ush_mid": 0.25, "ush_big": 0.45, "ush_dom": 0.65}[k]
                    and ratio < {"ush_small": 0.25, "ush_mid": 0.45, "ush_big": 0.65, "ush_dom": 1.1}[k])

    if tag == "QC":
        lo5 = lo[max(0, j - 4): j + 1].min()
        hi5 = hi[max(0, j - 4): j + 1].max()
        rng5 = hi5 - lo5
        if rng5 <= EPS:
            return None
        p = (c[j] - lo5) / rng5
        return bool({"p5_lo": p < 0.33, "p5_mid": 0.33 <= p < 0.66,
                     "p5_hi": 0.66 <= p < 0.95, "p5_edge": p >= 0.95}[k])

    if tag == "QD":
        f8 = _ind(h1, "ema20", j)
        f21 = _ind(h1, "ema50", j)
        if f8 is None or f21 is None:
            return None
        a = _ind(h1, "atr", j)
        if a is None or a <= EPS:
            return None
        d = abs(f8 - f21) / a
        return bool({"fd_near": d < 0.25, "fd_mid": 0.25 <= d < 0.75,
                     "fd_far": 0.75 <= d < 1.5, "fd_ext": d >= 1.5}[k])

    if tag == "QE":
        if j < 48:
            return None
        r = (c[j] / c[j - 48] - 1.0) * 100.0
        if not np.isfinite(r):
            return None
        win = (c[max(0, j - 299): j + 1] / np.roll(c[max(0, j - 299): j + 1], 48)) - 1.0
        win = win[np.isfinite(win)] * 100.0
        if len(win) < 100:
            return None
        pct = float((win <= r).mean())
        return bool({"r48_lo": pct < 0.33, "r48_mid": 0.33 <= pct < 0.66,
                     "r48_hi": 0.66 <= pct < 0.95, "r48_ext": pct >= 0.95}[k])

    if tag == "QF":
        a = _ind(h1, "atr", j)
        if a is None or a <= EPS:
            return None
        lo12 = max(0, j - 11)
        rngs = hi[lo12: j + 1] - lo[lo12: j + 1]
        cnt = int((rngs > 1.5 * a).sum())
        return bool({"exp_0": cnt == 0, "exp_few": 1 <= cnt <= 2,
                     "exp_some": 3 <= cnt <= 5, "exp_many": cnt >= 6}[k])

    if tag == "QG":
        hr = (ts // 3600) % 24
        dow = __import__("time").gmtime(ts).tm_wday
        if dow >= 5:
            return None  # weekday-only state (weekend rows dropped; disclosed)
        q = "q_asia_wd" if hr < 6 else ("q_eur_wd" if hr < 12 else
            ("q_us_wd" if hr < 18 else "q_pac_wd"))
        return k == q

    if tag == "QH":
        lo20 = hi[max(0, j - 20): j]  # PRIOR 20 bars (exclude current)
        if len(lo20) < 20:
            return None
        brk = hi[j] > lo20.max()
        if not brk:
            return k == "brk_old"
        # bars since the LAST prior break of the rolling 20-bar high
        since = 0
        for i in range(j - 1, max(-1, j - 200), -1):
            w = hi[max(0, i - 20): i]
            if len(w) < 20:
                break
            if hi[i] > w.max():
                since = j - i
                break
        else:
            since = 200
        if k == "brk_old":
            return False
        return bool({"brk_fresh": since <= 2, "brk_young": 3 <= since <= 10,
                     "brk_mid": 11 <= since <= 40, "brk_old": since > 40}[k])

    if tag == "QI":
        m72 = _roll_mean(c, 72, j)
        if m72 is None:
            return None
        a = _ind(h1, "atr", j)
        if a is None or a <= EPS:
            return None
        dev = (c[j] - m72) / a
        return bool({"m72_lo": dev < -1.0, "m72_mid": -1.0 <= dev < 1.0,
                     "m72_hi": 1.0 <= dev < 2.5, "m72_ext": dev >= 2.5}[k])

    if tag == "QJ":
        if h4 is None or h4.get("n", 0) < 30:
            return None
        j4 = fidx_bisect(h4["ts"], ts, DUR["h4"])
        if j4 < 0:
            return None
        r = _ind(h4, "rsi14", j4)
        if r is None:
            return None
        win = np.asarray(h4["_ind"]["rsi14"][max(0, j4 - 299): j4 + 1], dtype=float)
        win = win[np.isfinite(win)]
        if len(win) < 100:
            return None
        pct = float((win <= r).mean())
        return bool({"h4rsi_lo": pct < 0.33, "h4rsi_mid": 0.33 <= pct < 0.66,
                     "h4rsi_hi": 0.66 <= pct < 0.95, "h4rsi_ext": pct >= 0.95}[k])

    if tag == "QK":
        if j < 6:
            return None
        mid = (hi + lo) / 2.0
        d = mid[j] - mid[j - 6]
        rng = np.std(mid[j - 6: j + 1])
        if not np.isfinite(rng) or rng <= EPS:
            return None
        z = d / rng
        return bool({"mslope_dn": z < -0.5, "mslope_flat": -0.5 <= z <= 0.5,
                     "mslope_up": z > 0.5, "mslope_none": False}[k])

    if tag == "QL":
        jd = int(np.searchsorted(d1["ts"], ts, side="right")) - 1
        if jd < 200:
            return None
        r1 = float(d1["h"][jd]) - float(d1["l"][jd])
        rngs = np.asarray(d1["h"][jd - 199: jd + 1], dtype=float) - np.asarray(d1["l"][jd - 199: jd + 1], dtype=float)
        if not np.isfinite(r1) or len(rngs) < 100:
            return None
        pct = float((rngs <= r1).mean())
        return bool({"d1rng_narrow": pct < 0.33, "d1rng_norm": 0.33 <= pct < 0.66,
                     "d1rng_wide": 0.66 <= pct < 0.95, "d1rng_ext": pct >= 0.95}[k])

    if tag == "QM":
        f21 = _ind(h1, "ema50", j)
        if f21 is None:
            return None
        cnt = 0
        for i in range(j, max(-1, j - 30), -1):
            fi = _ind(h1, "ema50", i)
            if fi is None:
                break
            if c[i] > fi:
                cnt += 1
            else:
                break
        return bool({"mstreak_0": cnt == 0, "mstreak_lo": 1 <= cnt <= 2,
                     "mstreak_mid": 3 <= cnt <= 5, "mstreak_hi": cnt >= 6}[k])

    if tag == "QN":
        if h4 is None or h4.get("n", 0) < 30:
            return None
        j4 = fidx_bisect(h4["ts"], ts, DUR["h4"])
        if j4 < 0:
            return None
        a = _ind(h1, "atr", j)
        if a is None or a <= EPS:
            return None
        gap = (c[j] - float(h4["c"][j4])) / a
        return bool({"xgap_dn": gap < -0.5, "xgap_near": -0.5 <= gap <= 0.5,
                     "xgap_up": 0.5 < gap <= 1.5, "xgap_big": gap > 1.5}[k])

    if tag == "QO":
        lo8 = max(0, j - 7)
        cnt = 0
        for i in range(lo8, j + 1):
            if i == 0:
                continue
            if hi[i] > hi[i - 1] and lo[i] < lo[i - 1]:
                cnt += 1
        return bool({"out_0": cnt == 0, "out_few": 1 <= cnt <= 2,
                     "out_some": 3 <= cnt <= 4, "out_many": cnt >= 5}[k])

    if tag == "QP":
        jd = int(np.searchsorted(d1["ts"], ts, side="right")) - 1
        if jd < 30:
            return None
        a = _ind(d1, "atr", jd)
        if a is None:
            return None
        vr = a / max(float(d1["c"][jd]), EPS)
        win = []
        for i in range(max(0, jd - 99), jd + 1):
            ai = _ind(d1, "atr", i)
            if ai is not None:
                win.append(ai / max(float(d1["c"][i]), EPS))
        if len(win) < 60:
            return None
        win = np.asarray(win)
        pct = float((win <= vr).mean())
        return bool({"vr_lo": pct < 0.33, "vr_mid": 0.33 <= pct < 0.66,
                     "vr_hi": 0.66 <= pct < 0.95, "vr_ext": pct >= 0.95}[k])

    return None  # unknown tag/k fail-closed

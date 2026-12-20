#!/usr/bin/env python3
"""PHASE 3N (v39) cycle-1 — 3N_IB1 NEW MINING FAMILY PREDICATES (prereg committed
BEFORE run, R13).

24 entirely NEW filter families, tags UA..UX (first 24 free tags in alphabetical
order; zero collision vs ALL 138 prior prereg tags — asserted at run time). ALL
predicates use C1 completed-bar windows (v33_conventions.fidx_bisect) — no
lookahead (R15 class structurally excluded). Single source of truth: miner
(v49_mine_nib1) AND any future executor Track AC staging call THIS implementation
— parity by construction (R45).

Signature identical to v48_families.fam_cond: (tag, k, ts, side, h1, h4, d1, xau,
xag, xau_d1, xag_d1) -> bool | None. None = feature unavailable => dropped
(fail-closed). Metals volume is ABSENT (v=0) — no predicate touches volume.
R45 computability: own h1/h4/d1 OHLC + XAU/XAG h1/d1 OHLC + atr/rsi14/adx14/
ema(e8/e20/e21/e50/e100/e200) + bollinger(20,2) bmid/bup/bdn + macd(12,26,9)
+ cc.stoch_k / cc.cci (C1 helpers, closed-bar) subsets ONLY — ALL
device-computable from bridge M1 aggregates.
"""
from __future__ import annotations

import numpy as np

from v33_conventions import DUR, fidx_bisect  # C1 helpers (frozen)

EPS = 1e-12
TAGS = ("UA UB UC UD UE UF UG UH UI UJ UK UL UM UN UO UP UQ UR US UT UU UV UW UX").split()

# prereg ks per tag (fail-closed: any k outside the declared set => None)
TAG2KS = {
    "UA": ("os", "ob", "mid_lo", "mid_hi"),
    "UB": ("neg100", "pos100", "neg200", "pos200"),
    "UC": ("above", "below", "cross_up", "cross_dn"),
    "UD": ("up", "dn", "sharp_up", "sharp_dn"),
    "UE": ("up", "dn", "sharp_up", "sharp_dn"),
    "UF": ("squeeze", "expansion", "hard_sq", "hard_ex"),
    "UG": ("bull", "bear", "bull_wide", "bear_wide"),
    "UH": ("strong_up", "strong_dn", "up8", "dn4"),
    "UI": ("hh3", "hh5", "ll3", "ll5"),
    "UJ": ("d2p", "d2n", "d2p_big", "d2n_big"),
    "UK": ("hi", "lo", "vhi", "vlo"),
    "UL": ("hi", "lo", "vhi", "vlo"),
    "UM": ("up_rej", "dn_rej", "up_rej_big", "dn_rej_big"),
    "UN": ("bull3", "bear3", "bull5", "bear5"),
    "UO": ("above", "below", "above_wide", "below_wide"),
    "UP": ("with1", "against1", "with2", "against2"),
    "UQ": ("rising", "falling", "strong_rise", "weak"),
    "UR": ("with1", "against1", "with2", "against2"),
    "US": ("up", "dn", "sharp_up", "sharp_dn"),
    "UT": ("trend", "chop", "strong_trend", "dead_chop"),
    "UU": ("trend", "chop", "strong_trend", "dead_chop"),
    "UV": ("rel_up", "rel_dn", "rel_up_big", "rel_dn_big"),
    "UW": ("bull", "bear", "bull_wide", "bear_wide"),
    "UX": ("nr7", "nr7_up", "nr7_dn", "nr7_in"),
}
assert set(TAG2KS) == set(TAGS)


def _f(s, ts, dur):
    """C1 index of last completed bar containing ts; -1 if none."""
    return fidx_bisect(s["ts"], ts, dur)


def _fin(*vals):
    return all(v is not None and np.isfinite(v) for v in vals)


def _std24_hist_cache(s):
    """Rolling std of last-24 macd-hist values, cached deterministically on the
    series dict (same value every call — parity between miner and executor)."""
    if "_v49_std24hist" in s:
        return s["_v49_std24hist"]
    x = s["_x"]
    hist = x["macd"] - x["macdsig"]
    n = len(hist)
    out = np.full(n, np.nan)
    if n > 24:
        w = np.lib.stride_tricks.sliding_window_view(hist, 24)
        out[24:] = w.std(axis=1, ddof=0)
    s["_v49_std24hist"] = out
    return out


def fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1):
    ks = TAG2KS.get(tag)
    if ks is None or k not in ks:
        return None  # unknown tag or unknown k => drop (fail-closed, disclosed)
    # ---------------- h1 own-tf families ----------------
    if tag in ("UA", "UB", "UC", "UD", "UG", "UH", "UJ", "UK", "UM", "UN",
               "UQ", "US", "UT", "UV", "UX"):
        if h1 is None:
            return None
        j = _f(h1, ts, DUR["h1"])
        if j < 0:
            return None
        c, o, h, l = h1["c"], h1["o"], h1["h"], h1["l"]
        ind = h1["_ind"]
        x = h1["_x"]
        atr = ind["atr"]
        if tag == "UA":
            if j < 14:
                return None
            sk = float(np.clip(_stoch(h1, j, 14), 0.0, 1.0))
            return {"os": sk <= 0.2, "ob": sk >= 0.8,
                    "mid_lo": 0.4 <= sk < 0.5, "mid_hi": 0.5 <= sk < 0.6}[k]
        if tag == "UB":
            v = float(_cci(h1, j, 14)) if j >= 13 else None
            if not _fin(v):
                return None
            return {"neg100": v <= -100.0, "pos100": v >= 100.0,
                    "neg200": v <= -200.0, "pos200": v >= 200.0}[k]
        if tag == "UC":
            r = ind["rsi14"]
            if j < 6 or not (_fin(r[j], r[j - 1])):
                return None
            m5 = float(np.nanmean(r[j - 4: j + 1]))
            m5p = float(np.nanmean(r[j - 5: j])) if j >= 5 else np.nan
            if not _fin(m5, m5p):
                return None
            return {"above": r[j] > m5, "below": r[j] < m5,
                    "cross_up": r[j] > m5 and r[j - 1] <= m5p,
                    "cross_dn": r[j] < m5 and r[j - 1] >= m5p}[k]
        if tag == "UD":
            if j < 18 or not (_fin(atr[j])) or atr[j] <= EPS:
                return None
            hh = float(np.max(h[j - 13: j + 1]))
            ll = float(np.min(l[j - 13: j + 1]))
            if hh - ll <= EPS:
                return None
            pos0 = (c[j] - ll) / (hh - ll)
            hh5 = float(np.max(h[j - 17: j - 4]))
            ll5 = float(np.min(l[j - 17: j - 4]))
            if hh5 - ll5 <= EPS:
                return None
            pos5 = (c[j - 5] - ll5) / (hh5 - ll5)
            d = pos0 - pos5
            return {"up": d >= 0.2, "dn": d <= -0.2,
                    "sharp_up": d >= 0.4, "sharp_dn": d <= -0.4}[k]
        if tag == "UG":
            if j < 3 or not (_fin(x["e21"][j], x["e50"][j], atr[j])) or atr[j] <= EPS:
                return None
            d = float((x["e21"][j] - x["e50"][j]) / atr[j])
            return {"bull": d >= 0.5, "bear": d <= -0.5,
                    "bull_wide": d >= 1.2, "bear_wide": d <= -1.2}[k]
        if tag == "UH":
            if j < 12 or not _fin(x["e21"][j], x["e21"][j - 12]):
                return None
            cnt = int(np.sum(c[j - 11: j + 1] > x["e21"][j - 11: j + 1]))
            return {"strong_up": cnt >= 10, "strong_dn": cnt <= 2,
                    "up8": cnt >= 8, "dn4": cnt <= 4}[k]
        if tag == "UJ":
            hist = x["macd"] - x["macdsig"]
            if j < 2 or not all(_fin(hist[j - i]) for i in (0, 1, 2)):
                return None
            d2 = float(hist[j] - 2.0 * hist[j - 1] + hist[j - 2])
            sd = _std24_hist_cache(h1)
            if not _fin(sd[j]) or sd[j] <= EPS:
                return None
            return {"d2p": d2 > 0, "d2n": d2 < 0,
                    "d2p_big": d2 >= 0.5 * float(sd[j]),
                    "d2n_big": d2 <= -0.5 * float(sd[j])}[k]
        if tag == "UK":
            if j < 312 or not _fin(c[j], c[j - 12]) or c[j - 12] <= EPS:
                return None
            rets = c[12: j + 1] / c[11: j] - 1.0  # completed 12-bar returns ending <= j
            r0 = float(c[j] / c[j - 12] - 1.0)
            w = rets[-300:]
            w = w[np.isfinite(w)]
            if len(w) < 100:
                return None
            pct = float((w < r0).mean())
            return {"hi": pct >= 2 / 3, "lo": pct <= 1 / 3,
                    "vhi": pct >= 0.9, "vlo": pct <= 0.1}[k]
        if tag == "UM":
            rng = float(h[j] - l[j])
            if not (_fin(rng, atr[j])) or atr[j] <= EPS or rng <= EPS:
                return None
            wu = float(h[j] - c[j])
            wl = float(c[j] - l[j])
            if k in ("up_rej", "up_rej_big"):
                big = rng >= (1.2 if k == "up_rej" else 2.0) * atr[j]
                return bool(big and wu >= 0.6 * rng)
            big = rng >= (1.2 if k == "dn_rej" else 2.0) * atr[j]
            return bool(big and wl >= 0.6 * rng)
        if tag == "UN":
            n = 3 if k in ("bull3", "bear3") else 5
            if j < n:
                return None
            bull = all(c[j - i] > o[j - i] for i in range(n))
            bear = all(c[j - i] < o[j - i] for i in range(n))
            return {"bull3": bull, "bear3": bear, "bull5": bull, "bear5": bear}[k]
        if tag == "UQ":
            a = ind["adx14"]
            if j < 24 or not (_fin(a[j], a[j - 24])):
                return None
            m = float(np.nanmean(a[j - 23: j + 1]))
            if not _fin(m):
                return None
            return {"rising": a[j] > m, "falling": a[j] < m,
                    "strong_rise": bool(a[j] > m and a[j] >= 30.0),
                    "weak": bool(a[j] < m and a[j] <= 20.0)}[k]
        if tag == "US":
            if j < 22 or not _fin(x["bup"][j], x["bdn"][j], x["bup"][j - 3],
                                   x["bdn"][j - 3]) or x["bup"][j] - x["bdn"][j] <= EPS \
                    or x["bup"][j - 3] - x["bdn"][j - 3] <= EPS:
                return None
            pb0 = (c[j] - x["bdn"][j]) / (x["bup"][j] - x["bdn"][j])
            pb3 = (c[j - 3] - x["bdn"][j - 3]) / (x["bup"][j - 3] - x["bdn"][j - 3])
            d = pb0 - pb3
            return {"up": d >= 0.15, "dn": d <= -0.15,
                    "sharp_up": d >= 0.3, "sharp_dn": d <= -0.3}[k]
        if tag == "UT":
            n = 24
            if j < n or abs(float(c[j - n])) <= EPS:
                return None
            chg = abs(float(c[j] - c[j - n]))
            path = float(np.sum(np.abs(c[j - n + 1: j + 1] - c[j - n: j])))
            if not _fin(chg, path) or path <= EPS:
                return None
            er = chg / path
            return {"trend": er >= 0.5, "chop": er <= 0.2,
                    "strong_trend": er >= 0.7, "dead_chop": er <= 0.1}[k]
        if tag == "UV":
            if j < 25 or not (_fin(atr[j])) or atr[j] <= EPS:
                return None
            rngs = h[j - 24: j] - l[j - 24: j]  # 24 PRIOR bars (excludes current)
            med = float(np.median(rngs))
            if not _fin(med) or med <= EPS:
                return None
            s5 = float(np.sum(h[j - 5: j] - l[j - 5: j]))
            s20 = float(np.sum(h[j - 24: j - 4] - l[j - 24: j - 4]))
            if not _fin(s5, s20) or s20 <= EPS:
                return None
            was_sq = (s5 / (s20 / 4.0)) <= 0.6
            rng0 = float(h[j] - l[j])
            mult = rng0 / med
            up = c[j] > o[j]
            if k in ("rel_up", "rel_up_big"):
                thr = 1.8 if k == "rel_up" else 2.2
                return bool(was_sq and mult >= thr and up)
            thr = 1.8 if k == "rel_dn" else 2.2
            return bool(was_sq and mult >= thr and not up)
        if tag == "UX":
            if j < 7:
                return None
            rngs = h[j - 6: j + 1] - l[j - 6: j + 1]
            r0 = float(rngs[-1])
            if not _fin(r0) or rngs.min() <= 0:
                return None
            isnr = bool(r0 <= rngs.min() and r0 > 0)
            if k == "nr7":
                return isnr
            inb = bool(h[j] <= h[j - 1] and l[j] >= l[j - 1])
            return {"nr7_up": isnr and c[j] > o[j],
                    "nr7_dn": isnr and c[j] < o[j],
                    "nr7_in": isnr and inb}[k] if k != "nr7" else isnr
        return None

    # ---------------- h4 families ----------------  (UE adx-slope / UF bb-width pct / UP mom / UU efficiency / UW ribbon)
    if tag in ("UE", "UF", "UP", "UU", "UW"):
        if h4 is None:
            return None
        j4 = _f(h4, ts, DUR["h4"])
        if j4 < 0:
            return None
        c4, o4 = h4["c"], h4["o"]
        ind4 = h4["_ind"]
        x4 = h4["_x"]
        atr4 = ind4["atr"]
        if tag == "UE":
            if j4 < 3 or not (_fin(atr4[j4])) or atr4[j4] <= EPS:
                return None
            d = float(ind4["adx14"][j4] - ind4["adx14"][j4 - 3])
            return {"up": d > 2.0, "dn": d < -2.0,
                    "sharp_up": d > 6.0, "sharp_dn": d < -6.0}[k]
        if tag == "UF":
            if j4 < 299:
                return None  # trailing-300 percentile window (fail-closed)
            bup, bdn, bmid = x4["bup"], x4["bdn"], x4["bmid"]
            if not (_fin(bup[j4], bdn[j4], bmid[j4])) or bmid[j4] <= EPS:
                return None
            width = (bup[j4] - bdn[j4]) / bmid[j4]
            wv = (x4["bup"][j4 - 299: j4 + 1] - x4["bdn"][j4 - 299: j4 + 1]) \
                / np.maximum(x4["bmid"][j4 - 299: j4 + 1], EPS)
            wv = wv[np.isfinite(wv)]
            if len(wv) < 100:
                return None
            pct = float((wv < width).mean())
            return {"squeeze": pct <= 1 / 3, "expansion": pct >= 2 / 3,
                    "hard_sq": pct <= 0.1, "hard_ex": pct >= 0.9}[k]
        if tag == "UU":
            n = 8
            if j4 < n or abs(float(c4[j4 - n])) <= EPS:
                return None
            chg = abs(float(c4[j4] - c4[j4 - n]))
            path = float(np.sum(np.abs(c4[j4 - n + 1: j4 + 1] - c4[j4 - n: j4])))
            if not _fin(chg, path) or path <= EPS:
                return None
            er = chg / path
            return {"trend": er >= 0.5, "chop": er <= 0.2,
                    "strong_trend": er >= 0.7, "dead_chop": er <= 0.1}[k]
        if tag == "UP":
            if j4 < 8 or not (_fin(atr4[j4])) or atr4[j4] <= EPS:
                return None
            m = float((c4[j4] - c4[j4 - 8]) / atr4[j4])
            return {"with1": side * m >= 1.0, "against1": side * m <= -1.0,
                    "with2": side * m >= 2.0, "against2": side * m <= -2.0}[k]
        if tag == "UW":
            if j4 < 3 or not (_fin(x4["e50"][j4], x4["e200"][j4], atr4[j4])) or atr4[j4] <= EPS:
                return None
            d = float((x4["e50"][j4] - x4["e200"][j4]) / atr4[j4])
            return {"bull": d >= 0.3, "bear": d <= -0.3,
                    "bull_wide": d >= 0.8, "bear_wide": d <= -0.8}[k]
        return None

    # ---------------- d1 families ----------------
    if tag in ("UI", "UL", "UO", "UR"):
        if d1 is None:
            return None
        jd = _f(d1, ts, DUR["d1"])
        if jd < 0:
            return None
        c, h, l = d1["c"], d1["h"], d1["l"]
        ind = d1["_ind"]
        atr = ind["atr"]
        if tag == "UI":
            n = 3 if k in ("hh3", "ll3") else 5
            if jd < n:
                return None
            hh = all(h[jd - i] > h[jd - i - 1] for i in range(n))
            ll = all(l[jd - i] < l[jd - i - 1] for i in range(n))
            return {"hh3": hh, "hh5": hh, "ll3": ll, "ll5": ll}[k]
        if tag == "UL":
            a100 = d1.get("_v49_atr100")
            if a100 is None:
                a100 = _atr(d1["h"], d1["l"], d1["c"], 100)
                d1["_v49_atr100"] = a100
            if jd < 100 or not (_fin(atr[jd], a100[jd])) or a100[jd] <= EPS:
                return None
            ratio = float(atr[jd] / a100[jd])
            return {"hi": ratio >= 1.3, "lo": ratio <= 0.8,
                    "vhi": ratio >= 1.6, "vlo": ratio <= 0.6}[k]
        if tag == "UO":
            e = ind.get("ema20")
            if e is None:
                e = _ema(d1["c"], 20)
                ind["ema20"] = e
            if jd < 2 or not (_fin(e[jd], atr[jd])) or atr[jd] <= EPS:
                return None
            d = float(c[jd] - e[jd])
            return {"above": d > 0, "below": d < 0,
                    "above_wide": d >= 0.5 * float(atr[jd]),
                    "below_wide": d <= -0.5 * float(atr[jd])}[k]
        if tag == "UR":
            if jd < 5 or not (_fin(atr[jd])) or atr[jd] <= EPS:
                return None
            m = float((c[jd] - c[jd - 5]) / atr[jd])
            return {"with1": side * m >= 1.0, "against1": side * m <= -1.0,
                    "with2": side * m >= 2.0, "against2": side * m <= -2.0}[k]
        return None

    return None  # unknown tag -> drop (fail-closed, disclosed)


def _stoch(s, j, n=14):
    from v33_conventions import stoch_k as _sk
    return _sk(s, j, n)


def _cci(s, j, n=14):
    from v33_conventions import cci as _cc
    return _cc(s, j, n)


def _ema(c, n):
    from v33_conventions import ema as _e
    return _e(c, n)


def _atr(h, l, c, n):
    import p2b_primitives as prim
    return prim.atr(h, l, c, n)

#!/usr/bin/env python3
"""PHASE 3L (v33) 3L_IB1 — NEW MINING FAMILY PREDICATES (prereg 5b2115b33df399f1, R13).

51 families, tags RA..RZ + SA..SZ minus SE (SE collides with v313l prereg). ALL
predicates use C1 completed-bar windows (v33_conventions.fidx_bisect) — no lookahead
(R15 class structurally excluded). Single source of truth: miner (v46_mine_ib1) AND
executor Track Y staging call THIS implementation — parity by construction (R45).

Signature identical to v33_conventions.fam_cond: (tag, k, ts, side, h1, h4, d1,
xau, xag, xau_d1, xag_d1) -> bool | None. None = feature unavailable => dropped
(fail-closed). Metals volume is ABSENT (v=0) — no predicate touches volume.
"""
from __future__ import annotations

import time as _time

import numpy as np

from v33_conventions import DUR, fidx_bisect, pctile_lt  # C1 helpers (frozen)

EPS = 1e-12
TAGS = ("RA RB RC RD RE RF RG RH RI RJ RK RL RM RN RO RP RQ RR RS RT RU RV RW "
        "RX RY RZ SA SB SC SD SF SG SH SI SJ SK SL SM SN SO SP SQ SR SS ST SU "
        "SV SW SX SY SZ").split()

# prereg ks per tag (fail-closed: any k outside the declared set => None)
TAG2KS = {
    "RA": ("above", "below"), "RB": ("tight", "wide"), "RC": ("up3", "dn3"),
    "RD": ("top", "bot"), "RE": ("with", "against"), "RF": ("above", "below"),
    "RG": ("neutral", "edge"), "RH": ("body", "doji"), "RI": ("uprej", "dnrej"),
    "RJ": ("bull", "bear"), "RK": ("hi", "lo"), "RL": ("up", "dn"),
    "RM": ("with", "against"), "RN": ("with", "against"), "RO": ("with", "against"),
    "RP": ("ext", "near"), "RQ": ("top", "bot"), "RR": ("both", "else"),
    "RS": ("eu", "else"), "RT": ("mid", "else"), "RU": ("in", "out"),
    "RV": ("near_hi", "near_lo"), "RW": ("up2", "dn2"), "RX": ("above", "below"),
    "RY": ("up", "dn"), "RZ": ("shock", "calm"), "SA": ("with", "against"),
    "SB": ("above", "below"), "SC": ("with", "against"), "SD": ("os", "ob"),
    "SF": ("confirm", "diverge"), "SG": ("hhll", "llll"), "SH": ("above", "below"),
    "SI": ("above", "below"), "SJ": ("above", "below"), "SK": ("hi", "lo"),
    "SL": ("both", "else"), "SM": ("hi", "lo"), "SN": ("up", "dn"),
    "SO": ("hi", "lo"), "SP": ("flip", "same"), "SQ": ("up", "dn"),
    "SR": ("with", "against"), "SS": ("near_hi", "near_lo"), "ST": ("up", "dn"),
    "SU": ("above", "below"), "SV": ("align", "split"), "SW": ("squeeze", "expand"),
    "SX": ("with", "against"), "SY": ("lateny", "else"), "SZ": ("bull", "bear"),
}
assert set(TAG2KS) == set(TAGS)


def _f(s, ts, dur):
    """C1 index of last completed bar containing ts; -1 if none."""
    return fidx_bisect(s["ts"], ts, dur)


def _fin(*vals):
    return all(v is not None and np.isfinite(v) for v in vals)


def fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1):
    ks = TAG2KS.get(tag)
    if ks is None or k not in ks:
        return None  # unknown tag or unknown k => drop (fail-closed, disclosed)
    # ---------------- h1 own-tf families ----------------
    if tag in ("RA", "RB", "RC", "RG", "RH", "RI", "RJ", "RP", "RQ", "RV", "RY",
               "RZ", "SB", "SC", "SN", "SP", "SQ", "SR", "SS", "SX"):
        if h1 is None:
            return None
        j = _f(h1, ts, DUR["h1"])
        if j < 0:
            return None
        c, o, h, l = h1["c"], h1["o"], h1["h"], h1["l"]
        ind = h1["_ind"]
        x = h1["_x"]
        atr = ind["atr"]
        if tag == "RA":
            if j < 23:
                return None
            m = float(np.median(c[j - 23: j + 1]))
            return bool(c[j] > m) if k == "above" else bool(c[j] < m)
        if tag == "RB":
            if j < 19:
                return None
            rng = h[j] - l[j]
            m = float(np.median((h[j - 19: j + 1] - l[j - 19: j + 1])))
            if not _fin(m) or m <= 0 or not _fin(rng):
                return None
            return bool(rng <= 0.5 * m) if k == "tight" else bool(rng >= 1.5 * m)
        if tag == "RC":
            if j < 3:
                return None
            d3 = np.diff(c[j - 3: j + 1])
            return bool(np.all(d3 > 0)) if k == "up3" else bool(np.all(d3 < 0))
        if tag == "RG":
            r = ind["rsi14"][j]
            if not _fin(r):
                return None
            return bool(40.0 <= r <= 60.0) if k == "neutral" else bool(r < 40.0 or r > 60.0)
        if tag == "RH":
            if j < 0 or not _fin(h[j] - l[j]) or h[j] - l[j] <= EPS:
                return None
            ratio = abs(c[j] - o[j]) / (h[j] - l[j])
            return bool(ratio >= 0.7) if k == "body" else bool(ratio <= 0.3)
        if tag == "RI":
            if j < 0:
                return None
            up_w, dn_w = h[j] - c[j], c[j] - l[j]
            if not (_fin(up_w) and _fin(dn_w)):
                return None
            return bool(up_w >= 2.0 * max(dn_w, EPS)) if k == "uprej" \
                else bool(dn_w >= 2.0 * max(up_w, EPS))
        if tag == "RJ":
            e8, e21 = x["e8"][j], x["e21"][j]
            if not (_fin(e8) and _fin(e21)):
                return None
            return bool(e8 > e21) if k == "bull" else bool(e8 < e21)
        if tag == "RP":
            e = x["e50"][j]
            if j < 1 or not _fin(e, atr[j]) or atr[j] <= EPS:
                return None
            dist = abs(c[j] - e) / atr[j]
            return bool(dist > 1.0) if k == "ext" else bool(dist < 0.5)
        if tag == "RQ":
            if j < 320 or j < 21:
                return None
            retk = c[j] / c[j - 20] - 1.0
            i0 = np.arange(j - 300, j + 1)
            tr = c[i0] / c[i0 - 20] - 1.0
            pct = pctile_lt(tr, retk)
            if pct is None:
                return None
            return bool(pct >= 2 / 3) if k == "top" else bool(pct <= 1 / 3)
        if tag == "RV":
            if j < 0 or h[j] - l[j] <= EPS:
                return None
            pos = (c[j] - l[j]) / (h[j] - l[j])
            return bool(pos >= 0.75) if k == "near_hi" else bool(pos <= 0.25)
        if tag == "RY":
            ml, sg = x["macd"][j], x["macdsig"][j]
            ml3, sg3 = x["macd"][j - 3], x["macdsig"][j - 3]
            if j < 3 or not (_fin(ml, sg, ml3, sg3)):
                return None
            hist0, hist3 = ml - sg, ml3 - sg3
            return bool(hist0 > hist3) if k == "up" else bool(hist0 < hist3)
        if tag == "RZ":
            if j < 1:
                return None
            tr = max(h[j] - l[j], abs(h[j] - c[j - 1]), abs(l[j] - c[j - 1]))
            if not _fin(tr, atr[j]) or atr[j] <= EPS:
                return None
            return bool(tr >= 2.0 * atr[j]) if k == "shock" else bool(tr <= 0.5 * atr[j])
        if tag == "SB":
            e = x["e200"][j]
            if not _fin(e):
                return None
            return bool(c[j] > e) if k == "above" else bool(c[j] < e)
        if tag == "SC":
            if j < 1:
                return None
            gap = o[j] - c[j - 1]
            if not _fin(gap, atr[j]) or atr[j] <= EPS or abs(gap) <= 0.3 * atr[j]:
                return None
            return bool(side * gap > 0) if k == "with" else bool(side * gap < 0)
        if tag == "SN":
            if j < 1:
                return None
            e0, e1 = x["e21"][j], x["e21"][j - 1]
            if not (_fin(e0, e1)):
                return None
            up = bool(c[j - 1] <= e1 and c[j] > e0)
            dn = bool(c[j - 1] >= e1 and c[j] < e0)
            return up if k == "up" else dn
        if tag == "SP":
            if j < 6:
                return None
            r2 = c[j] / c[j - 2] - 1.0
            r6 = c[j] / c[j - 6] - 1.0
            if not (_fin(r2, r6)) or r2 == 0 or r6 == 0:
                return None
            return bool(r2 * r6 < 0) if k == "flip" else bool(r2 * r6 > 0)
        if tag == "SQ":
            if j < 24:
                return None
            ret = c[j] / c[j - 24] - 1.0
            if not _fin(ret) or ret == 0:
                return None
            return bool(ret > 0) if k == "up" else bool(ret < 0)
        if tag == "SR":
            if j < 9:
                return None
            m = float(np.median(c[j - 9: j + 1]))
            if not _fin(m):
                return None
            return bool(side * (c[j] - m) > 0) if k == "with" else bool(side * (c[j] - m) < 0)
        if tag == "SS":
            if j < 47:
                return None
            hh = float(np.max(h[j - 47: j + 1]))
            ll = float(np.min(l[j - 47: j + 1]))
            if not (_fin(hh, ll, atr[j])) or atr[j] <= EPS:
                return None
            if k == "near_hi":
                return bool(hh - c[j] <= 0.25 * atr[j])
            return bool(c[j] - ll <= 0.25 * atr[j])
        if tag == "SX":
            dd = d1
            if dd is None:
                return None
            di = int(np.searchsorted(dd["ts"], ts, side="right")) - 1
            if di < 0 or di >= dd["n"] or j < 1:
                return None
            disp = c[j] - dd["o"][di]
            if not (_fin(disp, atr[j])) or atr[j] <= EPS or abs(disp) <= 0.5 * atr[j]:
                return None
            return bool(side * disp > 0) if k == "with" else bool(side * disp < 0)
        return None

    # ---------------- h4 families ----------------
    if tag in ("RE", "RL", "RX", "SD", "SU", "SH", "SJ", "SL", "SO", "SV"):
        if h4 is None:
            return None
        j4 = _f(h4, ts, DUR["h4"])
        if j4 < 0:
            return None
        c4 = h4["c"]
        ind4 = h4["_ind"]
        x4 = h4["_x"]
        if tag == "RE":
            if j4 < 5:
                return None
            e = x4["e21"]
            if not (_fin(e[j4], e[j4 - 5])):
                return None
            up = e[j4] > e[j4 - 5]
            return bool(side > 0 and up or side < 0 and not up) if k == "with" \
                else bool(side > 0 and not up or side < 0 and up)
        if tag == "RL":
            if j4 < 10:
                return None
            a0, a1 = ind4["adx14"][j4], ind4["adx14"][j4 - 10]
            if not (_fin(a0, a1)):
                return None
            return bool(a0 > a1) if k == "up" else bool(a0 < a1)
        if tag == "RX":
            e = x4["e200"][j4]
            if not _fin(e):
                return None
            return bool(c4[j4] > e) if k == "above" else bool(c4[j4] < e)
        if tag == "SD":
            r = ind4["rsi14"][j4]
            if not _fin(r):
                return None
            return bool(r < 30) if k == "os" else bool(r > 70)
        if tag == "SU":
            if h1 is None:
                return None
            j1 = _f(h1, ts, DUR["h1"])
            if j1 < 0:
                return None
            e = x4["e8"][j4]
            if not _fin(e):
                return None
            return bool(h1["c"][j1] > e) if k == "above" else bool(h1["c"][j1] < e)
        if tag == "SH":
            if j4 < 0:
                return None
            e = x4["e50"][j4]
            if not _fin(e):
                return None
            return bool(c4[j4] > e) if k == "above" else bool(c4[j4] < e)
        if tag == "SJ":
            dd = d1
            if dd is None:
                return None
            jd = _f(dd, ts, DUR["d1"])
            if jd < 0:
                return None
            e = dd["_x"]["e20"][jd]
            if not _fin(e):
                return None
            return bool(c4[j4] > e) if k == "above" else bool(c4[j4] < e)
        if tag == "SL":
            if h1 is None or j4 < 6:
                return None
            j1 = _f(h1, ts, DUR["h1"])
            if j1 < 3:
                return None
            r1 = h1["c"][j1] / h1["c"][j1 - 3] - 1.0
            r4 = c4[j4] / c4[j4 - 6] - 1.0
            if not (_fin(r1, r4)):
                return None
            return bool(side * r1 > 0 and side * r4 > 0) if k == "both" \
                else not (side * r1 > 0 and side * r4 > 0)
        if tag == "SO":
            if j4 < 40:
                return None
            w = c4[j4 - 40: j4 + 1]
            hi, lo = float(np.max(w)), float(np.min(w))
            if hi <= lo:
                return None
            pos = (c4[j4] - lo) / (hi - lo)
            return bool(pos >= 2 / 3) if k == "hi" else bool(pos <= 1 / 3)
        if tag == "SV":
            if h1 is None or j4 < 300:
                return None
            j1 = _f(h1, ts, DUR["h1"])
            if j1 < 300:
                return None
            v1 = h1["_ind"]["atr"][j1] / h1["c"][j1]
            v4 = ind4["atr"][j4] / c4[j4]
            w1 = h1["_ind"]["atr"][j1 - 300: j1 + 1] / h1["c"][j1 - 300: j1 + 1]
            w4 = ind4["atr"][j4 - 300: j4 + 1] / c4[j4 - 300: j4 + 1]
            p1 = pctile_lt(w1, v1)
            p4 = pctile_lt(w4, v4)
            if p1 is None or p4 is None:
                return None
            return bool((p1 - 0.5) * (p4 - 0.5) > 0) if k == "align" \
                else bool((p1 - 0.5) * (p4 - 0.5) <= 0)
        return None

    # ---------------- d1 families ----------------
    if tag in ("RD", "RF", "RK", "RW", "SA", "SG", "SK", "ST", "SW", "SZ"):
        if d1 is None:
            return None
        jd = _f(d1, ts, DUR["d1"])
        if jd < 0:
            return None
        c, o, h, l = d1["c"], d1["o"], d1["h"], d1["l"]
        ind = d1["_ind"]
        x = d1["_x"]
        if tag == "RD":
            if jd < 120:
                return None
            w = ind["atr"][jd - 120: jd + 1]
            pct = pctile_lt(w, ind["atr"][jd])
            if pct is None:
                return None
            return bool(pct >= 2 / 3) if k == "top" else bool(pct <= 1 / 3)
        if tag == "RF":
            e = x["e8"][jd]
            if not _fin(e):
                return None
            return bool(c[jd] > e) if k == "above" else bool(c[jd] < e)
        if tag == "RK":
            if jd < 20:
                return None
            w = c[jd - 20: jd + 1]
            hi, lo = float(np.max(w)), float(np.min(w))
            if hi <= lo:
                return None
            pos = (c[jd] - lo) / (hi - lo)
            return bool(pos > 0.8) if k == "hi" else bool(pos < 0.2)
        if tag == "RW":
            if jd < 2:
                return None
            up = bool(c[jd] > c[jd - 1] and c[jd - 1] > c[jd - 2])
            dn = bool(c[jd] < c[jd - 1] and c[jd - 1] < c[jd - 2])
            return up if k == "up2" else dn
        if tag == "SA":
            if jd < 5:
                return None
            e = x["e20"]
            if not (_fin(e[jd], e[jd - 5])):
                return None
            up = e[jd] > e[jd - 5]
            return bool(side > 0 and up or side < 0 and not up) if k == "with" \
                else bool(side > 0 and not up or side < 0 and up)
        if tag == "SG":
            if jd < 2:
                return None
            hh = bool(h[jd] > h[jd - 1] and l[jd] > l[jd - 1]
                      and h[jd - 1] > h[jd - 2] and l[jd - 1] > l[jd - 2])
            ll = bool(h[jd] < h[jd - 1] and l[jd] < l[jd - 1]
                      and h[jd - 1] < h[jd - 2] and l[jd - 1] < l[jd - 2])
            return hh if k == "hhll" else ll
        if tag == "SK":
            if jd < 0 or h[jd] - l[jd] <= EPS:
                return None
            pos = (c[jd] - l[jd]) / (h[jd] - l[jd])
            return bool(pos >= 2 / 3) if k == "hi" else bool(pos <= 1 / 3)
        if tag == "ST":
            e8, e21 = x["e8"][jd], x["e21"][jd]
            if not (_fin(e8, e21)):
                return None
            return bool(e8 > e21) if k == "up" else bool(e8 < e21)
        if tag == "SW":
            if jd < 120:
                return None
            b = ind["bb_width_pct"]
            w = b[jd - 120: jd + 1]
            w = w[~np.isnan(w)]
            if len(w) == 0 or not np.isfinite(b[jd]):
                return None
            pct = float((w < b[jd]).mean())
            return bool(pct <= 1 / 3) if k == "squeeze" else bool(pct >= 2 / 3)
        if tag == "SZ":
            e20, e50 = x["e20"][jd], x["e50"][jd]
            if not (_fin(e20, e50)):
                return None
            return bool(e20 > e50) if k == "bull" else bool(e20 < e50)
        return None

    # ---------------- cross-asset families ----------------
    if tag in ("RM", "RN", "RO", "SF", "SM"):
        if tag == "RM":
            if xau is None or xag is None:
                return None
            jx = _f(xau, ts, DUR["h1"])
            jg = _f(xag, ts, DUR["h1"])
            if jx < 5 or jg < 5:
                return None
            r = xau["c"][jx] / xag["c"][jg]
            r0 = xau["c"][jx - 5] / xag["c"][jg - 5]
            if not (_fin(r, r0)) or r0 <= 0:
                return None
            ret = r / r0 - 1.0
            return bool(side * ret > 0) if k == "with" else bool(side * ret < 0)
        if tag == "RN":
            src = xau_d1
            kk = 3
        elif tag == "RO":
            src = xag_d1
            kk = 3
        else:
            src = None
        if tag in ("RN", "RO"):
            if src is None:
                return None
            j = _f(src, ts, DUR["d1"])
            if j < kk:
                return None
            ret = src["c"][j] / src["c"][j - kk] - 1.0
            if not _fin(ret) or ret == 0:
                return None
            return bool(side * ret > 0) if k == "with" else bool(side * ret < 0)
        if tag == "SF":
            if xau is None or xag is None:
                return None
            jx = _f(xau, ts, DUR["h1"])
            jg = _f(xag, ts, DUR["h1"])
            if jx < 12 or jg < 12:
                return None
            rx = xau["c"][jx] / xau["c"][jx - 12] - 1.0
            rg = xag["c"][jg] / xag["c"][jg - 12] - 1.0
            if not (_fin(rx, rg)) or rx == 0 or rg == 0:
                return None
            same = (rx > 0) == (rg > 0)
            return same if k == "confirm" else not same
        if tag == "SM":
            if xau_d1 is None or xag_d1 is None:
                return None
            jx = _f(xau_d1, ts, DUR["d1"])
            jg = _f(xag_d1, ts, DUR["d1"])
            if jx < 60 or jg < 60:
                return None
            r = xau_d1["c"][jx] / xag_d1["c"][jg]
            i0 = np.arange(jx - 60, jx + 1)
            j0 = np.clip(i0 - 60, 0, None)
            rat = xau_d1["c"][i0] / np.where(xag_d1["c"][j0] == 0, EPS, xag_d1["c"][j0])
            pct = pctile_lt(rat, r)
            if pct is None:
                return None
            return bool(pct >= 2 / 3) if k == "hi" else bool(pct <= 1 / 3)
        return None

    # ---------------- time/seasonality families ----------------
    if tag in ("RS", "RT", "SY"):
        hr = (_time.gmtime(ts).tm_hour)
        dw = _time.gmtime(ts).tm_wday
        if tag == "RS":
            return bool(12 <= hr < 15) if k == "eu" else bool(not (12 <= hr < 15))
        if tag == "RT":
            return bool(dw in (1, 2)) if k == "mid" else bool(dw not in (1, 2))
        if tag == "SY":
            return bool(18 <= hr < 21) if k == "lateny" else bool(not (18 <= hr < 21))
        return None

    if tag == "RU":
        if h1 is None:
            return None
        j = _f(h1, ts, DUR["h1"])
        if j < 0:
            return None
        a = h1["_ind"]["adx14"][j]
        if not _fin(a):
            return None
        return bool(20.0 <= a <= 30.0) if k == "in" else bool(not (20.0 <= a <= 30.0))

    if tag == "RR":
        if h4 is None or d1 is None:
            return None
        j4 = _f(h4, ts, DUR["h4"])
        jd = _f(d1, ts, DUR["d1"])
        if j4 < 0 or jd < 0:
            return None
        e4 = h4["_x"]["e20"][j4]
        ed = d1["_x"]["e20"][jd]
        if not (_fin(e4, ed)):
            return None
        b4 = h4["c"][j4] > e4 if side > 0 else h4["c"][j4] < e4
        bd = d1["c"][jd] > ed if side > 0 else d1["c"][jd] < ed
        return bool(b4 and bd) if k == "both" else bool(not (b4 and bd))

    return None  # unknown tag -> drop (fail-closed, disclosed)

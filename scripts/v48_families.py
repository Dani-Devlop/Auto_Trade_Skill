#!/usr/bin/env python3
"""PHASE 3M (v38) cycle-1 — 3M_MB1 NEW MINING FAMILY PREDICATES (prereg committed
BEFORE run, R13).

24 entirely NEW filter families, tags TA..TZ minus TF/TG (both collide with prior
preregs — disclosed in the prereg novelty table). ALL predicates use C1 completed-bar
windows (v33_conventions.fidx_bisect) — no lookahead (R15 class structurally excluded).
Single source of truth: miner (v48_mine_mb1) AND any future executor Track AA staging
call THIS implementation — parity by construction (R45).

Signature identical to v46_families.fam_cond: (tag, k, ts, side, h1, h4, d1, xau,
xag, xau_d1, xag_d1) -> bool | None. None = feature unavailable => dropped
(fail-closed). Metals volume is ABSENT (v=0) — no predicate touches volume.
R45 computability: own h1/h4/d1 OHLC + XAU/XAG h1/d1 OHLC + atr/rsi14/adx14/
ema(e8/e20/e21/e50/e100/e200) + bollinger(20,2) bmid/bup/bdn + macd(12,26,9)
subsets ONLY — ALL device-computable from bridge M1 aggregates.
"""
from __future__ import annotations

import time as _time

import numpy as np

from v33_conventions import DUR, fidx_bisect, pctile_lt  # C1 helpers (frozen)

EPS = 1e-12
TAGS = ("TA TB TC TD TE TH TI TJ TK TL TM TN TO TP TQ TR TS TT TU TV TW TX TY TZ").split()

# prereg ks per tag (fail-closed: any k outside the declared set => None)
TAG2KS = {
    "TA": ("up", "dn", "sharp_up", "sharp_dn"),
    "TB": ("up", "dn", "steep_up", "steep_dn"),
    "TC": ("bear", "bull", "bear_wide", "bull_wide"),
    "TD": ("pos3", "neg3", "xup", "xdn"),
    "TE": ("above", "below", "in_up", "in_dn"),
    "TH": ("up", "dn", "steep_up", "steep_dn"),
    "TI": ("strong", "weak", "maj", "min"),
    "TJ": ("with2", "against2", "with1", "against1"),
    "TK": ("up_dom", "dn_dom", "ext_up", "ext_dn"),
    "TL": ("in2", "in1", "out2", "in3"),
    "TM": ("squeeze", "expansion", "hard_sq", "hard_ex"),
    "TN": ("up", "dn", "up1", "dn1"),
    "TO": ("up", "dn", "big_up", "big_dn"),
    "TP": ("up", "dn", "steep_up", "steep_dn"),
    "TQ": ("xup", "xdn", "pos3", "neg3"),
    "TR": ("asia", "ldn_am", "lull", "far_ny"),
    "TS": ("hi", "lo", "vhi", "vlo"),
    "TT": ("with", "against", "with_big", "against_big"),
    "TU": ("hi", "lo", "mhi", "mlo"),
    "TV": ("strong", "quiet", "vstrong", "vquiet"),
    "TW": ("squeeze", "expand", "hard_sq", "hard_ex"),
    "TX": ("up_drive", "dn_drive", "big_up", "big_dn"),
    "TY": ("hhll3", "llll3", "hhll2", "llll2"),
    "TZ": ("e21_above", "e21_below", "e50_above", "e50_below"),
}
assert set(TAG2KS) == set(TAGS)


def _f(s, ts, dur):
    """C1 index of last completed bar containing ts; -1 if none."""
    return fidx_bisect(s["ts"], ts, dur)


def _fin(*vals):
    return all(v is not None and np.isfinite(v) for v in vals)


def _std24_cache(s):
    """Rolling std of last-24 h1 close-returns, cached deterministically on the
    series dict (same value every call — parity between miner and executor)."""
    c = s["c"]
    n = len(c)
    if "_v48_std24" in s:
        return s["_v48_std24"]
    out = np.full(n, np.nan)
    if n > 24:
        r = c[1:] / c[:-1] - 1.0
        w = np.lib.stride_tricks.sliding_window_view(r, 24)
        out[24:] = w.std(axis=1, ddof=0)  # window ending at close index i uses closes i-23..i
    s["_v48_std24"] = out
    return out


def fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1):
    ks = TAG2KS.get(tag)
    if ks is None or k not in ks:
        return None  # unknown tag or unknown k => drop (fail-closed, disclosed)
    # ---------------- h1 own-tf families ----------------
    if tag in ("TA", "TB", "TC", "TD", "TE", "TJ", "TK", "TM", "TN", "TS",
               "TU", "TV", "TX", "TY", "TZ"):
        if h1 is None:
            return None
        j = _f(h1, ts, DUR["h1"])
        if j < 0:
            return None
        c, o, h, l = h1["c"], h1["o"], h1["h"], h1["l"]
        ind = h1["_ind"]
        x = h1["_x"]
        atr = ind["atr"]
        if tag == "TA":
            r = ind["rsi14"]
            if j < 3 or not (_fin(r[j], r[j - 3])):
                return None
            d = float(r[j] - r[j - 3])
            return {"up": d > 1.0, "dn": d < -1.0, "sharp_up": d > 5.0,
                    "sharp_dn": d < -5.0}[k]
        if tag == "TB":
            if j < 5 or not (_fin(x["e50"][j], x["e50"][j - 5], atr[j])) or atr[j] <= EPS:
                return None
            d = float(x["e50"][j] - x["e50"][j - 5])
            return {"up": d > 0, "dn": d < 0, "steep_up": d > 0.3 * atr[j],
                    "steep_dn": d < -0.3 * atr[j]}[k]
        if tag == "TC":
            w = 20 if k in ("bear", "bull") else 40
            if j < w:
                return None
            seg = c[j - w + 1: j + 1]
            r = ind["rsi14"]
            if not _fin(r[j]):
                return None
            imax = int(np.argmax(seg))
            imin = int(np.argmin(seg))
            if k in ("bear", "bear_wide"):
                if imax != w - 1:
                    return False  # not making a new window high => filter drops
                ri = r[j - w + 1 + imax]
                if not _fin(ri):
                    return None
                return bool(r[j] < ri)
            if imin != w - 1:
                return False
            ri = r[j - w + 1 + imin]
            if not _fin(ri):
                return None
            return bool(r[j] > ri)
        if tag == "TD":
            ml, sg = x["macd"], x["macdsig"]
            if j < 2 or not all(_fin(ml[j - i], sg[j - i]) for i in (0, 1, 2)):
                return None
            if k == "pos3":
                return bool(ml[j] > 0 and ml[j - 1] > 0 and ml[j - 2] > 0)
            if k == "neg3":
                return bool(ml[j] < 0 and ml[j - 1] < 0 and ml[j - 2] < 0)
            if k == "xup":
                return bool(ml[j] > sg[j] and ml[j - 1] <= sg[j - 1])
            return bool(ml[j] < sg[j] and ml[j - 1] >= sg[j - 1])
        if tag == "TE":
            if j < 19:
                return None
            bup, bdn = x["bup"][j], x["bdn"][j]
            if not (_fin(bup, bdn)) or bup - bdn <= EPS:
                return None
            pb = (c[j] - bdn) / (bup - bdn)
            return {"above": pb > 1.0, "below": pb < 0.0,
                    "in_up": 0.5 <= pb <= 1.0, "in_dn": 0.0 <= pb < 0.5}[k]
        if tag == "TJ":
            if j < 6 or not _fin(atr[j]) or atr[j] <= EPS:
                return None
            m = float((c[j] - c[j - 6]) / atr[j])
            return {"with2": side * m >= 2.0, "against2": side * m <= -2.0,
                    "with1": side * m >= 1.0, "against1": side * m <= -1.0}[k]
        if tag == "TK":
            if j < 4:
                return None
            su = float(np.sum(h[j - 4: j + 1] - c[j - 4: j + 1]))
            sl = float(np.sum(c[j - 4: j + 1] - l[j - 4: j + 1]))
            if not (_fin(su, sl)) or (su + sl) <= EPS:
                return None
            return {"up_dom": su >= 2.0 * sl, "dn_dom": sl >= 2.0 * su,
                    "ext_up": su >= 4.0 * max(sl, EPS),
                    "ext_dn": sl >= 4.0 * max(su, EPS)}[k]
        if tag == "TM":
            if j < 19:
                return None
            s5 = float(np.sum(h[j - 4: j + 1] - l[j - 4: j + 1]))
            s20 = float(np.sum(h[j - 19: j + 1] - l[j - 19: j + 1]))
            if not (_fin(s5, s20)) or s20 <= EPS:
                return None
            ratio = s5 / (s20 / 4.0)  # 1.0 = 5-bar range equals the 20-bar average 5-bar range
            return {"squeeze": ratio <= 0.6, "expansion": ratio >= 1.5,
                    "hard_sq": ratio <= 0.4, "hard_ex": ratio >= 2.0}[k]
        if tag == "TN":
            if j < 48 or not (_fin(atr[j])) or atr[j] <= EPS:
                return None
            phh = float(np.max(h[j - 47: j]))
            pll = float(np.min(l[j - 47: j]))
            if not (_fin(phh, pll)):
                return None
            if k == "up":
                return bool(c[j] > phh + 0.25 * atr[j])
            if k == "dn":
                return bool(c[j] < pll - 0.25 * atr[j])
            if k == "up1":
                return bool(c[j] > phh + 1.0 * atr[j])
            return bool(c[j] < pll - 1.0 * atr[j])
        if tag == "TS":
            sd = _std24_cache(h1)
            if j < 324 or not np.isfinite(sd[j]):
                return None
            w = sd[j - 299: j + 1]
            w = w[np.isfinite(w)]
            if len(w) == 0:
                return None
            pct = pctile_lt(w, sd[j])
            if pct is None:
                return None
            return {"hi": pct >= 2 / 3, "lo": pct <= 1 / 3,
                    "vhi": pct >= 0.9, "vlo": pct <= 0.1}[k]
        if tag == "TU":
            if j < 13:
                return None
            hh = float(np.max(h[j - 13: j + 1]))
            ll = float(np.min(l[j - 13: j + 1]))
            if not (_fin(hh, ll)) or hh - ll <= EPS:
                return None
            pos = (c[j] - ll) / (hh - ll)
            return {"hi": pos >= 0.8, "lo": pos <= 0.2,
                    "mhi": 0.6 <= pos < 0.8, "mlo": 0.2 <= pos < 0.4}[k]
        if tag == "TV":
            a = ind["adx14"][j]
            if not _fin(a):
                return None
            return {"strong": a >= 40.0, "quiet": a <= 15.0,
                    "vstrong": a >= 50.0, "vquiet": a <= 10.0}[k]
        if tag == "TX":
            rng = h[j] - l[j]
            if not (_fin(rng, atr[j])) or atr[j] <= EPS or rng <= EPS:
                return None
            pos = (c[j] - l[j]) / rng
            return {"up_drive": rng >= 1.5 * atr[j] and pos >= 0.75,
                    "dn_drive": rng >= 1.5 * atr[j] and pos <= 0.25,
                    "big_up": rng >= 2.0 * atr[j] and pos >= 0.75,
                    "big_dn": rng >= 2.0 * atr[j] and pos <= 0.25}[k]
        if tag == "TY":
            n2 = 2 if k in ("hhll2", "llll2") else 3
            if j < n2:
                return None
            hu = all(h[j - i] > h[j - i - 1] for i in range(n2))
            lu = all(l[j - i] > l[j - i - 1] for i in range(n2))
            hd = all(h[j - i] < h[j - i - 1] for i in range(n2))
            ld = all(l[j - i] < l[j - i - 1] for i in range(n2))
            return {"hhll3": hu and lu, "llll3": hd and ld,
                    "hhll2": hu and lu, "llll2": hd and ld}[k]
        if tag == "TZ":
            e = x["e21"] if k.startswith("e21") else x["e50"]
            if j < 3 or not (_fin(e[j], atr[j])) or atr[j] <= EPS:
                return None
            if abs(c[j] - e[j]) > 0.25 * atr[j]:
                return False  # not at a retest distance => filter drops
            was_above = bool(all(c[j - 3 + i] > e[j - 3 + i] for i in (0, 1, 2))
                             and _fin(e[j - 3]))
            was_below = bool(all(c[j - 3 + i] < e[j - 3 + i] for i in (0, 1, 2))
                             and _fin(e[j - 3]))
            if k in ("e21_above", "e50_above"):
                return was_above
            return was_below
        return None

    # ---------------- h4 families ----------------
    if tag in ("TI", "TQ", "TW"):
        if h4 is None:
            return None
        j4 = _f(h4, ts, DUR["h4"])
        if j4 < 0:
            return None
        c4, o4, h4h, h4l = h4["c"], h4["o"], h4["h"], h4["l"]
        x4 = h4["_x"]
        if tag == "TI":
            if j4 < 9:
                return None
            frac = float(np.mean(c4[j4 - 9: j4 + 1] > o4[j4 - 9: j4 + 1]))
            return {"strong": frac >= 0.8, "weak": frac <= 0.2,
                    "maj": frac >= 0.6, "min": frac <= 0.4}[k]
        if tag == "TQ":
            ml, sg = x4["macd"], x4["macdsig"]
            if j4 < 2 or not all(_fin(ml[j4 - i], sg[j4 - i]) for i in (0, 1, 2)):
                return None
            hist0, hist1 = ml[j4] - sg[j4], ml[j4 - 1] - sg[j4 - 1]
            if k == "xup":
                return bool(hist0 > 0 and hist1 <= 0)
            if k == "xdn":
                return bool(hist0 < 0 and hist1 >= 0)
            if k == "pos3":
                return bool(hist0 > 0 and ml[j4 - 1] - sg[j4 - 1] > 0
                            and ml[j4 - 2] - sg[j4 - 2] > 0)
            return bool(hist0 < 0 and ml[j4 - 1] - sg[j4 - 1] < 0
                        and ml[j4 - 2] - sg[j4 - 2] < 0)
        if tag == "TW":
            if j4 < 29:
                return None
            s6 = float(np.sum(h4h[j4 - 5: j4 + 1] - h4l[j4 - 5: j4 + 1]))
            s30 = float(np.sum(h4h[j4 - 29: j4 + 1] - h4l[j4 - 29: j4 + 1]))
            if not (_fin(s6, s30)) or s30 <= EPS:
                return None
            ratio = s6 / (s30 / 5.0)
            return {"squeeze": ratio <= 0.7, "expand": ratio >= 1.4,
                    "hard_sq": ratio <= 0.5, "hard_ex": ratio >= 1.8}[k]
        return None

    # ---------------- d1 families ----------------
    if tag in ("TH", "TL", "TO", "TP", "TT"):
        if d1 is None:
            return None
        jd = _f(d1, ts, DUR["d1"])
        if jd < 0:
            return None
        c, o, h, l = d1["c"], d1["o"], d1["h"], d1["l"]
        ind = d1["_ind"]
        atr = ind["atr"]
        if tag == "TH":
            if jd < 5 or not (_fin(atr[jd], atr[jd - 5])) or atr[jd] <= EPS:
                return None
            d = float(atr[jd] - atr[jd - 5])
            return {"up": d > 0, "dn": d < 0, "steep_up": d > 0.3 * atr[jd],
                    "steep_dn": d < -0.3 * atr[jd]}[k]
        if tag == "TL":
            if jd < 3:
                return None
            in0 = bool(h[jd] < h[jd - 1] and l[jd] > l[jd - 1])
            in1 = bool(h[jd - 1] < h[jd - 2] and l[jd - 1] > l[jd - 2])
            in2 = bool(h[jd - 2] < h[jd - 3] and l[jd - 2] > l[jd - 3])
            out0 = bool(h[jd] > h[jd - 1] and l[jd] < l[jd - 1])
            out1 = bool(h[jd - 1] > h[jd - 2] and l[jd - 1] < l[jd - 2])
            return {"in2": in0 and in1, "in1": in0,
                    "out2": out0 and out1, "in3": in0 and in1 and in2}[k]
        if tag == "TO":
            if jd < 3 or c[jd - 3] <= EPS:
                return None
            ret = c[jd] / c[jd - 3] - 1.0
            if not _fin(ret):
                return None
            return {"up": ret >= 0.005, "dn": ret <= -0.005,
                    "big_up": ret >= 0.02, "big_dn": ret <= -0.02}[k]
        if tag == "TP":
            e = ind["ema200"]
            if jd < 5 or not (_fin(e[jd], e[jd - 5], atr[jd])) or atr[jd] <= EPS:
                return None
            d = float(e[jd] - e[jd - 5])
            return {"up": d > 0, "dn": d < 0, "steep_up": d > 0.3 * atr[jd],
                    "steep_dn": d < -0.3 * atr[jd]}[k]
        if tag == "TT":
            if jd < 1 or not (_fin(atr[jd])) or atr[jd] <= EPS:
                return None
            gap = o[jd] - c[jd - 1]
            if not _fin(gap):
                return None
            n = gap / atr[jd]
            return {"with": side * n > 0.3, "against": side * n < -0.3,
                    "with_big": side * n > 0.8, "against_big": side * n < -0.8}[k]
        return None

    # ---------------- time/seasonality family ----------------
    if tag == "TR":
        hr = _time.gmtime(ts).tm_hour
        return {"asia": 0 <= hr < 3, "ldn_am": 7 <= hr < 10,
                "lull": 15 <= hr < 18, "far_ny": 21 <= hr < 24}[k]

    return None  # unknown tag -> drop (fail-closed, disclosed)

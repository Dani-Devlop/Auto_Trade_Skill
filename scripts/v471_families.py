#!/usr/bin/env python3
"""v47.1 UG1 — 16 NEW mining families, J-series (JA..JP), zero tag overlap with ALL
prior preregs/code (collision-proofed in v471_mine_j1.py). Predicates are h1 own-tf,
C1 closed-bar (window ends at the completed bar whose close index j = fidx_bisect(h1.ts, ts)).
Constructions chosen to be arithmetically DISTINCT from every prior family set
(v33 P/Q series, v45 W/V/X/Y, v46 R/S, v48 T/Z, v49 U); descriptions carry the
distinctness reasoning. None = feature unavailable -> row dropped (fail-closed).
"""
from __future__ import annotations

import numpy as np

from v33_conventions import DUR, fidx_bisect  # frozen C1 helpers

EPS = 1e-12
TAGS = ("JA JB JC JD JE JF JG JH JI JJ JK JL JM JN JO JP").split()

TAG2KS = {
    "JA": ("body_lo", "body_mid", "body_hi", "body_vhi"),
    "JB": ("clv_top", "clv_vtop", "clv_bot", "clv_vbot"),
    "JC": ("z_lo", "z_vlo", "z_hi", "z_vhi"),
    "JD": ("rv_dry", "rv_low", "rv_hot", "rv_vhot"),
    "JE": ("e200_far_dn", "e200_dn", "e200_up", "e200_far_up"),
    "JF": ("hist_up3", "hist_up6", "hist_dn3", "hist_dn6"),
    "JG": ("spread_wide_up", "spread_wide_dn", "spread_tight_up", "spread_tight_dn"),
    "JH": ("range_3x", "range_2x", "range_half", "range_quarter"),
    "JI": ("gap_big_up", "gap_big_dn", "gap_flat", "gap_dead"),
    "JJ": ("rsi_os_2", "rsi_os_1", "rsi_ob_2", "rsi_ob_1"),
    "JK": ("pB_below0", "pB_low", "pB_above1", "pB_high"),
    "JL": ("day_open", "day_close", "lon_open", "ny_open"),
    "JM": ("mom2_up_big", "mom2_up", "mom2_dn_big", "mom2_dn"),
    "JN": ("e50_slope_hi", "e50_slope_lo", "e50_flat_hi", "e50_flat_lo"),
    "JO": ("stretch_up_big", "stretch_up", "stretch_dn_big", "stretch_dn"),
    "JP": ("inside_bar", "outer_bar", "tight_bar", "wide_bar"),
}


def _fin(*vs):
    return all(v is not None and np.isfinite(v) for v in vs)


def fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1):
    ks = TAG2KS.get(tag)
    if ks is None or k not in ks:
        return None  # unknown tag or k => drop (fail-closed)
    if h1 is None:
        return None
    j = fidx_bisect(h1["ts"], ts, DUR["h1"])
    if j < 20:
        return None
    o, h, l, c = h1["o"], h1["h"], h1["l"], h1["c"]
    ind = h1["_ind"]
    x = h1["_x"]
    atr = ind["atr"]

    if tag == "JA":  # single-bar body dominance |c-o|/(h-l)
        rng = h[j] - l[j]
        if rng <= EPS:
            return None
        b = abs(c[j] - o[j]) / rng
        return {"body_lo": b <= 0.2, "body_mid": 0.4 < b <= 0.6,
                "body_hi": b > 0.6, "body_vhi": b > 0.8}[k]

    if tag == "JB":  # close location value within own bar (single-bar; stoch is 14-bar window)
        rng = h[j] - l[j]
        if rng <= EPS:
            return None
        p = (c[j] - l[j]) / rng
        return {"clv_top": p >= 0.8, "clv_vtop": p >= 0.9,
                "clv_bot": p <= 0.2, "clv_vbot": p <= 0.1}[k]

    if tag == "JC":  # h1 return z-score vs rolling 100 bars
        if j < 120:
            return None
        rets = np.diff(c[j - 100: j + 1]) / c[j - 100: j]  # 100 completed returns
        sd = float(rets.std())
        if not _fin(sd) or sd <= EPS:
            return None
        z = (c[j] - c[j - 1]) / c[j - 1]
        z = (z - float(rets.mean())) / sd
        return {"z_lo": z <= -1.0, "z_vlo": z <= -2.0,
                "z_hi": z >= 1.0, "z_vhi": z >= 2.0}[k]

    if tag == "JD":  # realized-vol ratio std20/std100 (std-based; prior squeeze family was BB-width/ATR)
        if j < 120:
            return None
        r = np.diff(c[j - 100: j + 1]) / c[j - 100: j]
        s20 = float(r[-20:].std())
        s100 = float(r.std())
        if not _fin(s20, s100) or s100 <= EPS:
            return None
        q = s20 / s100
        return {"rv_dry": q <= 0.6, "rv_low": 0.6 < q <= 0.85,
                "rv_hot": q >= 1.25, "rv_vhot": q >= 1.8}[k]

    if tag == "JE":  # distance from e200 in ATR units (directional stretch, not alignment)
        if not _fin(atr[j]) or atr[j] <= EPS or not _fin(x["e200"][j]):
            return None
        d = (c[j] - float(x["e200"][j])) / float(atr[j])
        return {"e200_far_dn": d <= -2.0, "e200_dn": -2.0 < d <= -1.0,
                "e200_up": 1.0 <= d < 2.0, "e200_far_up": d >= 2.0}[k]

    if tag == "JF":  # MACD histogram sign persistence
        hist = x["macd"] - x["macdsig"]
        w = hist[j - 6: j + 1]
        if not _fin(w[-1]):
            return None
        up3 = bool((w[-3:] > 0).all()) if len(w) >= 3 else False
        up6 = bool((w > 0).all())
        dn3 = bool((w[-3:] < 0).all()) if len(w) >= 3 else False
        dn6 = bool((w < 0).all())
        return {"hist_up3": up3, "hist_up6": up6,
                "hist_dn3": dn3, "hist_dn6": dn6}[k]

    if tag == "JG":  # e8-e21 spread in ATR units, with own-bar direction
        if not _fin(atr[j], x["e8"][j], x["e21"][j]) or atr[j] <= EPS:
            return None
        sp = (float(x["e8"][j]) - float(x["e21"][j])) / float(atr[j])
        up = c[j] > o[j]
        return {"spread_wide_up": sp >= 1.0 and up, "spread_wide_dn": sp >= 1.0 and not up,
                "spread_tight_up": abs(sp) <= 0.1 and up, "spread_tight_dn": abs(sp) <= 0.1 and not up}[k]

    if tag == "JH":  # own-bar range vs rolling 100-bar range median
        if j < 120:
            return None
        rng = h[j] - l[j]
        med = float(np.median((h[j - 100: j] - l[j - 100: j])))
        if rng <= EPS or not _fin(med) or med <= EPS:
            return None
        q = rng / med
        return {"range_3x": q >= 3.0, "range_2x": 2.0 <= q < 3.0,
                "range_half": q <= 0.5, "range_quarter": q <= 0.25}[k]

    if tag == "JI":  # inter-bar displacement |c-o of prev close vs open| in ATR (gap proxy on continuous series)
        if not _fin(atr[j]) or atr[j] <= EPS:
            return None
        g = (o[j] - c[j - 1]) / float(atr[j])
        return {"gap_big_up": g >= 0.5, "gap_big_dn": g <= -0.5,
                "gap_flat": abs(g) <= 0.1, "gap_dead": abs(g) <= 0.02}[k]

    if tag == "JJ":  # RSI14 extreme persistence (2-bar)
        r = ind["rsi14"]
        if j < 6 or not _fin(r[j], r[j - 1]):
            return None
        return {"rsi_os_2": r[j] <= 25 and r[j - 1] <= 25,
                "rsi_os_1": r[j] <= 30 and not (r[j - 1] <= 30),
                "rsi_ob_2": r[j] >= 75 and r[j - 1] >= 75,
                "rsi_ob_1": r[j] >= 70 and not (r[j - 1] >= 70)}[k]

    if tag == "JK":  # Bollinger %B buckets ((c-bdn)/(bup-bdn))
        bup, bdn = x["bup"][j], x["bdn"][j]
        if not _fin(bup, bdn) or (bup - bdn) <= EPS:
            return None
        pb = (c[j] - bdn) / (bup - bdn)
        return {"pB_below0": pb <= 0.0, "pB_low": 0.0 < pb <= 0.1,
                "pB_above1": pb >= 1.0, "pB_high": 0.9 <= pb < 1.0}[k]

    if tag == "JL":  # UTC hour-of-completed-bar windows (bar j OPEN hour = ts bucket)
        hh = (h1["ts"][j] % 86400) // 3600
        return {"day_open": hh in (0, 1), "day_close": hh in (22, 23),
                "lon_open": hh in (7, 8), "ny_open": hh in (13, 14)}[k]

    if tag == "JM":  # 2-bar momentum in ATR units
        if not _fin(atr[j]) or atr[j] <= EPS or c[j - 2] <= EPS:
            return None
        m = (c[j] - c[j - 2]) / (float(atr[j]))
        return {"mom2_up_big": m >= 2.0, "mom2_up": 1.0 <= m < 2.0,
                "mom2_dn_big": m <= -2.0, "mom2_dn": -2.0 < m <= -1.0}[k]

    if tag == "JN":  # e50 slope (5-bar) in ATR units
        if not _fin(atr[j], x["e50"][j], x["e50"][j - 5]) or atr[j] <= EPS:
            return None
        s = (float(x["e50"][j]) - float(x["e50"][j - 5])) / float(atr[j])
        flat = abs(s) <= 0.1
        return {"e50_slope_hi": s >= 0.5 and not flat, "e50_slope_lo": s <= -0.5 and not flat,
                "e50_flat_hi": flat and c[j] > o[j], "e50_flat_lo": flat and c[j] <= o[j]}[k]

    if tag == "JO":  # 20-bar cumulative return in ATR units (stretch)
        if j < 40 or not _fin(atr[j]) or atr[j] <= EPS:
            return None
        st = (c[j] - c[j - 20]) / float(atr[j])
        return {"stretch_up_big": st >= 3.0, "stretch_up": 1.5 <= st < 3.0,
                "stretch_dn_big": st <= -3.0, "stretch_dn": -3.0 < st <= -1.5}[k]

    if tag == "JP":  # 3-bar geometry: inside/outer/tight/wide vs prev bar
        rng_c = h[j] - l[j]
        rng_p = h[j - 1] - l[j - 1]
        if rng_p <= EPS:
            return None
        if not _fin(atr[j]) or atr[j] <= EPS:
            return None
        inside = h[j] <= h[j - 1] and l[j] >= l[j - 1]
        outer = h[j] >= h[j - 1] and l[j] <= l[j - 1] and rng_c > rng_p
        tight = rng_c <= 0.3 * float(atr[j])
        wide = rng_c >= 2.0 * float(atr[j])
        return {"inside_bar": inside, "outer_bar": outer,
                "tight_bar": tight and not inside, "wide_bar": wide and not outer}[k]

    return None  # unreachable with frozen TAGS; fail-closed

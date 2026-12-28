#!/usr/bin/env python3
# RB0 CORRECTED COPY (v56.1) — mechanically derived from v54_families_e.py
# (sha16 3b4d889ea0322884) with the ONLY change being _d1_j -> canonical completed-bar
# (R220). Predicates byte-identical; provenance in
# scripts/v561_make_e_completed.py. NOT the module used at v54.1 bind time.
"""v54.1 ZC1 — 16 NEW mining families, E-series (EA..EP), zero tag overlap with
ALL prior prereg tags (mechanical scan: 236 used tags asserted absent; the E
first-letter was verified FULLY FREE at prereg time). Constructions arithmetically
DISTINCT from every prior family set (Q BA..BP v51, O OA..OP v49m, U UA..UX v49,
T TA..TZ v48, K KA..KP v48k, J JA..JP v471, R/S RA..SZ v46, N-series micro,
P/Q v33):

  EA bars-since-UTC-day-open age buckets   (pure time state; KD was first-4-bars
                                           RANGE position, BG quadrant x dow,
                                           KL hour x return)
  EB consecutive higher-highs streak       (HIGH-sequence persistence; OD closes,
                                           BM ema50-beyond)
  EC d1 close vs PRIOR-10-day-high, ATR    (d1 multi-day anchor distance; OO was
                                           CURRENT-day high, KJ own-TF 120-bar)
  ED vol-of-vol: std12/mean48 range ratio  (second-moment ratio; KH atr cross-TF,
                                           OC range vs median, OE range rank)
  EE h4 range percentile rank (prior 30)   (h4-TF range rank; OE h1, KM d1)
  EF d1 majority-of-3 direction            (3-day sequence state; BA 1-day pair)
  EG session typical-price deviation ATR   ((h+l+c)/3 since 00:00 UTC; OB was 24h
                                           plain-price mean dev)
  EH h1-range vs h4-range/4 ratio          (raw current-bar cross-TF range ratio,
                                           hourly-normalized; KH was atr14/atr14)
  EI h4 close-vs-ema20 side persistence    (3 consecutive h4 anchor-side; BM was
                                           h1 ema50 streak)
  EJ d1 5-day up/down range pressure ratio (sum(up-body-extents)/sum(down); no
                                           prior family used directional range
                                           sums)
  EK deviation z-score (close-sma20)       (self-normalized statistical dev; OB/BI
                                           were ATR/raw means)
  EL 1-lag range ratio (rng/rng[-1])       (single-lag expansion anatomy; OC 20-bar
                                           median, BF multi-bar count)
  EM h4 close position in 20-bar channel   (h4-TF channel position; OJ was h1
                                           midpoint position)
  EN d1 5-day net body / d1-ATR            (weekly net body momentum, ATR-normalized;
                                           BE/OH were return percentiles)
  EO upper-vs-lower wick asymmetry ratio   (uw-lw)/(uw+lw) DIFFERENCE; OF lower-wick
                                           ratio, BB upper-shadow ratio alone)
  EP intraday state vs d1 open/prior close (state vs d1 open x prior d1 close;
                                           OO was distance to d1 HIGH)

None = feature unavailable -> row dropped (fail-closed). Side-agnostic.
Volume-free (metals volume ABSENT, R45 scope fact carried). Closed-bar windows
only (v33_conventions.fidx_bisect / searchsorted-right on completed d1 bars).
No funding, no OBI/taker in THIS module. Device-computable subset (R45):
own h1/h4/d1 OHLC + atr/ema20/sma proxies from _ind, XAU/XAG context accepted
but unused (parity with shared signature).
"""
from __future__ import annotations

import numpy as np
import v561_completed_bar as cb  # noqa: E402

from v33_conventions import DUR, fidx_bisect  # frozen C1 helpers

EPS = 1e-12
TAGS = ("EA EB EC ED EE EF EG EH EI EJ EK EL EM EN EO EP").split()

TAG2KS = {
    "EA": ("day_fresh", "day_early", "day_mid", "day_late"),
    "EB": ("hh_0", "hh_lo", "hh_mid", "hh_hi"),
    "EC": ("d10_near", "d10_mid", "d10_far", "d10_ext"),
    "ED": ("vv_low", "vv_mid", "vv_high", "vv_ext"),
    "EE": ("h4rng_squeeze", "h4rng_norm", "h4rng_wide", "h4rng_ext"),
    "EF": ("d1_up3", "d1_dn3", "d1_maj_up", "d1_maj_dn"),
    "EG": ("sdev_lo", "sdev_mid", "sdev_hi", "sdev_ext"),
    "EH": ("xr_lo", "xr_mid", "xr_hi", "xr_ext"),
    "EI": ("e20_3up", "e20_3dn", "e20_2up", "e20_2dn"),
    "EJ": ("prs_up", "prs_balup", "prs_baldn", "prs_dn"),
    "EK": ("zdev_lo", "zdev_mid", "zdev_hi", "zdev_ext"),
    "EL": ("rr_squeeze", "rr_norm", "rr_expand", "rr_burst"),
    "EM": ("ch_lo", "ch_mid", "ch_hi", "ch_edge"),
    "EN": ("net5_dn", "net5_flat", "net5_up", "net5_strong"),
    "EO": ("wick_dn", "wick_bal", "wick_up", "wick_dom"),
    "EP": ("ep_above", "ep_below", "ep_between", "ep_at_open"),
}


def _d1_j(d1, ts):
    """RB0 (v56.1): canonical COMPLETED-bar read (R220) via
    v561_completed_bar.d1_completed_index; fail-closed None. The v54.1
    original returned the FORMING daily bar for intraday ts (I-54.6
    lookahead; EC/EN/EJ/EF 12/17 survivors voided)."""
    return cb.d1_completed_index(d1, ts)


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


def fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1):
    """Frozen entry-side filter for the E-series. True/False/None;
    None = feature unavailable (row dropped, fail-closed). Side-agnostic."""
    if h1 is None or h1.get("n", 0) < 30:
        return None
    j = fidx_bisect(h1["ts"], ts, DUR["h1"])
    if j < 0:
        return None
    o = np.asarray(h1["o"], dtype=float)
    c = np.asarray(h1["c"], dtype=float)
    hi = np.asarray(h1["h"], dtype=float)
    lo = np.asarray(h1["l"], dtype=float)
    a = _ind(h1, "atr", j)

    # ---------------- EA bars since UTC day open (pure time state) ----------
    if tag == "EA":
        day_start = (int(ts) // 86400) * 86400
        age_h = (int(ts) - day_start) / 3600.0
        return bool({"day_fresh": age_h < 2.0, "day_early": 2.0 <= age_h < 8.0,
                     "day_mid": 8.0 <= age_h < 16.0, "day_late": age_h >= 16.0}[k])

    # ---------------- EB consecutive higher-highs streak --------------------
    if tag == "EB":
        cnt = 0
        for i in range(j, 0, -1):
            if hi[i] > hi[i - 1]:
                cnt += 1
            else:
                break
        return bool({"hh_0": cnt == 0, "hh_lo": 1 <= cnt <= 2,
                     "hh_mid": 3 <= cnt <= 5, "hh_hi": cnt >= 6}[k])

    # ---------------- EC d1 close vs prior-10-day high (ATR units) ----------
    if tag == "EC":
        jd = _d1_j(d1, ts)
        if jd is None or jd < 20:
            return None
        h10 = float(np.max(np.asarray(d1["h"][jd - 10: jd], dtype=float)))  # PRIOR 10 d1 bars
        ad1 = _ind(d1, "atr", jd)
        if ad1 is None or ad1 <= EPS:
            return None
        dist = (h10 - float(d1["c"][jd])) / ad1
        return bool({"d10_near": dist < 0.5, "d10_mid": 0.5 <= dist < 1.5,
                     "d10_far": 1.5 <= dist < 3.0, "d10_ext": dist >= 3.0}[k])

    # ---------------- ED vol-of-vol: std12 / mean48 of h1 ranges ------------
    if tag == "ED":
        if j < 48:
            return None
        r = hi[max(0, j - 47): j + 1] - lo[max(0, j - 47): j + 1]
        if len(r) < 48:
            return None
        m48 = float(np.mean(r))
        if m48 <= EPS:
            return None
        s12 = float(np.std(r[-12:]))
        ratio = s12 / m48
        return bool({"vv_low": ratio < 0.5, "vv_mid": 0.5 <= ratio < 0.8,
                     "vv_high": 0.8 <= ratio < 1.2, "vv_ext": ratio >= 1.2}[k])

    # ---------------- EE h4 range percentile rank (prior 30 h4 bars) --------
    if tag == "EE":
        j4 = _h4_j(h4, ts)
        if j4 is None or j4 < 31:
            return None
        r4 = np.asarray(h4["h"][j4 - 30: j4], dtype=float) - np.asarray(h4["l"][j4 - 30: j4], dtype=float)
        r1 = float(h4["h"][j4]) - float(h4["l"][j4])
        if len(r4) < 30 or not np.isfinite(r1):
            return None
        pct = float((r4 <= r1).mean())
        return bool({"h4rng_squeeze": pct < 0.25, "h4rng_norm": 0.25 <= pct < 0.75,
                     "h4rng_wide": 0.75 <= pct < 0.95, "h4rng_ext": pct >= 0.95}[k])

    # ---------------- EF d1 majority-of-3 direction -------------------------
    if tag == "EF":
        jd = _d1_j(d1, ts)
        if jd is None or jd < 4:
            return None
        dirs = []
        for i in range(jd - 2, jd + 1):
            b = float(d1["c"][i]) - float(d1["o"][i])
            if abs(b) < EPS:
                return None
            dirs.append(1 if b > 0 else -1)
        s = sum(dirs)
        return bool({"d1_up3": s == 3, "d1_dn3": s == -3,
                     "d1_maj_up": s == 1, "d1_maj_dn": s == -1}[k])

    # ---------------- EG session typical-price deviation (ATR units) --------
    if tag == "EG":
        if a is None or a <= EPS:
            return None
        day_start = (int(ts) // 86400) * 86400
        i0 = int(np.searchsorted(h1["ts"], day_start, side="left"))
        if j - i0 + 1 < 8:
            return None
        tp = (hi[i0: j + 1] + lo[i0: j + 1] + c[i0: j + 1]) / 3.0
        dev = (c[j] - float(np.mean(tp))) / a
        return bool({"sdev_lo": dev < -1.0, "sdev_mid": -1.0 <= dev < 0.5,
                     "sdev_hi": 0.5 <= dev < 1.5, "sdev_ext": dev >= 1.5}[k])

    # ---------------- EH h1-range vs h4-range/4 (raw bars, hourly-norm) -----
    if tag == "EH":
        j4 = _h4_j(h4, ts)
        if j4 is None:
            return None
        r1 = float(hi[j] - lo[j])
        r4 = (float(h4["h"][j4]) - float(h4["l"][j4])) / 4.0
        if r1 < EPS or r4 < EPS:
            return None
        ratio = r1 / r4
        return bool({"xr_lo": ratio < 0.5, "xr_mid": 0.5 <= ratio < 1.2,
                     "xr_hi": 1.2 <= ratio < 2.0, "xr_ext": ratio >= 2.0}[k])

    # ---------------- EI h4 close-vs-ema20 side persistence -----------------
    if tag == "EI":
        j4 = _h4_j(h4, ts)
        if j4 is None or j4 < 3:
            return None
        sides = []
        for i in range(j4 - 2, j4 + 1):
            e = _ind(h4, "ema20", i)
            if e is None:
                return None
            d_ = float(h4["c"][i]) - e
            if abs(d_) < EPS:
                return None
            sides.append(1 if d_ > 0 else -1)
        s = sum(sides)
        return bool({"e20_3up": s == 3, "e20_3dn": s == -3,
                     "e20_2up": s == 1, "e20_2dn": s == -1}[k])

    # ---------------- EJ d1 5-day up/down range pressure --------------------
    if tag == "EJ":
        jd = _d1_j(d1, ts)
        if jd is None or jd < 5:
            return None
        up = dn = 0.0
        for i in range(jd - 4, jd + 1):
            rng = float(d1["h"][i]) - float(d1["l"][i])
            body = float(d1["c"][i]) - float(d1["o"][i])
            if rng <= EPS:
                continue
            frac = body / rng
            if frac >= 0:
                up += rng * frac
            else:
                dn += rng * (-frac)
        if dn < EPS and up < EPS:
            return None
        if dn < EPS:
            ratio = 2.5 if up > 0 else None
            if ratio is None:
                return None
        else:
            ratio = up / dn
        return bool({"prs_up": ratio >= 1.5, "prs_balup": 1.05 <= ratio < 1.5,
                     "prs_baldn": 0.67 <= ratio < 1.05, "prs_dn": ratio < 0.67}[k])

    # ---------------- EK deviation z-score (close - sma20, self-norm) -------
    if tag == "EK":
        if j < 96:
            return None
        m20 = float(np.mean(c[j - 19: j + 1]))
        dev = c[max(0, j - 95): j + 1] - np.array(
            [float(np.mean(c[max(0, i - 19): i + 1])) for i in range(max(0, j - 95), j + 1)])
        sd = float(np.std(dev))
        if sd <= EPS:
            return None
        z = (c[j] - m20) / sd
        return bool({"zdev_lo": z < -2.0, "zdev_mid": -2.0 <= z < 0.0,
                     "zdev_hi": 0.0 <= z < 2.0, "zdev_ext": z >= 2.0}[k])

    # ---------------- EL 1-lag range ratio ----------------------------------
    if tag == "EL":
        if j < 1:
            return None
        r1 = float(hi[j] - lo[j])
        r0 = float(hi[j - 1] - lo[j - 1])
        if r1 < EPS or r0 < EPS:
            return None
        ratio = r1 / r0
        return bool({"rr_squeeze": ratio < 0.6, "rr_norm": 0.6 <= ratio < 1.4,
                     "rr_expand": 1.4 <= ratio < 2.5, "rr_burst": ratio >= 2.5}[k])

    # ---------------- EM h4 close position in 20-bar h4 channel -------------
    if tag == "EM":
        j4 = _h4_j(h4, ts)
        if j4 is None or j4 < 20:
            return None
        lo20 = float(np.min(np.asarray(h4["l"][j4 - 19: j4 + 1], dtype=float)))
        hi20 = float(np.max(np.asarray(h4["h"][j4 - 19: j4 + 1], dtype=float)))
        rng = hi20 - lo20
        if rng <= EPS:
            return None
        p = (float(h4["c"][j4]) - lo20) / rng
        return bool({"ch_lo": p < 0.2, "ch_mid": 0.2 <= p < 0.5,
                     "ch_hi": 0.5 <= p < 0.8, "ch_edge": p >= 0.8}[k])

    # ---------------- EN d1 5-day net body / d1-ATR -------------------------
    if tag == "EN":
        jd = _d1_j(d1, ts)
        if jd is None or jd < 30:
            return None
        ad1 = _ind(d1, "atr", jd)
        if ad1 is None or ad1 <= EPS:
            return None
        net = sum(float(d1["c"][i]) - float(d1["o"][i]) for i in range(jd - 4, jd + 1))
        v = net / ad1
        return bool({"net5_dn": v < -1.5, "net5_flat": -1.5 <= v < 1.5,
                     "net5_up": 1.5 <= v < 3.0, "net5_strong": v >= 3.0}[k])

    # ---------------- EO upper-vs-lower wick asymmetry ----------------------
    if tag == "EO":
        rng = float(hi[j] - lo[j])
        if rng <= EPS:
            return None
        uw = float(hi[j] - max(c[j], o[j]))
        lw = float(min(c[j], o[j]) - lo[j])
        den = uw + lw
        if den <= EPS:
            asym = 0.0
        else:
            asym = (uw - lw) / den
        return bool({"wick_dn": asym < -0.33, "wick_bal": -0.33 <= asym < 0.0,
                     "wick_up": 0.0 <= asym < 0.33, "wick_dom": asym >= 0.33}[k])

    # ---------------- EP intraday state vs d1 open / prior d1 close ---------
    if tag == "EP":
        jd = _d1_j(d1, ts)
        if jd is None or jd < 1:
            return None
        dop = float(d1["o"][jd])
        pdc = float(d1["c"][jd - 1])
        cc_ = float(c[j])
        a_ = a if (a is not None and a > EPS) else None
        if a_ is not None and abs(cc_ - dop) < 0.1 * a_:
            return k == "ep_at_open"
        if cc_ > max(dop, pdc):
            return k == "ep_above"
        if cc_ < min(dop, pdc):
            return k == "ep_below"
        return k == "ep_between"

    return None  # unknown tag/k fail-closed

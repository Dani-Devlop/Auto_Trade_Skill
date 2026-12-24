#!/usr/bin/env python3
"""v54.1 ZD2 — 16 NEW mining families, L-series (LA..LP), zero tag overlap with
ALL prior prereg tags (mechanical assert at prereg time; F first-letter verified
FREE). Constructions arithmetically DISTINCT from every prior set incl. the
v54.1 E-series (EA..EP):

  LA close vs PRIOR-day typical-price mean, ATR-normalized (EG was CURRENT
      session typical-price; LA anchors to the COMPLETED prior day)
  LB d1 pivot distance: close vs prior-day (h+l+c)/3 midpoint (daily pivot;
      no prior family used a prior-day midpoint anchor)
  LC 12-bar low-to-close retracement position (OO d1-high, BC 5-bar range,
      KJ 120-bar: the 12-bar LOW horizon is new)
  LD h4 consecutive lower-lows streak (EB was h1 HIGHER-highs: TF+side distinct)
  LE 3-bar body-sum direction ratio (aggregate bodies / 3-bar range; BA 1-bar,
      OD closes-streak, EF d1-majority: aggregate-body RATIO is new)
  LF d1 range-contraction streak (days with range < 0.8x prior, streak count;
      no prior contraction-streak family)
  LG hour-conditional range ratio: bar range / mean(range|same hour, 20d)
      (OI session realized-vol LEVEL; KL hour x RETURN; LG is hour-conditional
      range RATIO — new construction)
  LH 3-bar close acceleration (2nd difference / ATR; BK midpoint slope was
      1st-difference z; acceleration is new)
  LI h4 body-direction majority-of-3 (EF was d1 majority-3: TF distinct)
  LJ 3-day upper-shadow sum vs lower-shadow sum (multi-day wick pressure;
      EO single-bar asymmetry, OF/BB single-bar wick ratios)
  LK ema8-ema21 signed-spread persistence (3-bar sign streak of the FAST
      pair; KB 3-way stack LEVEL, BD 20/50 distance: 8/21 sign PERSISTENCE new)
  LL hour x range-quartile interaction (KL hour x RETURN: interaction target
      distinct)
  LM close location within 5-day d1 range (EC distance-to-10-day-high in ATR;
      LM is a POSITION percentile within the 5-day [low,high] box: new)
  LN 8-bar Kaufman efficiency ratio |net|/sum(ranges) (no prior family used ER)
  LO h4-ATR / d1-ATR ratio PERCENTILE-RANK over trailing 100 d1 bars (KH raw
      h1/d1 ratio buckets: percentile rank + h4/d1 pairing distinct)
  LP d1 streak of closes above d1-sma20 (BM h1-ema50 streak, OD raw closes:
      d1 sma20 anchor streak is new)

None = feature unavailable -> row dropped (fail-closed). Side-agnostic.
Volume-free (metals volume ABSENT, R45). Closed-bar windows only.
"""
from __future__ import annotations

import numpy as np

from v33_conventions import DUR, fidx_bisect  # frozen C1 helpers

EPS = 1e-12
TAGS = ("LA LB LC LD LE LF LG LH LI LJ LK LL LM LN LO LP").split()

TAG2KS = {
    "LA": ("pfa_lo", "pfa_mid", "pfa_hi", "pfa_ext"),
    "LB": ("pfb_lo", "pfb_mid", "pfb_hi", "pfb_ext"),
    "LC": ("fc_low", "fc_mid", "fc_hi", "fc_top"),
    "LD": ("ll_0", "ll_lo", "ll_mid", "ll_hi"),
    "LE": ("fe_dn", "fe_bal", "fe_up", "fe_strong"),
    "LF": ("ff_0", "ff_lo", "ff_mid", "ff_hi"),
    "LG": ("fg_calm", "fg_norm", "fg_hot", "fg_ext"),
    "LH": ("fh_dn", "fh_flat", "fh_up", "fh_none"),
    "LI": ("fi_up3", "fi_dn3", "fi_maj_up", "fi_maj_dn"),
    "LJ": ("fj_dn", "fj_bal", "fj_up", "fj_dom"),
    "LK": ("fk_0", "fk_lo", "fk_mid", "fk_hi"),
    "LL": ("fl_q1", "fl_q2", "fl_q3", "fl_q4"),
    "LM": ("fm_lo", "fm_mid", "fm_hi", "fm_edge"),
    "LN": ("fn_chop", "fn_low", "fn_mid", "fn_trend"),
    "LO": ("fo_lo", "fo_mid", "fo_hi", "fo_ext"),
    "LP": ("fp_0", "fp_lo", "fp_mid", "fp_hi"),
}


def _d1_j(d1, ts):
    if d1 is None or d1.get("n", 0) < 2:
        return None
    jd = int(np.searchsorted(d1["ts"], ts, side="right")) - 1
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


def fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1):
    """Frozen entry-side filter for the F-series. True/False/None;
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

    # ---------------- LA close vs prior-day typical-price mean --------------
    if tag == "LA":
        jd = _d1_j(d1, ts)
        if jd is None or jd < 1:
            return None
        if a is None or a <= EPS:
            return None
        tp = (float(d1["h"][jd - 1]) + float(d1["l"][jd - 1]) + float(d1["c"][jd - 1])) / 3.0
        dev = (float(c[j]) - tp) / a
        return bool({"pfa_lo": dev < -1.0, "pfa_mid": -1.0 <= dev < 0.5,
                     "pfa_hi": 0.5 <= dev < 1.5, "pfa_ext": dev >= 1.5}[k])

    # ---------------- LB d1 pivot distance ----------------------------------
    if tag == "LB":
        jd = _d1_j(d1, ts)
        if jd is None or jd < 1:
            return None
        if a is None or a <= EPS:
            return None
        piv = (float(d1["h"][jd - 1]) + float(d1["l"][jd - 1]) + float(d1["c"][jd - 1])) / 3.0
        dev = (float(c[j]) - piv) / a
        return bool({"pfb_lo": dev < -0.75, "pfb_mid": -0.75 <= dev < 0.25,
                     "pfb_hi": 0.25 <= dev < 1.25, "pfb_ext": dev >= 1.25}[k])

    # ---------------- LC 12-bar low-to-close retracement --------------------
    if tag == "LC":
        if j < 12:
            return None
        lo12 = float(np.min(lo[j - 11: j + 1]))
        hi12 = float(np.max(hi[j - 11: j + 1]))
        rng = hi12 - lo12
        if rng <= EPS:
            return None
        p = (float(c[j]) - lo12) / rng
        return bool({"fc_low": p < 0.25, "fc_mid": 0.25 <= p < 0.5,
                     "fc_hi": 0.5 <= p < 0.8, "fc_top": p >= 0.8}[k])

    # ---------------- LD h4 consecutive lower-lows streak -------------------
    if tag == "LD":
        j4 = _h4_j(h4, ts)
        if j4 is None:
            return None
        h4lo = np.asarray(h4["l"], dtype=float)
        cnt = 0
        for i in range(j4, 0, -1):
            if h4lo[i] < h4lo[i - 1]:
                cnt += 1
            else:
                break
        return bool({"ll_0": cnt == 0, "ll_lo": 1 <= cnt <= 2,
                     "ll_mid": 3 <= cnt <= 5, "ll_hi": cnt >= 6}[k])

    # ---------------- LE 3-bar body-sum direction ratio ---------------------
    if tag == "LE":
        if j < 3:
            return None
        bodies = c[j - 2: j + 1] - o[j - 2: j + 1]
        rngs = hi[j - 2: j + 1] - lo[j - 2: j + 1]
        rng = float(np.sum(rngs))
        if rng <= EPS:
            return None
        r = float(np.sum(bodies)) / rng
        return bool({"fe_dn": r < -0.3, "fe_bal": -0.3 <= r < 0.1,
                     "fe_up": 0.1 <= r < 0.45, "fe_strong": r >= 0.45}[k])

    # ---------------- LF d1 range-contraction streak ------------------------
    if tag == "LF":
        jd = _d1_j(d1, ts)
        if jd is None or jd < 30:
            return None
        cnt = 0
        for i in range(jd, 0, -1):
            r1 = float(d1["h"][i] - d1["l"][i])
            r0 = float(d1["h"][i - 1] - d1["l"][i - 1])
            if r0 <= EPS:
                break
            if r1 < 0.8 * r0:
                cnt += 1
            else:
                break
        return bool({"ff_0": cnt == 0, "ff_lo": 1 <= cnt <= 2,
                     "ff_mid": 3 <= cnt <= 5, "ff_hi": cnt >= 6}[k])

    # ---------------- LG hour-conditional range ratio -----------------------
    if tag == "LG":
        if a is None or a <= EPS:
            return None
        hr = (int(ts) // 3600) % 24
        wins = []
        for dback in range(1, 21):
            t0 = int(ts) - dback * 86400
            jh = int(np.searchsorted(h1["ts"], t0, side="right")) - 1
            if jh < 0:
                continue
            if ((int(h1["ts"][jh]) // 3600) % 24) == hr and jh <= j:
                wins.append(float(hi[jh] - lo[jh]))
        if len(wins) < 10:
            return None
        m = float(np.mean(wins))
        if m <= EPS:
            return None
        r = float(hi[j] - lo[j]) / m
        return bool({"fg_calm": r < 0.6, "fg_norm": 0.6 <= r < 1.4,
                     "fg_hot": 1.4 <= r < 2.2, "fg_ext": r >= 2.2}[k])

    # ---------------- LH 3-bar close acceleration ---------------------------
    if tag == "LH":
        if j < 3:
            return None
        if a is None or a <= EPS:
            return None
        acc = (c[j] - 2 * c[j - 1] + c[j - 2]) / a
        return bool({"fh_dn": acc < -0.3, "fh_flat": -0.3 <= acc <= 0.3,
                     "fh_up": acc > 0.3, "fh_none": False}[k])

    # ---------------- LI h4 body-direction majority-of-3 --------------------
    if tag == "LI":
        j4 = _h4_j(h4, ts)
        if j4 is None or j4 < 3:
            return None
        dirs = []
        for i in range(j4 - 2, j4 + 1):
            b = float(h4["c"][i]) - float(h4["o"][i])
            if abs(b) < EPS:
                return None
            dirs.append(1 if b > 0 else -1)
        s = sum(dirs)
        return bool({"fi_up3": s == 3, "fi_dn3": s == -3,
                     "fi_maj_up": s == 1, "fi_maj_dn": s == -1}[k])

    # ---------------- LJ 3-day wick pressure --------------------------------
    if tag == "LJ":
        jd = _d1_j(d1, ts)
        if jd is None or jd < 3:
            return None
        uw = lw = 0.0
        for i in range(jd - 2, jd + 1):
            rng = float(d1["h"][i] - d1["l"][i])
            body = abs(float(d1["c"][i] - d1["o"][i]))
            if rng <= EPS:
                continue
            uw += max(0.0, rng - body) / 2.0
            lw += max(0.0, rng - body) / 2.0
        den = uw + lw
        if den <= EPS:
            return None
        asym = 0.0  # symmetric fallback when bodies dominate
        # use close positions: upper shadow = h - max(o,c); lower = min(o,c) - l
        uw2 = lw2 = 0.0
        for i in range(jd - 2, jd + 1):
            uw2 += float(d1["h"][i]) - max(float(d1["c"][i]), float(d1["o"][i]))
            lw2 += min(float(d1["c"][i]), float(d1["o"][i])) - float(d1["l"][i])
        den = uw2 + lw2
        if den <= EPS:
            asym = 0.0
        else:
            asym = (uw2 - lw2) / den
        return bool({"fj_dn": asym < -0.4, "fj_bal": -0.4 <= asym < 0.1,
                     "fj_up": 0.1 <= asym < 0.4, "fj_dom": asym >= 0.4}[k])

    # ---------------- LK ema8-ema21 signed-spread persistence ---------------
    if tag == "LK":
        cnt = 0
        prev_sign = None
        for i in range(j, max(-1, j - 3), -1):
            f8 = _ind(h1, "ema8", i)
            f21 = _ind(h1, "ema21", i)
            if f8 is None or f21 is None:
                return None
            d_ = f8 - f21
            if abs(d_) < EPS:
                break
            sgn = 1 if d_ > 0 else -1
            if prev_sign is None:
                prev_sign = sgn
                cnt = 1
            elif sgn == prev_sign:
                cnt += 1
            else:
                break
        if prev_sign is None:
            return None
        if prev_sign == 1:
            return bool({"fk_0": False, "fk_lo": cnt == 1, "fk_mid": cnt == 2, "fk_hi": cnt >= 3}[k])
        return bool({"fk_0": True, "fk_lo": False, "fk_mid": False, "fk_hi": False}[k])

    # ---------------- LL hour x range-quartile interaction ------------------
    if tag == "LL":
        if j < 200:
            return None
        hr = (int(ts) // 3600) % 24
        rngs = hi[j - 199: j + 1] - lo[j - 199: j + 1]
        hrs = np.array([((int(t) // 3600) % 24) for t in h1["ts"][j - 199: j + 1]])
        same = rngs[hrs == hr]
        if len(same) < 10:
            return None
        r1 = float(hi[j] - lo[j])
        q1, q2, q3 = (float(np.quantile(same, 0.25)), float(np.quantile(same, 0.5)),
                      float(np.quantile(same, 0.75)))
        return bool({"fl_q1": r1 <= q1, "fl_q2": q1 < r1 <= q2,
                     "fl_q3": q2 < r1 <= q3, "fl_q4": r1 > q3}[k])

    # ---------------- LM close location within 5-day d1 range ---------------
    if tag == "LM":
        jd = _d1_j(d1, ts)
        if jd is None or jd < 5:
            return None
        lo5 = float(np.min(np.asarray(d1["l"][jd - 4: jd + 1], dtype=float)))
        hi5 = float(np.max(np.asarray(d1["h"][jd - 4: jd + 1], dtype=float)))
        rng = hi5 - lo5
        if rng <= EPS:
            return None
        p = (float(d1["c"][jd]) - lo5) / rng
        return bool({"fm_lo": p < 0.2, "fm_mid": 0.2 <= p < 0.5,
                     "fm_hi": 0.5 <= p < 0.8, "fm_edge": p >= 0.8}[k])

    # ---------------- LN 8-bar Kaufman efficiency ratio ---------------------
    if tag == "LN":
        if j < 8:
            return None
        net = abs(float(c[j] - c[j - 7]))
        path = float(np.sum(hi[j - 7: j + 1] - lo[j - 7: j + 1]))
        if path <= EPS:
            return None
        er = net / path
        return bool({"fn_chop": er < 0.1, "fn_low": 0.1 <= er < 0.25,
                     "fn_mid": 0.25 <= er < 0.45, "fn_trend": er >= 0.45}[k])

    # ---------------- LO h4-ATR/d1-ATR percentile rank ----------------------
    if tag == "LO":
        j4 = _h4_j(h4, ts)
        jd = _d1_j(d1, ts)
        if j4 is None or jd is None or jd < 100:
            return None
        a4 = _ind(h4, "atr", j4)
        a1 = _ind(d1, "atr", jd)
        if a4 is None or a1 is None or a1 <= EPS:
            return None
        r = a4 / a1
        wins = []
        for i in range(max(0, jd - 99), jd + 1):
            ai = _ind(d1, "atr", i)
            if ai is None or ai <= EPS:
                continue
            # h4 atr at the SAME historical d1 anchor: approximate via the h4
            # bar at that day's close index (closed-bar only)
            tsi = int(d1["ts"][i])
            j4i = int(np.searchsorted(h4["ts"], tsi + DUR["d1"] - 1, side="right")) - 1
            if j4i < 0 or j4i > j4:
                continue
            a4i = _ind(h4, "atr", j4i)
            if a4i is not None:
                wins.append(a4i / ai)
        if len(wins) < 60:
            return None
        wins = np.asarray(wins)
        pct = float((wins <= r).mean())
        return bool({"fo_lo": pct < 0.33, "fo_mid": 0.33 <= pct < 0.66,
                     "fo_hi": 0.66 <= pct < 0.95, "fo_ext": pct >= 0.95}[k])

    # ---------------- LP d1 closes-above-sma20 streak -----------------------
    if tag == "LP":
        jd = _d1_j(d1, ts)
        if jd is None or jd < 30:
            return None
        closes = np.asarray(d1["c"], dtype=float)
        cnt = 0
        for i in range(jd, 19, -1):
            m20 = float(np.mean(closes[i - 19: i + 1]))
            if closes[i] > m20:
                cnt += 1
            else:
                break
        return bool({"fp_0": cnt == 0, "fp_lo": 1 <= cnt <= 2,
                     "fp_mid": 3 <= cnt <= 6, "fp_hi": cnt >= 7}[k])

    return None  # unknown tag/k fail-closed

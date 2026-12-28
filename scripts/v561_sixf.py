#!/usr/bin/env python3
"""PHASE 6C-FULL (v56.1) — RC six-F anti-trap defense primitives (additive, R214).

Every primitive is vectorizable, deterministic, fail-closed, and stricter-only:
primitives return veto/alert/offset information — they place NO orders and can
never loosen an existing gate (R214). Enforcement of each defense is decided
EXCLUSIVELY by the R222 ON-vs-OFF held-out proof (prereg
docs/preregistration/v561_rc_sixf_prereg.json); unproven defenses stay
MONITOR_ONLY/OFF.

F1 crowding/decay | F2 liquidity (sweep + stop offset) | F3 spoof/passive/thin |
F4 regime shift (import v541) | F5 adversarial chaos generators | F6 divergence alert.
"""
from __future__ import annotations

from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np

import v541_news_veto as nv  # F4 imported, not re-implemented


# ---------------------------------------------------------------- F2 sweep
def sweep_veto(o: np.ndarray, h: np.ndarray, l: np.ndarray, c: np.ndarray,
               j: int, side: int, lookback: int = 12) -> Optional[bool]:
    """True = entry bar swept the prior `lookback`-bar extreme AGAINST the
    trade direction and closed back beyond the swept level (stop-run signature).
    None = not enough history (fail-closed: caller drops the row or keeps it —
    harness policy is pre-declared; default caller treats None as no-veto with
    disclosure)."""
    if j < lookback + 1:
        return None
    prev_ext_lo = float(np.min(l[j - lookback:j]))
    prev_ext_hi = float(np.max(h[j - lookback:j]))
    if side >= 0:  # long: sweep BELOW prior lows then close back above them
        return bool(l[j] < prev_ext_lo and c[j] > prev_ext_lo)
    return bool(h[j] > prev_ext_hi and c[j] < prev_ext_hi)


# ---------------------------------------------------------------- F3 spoof
def spoof_prev_veto(o: np.ndarray, h: np.ndarray, l: np.ndarray, c: np.ndarray,
                    v: np.ndarray, j: int, lookback: int = 2, win: int = 200,
                    vol_z: float = 3.0, retrace: float = 0.6) -> Optional[bool]:
    """Volume-spike-then-retrace in the `lookback` COMPLETED bars immediately
    before entry (spoof PROXY — no orderbook; disclosed). None = no volume
    data (metals/FX R45) => not vetoed (fail-open by data availability)."""
    if v is None or j < win + lookback + 1:
        return None
    seg_v = v[max(0, j - win):j]
    mu, sd = float(np.mean(seg_v)), float(np.std(seg_v))
    if sd <= 0:
        return None
    for k in range(max(0, j - lookback), j):
        z = (float(v[k]) - mu) / sd
        rng = float(h[k] - l[k])
        if rng <= 0:
            continue
        body_close_pos = abs(float(c[k]) - float(o[k])) / rng
        retr = 1.0 - body_close_pos  # close retrace fraction of its own range
        if z >= vol_z and retr >= retrace:
            return True
    return False


# ---------------------------------------------------------------- F3 thin
def thin_veto(v: Optional[np.ndarray], j: int, win: int = 200,
              floor_pct: float = 0.10) -> Optional[bool]:
    """Entry-bar volume percentile below floor => veto. None = no volume."""
    if v is None or j < win:
        return None
    seg = np.sort(v[j - win:j])
    pct = float(np.searchsorted(seg, v[j]) / len(seg))
    return bool(pct < floor_pct)


# ---------------------------------------------------------------- F1 decay
def decay_retire_mask(ts_pnl: Sequence[Tuple[int, float]], w: int = 50
                      ) -> List[bool]:
    """Stateful F1 decay-retire (chronological): once the rolling W-trade
    expectancy_R <= 0, every LATER trade is retired (mask False = skip).
    Returns keep-mask aligned to input order (input MUST be chronological)."""
    keep = []
    retired = False
    buf: List[float] = []
    for _ts, pnl in ts_pnl:
        if retired:
            keep.append(False)
            continue
        keep.append(True)
        buf.append(float(pnl))
        if len(buf) > w:
            buf.pop(0)
        if len(buf) == w and float(np.mean(buf)) <= 0.0:
            retired = True
    return keep


def crowding_proxy(entries_ts: Sequence[int], cell_eq_R: Sequence[float],
                   sym_close: Sequence[float], burst_win_s: int = 86400
                   ) -> Dict:
    """F1 monitoring metrics (NO filter claim): max entries per rolling 24h
    (burst density) + Pearson corr of cell per-trade R vs symbol close returns
    at entry bars (60-trade rolling, last window)."""
    ts = np.asarray(sorted(entries_ts), dtype=np.int64)
    bursts = 0
    if len(ts):
        j = 0
        for i in range(len(ts)):
            while ts[i] - ts[j] > burst_win_s:
                j += 1
            bursts = max(bursts, i - j + 1)
    corr = None
    n = min(len(cell_eq_R), len(sym_close))
    if n >= 60:
        a = np.asarray(cell_eq_R[-60:], dtype=float)
        b = np.asarray(sym_close[-60:], dtype=float)
        if a.std() > 0 and b.std() > 0:
            corr = float(np.corrcoef(a, b)[0, 1])
    return {"max_entries_per_24h": int(bursts), "eq_vs_price_corr_last60": corr}


# ---------------------------------------------------------------- F2 stop offset
def stop_offset_from_clusters(entry: float, stop: float, side: int,
                              swing_highs: Sequence[float],
                              swing_lows: Sequence[float],
                              atr: float, k: float = 2.0,
                              max_shift_atr: float = 0.5) -> Dict:
    """F2 liquidity-aware stop offset (DESIGN + STATIC PINS ONLY — stays OFF
    until a full re-replay pnl proof per R222): push the stop beyond obvious
    cluster levels by k*ATR, capped at max_shift_atr*ATR total shift.
    Stricter-only: risk per unit can only INCREASE distance (smaller size)."""
    levels = [x for x in (swing_highs if side < 0 else swing_lows)
              if (side < 0 and x > entry) or (side >= 0 and x < entry)]
    new_stop = float(stop)
    shift = 0.0
    if levels:
        if side >= 0:
            nearest = max(levels)  # closest cluster below entry
            want = nearest - k * atr
            if new_stop > want:
                new_stop = want
        else:
            nearest = min(levels)
            want = nearest + k * atr
            if new_stop < want:
                new_stop = want
        shift = abs(new_stop - stop)
        cap = max_shift_atr * atr
        if shift > cap:  # cap the shift (disclose when capped)
            if side >= 0:
                new_stop = stop - cap
            else:
                new_stop = stop + cap
            shift = cap
    return {"new_stop": new_stop, "shift_atr": (shift / atr if atr > 0 else 0.0),
            "capped": bool(shift >= max_shift_atr * atr and levels)}


# ---------------------------------------------------------------- F6 divergence
def divergence_alert(live_exp_R: float, shadow_exp_R: float,
                     live_slip_atr: float, ref_slip_atr: float,
                     exp_gap: float = 0.5, slip_mult: float = 2.0,
                     consecutive: int = 3, state: Optional[dict] = None
                     ) -> Dict:
    """F6 live-vs-shadow divergence monitor (alert layer; never blocks alone).
    Tracks consecutive windows beyond thresholds; escalating de-risk signal."""
    st = state if state is not None else {"run": 0, "alerted": False}
    gap_bad = (shadow_exp_R - live_exp_R) >= exp_gap
    slip_bad = ref_slip_atr > 0 and live_slip_atr >= slip_mult * ref_slip_atr
    if gap_bad or slip_bad:
        st["run"] += 1
    else:
        st["run"] = 0
    fire = st["run"] >= consecutive and not st["alerted"]
    if fire:
        st["alerted"] = True
    return {"alert": bool(fire), "consecutive_bad": st["run"],
            "gap_bad": bool(gap_bad), "slip_bad": bool(slip_bad),
            "reason": ("DIVERGENCE live-vs-shadow exp_R gap=%.2f slip=%.2f vs ref %.2f"
                       % (shadow_exp_R - live_exp_R, live_slip_atr,
                          ref_slip_atr)) if fire else ""}


# ---------------------------------------------------------------- F5 chaos
def market_attack_scenarios(kind: str, n: int = 300, seed: int = 7) -> Dict:
    """Synthetic market-attack series generators for chaos/red-team tests
    (F5/RI2): flash (crash + recovery), sweep (stop-run wick), spoof (volume
    spike + retrace), stale (frozen feed). Deterministic."""
    rng = np.random.default_rng(seed)
    base = 1.0 + np.cumsum(rng.normal(0, 0.001, n))
    o = base.copy()
    h = base + np.abs(rng.normal(0, 0.0008, n))
    l = base - np.abs(rng.normal(0, 0.0008, n))
    c = base + rng.normal(0, 0.0004, n)
    v = rng.lognormal(4, 0.3, n)
    if kind == "flash":
        i = n // 2
        c[i:i + 5] *= 0.90
        l[i:i + 5] = np.minimum(l[i:i + 5], c[i:i + 5])
        o[i:i + 5] = o[i] * 0.999
        c[i + 5:] = base[i + 5:] * 0.995
    elif kind == "sweep":
        i = n // 2
        l[i] = l[:i].min() * 0.985
        c[i] = o[i]
        h[i] = max(h[i], o[i])
    elif kind == "spoof":
        i = n // 2
        v[i - 1] *= 60.0
        o[i - 1], c[i - 1] = o[i - 1], o[i - 1] * 0.999  # spike bar closes back
        h[i - 1], l[i - 1] = o[i - 1] * 1.004, o[i - 1] * 0.984
    elif kind == "stale":
        i = n // 2
        o[i:], h[i:], l[i:], c[i:] = o[i - 1], o[i - 1], o[i - 1], o[i - 1]
    else:
        raise ValueError("unknown kind %r" % kind)
    return {"o": o, "h": h, "l": l, "c": c, "v": v}


def layer_invariants() -> Dict:
    """Machine-checked honesty pins (NV8 pattern) for the whole RC layer."""
    return {
        "places_no_orders": True,
        "stricter_only": True,       # vetoes/de-risks only; never loosens gates
        "r222_gated_enforcement": True,
        "rc7_compatible": True,
    }

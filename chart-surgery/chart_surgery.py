"""Chart surgery: W1->M1 top-down price-action pipeline (repo section 4).

Pure, deterministic, stdlib-only functions over lists[Candle]:
- find_fractals / find_fvg / find_order_blocks: raw ICT/SMC structures
- find_sr_levels / find_liquidity_pools: clustered S/R and liquidity pools
- find_zones: merged Zone objects (FVG + order blocks + demand/supply,
  prob heuristics 0.55..0.75)
- detect_trigger: lowest-timeframe engulfing/pin-bar triggers touching a zone
- run_surgery: orchestrator producing the surgery dict consumed by the
  strategy library and the gate engine
- load_chart_image: contract stub marking screenshots as supporting evidence

Plain imports (`import chart_surgery`) work after `import bootstrap`
(see bootstrap.py), which puts this directory on sys.path.
"""
from __future__ import annotations

from typing import Dict, List, Optional, Sequence, Tuple

from models import Candle, Zone
import market_regime

TF_ORDER = market_regime.TF_ORDER

# Zone kinds that act as demand (long side) / supply (short side) evidence.
DEMAND_KINDS = ("demand", "OB_bull", "FVG_bull")
SUPPLY_KINDS = ("supply", "OB_bear", "FVG_bear")

LIQ_TOL_FRAC = 0.0005      # equal-high/low clustering tolerance (fraction of price)
SR_TOL_FRAC = 0.001        # S/R clustering tolerance (fraction of price)
ZONE_PROB_MIN = 0.55       # keep zone probs inside this band
ZONE_PROB_MAX = 0.75

_BASE_PROB = {
    "FVG_bull": 0.60, "FVG_bear": 0.60,
    "OB_bull": 0.65, "OB_bear": 0.65,
    "demand": 0.70, "supply": 0.70,
}

_TRIGGER_SCAN_TFS = ("M1", "M5", "M15", "H1", "H4")  # lowest first
_ZONE_TFS = ("H4", "H1", "M15")                      # zones: H4/H1 then refined M15
_DEMAND_WINDOW = 10        # bars after a fractal to evidence the follow-through move
_TOUCH_BUFFER_FRAC = 0.05  # fraction of zone height allowed as touch buffer


def ordered_tfs(candles_by_tf: Dict[str, List[Candle]]) -> List[str]:
    """Return the present timeframes in canonical W1->M1 order.

    Unknown timeframe keys are appended alphabetically after the known ones.
    """
    ordered = [tf for tf in TF_ORDER if tf in candles_by_tf]
    ordered += sorted(tf for tf in candles_by_tf if tf not in TF_ORDER)
    return ordered


def lowest_tf(candles_by_tf: Dict[str, List[Candle]]) -> Optional[str]:
    """Return the lowest (most granular) timeframe present, or None."""
    ordered = ordered_tfs(candles_by_tf)
    return ordered[-1] if ordered else None


def find_fractals(candles: List[Candle], left: int = 2, right: int = 2) -> List[Tuple[int, str, float]]:
    """Return pivot points as (index, "high"|"low", price).

    A fractal high needs the pivot high >= the left neighbour highs and
    strictly > the right neighbour highs (mirrored for lows). The asymmetric
    comparison prevents adjacent plateaus from producing duplicates while
    still registering separated equal highs/lows (needed for liquidity pools).
    """
    out: List[Tuple[int, str, float]] = []
    n = len(candles)
    for i in range(left, n - right):
        left_highs = [candles[j].high for j in range(i - left, i)]
        right_highs = [candles[j].high for j in range(i + 1, i + right + 1)]
        left_lows = [candles[j].low for j in range(i - left, i)]
        right_lows = [candles[j].low for j in range(i + 1, i + right + 1)]
        hi, lo = candles[i].high, candles[i].low
        if hi >= max(left_highs) and hi > max(right_highs):
            out.append((i, "high", hi))
        if lo <= min(left_lows) and lo < min(right_lows):
            out.append((i, "low", lo))
    return out


def find_fvg(candles: List[Candle]) -> List[dict]:
    """Detect 3-candle fair value gaps.

    Bullish FVG when candles[i-2].high < candles[i].low: zone top is
    candles[i].low, bottom is candles[i-2].high. Bearish FVG is mirrored
    (top = candles[i-2].low, bottom = candles[i].high). Each dict carries
    {"kind", "top", "bottom", "index"} where index is the third candle.
    """
    out: List[dict] = []
    for i in range(2, len(candles)):
        prev2, cur = candles[i - 2], candles[i]
        if prev2.high < cur.low:
            out.append({"kind": "FVG_bull", "top": cur.low, "bottom": prev2.high, "index": i})
        elif prev2.low > cur.high:
            out.append({"kind": "FVG_bear", "top": prev2.low, "bottom": cur.high, "index": i})
    return out


def find_order_blocks(candles: List[Candle], body_ratio: float = 0.6) -> List[dict]:
    """Detect order blocks: last opposite-colour candle before a displacement move.

    candle i is an OB_bull when candles[i] is bearish and candles[i+1] is
    bullish with body >= body_ratio * range and candles[i+1].close >
    candles[i].high. OB_bear is mirrored. The zone spans the OB candle's
    full range (top = high, bottom = low); dicts carry
    {"kind", "top", "bottom", "index", "displacement_index"}.
    """
    out: List[dict] = []
    for i in range(len(candles) - 1):
        a, b = candles[i], candles[i + 1]
        rng = b.high - b.low
        if rng <= 0:
            continue
        body = abs(b.close - b.open)
        bull_ob = (a.close < a.open and b.close > b.open
                   and body >= body_ratio * rng and b.close > a.high)
        bear_ob = (a.close > a.open and b.close < b.open
                   and body >= body_ratio * rng and b.close < a.low)
        if bull_ob:
            out.append({"kind": "OB_bull", "top": a.high, "bottom": a.low,
                        "index": i, "displacement_index": i + 1})
        elif bear_ob:
            out.append({"kind": "OB_bear", "top": a.high, "bottom": a.low,
                        "index": i, "displacement_index": i + 1})
    return out


def _cluster_levels(points: List[Tuple[float, object]], tolerance_frac: float) -> List[dict]:
    """Cluster (price, payload) points whose distance to the running cluster
    mean is within tolerance_frac * that mean. Returns clusters as dicts with
    keys {"ref", "prices", "payloads"}; input order for equal prices is kept
    (stable sort) so results are deterministic.
    """
    clusters: List[dict] = []
    for price, payload in sorted(points, key=lambda p: p[0]):
        if clusters and abs(price - clusters[-1]["ref"]) <= tolerance_frac * clusters[-1]["ref"]:
            cl = clusters[-1]
            cl["prices"].append(price)
            cl["payloads"].append(payload)
            cl["ref"] = sum(cl["prices"]) / len(cl["prices"])
        else:
            clusters.append({"ref": price, "prices": [price], "payloads": [payload]})
    return clusters


def find_sr_levels(candles: List[Candle], tolerance_frac: float = SR_TOL_FRAC) -> List[dict]:
    """Cluster fractal highs/lows within tolerance_frac into S/R zones.

    Every cluster becomes {"kind": "SR", "top", "bottom", "prob", "touches",
    "note"} with prob = touches/5 clamped to 0.3..0.9. Sorted by prob desc
    then bottom asc for deterministic output.
    """
    fractals = find_fractals(candles)
    points = [(price, (idx, kind)) for (idx, kind, price) in fractals]
    out: List[dict] = []
    for cl in _cluster_levels(points, tolerance_frac):
        prices = cl["prices"]
        touches = len(prices)
        n_highs = sum(1 for (_idx, kind) in cl["payloads"] if kind == "high")
        n_lows = touches - n_highs
        prob = max(0.3, min(0.9, touches / 5.0))
        out.append({"kind": "SR", "top": max(prices), "bottom": min(prices),
                    "prob": prob, "touches": touches,
                    "note": "%d touches (%d fractal highs, %d fractal lows)" % (
                        touches, n_highs, n_lows)})
    out.sort(key=lambda d: (-d["prob"], d["bottom"]))
    return out


def find_liquidity_pools(candles: List[Candle], tolerance_frac: float = LIQ_TOL_FRAC) -> List[dict]:
    """Detect equal highs / equal lows (liquidity pools) from fractals.

    Clusters of >= 2 fractal highs within tolerance become buy-side pools
    (note "buy-side"); >= 2 fractal lows become sell-side pools (note
    "sell-side"). Dicts carry {"kind": "liquidity", "top", "bottom",
    "touches", "note"} sorted by touches desc then bottom asc.
    """
    fractals = find_fractals(candles)
    out: List[dict] = []
    for kind, note in (("high", "buy-side"), ("low", "sell-side")):
        points = [(price, idx) for (idx, k, price) in fractals if k == kind]
        for cl in _cluster_levels(points, tolerance_frac):
            if len(cl["prices"]) < 2:
                continue
            prices = cl["prices"]
            out.append({"kind": "liquidity", "top": max(prices), "bottom": min(prices),
                        "touches": len(prices), "note": note})
    out.sort(key=lambda d: (-d["touches"], d["bottom"]))
    return out


def _direction_class(kind: str) -> str:
    """Map a zone kind to its directional class ("bull" or "bear")."""
    return "bull" if kind in DEMAND_KINDS else "bear"


def find_zones(candles: List[Candle], tf: str) -> List[Zone]:
    """Merge FVG + order blocks + demand/supply evidence into Zone objects.

    - FVG zones: prob 0.60
    - order blocks: prob 0.65
    - demand zone: bullish fractal low whose next <=10 bars close above the
      fractal candle high (prob 0.70); supply mirrored
    Overlapping same-direction zones of different kinds get a +0.05
    confluence bump; all probs stay clamped to 0.55..0.75 and notes describe
    the evidence. Output is sorted prob-desc for deterministic consumption.
    """
    zones: List[Zone] = []
    for d in find_fvg(candles):
        zones.append(Zone(kind=d["kind"], tf=tf, top=d["top"], bottom=d["bottom"],
                          prob=_BASE_PROB[d["kind"]],
                          note="3-candle fair value gap at index %d" % d["index"]))
    for d in find_order_blocks(candles):
        zones.append(Zone(kind=d["kind"], tf=tf, top=d["top"], bottom=d["bottom"],
                          prob=_BASE_PROB[d["kind"]],
                          note="order block before displacement candle at index %d"
                               % d["displacement_index"]))
    n = len(candles)
    for (i, kind, _price) in find_fractals(candles):
        window = range(i + 1, min(i + 1 + _DEMAND_WINDOW, n))
        if kind == "low":
            if any(candles[j].close > candles[i].high for j in window):
                zones.append(Zone(kind="demand", tf=tf, top=candles[i].high,
                                  bottom=candles[i].low, prob=_BASE_PROB["demand"],
                                  note="fractal low at index %d precedes up-move" % i))
        else:
            if any(candles[j].close < candles[i].low for j in window):
                zones.append(Zone(kind="supply", tf=tf, top=candles[i].high,
                                  bottom=candles[i].low, prob=_BASE_PROB["supply"],
                                  note="fractal high at index %d precedes down-move" % i))
    # Confluence bump: overlap with a different-kind zone of the same direction.
    for z in zones:
        cls = _direction_class(z.kind)
        for other in zones:
            if other is z or other.kind == z.kind or _direction_class(other.kind) != cls:
                continue
            if other.bottom <= z.top and z.bottom <= other.top:
                z.prob = min(ZONE_PROB_MAX, z.prob + 0.05)
                z.note = z.note + " +confluence %s" % other.kind
                break
    zones.sort(key=lambda z: (-z.prob, z.bottom, z.kind))
    return zones


def _pick_touching_zone(zones: List[Zone], kinds: Sequence[str], price: float) -> Optional[Zone]:
    """Pick the highest-(prob, height) zone of `kinds` whose range (with a
    small buffer of 5% of its height) contains `price`. First max wins ties.
    """
    best: Optional[Zone] = None
    best_key: Optional[Tuple[float, float]] = None
    for z in zones:
        if z.kind not in kinds:
            continue
        height = z.top - z.bottom
        buffer = _TOUCH_BUFFER_FRAC * height
        if z.bottom - buffer <= price <= z.top + buffer:
            key = (z.prob, height)
            if best is None or key > best_key:
                best, best_key = z, key
    return best


def detect_trigger(candles: List[Candle], zones: List[Zone]) -> Optional[dict]:
    """Detect a zone-touching candlestick trigger on `candles` (lowest tf).

    Bullish trigger: bullish engulfing (prev bearish, current bullish,
    current close > prev open, current open < prev close) or bullish pin bar
    (lower wick >= 2x body, close in top third of the range) whose LOW
    touches a demand-type zone. Bearish triggers mirrored via the candle
    HIGH touching a supply-type zone. Candles are scanned newest-first.
    Returns {"type", "tf" (zone tf), "price" (close), "direction",
    "confirmed": True, "zone_kind", "zone_top", "zone_bottom"} or None.
    """
    n = len(candles)
    for i in range(n - 1, 0, -1):
        prev, cur = candles[i - 1], candles[i]
        body = abs(cur.close - cur.open)
        rng = cur.high - cur.low
        bull_engulf = (prev.close < prev.open and cur.close > cur.open
                       and cur.close > prev.open and cur.open < prev.close)
        bear_engulf = (prev.close > prev.open and cur.close < cur.open
                       and cur.close < prev.open and cur.open > prev.close)
        lower_wick = min(cur.open, cur.close) - cur.low
        upper_wick = cur.high - max(cur.open, cur.close)
        bull_pin = (lower_wick > 0.0 and lower_wick >= 2.0 * body
                    and (rng <= 0.0 or cur.close >= cur.low + (2.0 / 3.0) * rng))
        bear_pin = (upper_wick > 0.0 and upper_wick >= 2.0 * body
                    and (rng <= 0.0 or cur.close <= cur.low + (1.0 / 3.0) * rng))
        if bull_engulf or bull_pin:
            z = _pick_touching_zone(zones, DEMAND_KINDS, cur.low)
            if z is not None:
                return {"type": "engulfing_bull" if bull_engulf else "pin_bull",
                        "tf": z.tf, "price": cur.close, "direction": "long",
                        "confirmed": True, "zone_kind": z.kind,
                        "zone_top": z.top, "zone_bottom": z.bottom}
        if bear_engulf or bear_pin:
            z = _pick_touching_zone(zones, SUPPLY_KINDS, cur.high)
            if z is not None:
                return {"type": "engulfing_bear" if bear_engulf else "pin_bear",
                        "tf": z.tf, "price": cur.close, "direction": "short",
                        "confirmed": True, "zone_kind": z.kind,
                        "zone_top": z.top, "zone_bottom": z.bottom}
    return None


def run_surgery(candles_by_tf: Dict[str, List[Candle]], symbol: str,
                context: Optional[dict] = None) -> dict:
    """Run the full top-down pipeline and return the surgery dict.

    Keys: "symbol", "bias" (tf -> trend), "direction_hint" ("long" when W1
    and D1 are up, "short" when both down, else None), "zones"
    (Zone.to_dict() list from H4/H1 then refined M15), "displacement"
    (max body/range ratio on M15/M5 with "present" = ratio >= 0.6),
    "trigger" (detect_trigger result or None, plus "pattern_tf" naming the
    timeframe where the candlestick pattern printed), "invalidation"
    (triggering zone boundary +/- 0.2*ATR(M5), None without a trigger) and
    "notes". Deterministic; optional `context` is echoed into notes only.
    """
    bias = market_regime.bias_map(candles_by_tf)
    w1, d1 = bias.get("W1"), bias.get("D1")
    if w1 == "up" and d1 == "up":
        direction_hint = "long"
    elif w1 == "down" and d1 == "down":
        direction_hint = "short"
    else:
        direction_hint = None

    nonempty = {tf: cs for tf, cs in candles_by_tf.items() if cs}
    present = ordered_tfs(candles_by_tf)

    zone_tfs = [tf for tf in _ZONE_TFS if tf in nonempty]
    if not zone_tfs:
        zone_tfs = [tf for tf in present if tf in nonempty]
    zones_by_tf = {tf: find_zones(nonempty[tf], tf) for tf in zone_tfs}
    zones_all: List[Zone] = [z for tf in zone_tfs for z in zones_by_tf[tf]]

    # Trigger scan: lowest timeframe first; each scan sees that tf's zones
    # plus the H4/H1 zones (top-down: LTF trigger at HTF zone).
    htf_zones = zones_by_tf.get("H4", []) + zones_by_tf.get("H1", [])
    trigger: Optional[dict] = None
    for tf in [tf for tf in _TRIGGER_SCAN_TFS if tf in nonempty]:
        cand_zones = zones_by_tf.get(tf, []) + htf_zones
        seen_ids = set()
        unique_zones = []
        for z in cand_zones:
            if id(z) not in seen_ids:
                seen_ids.add(id(z))
                unique_zones.append(z)
        trigger = detect_trigger(nonempty[tf], unique_zones)
        if trigger is not None:
            trigger["pattern_tf"] = tf
            break

    disp_tfs = [tf for tf in ("M15", "M5") if tf in nonempty]
    if not disp_tfs and present:
        disp_tfs = [present[-1]]
    ratio, disp_tf = 0.0, (disp_tfs[0] if disp_tfs else None)
    for tf in disp_tfs:
        r = max((abs(c.close - c.open) / (c.high - c.low)
                 for c in nonempty[tf] if c.high > c.low), default=0.0)
        if r > ratio:
            ratio, disp_tf = r, tf
    displacement = {"ratio": ratio, "present": ratio >= 0.6, "tf": disp_tf}

    invalidation: Optional[float] = None
    if trigger is not None:
        if "M5" in nonempty:
            atr_ref = market_regime.atr(nonempty["M5"], 14)
        elif present:
            atr_ref = market_regime.atr(nonempty[present[-1]], 14)
        else:
            atr_ref = 0.0
        if trigger["direction"] == "long":
            invalidation = trigger["zone_bottom"] - 0.2 * atr_ref
        else:
            invalidation = trigger["zone_top"] + 0.2 * atr_ref

    notes = [
        "bias: %s" % bias,
        "direction_hint: %s" % direction_hint,
        "zones: %d across %s" % (len(zones_all), zone_tfs),
        "displacement: ratio %.3f on %s (present=%s)" % (
            ratio, disp_tf, displacement["present"]),
        "trigger: %s" % (trigger["type"] if trigger else "none"),
        "visual chart-image review via load_chart_image is SUPPORTING evidence "
        "only; never the sole reason for an entry",
    ]
    if context:
        notes.append("context keys: " + ", ".join(sorted(context.keys())))

    return {
        "symbol": symbol,
        "bias": bias,
        "direction_hint": direction_hint,
        "zones": [z.to_dict() for z in zones_all],
        "displacement": displacement,
        "trigger": trigger,
        "invalidation": invalidation,
        "notes": notes,
    }


def load_chart_image(path: str) -> dict:
    """Contract stub for optional visual review of chart screenshots.

    Pure function (no filesystem access): marks the image at `path` as
    SUPPORTING evidence only. The multimodal review itself happens
    agent-side outside this module and must never be the sole reason for
    an entry.
    """
    return {
        "path": path,
        "status": "supporting-evidence-only",
        "note": "multimodal review of free chart-site screenshots is "
                "supporting evidence, never the sole reason",
    }

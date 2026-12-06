"""Strategy library: independent price-action strategy votes and consensus.

Four independent strategies (PA core with ICT/SMC evidence) each evaluate
the chart-surgery output, the per-timeframe candles and the market regime,
and emit one StrategyVote each (direction None = no opinion). Consensus
helpers aggregate votes and synthesize_candidate assembles the candidate
dict consumed by the gate engine. Stdlib only, deterministic.

Plain imports (`import strategies`) work after `import bootstrap`
(see bootstrap.py), which puts this directory on sys.path.
"""
from __future__ import annotations

from typing import Dict, List, Optional

from models import Candle, Costs, StrategyVote
import market_regime
import chart_surgery
from chart_surgery import DEMAND_KINDS, SUPPLY_KINDS, LIQ_TOL_FRAC, lowest_tf

RETEST_ATR_MULT = 0.3          # zone-retest proximity buffer (x ATR)
BREAK_RETEST_ATR_MULT = 0.2    # break-retest retest tolerance (x ATR)
PULLBACK_ATR_MULT = 0.5        # trend-pullback ema20 proximity (x ATR)
BREAK_CONFIDENCE = 0.6
SWEEP_BASE_CONFIDENCE = 0.55
SWEEP_DISPLACEMENT_BONUS = 0.2


def _no_opinion(name: str, reason: str) -> StrategyVote:
    """Build a neutral StrategyVote with no direction and zero confidence."""
    return StrategyVote(strategy=name, direction=None, confidence=0.0, reasons=[reason])


def _zone_dicts(surgery: dict) -> List[dict]:
    """Normalize surgery["zones"] entries (Zone objects or dicts) to dicts."""
    out: List[dict] = []
    for z in surgery.get("zones", []) or []:
        out.append(z.to_dict() if hasattr(z, "to_dict") else dict(z))
    return out


class Strategy:
    """Base strategy: a named, independent voter over surgery output."""

    name = "base"

    def evaluate(self, surgery: dict, candles_by_tf: Dict[str, List[Candle]],
                 regime: dict) -> StrategyVote:
        """Return a no-opinion vote; concrete strategies override this."""
        return _no_opinion(self.name, "base strategy has no opinion")


class ZoneRetestStrategy(Strategy):
    """Vote with the surgery direction_hint when the lowest-TF close is
    inside/near (within 0.3*ATR) an unmitigated demand (long) or supply
    (short) zone. Zones listed by chart surgery are treated as unmitigated;
    confidence equals the zone probability."""

    name = "zone-retest"

    def evaluate(self, surgery: dict, candles_by_tf: Dict[str, List[Candle]],
                 regime: dict) -> StrategyVote:
        """Vote in the direction_hint direction on a zone retest, else abstain."""
        hint = surgery.get("direction_hint")
        if hint not in ("long", "short"):
            return _no_opinion(self.name, "no direction_hint from surgery")
        tf = lowest_tf(candles_by_tf)
        candles = candles_by_tf.get(tf, []) if tf else []
        if len(candles) < 2:
            return _no_opinion(self.name, "insufficient lowest-TF candles")
        price = candles[-1].close
        atr_val = market_regime.atr(candles, 14)
        buffer = RETEST_ATR_MULT * atr_val
        kinds = DEMAND_KINDS if hint == "long" else SUPPLY_KINDS
        best: Optional[dict] = None
        best_prob = 0.0
        for zd in _zone_dicts(surgery):
            if zd.get("kind") not in kinds:
                continue
            top, bottom = float(zd["top"]), float(zd["bottom"])
            if bottom - buffer <= price <= top + buffer:
                prob = float(zd.get("prob", 0.6))
                if best is None or prob > best_prob:
                    best, best_prob = zd, prob
        if best is None:
            return _no_opinion(
                self.name,
                "no unmitigated %s-side zone within %.4f of price %s" % (hint, buffer, price))
        ztf = best.get("tf", tf)
        reasons = [
            "price %s retests %s zone on %s (top %s, bottom %s) within %s*ATR" % (
                price, best.get("kind"), ztf, best.get("top"), best.get("bottom"),
                RETEST_ATR_MULT),
            "zone prob %s used as vote confidence" % best_prob,
            "aligned with surgery direction_hint %s" % hint,
        ]
        return StrategyVote(strategy=self.name, direction=hint, confidence=best_prob,
                            reasons=reasons)


class BreakRetestStrategy(Strategy):
    """Detect a recent structural break on the lowest timeframe: a close
    beyond the most recent fractal high/low followed by a later close back
    within 0.2*ATR of that level. Vote in the break direction, confidence
    0.6."""

    name = "break-retest"

    def evaluate(self, surgery: dict, candles_by_tf: Dict[str, List[Candle]],
                 regime: dict) -> StrategyVote:
        """Vote long on a fractal-high break+retest, short on the mirror, else abstain."""
        tf = lowest_tf(candles_by_tf)
        candles = candles_by_tf.get(tf, []) if tf else []
        if len(candles) < 6:
            return _no_opinion(self.name, "insufficient candles for break-retest")
        atr_val = market_regime.atr(candles, 14)
        tol = BREAK_RETEST_ATR_MULT * atr_val
        fractals = chart_surgery.find_fractals(candles, 2, 2)
        for idx, kind, level in reversed(fractals):
            if kind == "high":
                brk = next((j for j in range(idx + 1, len(candles))
                            if candles[j].close > level), None)
                if brk is None:
                    continue
                retest = next((k for k in range(brk + 1, len(candles))
                               if abs(candles[k].close - level) <= tol), None)
                if retest is None:
                    continue
                return StrategyVote(strategy=self.name, direction="long",
                                    confidence=BREAK_CONFIDENCE,
                                    reasons=[
                                        "close %s broke above fractal high %s (bar %d) at bar %d"
                                        % (candles[brk].close, level, idx, brk),
                                        "retest close %s within %s*ATR of %s at bar %d"
                                        % (candles[retest].close, BREAK_RETEST_ATR_MULT,
                                           level, retest),
                                    ])
            brk = next((j for j in range(idx + 1, len(candles))
                        if candles[j].close < level), None)
            if brk is None:
                continue
            retest = next((k for k in range(brk + 1, len(candles))
                           if abs(candles[k].close - level) <= tol), None)
            if retest is None:
                continue
            return StrategyVote(strategy=self.name, direction="short",
                                confidence=BREAK_CONFIDENCE,
                                reasons=[
                                    "close %s broke below fractal low %s (bar %d) at bar %d"
                                    % (candles[brk].close, level, idx, brk),
                                    "retest close %s within %s*ATR of %s at bar %d"
                                    % (candles[retest].close, BREAK_RETEST_ATR_MULT,
                                       level, retest),
                                ])
        return _no_opinion(self.name, "no recent structural break-and-retest")


class LiquiditySweepStrategy(Strategy):
    """Reversal votes on liquidity sweeps: a candle whose high exceeds an
    equal-highs (buy-side) pool top but closes back at/below it within
    tolerance -> short; mirrored for sell-side pools -> long. Confidence
    0.55, plus 0.2 when chart surgery reports displacement."""

    name = "liquidity-sweep"

    def evaluate(self, surgery: dict, candles_by_tf: Dict[str, List[Candle]],
                 regime: dict) -> StrategyVote:
        """Vote against the swept side of a liquidity pool, else abstain."""
        tf = lowest_tf(candles_by_tf)
        candles = candles_by_tf.get(tf, []) if tf else []
        if len(candles) < 5:
            return _no_opinion(self.name, "insufficient candles for liquidity-sweep")
        pools = chart_surgery.find_liquidity_pools(candles, LIQ_TOL_FRAC)
        events: List[tuple] = []  # (candle index, vote direction, pool dict)
        for pool in pools:
            if pool["note"] == "buy-side":
                level = pool["top"]
                tol = LIQ_TOL_FRAC * level
                for j, c in enumerate(candles):
                    if c.high > level and c.close <= level + tol:
                        events.append((j, "short", pool))
            else:
                level = pool["bottom"]
                tol = LIQ_TOL_FRAC * level
                for j, c in enumerate(candles):
                    if c.low < level and c.close >= level - tol:
                        events.append((j, "long", pool))
        if not events:
            return _no_opinion(self.name, "no liquidity sweep detected")
        # Most recent sweep wins; on an exact index tie the long event wins
        # (deterministic tie-break).
        events.sort(key=lambda e: (e[0], e[1] != "long"))
        idx, direction, pool = events[-1]
        disp_present = bool((surgery.get("displacement") or {}).get("present", False))
        confidence = min(1.0, SWEEP_BASE_CONFIDENCE
                         + (SWEEP_DISPLACEMENT_BONUS if disp_present else 0.0))
        side = "buy-side" if direction == "short" else "sell-side"
        reasons = [
            "%s liquidity pool %s..%s (%d touches) swept at bar %d" % (
                side, pool["bottom"], pool["top"], pool["touches"], idx),
            "sweep close rejected back through the level -> reversal vote %s" % direction,
            "confidence %s (displacement present=%s)" % (confidence, disp_present),
        ]
        return StrategyVote(strategy=self.name, direction=direction,
                            confidence=confidence, reasons=reasons)


class TrendPullbackStrategy(Strategy):
    """Trend-continuation votes: when the regime trend is up and the lowest-TF
    close pulls back to within 0.5*ATR of ema20 -> long (mirrored short).
    Confidence equals the regime strength."""

    name = "trend-pullback"

    def evaluate(self, surgery: dict, candles_by_tf: Dict[str, List[Candle]],
                 regime: dict) -> StrategyVote:
        """Vote in the regime trend direction on an ema20 pullback, else abstain."""
        trend = regime.get("trend")
        if trend not in ("up", "down"):
            return _no_opinion(self.name, "regime is not directional")
        tf = lowest_tf(candles_by_tf)
        candles = candles_by_tf.get(tf, []) if tf else []
        if not candles:
            return _no_opinion(self.name, "no lowest-TF candles")
        atr_val = float(regime.get("atr", 0.0) or 0.0)
        ema20 = float(regime.get("ema20", 0.0) or 0.0)
        if atr_val <= 0.0:
            return _no_opinion(self.name, "regime ATR not positive")
        close = candles[-1].close
        if abs(close - ema20) > PULLBACK_ATR_MULT * atr_val:
            return _no_opinion(
                self.name,
                "close %s not within %s*ATR of ema20 %s" % (close, PULLBACK_ATR_MULT, ema20))
        direction = "long" if trend == "up" else "short"
        strength = max(0.0, min(1.0, float(regime.get("strength", 0.0) or 0.0)))
        reasons = [
            "regime trend %s (strength %s)" % (trend, strength),
            "close %s pulled back to within %s*ATR of ema20 %s" % (
                close, PULLBACK_ATR_MULT, ema20),
        ]
        return StrategyVote(strategy=self.name, direction=direction,
                            confidence=strength, reasons=reasons)


def evaluate_all(surgery: dict, candles_by_tf: Dict[str, List[Candle]], regime: dict,
                 strategies: Optional[List[Strategy]] = None) -> List[StrategyVote]:
    """Run the default independent strategy set (or a custom list) and
    return one StrategyVote per strategy, in the given order.

    Default set = the four PA strategies + one voter per PROMOTED registry
    rule (R6.2: gate-engine G9 consensus is wired to the promoted set only;
    candidate/retired rules never vote)."""
    if strategies is None:
        strategies = [ZoneRetestStrategy(), BreakRetestStrategy(),
                      LiquiditySweepStrategy(), TrendPullbackStrategy()]
        try:
            import validated
            strategies = strategies + validated.default_validated_strategies()
        except Exception as exc:  # noqa: BLE001 - degraded, not fatal
            import sys
            print("validated strategies unavailable: %s" % exc, file=sys.stderr)
    return [s.evaluate(surgery, candles_by_tf, regime) for s in strategies]


def consensus_count(votes: List[StrategyVote], direction: str) -> int:
    """Count votes whose direction equals `direction`, counted once per
    strategy name (strategies are independent; duplicate names dedupe)."""
    return len({v.strategy for v in votes if v.direction == direction})


def agree_directions(votes: List[StrategyVote]) -> Dict[str, List[str]]:
    """Map direction -> list of strategy names agreeing, in vote order with
    duplicate names deduped; "long" is listed before "short" when both exist."""
    grouped: Dict[str, List[str]] = {}
    for v in votes:
        if v.direction in ("long", "short"):
            names = grouped.setdefault(v.direction, [])
            if v.strategy not in names:
                names.append(v.strategy)
    return {d: grouped[d] for d in ("long", "short") if d in grouped}


def synthesize_candidate(symbol: str, surgery: dict, votes: List[StrategyVote],
                         entry: float, stop: float, target: float, hit_prob: float,
                         costs: Optional[Costs] = None) -> dict:
    """Assemble the candidate dict consumed by the gate engine.

    Fields: symbol, direction (majority of votes, falling back to the
    surgery direction_hint on ties), entry, stop, target, hit_prob,
    rr = |target-entry| / |entry-stop| (0.0 when stop == entry), zone_tf
    (highest-prob zone's tf, falling back to the trigger tf), trigger_tf,
    confluence_evidence (zone notes), strategy_votes (dicts), bias_by_tf,
    external: False, source: None, costs (breakdown when provided).
    """
    counts = {"long": 0, "short": 0}
    seen = {"long": set(), "short": set()}
    for v in votes:
        if v.direction in counts and v.strategy not in seen[v.direction]:
            seen[v.direction].add(v.strategy)
            counts[v.direction] += 1
    if counts["long"] > counts["short"]:
        direction = "long"
    elif counts["short"] > counts["long"]:
        direction = "short"
    else:
        direction = surgery.get("direction_hint")

    zones = _zone_dicts(surgery)
    best_zone: Optional[dict] = None
    for z in zones:
        if best_zone is None or float(z.get("prob", 0.0)) > float(best_zone.get("prob", 0.0)):
            best_zone = z
    trigger = surgery.get("trigger")
    zone_tf = best_zone.get("tf") if best_zone else None
    if zone_tf is None and trigger:
        zone_tf = trigger.get("tf")
    trigger_tf = trigger.get("tf") if trigger else None
    confluence_evidence = [
        z.get("note") or ("%s@%s" % (z.get("kind"), z.get("tf")))
        for z in zones
    ][:10]
    denom = abs(float(entry) - float(stop))
    rr = abs(float(target) - float(entry)) / denom if denom > 1e-12 else 0.0
    costs_out = None
    if costs is not None:
        costs_out = costs.breakdown() if hasattr(costs, "breakdown") else dict(costs)
    return {
        "symbol": symbol,
        "direction": direction,
        "entry": float(entry),
        "stop": float(stop),
        "target": float(target),
        "hit_prob": float(hit_prob),
        "rr": rr,
        "zone_tf": zone_tf,
        "trigger_tf": trigger_tf,
        "confluence_evidence": confluence_evidence,
        "strategy_votes": [
            {"strategy": v.strategy, "direction": v.direction,
             "confidence": v.confidence, "reasons": list(v.reasons)}
            for v in votes
        ],
        "bias_by_tf": dict(surgery.get("bias", {}) or {}),
        "external": False,
        "source": None,
        "costs": costs_out,
    }

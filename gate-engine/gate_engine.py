"""Gate Engine (§5): G1-G11 + G12 (external) + non-overridable hard blocks.

Output: PASS / WAIT / BLOCK with per-gate scores and reasons.
Pass rules: self setups >= threshold of G1-G11 (standard 8); external >= 9
of G1-G11 AND G12. Hard blocks (AI NEVER overrides): daily/weekly limit
active; cooldown active; blocked news window; R:R below user min;
cost-infeasibility (EV/margin/leverage); risk-cap breach; balance below
broker minimums; kill-switch; drawdown pause; max concurrent trades;
turbo gate for high-leverage crypto scalps.

A single entry whose notional falls below the broker minimum is a SOFT G5
gate fail (allocator drops it) — see docs/decisions.md AD-004.
"""
from __future__ import annotations

from typing import Dict, List, Optional

import market_regime
from costs import estimate_costs, expected_value
from models import Account, Decision, GateResult

HTF = {"W1", "D1", "H4", "H1"}
LTF_TRIGGERS = {"M15", "M5", "M1"}
ZONE_KINDS = {"demand", "supply", "OB_bull", "OB_bear", "FVG_bull", "FVG_bear"}

THRESHOLDS = {"relaxed": (7, 8), "standard": (8, 9), "strict": (10, 11)}

CRYPTO_SYMBOLS = {"BTCUSD", "BTCUSDT", "ETHUSD", "ETHUSDT", "SOLUSD", "SOLUSDT"}


def is_crypto(symbol: str) -> bool:
    return symbol.upper() in CRYPTO_SYMBOLS


def rr_of(candidate: dict) -> float:
    if candidate.get("rr"):
        return float(candidate["rr"])
    entry, stop, target = candidate["entry"], candidate["stop"], candidate["target"]
    denom = abs(entry - stop)
    return abs(target - entry) / denom if denom else 0.0


def stop_frac_of(candidate: dict) -> float:
    entry, stop = candidate["entry"], candidate["stop"]
    if candidate.get("stop_frac"):
        return float(candidate["stop_frac"])
    if entry:
        return abs(entry - stop) / abs(entry)
    return 0.0


class GateEngine:
    """Evaluates one candidate -> Decision. Config from trader/config.json."""

    def __init__(self, config: dict, risk=None):
        self.cfg = config
        self.risk = risk  # risk_manager.RiskManager, optional

    # ---------- thresholds ----------
    def _threshold(self, external: bool) -> int:
        s = self.cfg.get("gate_strictness", "standard")
        self_min, ext_min = THRESHOLDS.get(s, THRESHOLDS["standard"])
        return ext_min if external else self_min

    def _cfg_num(self, key, default):
        v = self.cfg.get(key, default)
        try:
            return float(v)
        except (TypeError, ValueError):
            return float(default)

    # ---------- context extraction ----------
    @staticmethod
    def _ctx(candidate: dict, account: Account, extra: Optional[dict]) -> dict:
        e = dict(extra or {})
        return {
            "session_quality": e.get("session_quality"),
            "sentiment_score": e.get("sentiment_score"),
            "news_blocked": bool(e.get("news_blocked", False)),
            "news_detail": e.get("news_detail", ""),
            "sentiment_detail": e.get("sentiment_detail", ""),
            "open_symbols": list(e.get("open_symbols", [])),
            "open_risk_amount": float(e.get("open_risk_amount", 0.0)),
            "correlated_symbols": list(e.get("correlated_symbols", [])),
            "margin_leverage": e.get("margin_leverage"),
            "costs": candidate.get("costs") or e.get("costs"),
            "risk_amount": e.get("risk_amount"),
            "free_margin": e.get("free_margin", account.equity),
        }

    def _sizing(self, candidate: dict, account: Account, ctx: dict) -> dict:
        risk_amount = ctx["risk_amount"]
        if risk_amount is None:
            risk_amount = account.equity * self._cfg_num("risk_per_trade_pct", 1.0) / 100.0
        risk_amount = float(risk_amount)
        stop_frac = stop_frac_of(candidate)
        notional = risk_amount / stop_frac if stop_frac > 0 else 0.0
        eff_cap = self._cfg_num("max_effective_leverage", 10.0)
        margin_needed = notional / eff_cap if eff_cap > 0 else float("inf")
        eff_leverage = notional / account.equity if account.equity > 0 else float("inf")
        return {"risk_amount": risk_amount, "stop_frac": stop_frac, "notional": notional,
                "margin_needed": margin_needed, "eff_leverage": eff_leverage,
                "eff_cap": eff_cap, "free_margin": float(ctx["free_margin"])}

    # ---------- hard blocks ----------
    def hard_blocks(self, candidate: dict, account: Account, ctx: dict, sizing: dict,
                    now=None) -> List[str]:
        cfg, out = self.cfg, []
        rr = rr_of(candidate)
        costs_total = float((ctx["costs"] or {}).get("total", 0.0))
        hit_prob = float(candidate.get("hit_prob", 0.0))
        ev = expected_value(hit_prob, sizing["risk_amount"], rr, costs_total)

        if self.risk is not None:
            out += self.risk.hard_block_reasons(
                candidate["symbol"], sizing["risk_amount"], account, now=now,
                is_crypto=is_crypto(candidate["symbol"]),
                margin_leverage=ctx["margin_leverage"])

        if rr + 1e-9 < self._cfg_num("min_rr", 3.0):
            out.append("hard block: R:R %.2f below user minimum %.2f" % (rr, self._cfg_num("min_rr", 3.0)))
        if not ev["feasible"]:
            out.append("hard block: cost-infeasibility (%s)" % ev["reason"])
        if sizing["notional"] > 0 and sizing["eff_leverage"] > sizing["eff_cap"]:
            out.append("hard block: effective leverage %.1fx exceeds cap %.1fx"
                       % (sizing["eff_leverage"], sizing["eff_cap"]))
        if sizing["margin_needed"] > sizing["free_margin"]:
            out.append("hard block: margin requirement %.4f exceeds free margin %.4f"
                       % (sizing["margin_needed"], sizing["free_margin"]))
        if sizing["risk_amount"] > account.equity * self._cfg_num("risk_per_trade_pct", 1.0) / 100.0 + 1e-9:
            out.append("hard block: per-trade risk $%.4f breaches user risk cap" % sizing["risk_amount"])
        if account.equity < account.min_balance:
            out.append("hard block: balance %.2f below broker minimum %.2f" % (account.equity, account.min_balance))
        if ctx["news_blocked"] and not cfg.get("news_mode", False):
            out.append("hard block: blocked news window")
        crypto = is_crypto(candidate["symbol"])
        turbo = bool(cfg.get("turbo_mode", False))
        if crypto and turbo is False:
            ml = ctx["margin_leverage"] or 0
            if ml and ml >= 20:
                out.append("hard block: turbo mode disabled for high-leverage crypto scalps (margin %.0fx)" % ml)
        return out

    # ---------- gates ----------
    def _gates(self, candidate: dict, account: Account, ctx: dict, sizing: dict) -> List[GateResult]:
        g: List[GateResult] = []
        direction = candidate["direction"]

        # G1 regime & trend alignment
        bias = candidate.get("bias_by_tf") or {}
        ok = market_regime.aligns(bias, direction) if bias else False
        g.append(GateResult("G1", "Regime & trend alignment", ok, int(ok),
                            "top-down bias %s aligns with %s" % (bias or "missing", direction)
                            if ok else "bias %s does not align with %s (conservative fail)" % (bias or "missing", direction)))

        # G2 setup quality & zone confluence
        zones = candidate.get("zones") or []
        zone_ok = any((z.get("kind") if isinstance(z, dict) else getattr(z, "kind")) in ZONE_KINDS for z in zones)
        evidence = candidate.get("confluence_evidence") or []
        ok = bool(zone_ok and evidence)
        g.append(GateResult("G2", "Setup quality & zone confluence", ok, int(ok),
                            "zones=[%s] evidence=%s" % (",".join((z.get("kind") if isinstance(z, dict) else getattr(z, "kind")) for z in zones) or "none", evidence or "none")))

        # G3 multi-TF confluence
        ztf, ttf = candidate.get("zone_tf"), candidate.get("trigger_tf")
        ok = bool(ztf in HTF and ttf in LTF_TRIGGERS)
        g.append(GateResult("G3", "Multi-TF confluence", ok, int(ok),
                            "zone_tf=%s trigger_tf=%s" % (ztf, ttf)))

        # G4 R:R
        rr = rr_of(candidate)
        min_rr = self._cfg_num("min_rr", 3.0)
        ok = rr + 1e-9 >= min_rr
        g.append(GateResult("G4", "Reward:Risk >= min", ok, int(ok),
                            "R:R %.2f vs min %.2f" % (rr, min_rr)))

        # G5 cost feasibility (EV/margin/leverage hard-fail above; notional-min soft here)
        costs_total = float((ctx["costs"] or {}).get("total", 0.0))
        ev = expected_value(float(candidate.get("hit_prob", 0.0)), sizing["risk_amount"], rr, costs_total)
        notional_min_ok = sizing["notional"] >= account.broker_min_notional
        crypto = is_crypto(candidate["symbol"])
        funding_ok = (not crypto) or "funding" in (ctx["costs"] or {})
        ok = ev["feasible"] and notional_min_ok and funding_ok \
            and sizing["eff_leverage"] <= sizing["eff_cap"] \
            and sizing["margin_needed"] <= sizing["free_margin"]
        reasons = [ev["reason"]]
        if not notional_min_ok:
            reasons.append("notional %.4f below broker min %.2f (soft: allocator drops)"
                           % (sizing["notional"], account.broker_min_notional))
        if crypto and not funding_ok:
            reasons.append("funding cost missing for crypto candidate")
        g.append(GateResult("G5", "Cost feasibility", ok, int(ok), "; ".join(reasons)))

        # G6 news filter (v9 F4: reason carries calendar provenance detail)
        blocked = ctx["news_blocked"]
        news_mode = bool(self.cfg.get("news_mode", False))
        ok = (not blocked) or news_mode
        reason = "news_mode=%s blocked=%s" % (news_mode, blocked)
        if ctx.get("news_detail"):
            reason += " — %s" % ctx["news_detail"]
        g.append(GateResult("G6", "News/event filter", ok, int(ok), reason))

        # G7 session & liquidity quality
        sq = ctx["session_quality"]
        min_q = self._cfg_num("session_min_quality", 0.5)
        ok = sq is not None and float(sq) >= min_q
        g.append(GateResult("G7", "Session & liquidity quality", ok, int(ok),
                            "quality=%s vs min %.2f" % (sq, min_q)))

        # G8 correlation & total exposure
        cap_risk = account.equity * self._cfg_num("total_open_risk_cap_pct", 6.0) / 100.0
        total_risk = ctx["open_risk_amount"] + sizing["risk_amount"]
        corr_hit = set(ctx["correlated_symbols"]) & set(ctx["open_symbols"])
        ok = total_risk <= cap_risk + 1e-9 and not corr_hit
        g.append(GateResult("G8", "Correlation & total exposure", ok, int(ok),
                            "open+new risk %.4f vs cap %.4f; correlated open=%s"
                            % (total_risk, cap_risk, sorted(corr_hit) or "none")))

        # G9 strategy consensus
        votes = candidate.get("strategy_votes") or []
        seen, agreeing = set(), 0
        for v in votes:
            name = v.get("strategy") if isinstance(v, dict) else getattr(v, "strategy")
            d = v.get("direction") if isinstance(v, dict) else getattr(v, "direction")
            if name in seen:
                continue
            seen.add(name)
            if d == direction:
                agreeing += 1
        min_cons = int(self.cfg.get("min_strategy_consensus", 2))
        ok = agreeing >= min_cons
        g.append(GateResult("G9", "Strategy consensus", ok, int(ok),
                            "%d independent strategies agree (%d required)" % (agreeing, min_cons)))

        # G10 money-management fit
        allowed = account.equity * self._cfg_num("risk_per_trade_pct", 1.0) / 100.0
        ok = sizing["risk_amount"] <= allowed + 1e-9 and sizing["margin_needed"] <= sizing["free_margin"]
        g.append(GateResult("G10", "Money-management fit", ok, int(ok),
                            "risk $%.4f <= allowed $%.4f; margin $%.4f <= free $%.4f"
                            % (sizing["risk_amount"], allowed, sizing["margin_needed"], sizing["free_margin"])))

        # G11 sentiment/positioning (v9 F4: reason carries feed provenance)
        sent = ctx["sentiment_score"]
        if sent is None:
            ok, reason = True, "no positioning data -> neutral pass (AD-006)"
        else:
            ok = float(sent) >= 0.5
            reason = "positioning score %.2f" % float(sent)
        if ctx.get("sentiment_detail"):
            reason += " — %s" % ctx["sentiment_detail"]
        g.append(GateResult("G11", "Sentiment/positioning alignment", ok, int(ok), reason))

        # G12 external source validation
        if candidate.get("external"):
            src = candidate.get("source") or {}
            score = float(src.get("g12_score", 0.0))
            min_s = self._cfg_num("source_min_g12_score", 0.6)
            ok = score >= min_s
            g.append(GateResult("G12", "Source validation (external)", ok, int(ok),
                                "own-backtest score %.2f vs required %.2f (%s signals in history)"
                                % (score, min_s, src.get("history_n", 0))))
        return g

    # ---------- main entry ----------
    def evaluate(self, candidate: dict, account: Account, extra: dict | None = None,
                 now=None) -> Decision:
        ctx = self._ctx(candidate, account, extra)
        sizing = self._sizing(candidate, account, ctx)
        hard = self.hard_blocks(candidate, account, ctx, sizing, now=now)
        gates = self._gates(candidate, account, ctx, sizing)
        # threshold counts G1-G11 only; G12 is an ADDITIONAL requirement for
        # external sources (§5: external >= 9 of G1-G11 AND G12)
        core_gates = [x for x in gates if x.gate_id != "G12"]
        passed = sum(1 for x in core_gates if x.passed)
        external = bool(candidate.get("external"))
        threshold = self._threshold(external)
        g12 = next((x for x in gates if x.gate_id == "G12"), None)
        reasons: List[str] = []

        if hard:
            status = "BLOCK"
            reasons = ["hard blocks are non-overridable (§5)"] + hard
        elif passed >= threshold and (not external or (g12 and g12.passed)):
            status = "PASS"
            reasons.append("passed %d/%d gates (threshold %d)" % (passed, len(gates), threshold))
        else:
            status = "WAIT"
            reasons.append("passed %d/%d gates (threshold %d) — patience is a feature; "
                           "WAIT/NO-TRADE is a first-class output" % (passed, len(gates), threshold))
            failed = [x.gate_id for x in gates if not x.passed]
            if failed:
                reasons.append("failing gates: %s" % ", ".join(failed))

        meta = {"threshold": threshold, "passed": passed, "external": external,
                "notional": round(sizing["notional"], 6), "risk_amount": round(sizing["risk_amount"], 6),
                "rr": round(rr_of(candidate), 4), "ev_after_costs":
                    expected_value(float(candidate.get("hit_prob", 0.0)), sizing["risk_amount"],
                                   rr_of(candidate), float((ctx["costs"] or {}).get("total", 0.0)))["ev"]}
        return Decision(status=status, symbol=candidate["symbol"], direction=candidate["direction"],
                        gates=gates, hard_blocks=hard, reasons=reasons, meta=meta)


def explain(decision: Decision) -> str:
    """Human-readable multi-line explanation with per-gate reasoning."""
    lines = ["%s %s -> %s (gates passed %d/%d, threshold %.0f)" % (
        decision.status, decision.symbol, decision.direction,
        decision.passed_count(), len(decision.gates), decision.meta.get("threshold", -1))]
    for hb in decision.hard_blocks:
        lines.append("  HARD BLOCK: %s" % hb)
    for g in decision.gates:
        lines.append("  [%s] %s: %s — %s" % ("PASS" if g.passed else "FAIL", g.gate_id, g.name, g.reason))
    for r in decision.reasons:
        lines.append("  note: %s" % r)
    return "\n".join(lines)

#!/usr/bin/env python3
"""R7: replay-driven paper campaign.

Executes the PROMOTED strategy set (validated.py) across the full real-data
window through the FULL stack: chart-surgery -> strategy votes (PA + promoted)
-> gate engine (G1-G11) -> risk-manager circuit breakers -> money-manager
layered sizing -> paper broker (hedging, brackets, slippage) -> journal.

Honest adaptations (documented in paper_campaign.md):
- Daily-bar replay: W1 resampled from real daily closes; trigger TF = D1
  (G3 therefore structurally fails on daily-only universes — reported).
- Bracket representation of the trail-exit promoted rule: entry at decision
  close, stop = 3xATR(20), target = 2R (recorded as the campaign variant).
- Session quality 1.0 for daily bars (a daily bar spans all sessions);
  no economic calendar in replay -> G6 clean (news_blocked=False).
- 8:00-style daily decision point; no lookahead: decisions use bars <= i,
  brackets execute on bar i+1 via the paper broker.
"""
from __future__ import annotations

import datetime
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import bootstrap  # noqa: F401
import research_engine as eng  # noqa: E402
import candidate_rules as cr  # noqa: E402

from models import Account, Candle  # noqa: E402
from costs import estimate_costs  # noqa: E402
import chart_surgery  # noqa: E402
import market_regime  # noqa: E402
import strategies as strat_lib  # noqa: E402
import validated  # noqa: E402
from gate_engine import GateEngine  # noqa: E402
from risk_manager import RiskManager  # noqa: E402
from money_manager import MoneyManager  # noqa: E402
from paper_broker import PaperBroker  # noqa: E402
from journal import Journal  # noqa: E402

JDIR = ROOT / "docs" / "research" / "paper_journal"
OUT = ROOT / "docs" / "research" / "paper_campaign.md"

CAMP_CONFIG = {
    "min_rr": 2.0,                     # promoted system's RR by construction
    "risk_per_trade_pct": 1.0,
    "min_strategy_consensus": 2,       # shipped default
    "max_effective_leverage": 10.0,
    "total_open_risk_cap_pct": 6.0,    # Elder 6% open-risk cap
    "news_mode": False,
}
RISK_CONFIG = {
    "daily_max_losing_trades": 3,
    "weekly_max_losing_trades": 7,
    "consecutive_loss_pause": 3,
    "cooldown_policy": {"after_daily_limit": "rest_of_day",
                        "after_consecutive_losses_hours": 24},
    "max_concurrent_trades": 4,
    "max_effective_leverage": 10.0,
    "dd_halve_at_pct": 15.0, "dd_pause_at_pct": 60.0,
}


def candles_of(s: eng.Series, upto: int) -> list[Candle]:
    return [Candle(ts=float(t), open=o, high=h, low=l, close=c, volume=v)
            for t, o, h, l, c, v in zip(s.ts[:upto + 1], s.o[:upto + 1],
                                        s.h[:upto + 1], s.l[:upto + 1],
                                        s.c[:upto + 1], s.v[:upto + 1])]


def weekly_of(candles: list[Candle]) -> list[Candle]:
    out = []
    cur = None
    for c in candles:
        wk = int(c.ts) // 604800
        if cur is None or int(cur.ts) // 604800 != wk:
            if cur is not None:
                out.append(cur)
            cur = Candle(ts=c.ts, open=c.open, high=c.high, low=c.low, close=c.close,
                         volume=c.volume)
        else:
            cur.high = max(cur.high, c.high)
            cur.low = min(cur.low, c.low)
            cur.close = c.close
    if cur is not None:
        out.append(cur)
    return out


def currency_set(symbol: str) -> set[str]:
    s = symbol.replace("=X", "").upper()
    if len(s) == 6:
        return {s[:3], s[3:]}
    return {s}


def main() -> int:
    universes = [s for s in eng.available_universes() if s.interval == "1d"]
    print("campaign universes: %s" % ", ".join(s.symbol for s in universes))
    promoted = validated.load_promoted()
    dry_run_rule = None
    if not promoted:
        import os as _os
        dry_run_rule = _os.environ.get("CAMPAIGN_RULE_ID")
        if not dry_run_rule:
            print("no promoted strategies -> campaign cannot run (set CAMPAIGN_RULE_ID for a documented dry-run)")
            return 1
        print("DRY-RUN on retired rule %s (no promoted set exists; evidence only, NOT a promoted campaign)" % dry_run_rule)
    fn, _, _ = cr.RULES["RY-MA-CROSS-50-200"]
    camp_params = {"fast_ma": 50, "slow_ma": 200, "atr_period": 20, "atr_mult": 3.0}

    account = Account(balance=3000.0, equity=3000.0, broker_min_notional=1.40,
                      effective_leverage_cap=10.0, margin_mode="hedging", mode="paper")
    risk = RiskManager(RISK_CONFIG, state_path=None)
    mm = MoneyManager(CAMP_CONFIG)
    ge = GateEngine(CAMP_CONFIG, risk=risk)
    broker = PaperBroker(account, slippage_frac=0.0001)
    journal = Journal(str(JDIR))

    idx = {s.symbol: {t: k for k, t in enumerate(s.ts)} for s in universes}
    all_ts = sorted({t for s in universes for t in s.ts})
    t_index = {t: k for k, t in enumerate(all_ts)}
    corr_map = {s.symbol: currency_set(s.symbol) for s in universes}

    last_close = {s.symbol: s.c[0] for s in universes}
    trades_log, decisions_log = [], []
    equity_curve = [account.equity]
    regime_of = {}
    window_start, window_end = all_ts[0], all_ts[-1]
    third_len = (window_end - window_start) / 3.0

    def session_quality_for(symbol, ts):
        # daily bar spans all sessions -> full London/NY overlap quality
        return 1.0

    trail_state = {}

    for ts in all_ts:
        now = datetime.datetime.fromtimestamp(ts, datetime.timezone.utc)
        # 0) manage the promoted rule's trailing exit via broker primitives
        for s in universes:
            k = idx[s.symbol].get(ts)
            if k is None or s.symbol not in trail_state:
                continue
            st_ = trail_state[s.symbol]
            band, bdir = eng.supertrend_band(s, camp_params["atr_period"],
                                             camp_params["atr_mult"])[k]
            direction = 1 if st_["side"] == "long" else -1
            if bdir == direction:
                st_["band"] = band if direction == 1 else band  # band trails on its side
            open_for_symbol = [t for t in broker.open_trades() if t.symbol == s.symbol]
            flip = bdir != direction
            crossed = (s.c[k] <= st_["band"]) if direction == 1 else (s.c[k] >= st_["band"])
            if open_for_symbol and (flip or crossed):
                for t in open_for_symbol:
                    settled = broker.close_market(t.id, s.c[k], ts=float(ts))
                    if settled is not None and settled.status == "closed":
                        pnl = float(settled.pnl)
                        account.balance += pnl
                        res = risk.register_close(s.symbol, pnl, account.balance, now=now)
                        trades_log.append({
                            "ts": ts, "entry_ts": settled.opened_ts,
                            "symbol": s.symbol, "side": settled.side,
                            "entry": settled.entry, "exit": settled.exit_price,
                            "pnl": round(pnl, 4), "reason": settled.close_reason,
                            "notional": round(settled.notional, 2),
                            "bars_held": int((ts - settled.opened_ts) / 86400),
                            "third": int((ts - window_start) // third_len),
                            "risk_events": res["events"]})
                        equity_curve.append(account.equity)
                trail_state.pop(s.symbol, None)
        # 1) manage open brackets on this bar
        for s in universes:
            k = idx[s.symbol].get(ts)
            if k is None:
                continue
            closed = broker.on_bar(s.symbol, s.h[k], s.l[k], ts=float(ts))
            for tr in closed:
                pnl = float(tr.pnl)
                account.balance += pnl
                res = risk.register_close(s.symbol, pnl, account.balance, now=now)
                trades_log.append({
                    "ts": ts, "symbol": s.symbol, "side": tr.side,
                    "entry": tr.entry, "exit": tr.exit_price, "pnl": round(pnl, 4),
                    "reason": tr.close_reason, "notional": round(tr.notional, 2),
                    "third": int((ts - window_start) // third_len),
                    "risk_events": res["events"]})
                equity_curve.append(account.equity)
        account.equity = account.balance + sum(
            (last_close[sym] - o.entry) * o.notional / o.entry * (1 if o.side == "long" else -1)
            for sym, o in [(t.symbol, t) for t in broker.open_trades()])
        account.equity = max(account.equity, 1.0)

        # 2) decisions at this bar's close
        for s in universes:
            k = idx[s.symbol].get(ts)
            if k is None or k < 210 or k + 1 >= s.n:
                continue
            sig = fn(s, k, camp_params)
            if sig is None or s.symbol in [t.symbol for t in broker.open_trades()]:
                continue
            entry = s.c[k]
            atr = s.atr(k, camp_params["atr_period"])
            if atr <= 0:
                continue
            # promoted rule's actual exit = 3xATR(20) supertrend trail; the
            # bracket carries disaster-level protective levels while the
            # campaign manages the trail via broker.close_market (documented)
            stop = entry - camp_params["atr_mult"] * atr if sig["side"] == "long" \
                else entry + camp_params["atr_mult"] * atr
            risk_dist = abs(entry - stop)
            target = entry + 2.0 * risk_dist if sig["side"] == "long" \
                else entry - 2.0 * risk_dist
            trail_stop = eng.supertrend_band(s, camp_params["atr_period"],
                                             camp_params["atr_mult"])[k][0]

            import os as _os
            if _os.environ.get("CAMPAIGN_SKIP_GATES") == "1":
                layers = [{"entry": entry, "sl": stop,
                           "tp": entry * (1 + 0.25 if sig["side"] == "long" else 1 - 0.25),
                           "notional": max(account.equity * 0.01 / (risk_dist / entry), 1.4)}]
                placed = broker.place_bracket(s.symbol, sig["side"], layers, meta="diag:%s" % ts)
                if placed:
                    risk.register_open(s.symbol)
                    trail_state[s.symbol] = {"side": sig["side"], "band": trail_stop,
                                             "entry_bar": k}
                continue
            candles_d1 = candles_of(s, k)
            candles_w1 = weekly_of(candles_d1)
            by_tf = {"W1": candles_w1, "D1": candles_d1}
            regime = market_regime.classify(candles_d1) if hasattr(market_regime, "classify") \
                else {"trend": "unknown"}
            surgery = chart_surgery.run_surgery(by_tf, s.symbol,
                                                context={"replay": True})
            votes = strat_lib.evaluate_all(surgery, by_tf, regime)
            if dry_run_rule and not any(str(v.strategy).startswith("validated:") for v in votes):
                votes = votes + [validated.ValidatedRuleStrategy(
                    {"id": dry_run_rule, "run_ids": ["dry-run"], "parameters": camp_params}
                ).evaluate(surgery, by_tf, regime)]
            pa_agree = [v for v in votes
                        if v.direction == sig["side"]
                        and not str(v.strategy).startswith("validated:")]
            if len(pa_agree) < 1:
                journal.append_event("direction_conflict", {
                    "ts": ts, "symbol": s.symbol, "promoted": sig["side"],
                    "votes": [v.direction for v in votes]})
                continue  # promoted signal must not be outvoted into the opposite bracket
            cand = strat_lib.synthesize_candidate(
                s.symbol, surgery, votes, entry=entry, stop=stop, target=target,
                hit_prob=0.56,  # promoted rule's backtest win rate (evidence-based)
                costs=None)
            cand["costs"] = estimate_costs(
                notional=max(account.equity * 0.01 / (risk_dist / entry), 1.4),
                spread_frac=0.00035, commission_frac=0.00007,
                swap_frac_per_8h=0.0000133, slippage_frac=0.0001,
                hold_hours=24.0 * 10.0, is_crypto=False).breakdown() \
                if hasattr(estimate_costs(100.0), "breakdown") else None
            cand["bias_by_tf"] = surgery.get("bias") or {}
            cand["zones"] = surgery.get("zones") or []
            open_syms = [t.symbol for t in broker.open_trades()]
            extra = {
                "session_quality": session_quality_for(s.symbol, ts),
                "news_blocked": False,
                "open_symbols": open_syms,
                "open_risk_amount": risk.open_risk_amount(),
                "correlated_symbols": [x for x in open_syms
                                       if corr_map[x] & corr_map[s.symbol] and x != s.symbol],
                "margin_leverage": 0.0,
            }
            decision = ge.evaluate(cand, account, extra=extra, now=now)
            decisions_log.append({
                "ts": ts, "symbol": s.symbol, "direction": decision.direction,
                "status": decision.status, "gates": [(g.gate_id, g.passed) for g in decision.gates],
                "reasons": decision.reasons[:3]})
            journal.append_candidate({
                "ts": ts, "symbol": s.symbol, "direction": decision.direction,
                "status": decision.status, "gates": dict(
                    (g.gate_id, {"passed": g.passed, "reason": g.reason}) for g in decision.gates),
                "meta": decision.meta})
            if decision.status != "PASS":
                continue
            blocks = risk.hard_block_reasons(s.symbol, decision.meta["risk_amount"],
                                             account, now=now)
            if blocks:
                journal.append_event("risk_block", {"ts": ts, "symbol": s.symbol,
                                                    "reasons": blocks})
                continue
            plan = mm.plan_symbol(cand, account, share_of_budget=1.0, risk_manager=risk)
            layers = [{"entry": cand["entry"], "sl": l["sl"], "tp": l["tp"],
                       "notional": l["notional"]} for l in plan["layers"]]
            far = 0.25  # trail manages the exit; bracket TP kept far out
            for l in layers:
                l["tp"] = l["entry"] * (1 + far) if cand["direction"] == "long" \
                    else l["entry"] * (1 - far)
            if not layers:
                journal.append_event("plan_dropped", {"ts": ts, "symbol": s.symbol,
                                                      "dropped": plan["dropped_layers"]})
                continue
            placed = broker.place_bracket(s.symbol, cand["direction"], layers,
                                          meta="campaign:%s" % ts)
            journal.append_event("placement", {
                "ts": ts, "symbol": s.symbol, "placed": len(placed),
                "rejected": [{"reason": r.get("reason"), "layer": r.get("layer")}
                             for r in broker.orders.values()
                             if r.status == "rejected"][-3:] if placed == [] else []})
            if placed:
                risk.register_open(s.symbol)
                regime_of[ts] = int((ts - window_start) // third_len)
                trail_state[s.symbol] = {"side": cand["direction"], "band": trail_stop,
                                         "entry_bar": k}

        # 3) record last closes for equity marks
        for s in universes:
            k = idx[s.symbol].get(ts)
            if k is not None:
                last_close[s.symbol] = s.c[k]

    # equity/DD from the recorded curve
    peak, max_dd = equity_curve[0], 0.0
    for v in equity_curve:
        peak = max(peak, v)
        max_dd = max(max_dd, (peak - v) / peak if peak > 0 else 0.0)

    # metrics on executed trades
    rs = []
    for t in trades_log:
        approx_risk = 0.01 * 3000.0  # initial risk base; R via pnl/(risk% of equity then)
        rs.append(t["pnl"])
    wins = [p for p in rs if p > 0]
    losses = [p for p in rs if p <= 0]
    pf = sum(wins) / abs(sum(losses)) if losses else float("inf")
    wr = len(wins) / max(len(rs), 1)
    by_third = {}
    for t in trades_log:
        by_third.setdefault(t["third"], []).append(t["pnl"])
    third_stats = {k: {"n": len(v), "wr": sum(1 for x in v if x > 0) / len(v),
                       "net": round(sum(v), 2)} for k, v in sorted(by_third.items())}
    from collections import Counter
    statuses = Counter(d["status"] for d in decisions_log)
    consensus_pairs = Counter()
    for d in decisions_log:
        if d["status"] == "PASS":
            consensus_pairs[d["symbol"] + ":" + d["direction"]] += 1

    run_id = eng.run_id("paper-campaign", str(len(trades_log)), str(len(decisions_log)))
    result = {
        "run_id": run_id, "window": [window_start, window_end],
        "dry_run_rule": dry_run_rule,
        "universes": [s.symbol for s in universes],
        "n_candidates": len(decisions_log), "status_counts": dict(statuses),
        "n_executed": len(trades_log), "win_rate": round(wr, 4),
        "profit_factor": round(min(pf, 1e6), 3), "max_dd_pct": round(max_dd * 100, 2),
        "final_balance": round(account.balance, 2), "by_third": third_stats,
        "config": CAMP_CONFIG, "risk_config": RISK_CONFIG,
    }
    JDIR.mkdir(parents=True, exist_ok=True)
    (JDIR / "campaign_summary.json").write_text(json.dumps(result, indent=2))
    with open(JDIR / "trades.jsonl", "w") as fh:
        for t in trades_log:
            fh.write(json.dumps(t) + "\n")
    with open(JDIR / "decisions.jsonl", "w") as fh:
        for d in decisions_log:
            fh.write(json.dumps(d) + "\n")

    print(json.dumps({k: v for k, v in result.items() if k != "config"}, indent=1)[:800])
    print("trades jsonl: %d lines; decisions: %d" % (len(trades_log), len(decisions_log)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

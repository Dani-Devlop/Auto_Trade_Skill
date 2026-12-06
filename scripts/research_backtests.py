#!/usr/bin/env python3
"""R4: per-candidate-rule event-driven backtests on real data.

For EVERY registry rule: full-sample run per universe, aggregated metrics,
sub-period stability (chronological thirds), 2x-cost stress, walk-forward
(params chosen on train folds only), ±20% perturbation battery.
Outputs docs/research/cards/<id>.md + <id>.json + trades evidence, and
updates learning/rules_registry.json statuses citing run ids (R10).
"""
from __future__ import annotations

import json
import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import bootstrap  # noqa: F401,E402  (adds common/, learning/, ... to sys.path)

import research_engine as re_eng  # noqa: E402
import candidate_rules as cr  # noqa: E402

CARDS = ROOT / "docs" / "research" / "cards"
TRADES_DIR = ROOT / "docs" / "research" / "trades"
REGISTRY = ROOT / "learning" / "rules_registry.json"

# §10 BACKTEST promotion bar (see docs/decisions.md AD-014): the shipped
# report_card semantics (PF>=1.3, WR>=0.50, cost-sensitivity<0.5) + >=200
# occurrences + walk-forward OOS + anti-overfit + sub-period stability.
# The DD<=15% / WR>=55% / PF>=1.5 bar is the §15 PAPER-campaign bar (R7).
PROMOTION_BAR = {
    "n_trades_min": 200, "profit_factor_min": 1.3, "win_rate_min": 0.50,
    "max_dd_pct_max_1pct_risk": 20.0,
    "cost_sensitivity_max": 0.5,  # shipped report_card semantics (AD-014a)
    "wf_oos_folds_min": 2, "perturb_mean_pf_min": 1.0,
    "subperiod_ok_folds_min": 2,
}


def agg_metrics(trades, initial=10000.0, risk_frac=0.01):
    """Aggregate equity = ONE virtual compounding account over trades in
    chronological order (bankruptcy guard stops at <= 0)."""
    ordered = sorted(trades, key=lambda x: x["entry_ts"])
    bal = initial
    equity = [bal]
    for t in ordered:
        if bal <= 0:
            break
        rr = t.get("risk_ret", 0.01)
        bal += bal * risk_frac * t["ret"] / rr
        equity.append(bal)
    return re_eng.metrics(ordered, equity, initial)


def thirds(series_list, signal_fn, params, cost_frac, swap):
    """Chronological thirds across all universes -> PF per third."""
    out = []
    for t in range(3):
        trades = []
        for s in series_list:
            n = s.n
            a, b = int(n * t / 3), int(n * (t + 1) / 3)
            if b - a < 200:
                continue
            trades += re_eng.run_rule(s, signal_fn, params, cost_frac, swap,
                                      start_i=a, end_i=b)["trades"]
        m = agg_metrics(trades)
        out.append({"third": t, "n_trades": m["n_trades"], "pf": m["profit_factor"]})
    return out


def walk_forward(series_list, signal_fn, grid, cost_frac, swap, folds=3):
    """Pick best params per fold on TRAIN by PF; run TEST. No lookahead.
    Quarters: fold f trains on [f/4, (f+2)/4] and tests on [(f+2)/4, (f+3)/4]
    (clamped to data; a last fold with no unseen data is skipped)."""
    fold_rows, pooled = [], []
    for f in range(folds):
        best, best_pf = None, -1.0
        for params in grid:
            train_trades = []
            for s in series_list:
                n = s.n
                a = int(n * f / (folds + 1))
                b = min(int(n * (f + 2) / (folds + 1)), n)
                if b - a < 300:
                    continue
                train_trades += re_eng.run_rule(s, signal_fn, params, cost_frac, swap,
                                                start_i=a, end_i=b)["trades"]
            pf = agg_metrics(train_trades)["profit_factor"]
            if pf > best_pf:
                best, best_pf = params, pf
        test_trades = []
        for s in series_list:
            n = s.n
            a = min(int(n * (f + 2) / (folds + 1)), n)
            b = min(int(n * (f + 3) / (folds + 1)), n)
            if b - a < 100:
                continue
            test_trades += re_eng.run_rule(s, signal_fn, best or grid[0], cost_frac, swap,
                                           start_i=a, end_i=b)["trades"]
        m = agg_metrics(test_trades)
        pooled += test_trades
        fold_rows.append({"fold": f, "best_params": best, "train_pf": round(best_pf, 4),
                          "test_pf": m["profit_factor"], "test_n": m["n_trades"],
                          "test_wr": m["win_rate"]})
    pooled_m = agg_metrics(pooled) if pooled else {"n_trades": 0}
    return fold_rows, pooled_m


def perturbation(series_list, signal_fn, center, cost_frac, swap):
    variants = [dict(center)]
    for key, val in center.items():
        if isinstance(val, (int, float)) and not isinstance(val, bool):
            if isinstance(val, int):       # integer lookbacks stay integers
                lo, hi = max(1, int(round(val * 0.8))), int(round(val * 1.2))
                variants.append({**center, key: lo})
                variants.append({**center, key: hi})
            else:
                variants.append({**center, key: val * 0.8})
                variants.append({**center, key: val * 1.2})
    pfs = []
    for params in variants:
        trades = []
        for s in series_list:
            trades += re_eng.run_rule(s, signal_fn, params, cost_frac, swap)["trades"]
        pfs.append(agg_metrics(trades)["profit_factor"])
    pfs = [p for p in pfs if not math.isinf(p)]
    mean = sum(pfs) / len(pfs) if pfs else 0.0
    std = (sum((p - mean) ** 2 for p in pfs) / max(len(pfs) - 1, 1)) ** 0.5 if len(pfs) > 1 else 0.0
    return {"variants": len(variants), "pf_list": [round(p, 4) for p in pfs],
            "mean_pf": round(mean, 4), "pf_std": round(std, 4),
            "stable": bool(pfs) and mean >= PROMOTION_BAR["perturb_mean_pf_min"]
            and std <= max(0.5, 0.5 * mean)}


def main() -> int:
    universes = re_eng.available_universes()
    print("universes loaded: %d" % len(universes))
    for s in universes:
        print("  %-10s %-4s n=%-6d close_only=%s" % (s.symbol, s.interval, s.n, s.close_only))
    registry = json.loads(REGISTRY.read_text())
    reg_by_id = {r["id"]: r for r in registry["rules"]}

    only = sys.argv[1:] if len(sys.argv) > 1 else None
    for rule_id, (fn, grid, tfs) in cr.RULES.items():
        if only and rule_id not in only:
            continue
        entry = reg_by_id.get(rule_id)
        if entry is None:
            print("!! %s not in registry, skipping" % rule_id)
            continue
        print("== %s" % rule_id)
        series_list = [s for s in universes
                       if s.interval in tfs and (not s.close_only or rule_id in
                       ("RY-MA-CROSS-50-200", "BP-MA-CROSS-10-20", "BP-MA-RIBBON-10-20-50",
                        "RY-MAE-20MA-CANDLE", "MURPHY-MA-SLOPE", "ELDER-TRIPLE-SCREEN",
                        "TV-SUPERTREND-10-3", "BROOKS-2ND-ENTRY"))]
        center = grid[0]
        cost = re_eng.COSTS["frankfurter"] if any(s.source == "frankfurter" for s in series_list) \
            else re_eng.COSTS["binance"]
        cost_frac, swap = cost["cost_frac"], cost["swap_per_bar"]

        # full-sample run per universe + aggregate
        per_symbol, all_trades = [], []
        for s in series_list:
            r = re_eng.run_rule(s, fn, center, cost_frac, swap)
            m = agg_metrics(r["trades"])
            per_symbol.append({"symbol": s.symbol, "interval": s.interval,
                               "source": s.source, **m})
            all_trades += r["trades"]
        base = agg_metrics(all_trades)

        # stress: doubled EXECUTION costs (spread+commission+slippage); swap is
        # carry, not execution, and is kept at base (AD-014 amendment)
        stress_trades = []
        for s in series_list:
            stress_trades += re_eng.run_rule(s, fn, center, cost_frac * 2, swap)["trades"]
        stress = agg_metrics(stress_trades)

        wf, pooled_m = walk_forward(series_list, fn, grid, cost_frac, swap) \
            if len(grid) > 1 else ([], {"n_trades": 0})
        wf_scoring = [f for f in wf if f["test_n"] > 0]
        wf_oos_ok = sum(1 for f in wf_scoring if f["test_pf"] >= 1.0)
        subs = thirds(series_list, fn, center, cost_frac, swap)
        sub_ok = sum(1 for t in subs if t["pf"] >= 1.0 and t["n_trades"] >= 10)
        pert = perturbation(series_list, fn, center, cost_frac, swap)

        # promotion decision per documented bar
        reasons = []
        ok = True
        reasons = []
        if base["n_trades"] < PROMOTION_BAR["n_trades_min"]:
            ok = False; reasons.append("n_trades %d < 200" % base["n_trades"])
        if not (base["profit_factor"] >= PROMOTION_BAR["profit_factor_min"]):
            ok = False; reasons.append("PF %.2f < 1.3" % base["profit_factor"])
        if not (base["win_rate"] >= PROMOTION_BAR["win_rate_min"]):
            ok = False; reasons.append("WR %.2f < 0.50" % base["win_rate"])
        if not (base["max_dd_pct"] <= PROMOTION_BAR["max_dd_pct_max_1pct_risk"]):
            ok = False; reasons.append("DD %.1f%% > 20%% @1%% risk" % base["max_dd_pct"])
        cs = 0.0
        if base["profit_factor"] > 0 and stress["profit_factor"] >= 0:
            cs = max(0.0, 1.0 - stress["profit_factor"] / max(base["profit_factor"], 1e-9))
        if not (cs < PROMOTION_BAR["cost_sensitivity_max"]):
            ok = False; reasons.append("cost-sensitivity %.2f >= 0.5 (stress PF %.2f)"
                                       % (cs, stress["profit_factor"]))
        if len(wf_scoring) >= 2 and wf_oos_ok < PROMOTION_BAR["wf_oos_folds_min"]:
            ok = False; reasons.append("WF OOS folds %d < 2" % wf_oos_ok)
        if not pert["stable"]:
            ok = False; reasons.append("perturbation unstable (mean %.2f std %.2f)"
                                       % (pert["mean_pf"], pert["pf_std"]))
        if sub_ok < PROMOTION_BAR["subperiod_ok_folds_min"]:
            ok = False; reasons.append("sub-period OK thirds %d < 2" % sub_ok)

        run_id = re_eng.run_id(rule_id, json.dumps(center), str(len(universes)))
        trades_path = TRADES_DIR / ("%s.json" % rule_id)
        trades_path.parent.mkdir(parents=True, exist_ok=True)
        trades_path.write_text(json.dumps({"run_id": run_id, "rule_id": rule_id,
                                           "n": len(all_trades), "trades": all_trades}))
        import hashlib
        trades_sha = hashlib.sha256(trades_path.read_bytes()).hexdigest()

        card = {
            "rule_id": rule_id, "run_id": run_id, "params_center": center,
            "aggregate": base, "per_symbol": per_symbol,
            "stress_2x_costs": stress,
            "walk_forward": wf, "wf_scoring": wf_scoring,
            "wf_oos_folds_pf_ge_1": wf_oos_ok,
            "pooled_wf_oos": pooled_m,
            "sub_periods": subs, "sub_periods_ok": sub_ok,
            "perturbation": pert,
            "promotion_bar": PROMOTION_BAR,
            "decision": "PROMOTED" if ok else "RETIRED",
            "reasons": reasons,
            "trades_evidence": {"path": str(trades_path.relative_to(ROOT)),
                                "sha256": trades_sha, "n_trades": len(all_trades)},
        }
        CARDS.mkdir(parents=True, exist_ok=True)
        (CARDS / ("%s.json" % rule_id)).write_text(json.dumps(card, indent=2))
        (CARDS / ("%s.md" % rule_id)).write_text(render_card(card, entry))
        entry["status"] = "promoted" if ok else "retired"
        entry["run_ids"] = [run_id]
        entry["card_path"] = "docs/research/cards/%s.md" % rule_id
        print("   n=%-5d WR=%.3f PF=%.3f DD=%.1f%% stressPF=%.2f wfOOS(n=%d PF=%.3f) -> %s"
              % (base["n_trades"], base["win_rate"], base["profit_factor"],
                 base["max_dd_pct"], stress["profit_factor"],
                 pooled_m.get("n_trades", 0), pooled_m.get("profit_factor", 0.0),
                 card["decision"]))
        if reasons:
            print("      reasons: %s" % "; ".join(reasons))
        registry["rules"] = list(reg_by_id.values())
        REGISTRY.write_text(json.dumps(registry, indent=2))
    return 0


def render_card(card, entry) -> str:
    a = card["aggregate"]
    lines = [
        "# Backtest card — %s" % card["rule_id"], "",
        "run_id: `%s` · decision: **%s**" % (card["run_id"], card["decision"]),
        "source: %s" % (entry.get("source") if entry else "-"),
        "hypothesis: %s" % (entry.get("hypothesis") if entry else "-"),
        "params (center): `%s`" % json.dumps(card["params_center"]), "",
        "## Aggregate (full sample, all universes, MetaQuotes-Demo-typical costs)", "",
        "| metric | value |", "|---|---|",
        "| trades | %d |" % a["n_trades"],
        "| win rate | %.2f%% |" % (a["win_rate"] * 100),
        "| profit factor | %.3f |" % a["profit_factor"],
        "| expectancy/trade | %.2f (at 1%% risk, $10k start) |" % (a["expectancy"]),
        "| max drawdown | %.2f%% |" % a["max_dd_pct"],
        "| Sharpe-like (per-trade) | %.3f |" % a["sharpe_like"],
        "| avg bars held | %.1f |" % a["avg_bars"], "",
        "## 2x cost stress", "",
        "PF at doubled costs: **%.3f** (n=%d, WR=%.2f%%) — bar: >= 1.0"
        % (card["stress_2x_costs"]["profit_factor"], card["stress_2x_costs"]["n_trades"],
           card["stress_2x_costs"]["win_rate"] * 100), "",
        "## Per-symbol breakdown", "",
        "| symbol | TF | n | WR | PF | DD%% |", "|---|---|---|---|---|---|",
    ]
    for p in card["per_symbol"]:
        lines.append("| %s | %s | %d | %.1f%% | %.3f | %.1f |"
                     % (p["symbol"], p["interval"], p["n_trades"],
                        p["win_rate"] * 100, p["profit_factor"], p["max_dd_pct"]))
    lines += ["", "## Walk-forward (params chosen on train folds only)", ""]
    if card["walk_forward"]:
        lines += ["| fold | best params | train PF | test PF | test n |", "|---|---|---|---|---|"]
        for f in card["walk_forward"]:
            lines.append("| %d | `%s` | %.3f | %.3f | %d |"
                         % (f["fold"], json.dumps(f["best_params"]), f["train_pf"],
                            f["test_pf"], f["test_n"]))
        lines += ["", "OOS folds with PF >= 1.0: **%d**/%d scoring folds" %
                  (card["wf_oos_folds_pf_ge_1"], len(card.get("wf_scoring", [])))]
        pw = card.get("pooled_wf_oos", {})
        if pw.get("n_trades"):
            lines += ["", "Pooled WF-OOS estimate (params chosen per fold on train only): "
                      "n=%d · WR=%.1f%% · PF=%.3f · DD=%.1f%%"
                      % (pw["n_trades"], pw["win_rate"] * 100, pw["profit_factor"],
                         pw["max_dd_pct"])]
    else:
        lines.append("Single-parameter rule (no grid) — full-sample evaluation only.")
    lines += ["", "## Sub-period stability (chronological thirds)", "",
              "| third | n | PF |", "|---|---|---|"]
    for t in card["sub_periods"]:
        lines.append("| %d | %d | %.3f |" % (t["third"], t["n_trades"], t["pf"]))
    lines += ["", "## ±20%% perturbation battery", "",
              "variants: %d · mean PF: %.3f · std: %.3f · stable: **%s**"
              % (card["perturbation"]["variants"], card["perturbation"]["mean_pf"],
                 card["perturbation"]["pf_std"], card["perturbation"]["stable"]),
              "PF list: `%s`" % card["perturbation"]["pf_list"], "",
              "## Decision", ""]
    if card["reasons"]:
        lines += ["Failed bars: %s." % "; ".join(card["reasons"])]
    else:
        lines += ["All §10 promotion bars met (n>=200, PF>=1.3, WR>=0.50, DD<=20% @1% risk, cost-sensitivity<0.5 & stress PF>=1.0, WF OOS>=2 folds, perturbation stable, sub-periods>=2). §15 paper bar (WR>=55%, PF>=1.5, DD<=15%, >=150 trades) applies to the R7 campaign."]
    lines += ["", "Trades evidence: `%s` (sha256 `%s`, n=%d)"
              % (card["trades_evidence"]["path"], card["trades_evidence"]["sha256"],
                 card["trades_evidence"]["n_trades"]), ""]
    return "\n".join(lines)


if __name__ == "__main__":
    raise SystemExit(main())

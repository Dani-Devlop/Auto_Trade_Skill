"""Onboarding questionnaire (§3): first run or re-run via /setup.

17 questions with safe defaults; saves to trader/config.json (gitignored —
contains preferences only, NEVER secrets; credentials live in .env per §S).
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG_PATH = ROOT / "trader" / "config.json"

STYLES = ["day", "swing", "scalp", "hybrid"]
STRICTNESS = ["relaxed", "standard", "strict"]
GOALS = ["growth", "learning", "validation"]

TURBO_WARNING = ("WARNING: turbo mode (1-min high-leverage crypto scalps) can erase a "
                 "week of profit in one minute. It stays OFF unless you explicitly "
                 "enable it, and extra gates apply when enabled.")
LIVE_WARNING = ("Live mode is OFF by default. Every live order requires your typed "
                "per-order approval. Paper trading is the default and the promotion "
                "ladder (docs/promotion.md) gates every step toward live.")

QUESTIONS = [
    {"num": 1, "id": "style", "prompt": "Trading style?", "choices": STYLES, "default": "hybrid",
     "help": "day / swing / scalp / hybrid"},
    {"num": 2, "id": "markets", "prompt": "Markets?", "choices": ["forex_majors+XAUUSD", "forex_majors+XAUUSD+crypto(phase2)"],
     "default": ["forex_majors", "XAUUSD"], "help": "forex majors + XAUUSD first; crypto adapters ship as phase 2"},
    {"num": 3, "id": "tf_ladder", "prompt": "Timeframe ladder?", "choices": ["AUTO"], "default": "AUTO",
     "help": "AUTO: W1/D1 -> H4/H1 -> M15/M5 -> M1"},
    {"num": 4, "id": "session", "prompt": "Session?", "choices": ["AUTO", "london", "newyork", "tokyo", "sydney"],
     "default": "AUTO", "help": "AUTO = agent picks the best session; 24/7 capable"},
    {"num": 5, "id": "risk_per_trade_pct", "prompt": "Risk per trade %?", "choices": None, "default": 1.0,
     "help": "default 1%; agent may suggest less for small balances", "validator": "risk"},
    {"num": 6, "id": "limits", "prompt": "Daily / weekly losing-trade limits?", "choices": None,
     "default": {"daily_max_losing_trades": 3, "weekly_max_losing_trades": 7, "daily_drawdown_cap_pct": 15.0},
     "help": "3 / 7 defaults + optional % drawdown cap", "validator": "limits"},
    {"num": 7, "id": "consecutive_loss_pause", "prompt": "Pause after how many consecutive losses?", "choices": None,
     "default": 3, "help": "default 3", "validator": "positive_int"},
    {"num": 8, "id": "max_concurrent_trades", "prompt": "Max concurrent trades?", "choices": None, "default": 4,
     "help": "AI decides within this hard cap (default 4)", "validator": "positive_int"},
    {"num": 9, "id": "personality", "prompt": "Personality?", "choices": ["balanced", "conservative", "aggressive"],
     "default": "balanced", "help": "balanced default"},
    {"num": 10, "id": "goals", "prompt": "Goals?", "choices": GOALS, "default": ["growth", "learning", "validation"],
     "help": "growth + learning + validation default"},
    {"num": 11, "id": "gate_strictness", "prompt": "Gate strictness?", "choices": STRICTNESS, "default": "standard",
     "help": "standard: self >=8/11, external >=9/11 + G12; relaxed/strict available"},
    {"num": 12, "id": "max_effective_leverage", "prompt": "Max effective leverage (x)?", "choices": None,
     "default": 10.0, "help": "10x default; warning applies even if broker offers 1:100", "validator": "leverage"},
    {"num": 13, "id": "min_strategy_consensus", "prompt": "Min independent strategies agreeing?", "choices": None,
     "default": 2, "help": "default 2; strict = 3", "validator": "positive_int"},
    {"num": 14, "id": "turbo_mode", "prompt": "Turbo mode (1-min high-leverage crypto scalps)?", "choices": [True, False],
     "default": False, "help": "OFF default", "validator": "bool", "warning": TURBO_WARNING},
    {"num": 15, "id": "cooldown_policy", "prompt": "Cooldown policy?", "choices": ["auto"],
     "default": {"after_daily_limit": "rest_of_day", "after_consecutive_losses_hours": 24}, "help": "auto: rest-of-day after daily limit; 24h after 3 consecutive losses; configurable"},
    {"num": 16, "id": "signal_sources", "prompt": "External signal sources?", "choices": None, "default": [],
     "help": "empty default; add 20-100 later; usable only after G12 own-backtest validation"},
    {"num": 17, "id": "live_mode", "prompt": "Live mode?", "choices": [True, False], "default": False,
     "help": "OFF default; per-order approval ON default", "validator": "bool", "warning": LIVE_WARNING},
]

BASE_CONFIG = {
    "version": 1,
    "markets": ["forex_majors", "XAUUSD"],
    "crypto_enabled": False,
    "per_order_approval": True,
    "news_mode": False,
    "min_rr": 3.0,
    "source_min_g12_score": 0.6,
    "runtime_mode": "paper",
    "initial_balance": 3000,
    "account_type": "Forex Hedged USD",
    "broker_leverage": "1:100",
    "session_min_quality": 0.5,
    "total_open_risk_cap_pct": 6.0,
    "max_layers_best_symbol": 3,
    "report_interval_hours": 2,
}


def suggest_risk(balance: float) -> float:
    """§3.5: agent may suggest risk per trade based on balance (conservative)."""
    if balance < 100:
        return 0.5
    if balance < 1000:
        return 0.75
    return 1.0


def _validate(q: dict, value, config: dict):
    v = q.get("validator")
    if v == "risk":
        f = float(value)
        if not (0.05 <= f <= 5.0):
            raise ValueError("risk per trade must be 0.05..5.0 %")
        return f
    if v == "positive_int":
        i = int(value)
        if i < 1:
            raise ValueError("must be >= 1")
        return i
    if v == "leverage":
        f = float(value)
        if f > 10.0:
            print("warning: effective leverage above 10x is dangerous; keeping your choice in config, gates will warn")
        if not (1.0 <= f <= 50.0):
            raise ValueError("leverage must be 1..50")
        return f
    if v == "bool":
        if isinstance(value, bool):
            return value
        if str(value).lower() in ("true", "yes", "1", "on"):
            return True
        if str(value).lower() in ("false", "no", "0", "off"):
            return False
        raise ValueError("expected true/false")
    if v == "limits":
        if isinstance(value, dict):
            out = {"daily_max_losing_trades": int(value.get("daily_max_losing_trades", 3)),
                   "weekly_max_losing_trades": int(value.get("weekly_max_losing_trades", 7)),
                   "daily_drawdown_cap_pct": float(value.get("daily_drawdown_cap_pct", 15.0))}
            if out["daily_max_losing_trades"] < 1 or out["weekly_max_losing_trades"] < 1:
                raise ValueError("limits must be >= 1")
            if not (1.0 <= out["daily_drawdown_cap_pct"] <= 50.0):
                raise ValueError("drawdown cap must be 1..50 %")
            return out
        raise ValueError("expected dict with daily_max_losing_trades/weekly_max_losing_trades/daily_drawdown_cap_pct")
    if q["id"] == "style":
        s = str(value).lower()
        if s not in STYLES:
            raise ValueError("style must be one of %s" % STYLES)
        return s
    if q["id"] == "gate_strictness":
        s = str(value).lower()
        if s not in STRICTNESS:
            raise ValueError("strictness must be one of %s" % STRICTNESS)
        return s
    if q["id"] == "goals":
        if isinstance(value, str):
            value = [x.strip() for x in value.split(",") if x.strip()]
        for g in value:
            if g not in GOALS:
                raise ValueError("goals must be chosen from %s" % GOALS)
        return value
    return value


def default_config() -> dict:
    """The full default configuration (§3 defaults + safe runtime keys)."""
    config = dict(BASE_CONFIG)
    for q in QUESTIONS:
        config[q["id"]] = json.loads(json.dumps(q["default"]))  # deep copy
    # flatten the limits sub-dict into top-level keys used by engines
    lim = config.pop("limits")
    config.update(lim)
    return config


def run_onboarding(answers: dict | None = None, input_fn=input, echo=print,
                   save_path: Path | None = None) -> dict:
    """Run the 17-question questionnaire. answers=None -> interactive.
    answers={question_id: value} -> non-interactive (used by tests / /setup).
    Returns the merged config; writes trader/config.json by default.
    """
    config = default_config()
    if answers is None:
        echo("chart-surgeon onboarding — press Enter to accept the default.\n")
        for q in QUESTIONS:
            choices = q.get("choices")
            hint = ("choices: %s" % choices) if choices else q.get("help", "")
            raw = input_fn("Q%d. %s [%s] (%s) > " % (q["num"], q["prompt"], q["default"], hint))
            value = q["default"] if raw.strip() == "" else raw
            for _ in range(3):
                try:
                    config[q["id"]] = _validate(q, value, config)
                    break
                except (ValueError, TypeError) as exc:
                    echo("invalid: %s — try again" % exc)
                    value = input_fn("Q%d. %s > " % (q["num"], q["prompt"]))
            if q.get("warning") and config[q["id"]] is True:
                echo(q["warning"])
            elif q.get("warning"):
                echo(q["warning"])
    else:
        unknown = set(answers) - {q["id"] for q in QUESTIONS}
        if unknown:
            raise ValueError("unknown question ids: %s" % sorted(unknown))
        for q in QUESTIONS:
            if q["id"] in answers:
                config[q["id"]] = _validate(q, answers[q["id"]], config)
            if q.get("warning"):
                echo(q["warning"]) if config[q["id"]] is True or q["id"] == "live_mode" else None
    config["per_order_approval"] = True if not config.get("live_mode") else config.get("per_order_approval", True)
    if config.get("turbo_mode"):
        config["crypto_enabled"] = True
    path = Path(save_path) if save_path else DEFAULT_CONFIG_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(config, indent=2, sort_keys=True))
    return config


def load_config(path: Path | None = None) -> dict:
    p = Path(path) if path else DEFAULT_CONFIG_PATH
    if not p.exists():
        return default_config()
    return json.loads(p.read_text())


def main() -> int:
    cfg = run_onboarding()
    print("saved -> %s" % (DEFAULT_CONFIG_PATH,))
    print("style=%s risk=%s%% limits(3/7)=%s/%s strictness=%s turbo=%s live=%s" % (
        cfg["style"], cfg["risk_per_trade_pct"], cfg["daily_max_losing_trades"],
        cfg["weekly_max_losing_trades"], cfg["gate_strictness"], cfg["turbo_mode"], cfg["live_mode"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

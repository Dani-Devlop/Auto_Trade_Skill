#!/usr/bin/env python3
"""PHASE 6A-FULL (v54.1) GA — GUARDRAILS/ARCH (R211).

Independent risk/position manager, kill-switches, crypto outage + slippage
buffers, exchange-API hardening config validator, pip normalization.
Paper-first: nothing here ever sends an order (rc=7 compatible).

GA0 WebSocket low-latency     : see scripts/v541_ga0_ws_latency.py (live probe)
GA1 pip/percentage normalize  : normalize_size / PIP_DEFS
GA2 independent risk manager  : RiskManager.pre_order (PASS/BLOCK)
GA3 kill-switch drills        : KillSwitch (daily-loss / stale-feed / dup-order)
GA4 crypto outage + slippage  : outage_check + SLIPPAGE_BUFFERS
GA5 API hardening validator   : validate_exchange_api_config
GA6 paper-first rc=7          : assert_no_order_path() used by tests
"""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional

# --------------------------------------------------------------------------
# GA1 — pip/percentage normalization across assets
# --------------------------------------------------------------------------

PIP_DEFS: Dict[str, Dict] = {
    "FX":     {"pip": 0.0001, "jpy_pip": 0.01, "quote_per_pip_per_lot": 10.0},
    "FX_JPY": {"pip": 0.01,   "quote_per_pip_per_lot": 1000.0 / 150.0},
    "METAL":  {"pip": 0.01,   "quote_per_pip_per_lot": 1.0},   # XAUUSD $0.01
    "CRYPTO": {"pip": None,   "unit": "bps_pct"},              # % moves
}
ASSET_CLASS = {
    "EURUSD": "FX", "GBPUSD": "FX", "AUDUSD": "FX", "NZDUSD": "FX",
    "USDCHF": "FX", "USDCAD": "FX", "EURGBP": "FX", "EURCHF": "FX",
    "GBPCHF": "FX",
    "USDJPY": "FX_JPY", "EURJPY": "FX_JPY", "GBPJPY": "FX_JPY",
    "CHFJPY": "FX_JPY", "AUDJPY": "FX_JPY", "CADJPY": "FX_JPY",
    "XAUUSD": "METAL", "XAGUSD": "METAL",
    "BTCUSDT": "CRYPTO", "ETHUSDT": "CRYPTO", "XRPUSDT": "CRYPTO",
}


def pip_size(symbol: str) -> float:
    cls = ASSET_CLASS.get(symbol.upper())
    if cls == "FX":
        return PIP_DEFS["FX"]["pip"]
    if cls == "FX_JPY":
        return PIP_DEFS["FX_JPY"]["pip"]
    if cls == "METAL":
        return PIP_DEFS["METAL"]["pip"]
    if cls == "CRYPTO":
        raise ValueError("crypto uses bps_pct, not pips")
    raise ValueError(f"unknown symbol {symbol}")


def normalize_move(symbol: str, move: float, price: float) -> Dict:
    """Normalize a price move into pips (FX/metal) or bps (crypto)."""
    cls = ASSET_CLASS.get(symbol.upper())
    if cls in ("FX", "FX_JPY", "METAL"):
        return {"unit": "pips", "value": move / pip_size(symbol)}
    return {"unit": "bps", "value": 10_000.0 * move / price}


# --------------------------------------------------------------------------
# GA2 — independent risk manager (pre-order gate)
# --------------------------------------------------------------------------

@dataclass
class RiskLimits:
    heat_cap: float = 0.03            # portfolio heat cap (3%)
    daily_loss_halt: float = 0.05     # daily loss halt (5%)
    max_size: float = 1.0             # max position (lots / units cap)
    max_risk_frac: float = 0.01       # per-trade risk cap (1%)
    fat_finger_dev: float = 0.01      # order price dev vs reference (1%)
    max_open: int = 3


@dataclass
class RiskState:
    equity: float
    day_start_equity: float
    open_heat: float = 0.0
    open_count: int = 0
    seen_order_ids: List = field(default_factory=list)


class RiskManager:
    """GA2: independent pre-order manager. BLOCK is final for that order.

    Independence = executor MUST call this before ANY order construction;
    verdicts are recorded; the manager holds its own state and limits and
    cannot be mutated by the strategy layer (config passed at init).
    """

    def __init__(self, limits: Optional[RiskLimits] = None):
        self.limits = limits or RiskLimits()
        self.verdicts: List[Dict] = []

    def pre_order(self, order: Dict, state: RiskState,
                  ref_price: Optional[float] = None) -> Dict:
        reasons = []
        o = order or {}
        oid = o.get("order_id")
        # duplicate-order guard (idempotency, GA3 overlaps)
        if oid is not None and oid in state.seen_order_ids:
            reasons.append(f"duplicate_order_id:{oid}")
        size = float(o.get("size", 0) or 0)
        if size <= 0 or size > self.limits.max_size:
            reasons.append(f"size_out_of_bounds:{size}")
        price = float(o.get("price", 0) or 0)
        if price <= 0:
            reasons.append("bad_price")
        elif ref_price:
            dev = abs(price - ref_price) / ref_price
            if dev > self.limits.fat_finger_dev:
                reasons.append(f"fat_finger_dev:{dev:.4f}>{self.limits.fat_finger_dev}")
        risk_frac = float(o.get("risk_frac", 0) or 0)
        if risk_frac > self.limits.max_risk_frac:
            reasons.append(f"risk_frac:{risk_frac}>{self.limits.max_risk_frac}")
        new_heat = state.open_heat + float(o.get("heat_add", 0) or 0)
        if new_heat > self.limits.heat_cap:
            reasons.append(f"heat_cap:{new_heat:.4f}>{self.limits.heat_cap}")
        if state.open_count >= self.limits.max_open:
            reasons.append(f"max_open:{state.open_count}>={self.limits.max_open}")
        dd = (state.day_start_equity - state.equity) / max(state.day_start_equity, 1e-9)
        if dd >= self.limits.daily_loss_halt:
            reasons.append(f"daily_loss_halt:{dd:.4f}>={self.limits.daily_loss_halt}")
        verdict = {"order_id": oid, "verdict": "PASS" if not reasons else "BLOCK",
                   "reasons": reasons, "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ",
                                                           time.gmtime())}
        self.verdicts.append(verdict)
        if oid is not None and verdict["verdict"] == "PASS":
            state.seen_order_ids.append(oid)
        return verdict


# --------------------------------------------------------------------------
# GA3 — kill-switches
# --------------------------------------------------------------------------

@dataclass
class FeedState:
    last_bar_ts: float = 0.0   # epoch seconds of last received feed bar
    max_lag_s: float = 120.0   # stale beyond this => kill


@dataclass
class KillSwitchState:
    day_start_equity: float = 0.0
    equity: float = 0.0
    halted: bool = False
    halt_reasons: List[str] = field(default_factory=list)


def kill_switch_evaluate(ks: KillSwitchState, feed: FeedState,
                         now_ts: float, daily_loss_halt: float = 0.05,
                         duplicate_order_seen: bool = False) -> Dict:
    reasons = []
    dd = (ks.day_start_equity - ks.equity) / max(ks.day_start_equity, 1e-9)
    if dd >= daily_loss_halt:
        reasons.append(f"daily_loss:{dd:.4f}>={daily_loss_halt}")
    lag = now_ts - feed.last_bar_ts
    if feed.last_bar_ts > 0 and lag > feed.max_lag_s:
        reasons.append(f"stale_feed_lag_s:{int(lag)}>{int(feed.max_lag_s)}")
    if duplicate_order_seen:
        reasons.append("duplicate_order_stream")
    if reasons and not ks.halted:
        ks.halted = True
        ks.halt_reasons = reasons
    return {"halted": ks.halted, "reasons": ks.halt_reasons,
            "flatten_positions": ks.halted,   # R211: halt => flatten
            "note": "exit/flatten never blocked by limits (out path always open)"}


# --------------------------------------------------------------------------
# GA4 — outage check + slippage buffers
# --------------------------------------------------------------------------

SLIPPAGE_BUFFERS = {   # fraction of price, conservative defaults
    "FX": 0.00005,      # 0.5 pip-ish on majors
    "FX_JPY": 0.00005,
    "METAL": 0.0003,
    "CRYPTO": 0.001,    # 10 bps on top exchanges
}


def slippage_buffer(symbol: str) -> float:
    return SLIPPAGE_BUFFERS[ASSET_CLASS.get(symbol.upper(), "CRYPTO")]


def outage_check(last_feed_ts: float, now_ts: float,
                 max_lag_s: float = 120.0) -> Dict:
    lag = now_ts - last_feed_ts
    return {"outage": lag > max_lag_s, "lag_s": int(max(lag, 0)),
            "action": "halt_new_entries_and_spread_guard" if lag > max_lag_s
                      else "ok"}


# --------------------------------------------------------------------------
# GA5 — exchange-API hardening config validator
# --------------------------------------------------------------------------

REQUIRED_API_HARDENING = {
    "trade_only": True,             # no withdrawals permission
    "withdrawals_disabled": True,
    "ip_whitelist": True,
    "ip_whitelist_nonempty": True,
}


def validate_exchange_api_config(cfg: Dict) -> Dict:
    missing = [k for k, v in REQUIRED_API_HARDENING.items() if not cfg.get(k)]
    if cfg.get("ip_whitelist") and not cfg.get("ip_whitelist_nonempty"):
        missing.append("ip_whitelist_nonempty")
    return {"ok": not missing, "missing": missing,
            "note": "GA5 fail-closed: any missing hardening => config REJECTED"}


def validate_sshd_config(cfg: Dict) -> Dict:
    missing = []
    if not cfg.get("password_auth_disabled"):
        missing.append("password_auth_disabled")
    if not cfg.get("key_auth_only"):
        missing.append("key_auth_only")
    if not cfg.get("root_login_restricted") and cfg.get("root_login") not in ("prohibit-password", "no"):
        missing.append("root_login_restricted")
    return {"ok": not missing, "missing": missing}


# --------------------------------------------------------------------------
# GA6 — paper-first invariant (rc=7 compatible)
# --------------------------------------------------------------------------

def assert_no_order_path() -> Dict:
    """Machine-checkable: this module defines NO broker/order send function."""
    import inspect
    orderish = ("send_order", "place_order", "submit_order", "post_order")
    bad = [n for n, _ in inspect.getmembers(_module(), inspect.isfunction)
           if any(p in n.lower() for p in orderish)]
    return {"no_order_path": not bad, "offenders": bad}


def _module():
    import sys
    return sys.modules[__name__]

#!/usr/bin/env python3
"""v47.1 UC3/UF7 — POSITION SIZING + DD-CONTROL (LOCKED, R109): pure logic, no IO.

  risk_usd(equity, risk_frac)            — fixed-fractional risk per trade.
  lots_from_risk(...)                    — lots such that stop distance x contract
                                           x lots == risk_usd (bounded by broker min/max).
  HeatCap                                — open-risk accounting; refuses new risk beyond cap.
  vol_target_scale(...)                  — vol-targeting multiplier, clamped [0.5, 1.5].
  DDController                           — UF7: de-risk 50% at DD>=10%, pause new entries at
                                           DD>=12.5%, resume only after DD<8%. LOCKED constants.
"""
from __future__ import annotations

RISK_FRAC_DEFAULT = 0.0025          # 0.25% per trade (campaign convention)
HEAT_CAP_FRAC = 0.01                # 1.0% total open risk cap
DERISK_DD = 10.0                    # % — start de-risking
PAUSE_DD = 12.5                     # % — pause new entries
RESUME_DD = 8.0                     # % — resume only below this
DERISK_FACTOR = 0.5                 # halve risk while in de-risk band
VOL_TARGET_MIN, VOL_TARGET_MAX = 0.5, 1.5


def risk_usd(equity, risk_frac=RISK_FRAC_DEFAULT):
    if equity <= 0:
        raise ValueError("equity must be > 0")
    if not (0 < risk_frac <= 0.02):
        raise ValueError("risk_frac must be in (0, 0.02] — no bar raising (R10)")
    return equity * risk_frac


def lots_from_risk(risk_usd_, stop_distance, contract_size, price,
                   lots_min=0.01, lots_max=100.0):
    """lots = risk_usd / (stop_distance * contract_size) — price-denominated stops."""
    if stop_distance <= 0 or contract_size <= 0 or price <= 0:
        raise ValueError("stop_distance/contract_size/price must be > 0")
    raw = risk_usd_ / (stop_distance * contract_size)
    return max(lots_min, min(raw, lots_max))


class HeatCap:
    def __init__(self, equity, cap_frac=HEAT_CAP_FRAC):
        self.equity = float(equity)
        self.cap_frac = float(cap_frac)
        self.open_risk = 0.0

    @property
    def cap_usd(self):
        return self.equity * self.cap_frac

    def try_add(self, risk_usd_):
        """Return True and add risk if it fits under the cap; else False (refuse)."""
        if self.open_risk + risk_usd_ > self.cap_usd + 1e-12:
            return False
        self.open_risk += risk_usd_
        return True

    def release(self, risk_usd_):
        self.open_risk = max(self.open_risk - risk_usd_, 0.0)


def vol_target_scale(realized_vol, target_vol, vmin=VOL_TARGET_MIN, vmax=VOL_TARGET_MAX):
    """Multiplier = target/realized, clamped. Zero realized vol -> vmin (conservative)."""
    if realized_vol is None or realized_vol <= 0:
        return vmin
    return max(vmin, min(target_vol / realized_vol, vmax))


class DDController:
    """UF7 locked rule. dd_pct = current drawdown percent from equity peak."""
    state = "NORMAL"  # NORMAL | DERISK | PAUSED

    def __init__(self):
        self.state = "NORMAL"

    def update(self, dd_pct):
        dd = float(dd_pct)
        if self.state == "NORMAL":
            if dd >= PAUSE_DD:
                self.state = "PAUSED"
            elif dd >= DERISK_DD:
                self.state = "DERISK"
        elif self.state == "DERISK":
            if dd >= PAUSE_DD:
                self.state = "PAUSED"
            elif dd < RESUME_DD:
                self.state = "NORMAL"
        elif self.state == "PAUSED":
            if dd < RESUME_DD:
                self.state = "NORMAL"
            elif dd < DERISK_DD:
                # hysteresis: stay PAUSED until full resume threshold (never partial-resume from pause)
                self.state = "PAUSED"
        return self.state

    def risk_multiplier(self):
        return DERISK_FACTOR if self.state == "DERISK" else (0.0 if self.state == "PAUSED" else 1.0)

    def may_enter(self):
        return self.state != "PAUSED"

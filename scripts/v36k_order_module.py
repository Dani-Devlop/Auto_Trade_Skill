#!/usr/bin/env python3
"""PHASE 3K (v36) HB5 MOCK ORDER MODULE — structural rc=7 locks.

This module is the ONLY order path in the v36k demo pipeline rehearsal and it
is MOCK-ONLY:

  - If env ATS_ALLOW_REAL_ORDERS is set to ANY value -> exit 7 immediately.
  - place_order/close_all execute NO transport whatsoever: there is no broker
    client import in this file (no MetaTrader5, no sockets), the fill is a
    deterministic arithmetic object, and every action is appended to the
    tamper-evident journal chain via the caller-provided `append` callable.
  - If mode is ever not "MOCK" -> RefusalError (rc=7 path), never a real call.

R59: pipeline proof runs in MOCK; demo activation itself remains LOCKED (R49).
"""
from __future__ import annotations

import os
import sys

if os.environ.get("ATS_ALLOW_REAL_ORDERS"):
    sys.stderr.write("FATAL rc=7: ATS_ALLOW_REAL_ORDERS set; order module is "
                     "MOCK-ONLY (R59/R52)\n")
    sys.exit(7)

MODE = "MOCK"


class RefusalError(RuntimeError):
    """Raised on any non-MOCK request — the rc=7 code path."""


def _guard(mode: str):
    if MODE != "MOCK" or mode != "MOCK":
        raise RefusalError("rc=7: order module is MOCK-ONLY; non-MOCK request "
                           "refused structurally (no transport exists)")


def place_order(append, *, signal_key: str, symbol: str, side: str,
                lots: float, price: float, sl: float, tp: float,
                equity: float, risk_frac: float) -> dict:
    """MOCK fill: deterministic arithmetic only; journal-chained event."""
    _guard("MOCK")
    return append({
        "event": "ORDER_PLACE",
        "mode": "MOCK",
        "key": signal_key,
        "symbol": symbol,
        "side": side,
        "lots": round(float(lots), 4),
        "price": round(float(price), 6),
        "sl": round(float(sl), 6),
        "tp": round(float(tp), 6),
        "equity_before": round(float(equity), 4),
        "risk_frac": float(risk_frac),
    })


def close_all(append, *, positions: list, reason: str,
              prices: dict | None = None) -> list:
    """MOCK flatten: deterministic closes; journal-chained events."""
    _guard("MOCK")
    out = []
    for p in positions:
        px = (prices or {}).get(p["symbol"], p["entry"])
        out.append(append({
            "event": "ORDER_CLOSE",
            "mode": "MOCK",
            "key": p["key"],
            "symbol": p["symbol"],
            "side": p["side"],
            "exit_price": round(float(px), 6),
            "reason": reason,
        }))
    return out

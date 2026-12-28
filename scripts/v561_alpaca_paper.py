#!/usr/bin/env python3
"""PHASE 6C-FULL (v56.1) — RD3 Alpaca PAPER connector for crypto-paper (CP).

Borrowed from ATL (secondary-only, additive). HARD FAIL-CLOSED:
  - no API keys present => connect() raises PermissionError (disabled);
  - PAPER endpoint only (https://paper-api.alpaca.markets) — the live endpoint
    string appears NOWHERE in this module;
  - no order is ever sent by this module in the campaign: place_order() exists
    ONLY as a documented stub that raises (owner words CONNECT LIVE / AUTONOMOUS
    DEMO are required even before this connector could be considered);
  - rc=7 compatible; never summed with historical counters.
"""
from __future__ import annotations

import os
from typing import Dict, Optional

PAPER_BASE_URL = "https://paper-api.alpaca.markets"  # PAPER ONLY (by design)


def credentials_present() -> bool:
    return bool(os.environ.get("APCA_API_KEY_ID")) and \
        bool(os.environ.get("APCA_API_SECRET_KEY"))


def connect() -> Dict:
    """Return a paper-only session descriptor. Fail-closed without keys."""
    if not credentials_present():
        raise PermissionError(
            "ALPACA_KEYS_ABSENT: connector disabled (fail-closed). "
            "No keys are provided by the campaign; this is by design.")
    return {"base_url": PAPER_BASE_URL, "paper_only": True,
            "key_id_tail": os.environ["APCA_API_KEY_ID"][-4:]}


def place_order(*_a, **_k) -> Dict:
    """STUB THAT ALWAYS RAISES — the campaign is rc=7 paper-first; no order
    code paths exist until owner words unlock demo (and then via the
    executor's own guarded path, never this connector)."""
    raise RuntimeError(
        "ORDER_CODE_PATH_LOCKED: rc=7 campaign; pass-set=0; owner words "
        "required (CONNECT MT5/AUTONOMOUS DEMO). This connector never sends "
        "orders (RD3 stub).")


def get_account_stub() -> Dict:
    """Descriptor only; performs NO network call (no keys in campaign)."""
    return {"paper_only": True, "mode": "CP (crypto-paper reference)",
            "network_call_made": False}

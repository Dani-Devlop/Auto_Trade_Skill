"""MetaTrader 5 bridge (§12): MetaTrader5 python lib or MetaTrader MCP server.

- Credentials come ONLY from local .env via env vars (MT5_LOGIN, MT5_PASSWORD,
  MT5_SERVER, optional read-only MT5_INVESTOR) — never hardcoded, never logged.
- Hedging + netting modes supported; demo-first (CONFIG runtime mode gates live).
- The MetaTrader5 package is Windows-only; on Linux sandboxes this bridge
  reports available() == False and the paper broker is used instead (§S5).
"""
from __future__ import annotations

import os
from typing import List, Optional

from models import Candle

TIMEFRAMES = {"M1": 1, "M5": 5, "M15": 15, "H1": 16385, "H4": 16388, "D1": 16408, "W1": 32769}


def _mask(value: str | None) -> str:
    if not value:
        return "(empty)"
    if len(value) <= 6:
        return "****"
    return value[:4] + "****" + value[-3:]


class MT5Bridge:
    """Thin, injectable wrapper. Tests pass a fake module (mocked, offline)."""

    def __init__(self, mt5_module=None, env: Optional[dict] = None):
        self._mt5 = mt5_module
        self.env = env if env is not None else dict(os.environ)
        self.connected = False
        self._account_info = {}

    def available(self) -> bool:
        if self._mt5 is not None:
            return True
        try:
            import MetaTrader5  # noqa: F401
            return True
        except ImportError:
            return False

    def _module(self):
        if self._mt5 is None:
            import MetaTrader5  # noqa: F401
            self._mt5 = MetaTrader5
        return self._mt5

    def connect(self, login: Optional[int] = None, password: Optional[str] = None,
                server: Optional[str] = None, terminal_path: Optional[str] = None) -> dict:
        """Connect using env credentials by default. NEVER logs the password."""
        mt5 = self._module()
        login = login if login is not None else int(self.env.get("MT5_LOGIN", "0") or 0)
        password = password if password is not None else self.env.get("MT5_PASSWORD", "")
        server = server if server is not None else self.env.get("MT5_SERVER", "")
        ok_init = mt5.initialize(terminal_path) if terminal_path else mt5.initialize()
        if not ok_init:
            err = mt5.last_error() if hasattr(mt5, "last_error") else ("", "")
            return {"ok": False, "error": "initialize failed: %s" % (err[0] if err else "")}
        ok_login = mt5.login(login, password=password, server=server)
        if not ok_login:
            return {"ok": False, "error": "login failed for login=%s server=%s (credentials never logged)"
                                            % (_mask(str(login)), server)}
        info = mt5.account_info()
        self.connected = True
        self._account_info = {"login": getattr(info, "login", login), "server": server,
                              "margin_mode": getattr(info, "margin_mode", "hedging"),
                              "leverage": getattr(info, "leverage", 100),
                              "balance": getattr(info, "balance", 0.0)}
        return {"ok": True, "account": {k: v for k, v in self._account_info.items()}}

    def order_send_bracket(self, symbol: str, side: str, layers: List[dict],
                           dry_run: bool = True) -> List[dict]:
        """Map per-layer bracket orders to MT5 requests. dry_run=True returns the
        request dicts without sending (paper-first; live needs typed approval)."""
        mt5 = self._module()
        requests = []
        for i, layer in enumerate(layers):
            req = {
                "action": mt5.TRADE_ACTION_DEAL,
                "symbol": symbol,
                "volume": round(float(layer["notional"]) / 100000.0, 2),  # lots
                "type": mt5.ORDER_TYPE_BUY if side == "long" else mt5.ORDER_TYPE_SELL,
                "price": float(layer["entry"]),
                "sl": float(layer["sl"]),
                "tp": float(layer["tp"]),
                "deviation": 20,
                "magic": 20261205,
                "comment": "chart-surgeon L%d" % (i + 1),
                "type_time": mt5.ORDER_TIME_GTC,
                "type_filling": mt5.ORDER_FILLING_IOC,
            }
            if dry_run:
                requests.append({"dry_run": True, "request": req})
                continue
            result = mt5.order_send(req)
            if result is None or getattr(result, "retcode", None) not in (10009, 10008):  # PLACED/DONE
                raise RuntimeError("order_send failed retcode=%s comment=%s" %
                                   (getattr(result, "retcode", None), req["comment"]))
            requests.append({"dry_run": False, "request": req,
                             "retcode": getattr(result, "retcode", None),
                             "order": getattr(result, "order", None)})
        return requests

    def copy_rates(self, symbol: str, timeframe: str, count: int,
                   ts_start: int = 0) -> List[Candle]:
        mt5 = self._module()
        tf = TIMEFRAMES.get(timeframe)
        if tf is None:
            raise ValueError("unsupported timeframe %s" % timeframe)
        rates = mt5.copy_rates_from_pos(symbol, tf, 0, count)
        out = []
        for r in rates or []:
            out.append(Candle(ts=float(getattr(r, "time", 0)), open=float(r.open),
                              high=float(r.high), low=float(r.low), close=float(r.close),
                              volume=float(getattr(r, "tick_volume", 0) or 0)))
        return out

    def investor_mode(self) -> bool:
        """§S6: the investor password is read-only monitoring; never for orders."""
        return bool(self.env.get("MT5_INVESTOR"))

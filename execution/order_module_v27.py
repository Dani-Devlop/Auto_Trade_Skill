#!/usr/bin/env python3
"""v27.1 B5 — ORDER-EXECUTION MODULE (BUILD ONLY, LOCKED — R14).

Pre-built so demo execution is IMMEDIATE on promotion. NEVER enables itself:
  * OrderGate returns rc=7 unless pass_set > 0 AND owner_connect_mt5 is True AND
    the demo-ladder stage >= 1 (R11). pass_set defaults to 0 (locked).
  * The real ZMQ transport class exists but raises LockError unless the gate is
    open AND allow_real=True; the default transport is a scripted MOCK.
  * TRADE wire schema VERBATIM from device EA source (Include/ejtraderMT/Broker.mqh,
    fetched read-only 2026-12-17): {"action":"TRADE","actionType":"ORDER_TYPE_BUY|"
    "ORDER_TYPE_SELL|ORDER_TYPE_BUY_LIMIT|ORDER_TYPE_SELL_LIMIT|ORDER_TYPE_BUY_STOP|"
    "ORDER_TYPE_SELL_STOP","symbol","id","volume","stoploss","takeprofit","price",
    "deviation","comment","expiration"} — market orders fill at server ASK/BID.
  * Risk manager: per-trade rung 0.10%-0.25% (default 0.10%), max open 3, max daily
    loss 1% (day halt), kill-switch (armed persists). Journal: JSONL, seq + prev-hash.
NO orders are sent by this build. Unit tests use the mock transport only.
"""
from __future__ import annotations
import datetime as dt
import hashlib
import json
import pathlib
from dataclasses import dataclass, field
from typing import Optional

RC_LOCKED = 7  # R1/R14: nothing executes while pass-set=0


class LockError(RuntimeError):
    pass


# --------------------------------------------------------------- gate --
@dataclass
class OrderGate:
    pass_set: int = 0                 # locked default; set >0 ONLY by owner word (V8 path)
    owner_connect_mt5: bool = False   # owner word CONNECT MT5 / AUTONOMOUS DEMO
    demo_stage: int = 0               # 0 paper, 1 demo-real, 2 demo-campaign, 3 live
    live_mode: bool = False           # R11: live requires separate owner word + stage 3

    def evaluate(self) -> tuple[bool, int, str]:
        if self.pass_set <= 0:
            return False, RC_LOCKED, "pass-set=0 (R1): nothing executes"
        if not self.owner_connect_mt5:
            return False, RC_LOCKED, "owner CONNECT MT5 word absent"
        if self.demo_stage < 1:
            return False, RC_LOCKED, "demo ladder stage < 1 (R11: demo before live)"
        if self.live_mode and self.demo_stage < 3:
            return False, RC_LOCKED, "live blocked: ladder stage < 3 (R11)"
        return True, 0, "gate open"


# ------------------------------------------------------- risk manager --
@dataclass
class RiskConfig:
    rung_frac_min: float = 0.001      # 0.10% per trade
    rung_frac_max: float = 0.0025     # 0.25% per trade (ladder upper rung)
    max_open_positions: int = 3
    max_daily_loss_frac: float = 0.01  # 1% equity
    equity0: float = 3000.0


@dataclass
class RiskState:
    day_key: str = ""
    day_pnl_frac: float = 0.0
    open_positions: dict = field(default_factory=dict)
    kill_switch: bool = False


class RiskManager:
    def __init__(self, cfg: RiskConfig, state: Optional[RiskState] = None):
        self.cfg = cfg
        self.state = state or RiskState()

    def _today(self) -> str:
        return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")

    def _roll_day(self):
        tk = self._today()
        if self.state.day_key != tk:
            self.state.day_key = tk
            self.state.day_pnl_frac = 0.0

    def arm_kill_switch(self, reason: str) -> dict:
        self.state.kill_switch = True
        return {"event": "kill_switch_armed", "reason": reason,
                "utc": dt.datetime.now(dt.timezone.utc).isoformat()}

    def disarm_kill_switch(self, reason: str, owner_word: bool = False) -> dict:
        if not owner_word:
            raise LockError("kill-switch disarm requires owner word")
        self.state.kill_switch = False
        return {"event": "kill_switch_disarmed", "reason": reason,
                "utc": dt.datetime.now(dt.timezone.utc).isoformat()}

    def can_open(self, symbol: str, risk_frac: float, dedupe_key: str) -> tuple[bool, str, dict]:
        self._roll_day()
        ev = {"check": "can_open", "symbol": symbol, "risk_frac": risk_frac,
              "dedupe_key": dedupe_key, "utc": dt.datetime.now(dt.timezone.utc).isoformat()}
        if self.state.kill_switch:
            return False, "kill-switch armed (halt-all)", ev
        if self.state.day_pnl_frac <= -self.cfg.max_daily_loss_frac:
            return False, "daily loss limit %.1f%% hit (day halted)" % (100 * self.cfg.max_daily_loss_frac), ev
        if not (self.cfg.rung_frac_min - 1e-12 <= risk_frac <= self.cfg.rung_frac_max + 1e-12):
            return False, "risk_frac %.4f outside ladder [%.4f, %.4f]" % (
                risk_frac, self.cfg.rung_frac_min, self.cfg.rung_frac_max), ev
        if symbol in self.state.open_positions:
            return False, "already open: %s" % symbol, ev
        if len(self.state.open_positions) >= self.cfg.max_open_positions:
            return False, "max open positions %d reached" % self.cfg.max_open_positions, ev
        return True, "ok", ev

    def register_open(self, symbol: str, dedupe_key: str) -> None:
        self.state.open_positions[symbol] = {"dedupe_key": dedupe_key,
                                             "opened_utc": dt.datetime.now(dt.timezone.utc).isoformat()}

    def register_close(self, symbol: str, pnl_frac: float) -> dict:
        pos = self.state.open_positions.pop(symbol, None)
        self._roll_day()
        self.state.day_pnl_frac += pnl_frac
        ev = {"event": "closed", "symbol": symbol, "pnl_frac": pnl_frac,
              "day_pnl_frac": self.state.day_pnl_frac,
              "halted": self.state.day_pnl_frac <= -self.cfg.max_daily_loss_frac}
        if pos:
            ev["opened_utc"] = pos.get("opened_utc")
        if ev["halted"] and not self.state.kill_switch:
            ev["kill_switch_armed_auto"] = self.arm_kill_switch("daily loss limit")["event"]
        return ev


# ---------------------------------------------------------- transports --
class MockTransport:
    """Scripted reply transport. NEVER touches a socket."""

    def __init__(self, replies: Optional[list] = None):
        self.replies = list(replies or [])
        self.sent: list[dict] = []

    def send(self, frame: dict) -> dict:
        self.sent.append(json.loads(json.dumps(frame)))
        if self.replies:
            return self.replies.pop(0)
        return {"status": "MOCK_OK", "echo_action": frame.get("action"),
                "echo_actionType": frame.get("actionType"), "order_ticket": None,
                "note": "MOCK — no real order was placed"}


class ZmqRealTransport:
    """REAL ejtraderMT TRADE transport (device-local 15557, UP-LOCAL only).
    Construction requires an OPEN gate verdict + explicit allow_real=True.
    UNTESTED against a live EA (mock-only build); schema verified from EA source."""

    def __init__(self, endpoint: str = "tcp://127.0.0.1:15557", gate_open: bool = False,
                 allow_real: bool = False):
        if not (gate_open and allow_real):
            raise LockError("real transport locked: gate_open=%s allow_real=%s (R14)" % (gate_open, allow_real))
        self.endpoint = endpoint

    def send(self, frame: dict) -> dict:  # pragma: no cover - never enabled in this build
        import zmq  # local import: only reachable when unlocked
        ctx = zmq.Context()
        sock = ctx.socket(zmq.REQ)
        sock.setsockopt(zmq.RCVTIMEO, 10000)
        sock.setsockopt(zmq.LINGER, 0)
        sock.connect(self.endpoint)
        try:
            sock.send_string(json.dumps(frame))
            return json.loads(sock.recv_string())
        finally:
            sock.close(0)
            ctx.term()


def encode_trade_frame(symbol: str, side: str, volume_lots: float, stoploss: float,
                       takeprofit: float, deviation: int = 20, comment: str = "",
                       order_id: int = 0, price: float = 0.0, expiration: int = 0) -> dict:
    """VERBATIM schema per Include/ejtraderMT/Broker.mqh (device, read 2026-12-17)."""
    at = "ORDER_TYPE_BUY" if side == "buy" else "ORDER_TYPE_SELL"
    if side.endswith("_limit") or side.endswith("_stop"):
        at = "ORDER_TYPE_" + side.upper()
    return {"action": "TRADE", "actionType": at, "symbol": symbol, "id": int(order_id),
            "volume": float(volume_lots), "stoploss": float(stoploss),
            "takeprofit": float(takeprofit), "price": float(price),
            "deviation": int(deviation), "comment": str(comment)[:40],
            "expiration": int(expiration)}


# ------------------------------------------------------------- journal --
class OrderJournal:
    """Append-only JSONL with seq + prev-line sha256 (tamper-evident chain)."""

    def __init__(self, path: pathlib.Path):
        self.path = pathlib.Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._seq = 0
        self._prev = "0" * 64
        if self.path.exists():
            for line in self.path.read_text().splitlines():
                if line.strip():
                    rec = json.loads(line)
                    self._seq = rec["seq"]
                    self._prev = rec["hash"]

    def append(self, kind: str, payload: dict) -> dict:
        self._seq += 1
        body = json.dumps({"seq": self._seq, "kind": kind, "payload": payload}, sort_keys=True)
        h = hashlib.sha256((self._prev + body).encode()).hexdigest()
        rec = {"seq": self._seq, "kind": kind, "payload": payload,
               "prev": self._prev, "hash": h,
               "utc": dt.datetime.now(dt.timezone.utc).isoformat()}
        with open(self.path, "a") as fh:
            fh.write(json.dumps(rec, sort_keys=True) + "\n")
        self._prev = h
        return rec


# ----------------------------------------------------------- executor --
class OrderExecutor:
    """Gate -> risk -> encode -> transport -> journal. Dedupe idempotent."""

    def __init__(self, gate: OrderGate, risk: RiskManager, transport,
                 journal: OrderJournal):
        self.gate = gate
        self.risk = risk
        self.transport = transport
        self.journal = journal
        self._seen: set[str] = set()

    def submit(self, symbol: str, side: str, risk_frac: float, equity: float,
               entry: float, stop: float, take_profit: float = 0.0,
               dedupe_key: str = "", volume_lots: Optional[float] = None,
               comment: str = "ats-v27") -> dict:
        allowed, rc, reason = self.gate.evaluate()
        self.journal.append("gate", {"allowed": allowed, "rc": rc, "reason": reason,
                                     "pass_set": self.gate.pass_set})
        if not allowed:
            return {"submitted": False, "rc": rc, "reason": reason}
        if dedupe_key and dedupe_key in self._seen:
            self.journal.append("dedupe", {"dedupe_key": dedupe_key, "action": "reject"})
            return {"submitted": False, "rc": 6, "reason": "duplicate dedupe_key"}
        ok, why, ev = self.risk.can_open(symbol, risk_frac, dedupe_key)
        self.journal.append("risk", ev | {"ok": ok, "why": why})
        if not ok:
            return {"submitted": False, "rc": 5, "reason": why}
        risk_amount = equity * risk_frac
        if volume_lots is None:
            volume_lots = 0.01  # minimum lot; sizing finalized at ladder stage 1 wiring
        frame = encode_trade_frame(symbol, side, volume_lots, stop, take_profit,
                                   comment=comment, order_id=abs(hash(dedupe_key)) % 10**9,
                                   price=entry)
        reply = self.transport.send(frame)
        self.journal.append("order", {"frame": frame, "reply": reply})
        if reply.get("status") in ("MOCK_OK", "OK") or "error" not in reply:
            self.risk.register_open(symbol, dedupe_key)
            if dedupe_key:
                self._seen.add(dedupe_key)
        return {"submitted": True, "rc": 0, "frame": frame, "reply": reply}

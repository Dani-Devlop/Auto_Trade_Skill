#!/usr/bin/env python3
"""v47.1 UC2 — ORDER MODULE HARDENING (LOCKED, R109): pure logic, no IO, no orders.

Components:
  OrderIdempotency   — same client order id MUST return the recorded result, never
                       double-place (idempotency key = (client_id) -> outcome).
  RetryBackoff       — transient failures retried with exponential backoff up to
                       max_retries; non-transient (reject) codes NEVER retried.
  PartialFillAccumulator — tracks filled qty vs requested; order completes only
                       when cumulative filled >= requested; exposes remaining().
  RejectHandler      — maps reject reasons to policy actions (halt / requote / drop).

MOCK-ONLY by construction: no transport, no sockets. Real placement stays in the
bridge under pass_set>0 gating (R1/R16/R26); this module only hardens bookkeeping.
"""
from __future__ import annotations

import time


class DuplicateOrderError(Exception):
    """Same client_id already resolved with a DIFFERENT outcome — refuse to replay."""


class OrderIdempotency:
    def __init__(self):
        self._seen = {}

    def place(self, client_id, outcome):
        """Record an outcome for client_id. Returns (replayed, outcome)."""
        if client_id in self._seen:
            prior = self._seen[client_id]
            if prior != outcome:
                raise DuplicateOrderError(
                    "client_id %r prior outcome %r != new %r" % (client_id, prior, outcome))
            return True, outcome
        self._seen[client_id] = outcome
        return False, outcome

    def known(self, client_id):
        return client_id in self._seen

    def outcome(self, client_id):
        return self._seen.get(client_id)


TRANSIENT_CODES = {"TIMEOUT", "REQUOTE", "CONNECTION_LOST", "PRICE_OFF"}
FATAL_CODES = {"INVALID_SYMBOL", "INVALID_VOLUME", "MARKET_CLOSED",
               "NO_MONEY", "TRADE_DISABLED", "LONGS_DISABLED", "SHORTS_DISABLED"}


class RetryBackoff:
    def __init__(self, max_retries=3, base_delay_s=0.5, factor=2.0, max_delay_s=8.0,
                 sleeper=time.sleep):
        self.max_retries = max_retries
        self.base_delay_s = base_delay_s
        self.factor = factor
        self.max_delay_s = max_delay_s
        self._sleep = sleeper

    def run(self, fn, classify):
        """fn() -> (code, result). classify(code) in {'transient','fatal','ok'}."""
        delay = self.base_delay_s
        attempts = 0
        while True:
            code, result = fn()
            attempts += 1
            kind = classify(code)
            if kind == "ok":
                return {"attempts": attempts, "code": code, "result": result, "retried": attempts - 1}
            if kind == "fatal" or attempts > self.max_retries:
                return {"attempts": attempts, "code": code, "result": result,
                        "retried": attempts - 1, "gave_up": True}
            self._sleep(min(delay, self.max_delay_s))
            delay *= self.factor


class PartialFillAccumulator:
    def __init__(self, requested_qty):
        self.requested_qty = float(requested_qty)
        self.filled_qty = 0.0

    def add(self, qty):
        if qty < 0:
            raise ValueError("fill qty must be >= 0")
        self.filled_qty = min(self.filled_qty + float(qty), self.requested_qty)

    @property
    def complete(self):
        return self.filled_qty >= self.requested_qty - 1e-12

    def remaining(self):
        return max(self.requested_qty - self.filled_qty, 0.0)


class RejectHandler:
    """Policy: MARKET_CLOSED/TRADE_DISABLED/etc -> drop (no retry);
    PRICE_OFF/REQUOTE -> requote allowed once then drop; others fatal -> drop."""

    def __init__(self, max_requotes=1):
        self.max_requotes = max_requotes
        self.requotes = 0

    def handle(self, code):
        if code in FATAL_CODES:
            return "drop"
        if code in ("PRICE_OFF", "REQUOTE"):
            if self.requotes < self.max_requotes:
                self.requotes += 1
                return "requote"
            return "drop"
        if code in TRANSIENT_CODES:
            return "retry"
        return "drop"

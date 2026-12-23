"""v47.1 UC2 — order module hardening: idempotency, retry/backoff, partial fills, rejects."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import pytest  # noqa: E402

from v471_order_hardening import (DuplicateOrderError, OrderIdempotency,  # noqa: E402
                                  PartialFillAccumulator, RejectHandler, RetryBackoff)


def test_idempotent_same_outcome_replays_once():
    idem = OrderIdempotency()
    first_replay, r1 = idem.place("c1", {"status": "FILLED", "ticket": 7})
    second_replay, r2 = idem.place("c1", {"status": "FILLED", "ticket": 7})
    assert first_replay is False and second_replay is True
    assert r1 == r2


def test_idempotent_conflicting_outcome_refused():
    idem = OrderIdempotency()
    idem.place("c1", {"status": "FILLED", "ticket": 7})
    with pytest.raises(DuplicateOrderError):
        idem.place("c1", {"status": "FILLED", "ticket": 99})


def test_idempotent_unknown_and_outcome():
    idem = OrderIdempotency()
    assert not idem.known("zz")
    idem.place("zz", "REJECTED")
    assert idem.known("zz") and idem.outcome("zz") == "REJECTED"


def test_retry_backoff_retries_transient_then_ok():
    sleeps = []
    rb = RetryBackoff(max_retries=3, base_delay_s=0.1, sleeper=sleeps.append)
    seq = [("TIMEOUT", None), ("TIMEOUT", None), ("OK", "x")]
    it = iter(seq)
    res = rb.run(lambda: next(it), lambda c: "ok" if c == "OK" else "transient")
    assert res["attempts"] == 3 and res["retried"] == 2 and res["result"] == "x"
    assert sleeps == [0.1, 0.2]  # exponential


def test_retry_backoff_fatal_never_retried():
    rb = RetryBackoff(max_retries=5, base_delay_s=0.1, sleeper=lambda _s: None)
    res = rb.run(lambda: ("NO_MONEY", None), lambda c: "fatal" if c == "NO_MONEY" else "ok")
    assert res["attempts"] == 1 and res.get("gave_up") is True


def test_retry_backoff_gives_up_after_max():
    sleeps = []
    rb = RetryBackoff(max_retries=2, base_delay_s=0.1, sleeper=sleeps.append)
    res = rb.run(lambda: ("CONNECTION_LOST", None), lambda c: "transient")
    assert res["attempts"] == 3 and res.get("gave_up") is True  # 1 initial + 2 retries
    assert len(sleeps) == 2


def test_retry_backoff_delay_capped():
    sleeps = []
    rb = RetryBackoff(max_retries=10, base_delay_s=1.0, factor=10.0,
                      max_delay_s=2.0, sleeper=sleeps.append)
    rb.run(lambda: ("TIMEOUT", None), lambda c: "transient" if c == "TIMEOUT" else "ok")
    assert all(s <= 2.0 for s in sleeps)


def test_partial_fill_accumulates_and_completes():
    acc = PartialFillAccumulator(3.0)
    acc.add(1.0)
    assert not acc.complete and acc.remaining() == 2.0
    acc.add(1.5)
    assert not acc.complete
    acc.add(0.5)
    assert acc.complete and acc.remaining() == 0.0


def test_partial_fill_capped_and_negative_refused():
    acc = PartialFillAccumulator(2.0)
    acc.add(5.0)  # overfill clamped
    assert acc.filled_qty == 2.0
    with pytest.raises(ValueError):
        acc.add(-1.0)


def test_reject_handler_fatal_drops():
    rh = RejectHandler()
    assert rh.handle("INVALID_VOLUME") == "drop"
    assert rh.handle("MARKET_CLOSED") == "drop"


def test_reject_handler_requote_budget_shared_then_drop():
    rh = RejectHandler(max_requotes=1)
    assert rh.handle("REQUOTE") == "requote"
    assert rh.handle("PRICE_OFF") == "drop"   # budget consumed by the first requote
    assert rh.handle("REQUOTE") == "drop"     # budget exhausted


def test_reject_handler_transient_routes_to_retry():
    rh = RejectHandler()
    assert rh.handle("TIMEOUT") == "retry"
    assert rh.handle("CONNECTION_LOST") == "retry"


def test_reject_handler_unknown_drops_conservative():
    rh = RejectHandler()
    assert rh.handle("SOMETHING_NEW") == "drop"

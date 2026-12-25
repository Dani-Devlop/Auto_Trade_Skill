#!/usr/bin/env python3
"""v48-FULL SE1: RUNTIME import pins (I-48.2 lesson) — source-text pins cannot
catch runtime variable clobber (a duplicated assignment line silently overwrote
TRACK_GC_FORWARD_START_UTC for ~12h while the text pin still passed).
These pins import the executor module and assert RUNTIME values fail-closed."""
import calendar
import importlib.util
import pathlib
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load_executor():
    spec = importlib.util.spec_from_file_location(
        "v14_executor_runtime_pin", ROOT / "scripts" / "v14_executor.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_runtime_gc_pin_utc():
    m = _load_executor()
    assert m.TRACK_GC_FORWARD_START_UTC == "2026-12-24T22:12:11Z", (
        "runtime GC pin drifted: %r (I-48.2 class: var clobber)" % m.TRACK_GC_FORWARD_START_UTC)


def test_runtime_gc_fwd_start_epoch():
    m = _load_executor()
    want = calendar.timegm(time.strptime("2026-12-24T22:12:11Z", "%Y-%m-%dT%H:%M:%SZ"))
    assert m.TRACK_GC_FWD_START == want, (
        "runtime GC epoch drifted: %r != %r" % (m.TRACK_GC_FWD_START, want))


def test_runtime_db_pin_utc():
    m = _load_executor()
    assert m.TRACK_DB_FORWARD_START_UTC == "2026-12-24T18:44:19Z", (
        "runtime DB pin drifted: %r" % m.TRACK_DB_FORWARD_START_UTC)


def test_runtime_gc_db_pins_distinct():
    m = _load_executor()
    assert m.TRACK_GC_FORWARD_START_UTC != m.TRACK_DB_FORWARD_START_UTC, (
        "GC and DB pins collapsed to one value (I-48.2 clobber signature)")


def test_runtime_composition_arg_order():
    """I-48.2 display-shift signature: GC arg must come right after DB in the
    composition format args (source-text scan of the call site)."""
    src = (ROOT / "scripts" / "v14_executor.py").read_text()
    i_db = src.index('TRACK_DB_FORWARD_START_UTC or "UNBOUND",')
    i_gc = src.index('TRACK_GC_FORWARD_START_UTC or "UNBOUND",')
    i_t = src.index('TRACK_T_FORWARD_START_UTC or "UNBOUND",')
    assert i_db < i_gc < i_t, "composition arg order regressed (db, gc, t, ...) expected"

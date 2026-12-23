#!/usr/bin/env python3
"""PHASE 3S (v45) SA7 pins — R101 load offload.

Functional tests run the REAL pipeline_loop.sh guard via its self-test hook
(ATS_GUARD_SELFTEST=1) with synthetic loadavg files, so the exact shell code
that ships is what gets exercised. Static pins hold the thresholds and the
group-kill supervisor config. No device, no network, no children spawned.
"""
import pathlib
import subprocess
import tempfile

REPO = pathlib.Path(__file__).resolve().parents[1]
LOOP = REPO / "scripts" / "pipeline_loop.sh"
DEPLOY_CONF = REPO / "deploy" / "supervisord.conf"


def _run_guard(loadavg_line: str, tmp: pathlib.Path):
    loadfile = tmp / f"loadavg_{abs(hash(loadavg_line))}"
    loadfile.write_text(loadavg_line + " 1/2/3 4/5/6\n")
    logd = tmp / f"logd_{abs(hash(loadavg_line))}"
    env = {
        "PATH": "/usr/bin:/bin",
        "ATS_GUARD_SELFTEST": "1",
        "ATS_LOADAVG": str(loadfile),
        "ATS_LOGD": str(logd),
        "ATS_GUARD_TICK_SEC": "0",
    }
    p = subprocess.run(["sh", str(LOOP)], env=env, capture_output=True,
                       text=True, timeout=60)
    logfile = logd / "pipeline_loop.log"
    lines = logfile.read_text().splitlines() if logfile.exists() else []
    return p, [ln.split("] ", 1)[-1] for ln in lines]


def test_guard_defers_above_8_then_fails_open():
    with tempfile.TemporaryDirectory() as td:
        p, events = _run_guard("24.00 21.50 22.29", pathlib.Path(td))
        assert p.returncode == 0, p.stderr
        defers = [e for e in events if e.startswith("GUARD_DEFER ")]
        cap = [e for e in events if e.startswith("GUARD_DEFER_CAP ")]
        assert len(defers) == 5, events           # ticks 0..4, bounded
        assert len(cap) == 1 and "FAILING OPEN" in cap[0], events
        assert "selftest done" in events


def test_guard_warns_between_4_and_8_and_starts():
    with tempfile.TemporaryDirectory() as td:
        p, events = _run_guard("5.50 5.00 4.90", pathlib.Path(td))
        assert p.returncode == 0, p.stderr
        warns = [e for e in events if e.startswith("GUARD_WARN ")]
        assert len(warns) == 1 and "5.5" in warns[0] or "5.50" in warns[0], events
        assert not any(e.startswith("GUARD_DEFER") for e in events), events
        assert "selftest done" in events


def test_guard_silent_below_4():
    with tempfile.TemporaryDirectory() as td:
        p, events = _run_guard("1.20 1.00 0.90", pathlib.Path(td))
        assert p.returncode == 0, p.stderr
        assert not any(e.startswith("GUARD_") for e in events), events
        assert "selftest done" in events


def test_selftest_exits_before_state_mutation():
    # the self-test path must exit before pid files / children: script stops at
    # the hook, so nothing after it (child definitions/calls) executes
    with tempfile.TemporaryDirectory() as td:
        tmp = pathlib.Path(td)
        p, events = _run_guard("1.00 1.00 1.00", tmp)
        assert p.returncode == 0
        joined = "\n".join(events)
        assert "pipeline supervisor pid" not in joined
        assert "start collector" not in joined


def test_static_pins_thresholds_and_overrides():
    src = LOOP.read_text()
    assert "GUARD_WARN" in src and "GUARD_DEFER" in src and "GUARD_DEFER_CAP" in src
    assert 'ATS_LOADAVG:-/proc/loadavg' in src
    assert 'ATS_GUARD_TICK_SEC:-60' in src
    assert 'ATS_LOGD:-/root/forward_state/logs' in src
    assert 'ATS_GUARD_SELFTEST' in src
    assert "load_check \"$name\"" in src  # wired into child()
    # thresholds: >8 defer, >4 warn (awk comparisons)
    assert "exit !(" in src and "> 8" in src and "> 4" in src
    assert "-ge 5" in src  # bounded 5 ticks
    # host-load disclosure present
    assert "HOST" in src and "multi-tenant" in src


def test_supervisord_pipeline_group_kill_pinned():
    conf = DEPLOY_CONF.read_text()
    section = conf.split("[program:pipeline]")[1].split("[program:")[0]
    assert "stopasgroup=true" in section, "pipeline must group-kill on stop"
    assert "killasgroup=true" in section
    # R19 lesson comment present
    assert "ORPHANS" in section.upper()

"""v68 IA0 ADDITIVE PINS — durable boot-order contract (R241 / MISSION IA0).

Locks the v68 boot-order upgrade of the device_boot bundle WITHOUT a device:
  dbus=5 -> slim(X)=10 -> envstart=15 (oneshot) -> x11vnc=20 (waits X)
  -> metatrader=30 (waits X+slim.auth in wrapper) ; startretries raised to 20
  for the three X/wine-coupled programs; bounded samplers self-terminate (R97).
Contract upgrade vs v62 pins is DISCLOSED in the v68 checkpoint (values got
STRICTER: higher retry budget + explicit spawn order; no key was removed).
"""
from __future__ import annotations

import importlib.util
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
BOOT = ROOT / "scripts" / "device_boot"


def _read(name: str) -> str:
    return (BOOT / name).read_text()


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name[:-3], BOOT / name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_boot_order_priorities_v68():
    mod = _load("supervisord_boot_patch.py")
    assert mod.VALUES[("dbus", "priority")] == "5"
    assert mod.VALUES[("slim", "priority")] == "10"
    assert mod.VALUES[("envstart", "priority")] == "15"
    assert mod.VALUES[("x11vnc", "priority")] == "20"
    assert mod.VALUES[("metatrader", "priority")] == "30"


def test_startretries_raised_v68():
    mod = _load("supervisord_boot_patch.py")
    assert mod.VALUES[("slim", "startretries")] == "20"
    assert mod.VALUES[("x11vnc", "startretries")] == "20"
    assert mod.VALUES[("metatrader", "startretries")] == "20"
    # carried invariants unchanged
    assert mod.VALUES[("envstart", "autorestart")] == "false"
    assert mod.VALUES[("metatrader", "startsecs")] == "120"
    assert mod.VALUES[("metatrader", "stopasgroup")] == "true"


def test_dbus_managed_section_v68():
    mod = _load("supervisord_boot_patch.py")
    cmd, managed = mod.WRAPPERS["dbus"]
    assert cmd == "/bin/sh /root/dbus-safe.sh"
    assert "priority" in managed
    assert ("dbus", "priority") in mod.VALUES


def test_patch_applies_boot_order_to_conf(tmp_path):
    """End-to-end: a v62-era conf gains the v68 priorities idempotently."""
    import subprocess
    import sys
    mod = _load("supervisord_boot_patch.py")
    conf = tmp_path / "supervisord.conf"
    conf.write_text(
        "[program:dbus]\ncommand=/bin/sh /root/dbus-safe.sh\n\n"
        "[program:slim]\ncommand=/bin/sh /root/slim-safe.sh\npriority=100\n"
        "startretries=10\n\n"
        "[program:metatrader]\ncommand=/bin/sh /root/mt5-run.sh\n"
        "environment=DISPLAY=\":0\"\n"
    )
    rc = subprocess.run([sys.executable, str(BOOT / "supervisord_boot_patch.py"),
                         "--conf", str(conf)], capture_output=True, text=True)
    assert rc.returncode == 0, rc.stdout + rc.stderr
    after = conf.read_text()
    # managed keys updated in place, foreign key (environment) preserved
    assert "environment=DISPLAY=\":0\"" in after
    # v68 values present
    for needle in ("priority=5", "priority=10", "priority=30", "startretries=20"):
        assert needle in after, needle
    # idempotent second run
    rc = subprocess.run([sys.executable, str(BOOT / "supervisord_boot_patch.py"),
                         "--conf", str(conf)], capture_output=True, text=True)
    assert rc.returncode == 0 and "already compliant" in rc.stdout


def test_mt5_run_has_bounded_x_gate_v68():
    t = _read("mt5-run.sh")
    assert "[ $i -lt 120 ]" in t, "mt5-run must self-gate on X <=120s (R241)"
    assert "[ -S /tmp/.X11-unix/X0 ]" in t and "[ -f /var/run/slim.auth ]" in t
    # carried v58/v65 semantics untouched
    assert "error loading chart" in t and "mt5-inject.sh" in t
    assert 'terminal6[4].exe' in t and "wineserver -k" in t


def test_dbus_safe_additive_and_order_free():
    t = _read("dbus-safe.sh")
    assert "exec /usr/bin/dbus-daemon --system --nofork" in t
    for bad in ("kill ", "pkill", "killall",
                "ordersend", "order_send", "tradeaction", "trade_action"):
        assert bad not in t.lower().replace(" ", ""), bad


def test_v68_sampler_bounded_self_terminating_r97():
    t = _read("v68_uptime_sampler.sh")
    assert "[ $i -lt 75 ]" in t, ">=60 samples x 60s required (IA2)"
    assert "self-terminated" in t and "R97" in t
    assert "term_rss_kb" in t and "term_cpu_pct" in t and "p15557" in t
    for bad in ("while true", "crontab", "at -f"):
        assert bad not in t, "no unbounded/scheduled semantics (R97)"


def test_apply_installs_dbus_and_sampler_v68():
    t = _read("apply_boot_bundle.sh")
    assert "dbus-safe.sh" in t
    assert "v68_uptime_sampler.sh" in t
    assert "restart sshd" not in t.lower()

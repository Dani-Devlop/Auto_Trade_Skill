"""v62 RB1 ADDITIVE PINS — boot-stability bundle contract (R227).

These pins lock the DEVICE_BOOT bundle semantics WITHOUT a device:
wrapper safety properties, additive-only supervisord patch behavior,
watchdog fail-closed order-free behavior, drill restart-only semantics.
Nothing here touches strategy code; parity miner==executor unaffected.
"""
from __future__ import annotations

import importlib.util
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
BOOT = ROOT / "scripts" / "device_boot"

ORDER_FORBIDDEN = ("ORDER_SEND", "ORDER_CLOSE", "POSITION_OPEN", "TRADE_ACTION",
                   "order_send", "send_order", "PLACE_ORDER")


def _read(name: str) -> str:
    return (BOOT / name).read_text()


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name[:-3], BOOT / name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---------------- slim-safe ----------------

def test_slim_safe_clears_locks_only_when_no_process():
    t = _read("slim-safe.sh")
    # both rm-f guards MUST be gated by pgrep guards (crash-safe)
    assert t.count("pgrep Xorg") == 1 and t.count("pgrep slim") == 1
    assert "rm -f /tmp/.X0-lock" in t and "rm -f /var/lock/slim.lock" in t
    for bad in ("kill ", "pkill", "killall"):
        assert bad not in t, "slim-safe must never kill processes"


def test_slim_safe_execs_slim():
    assert "exec /usr/bin/slim" in _read("slim-safe.sh")


# ---------------- x11vnc ----------------

def test_x11vnc_bounded_wait_and_flags():
    t = _read("x11vnc-session.sh")
    assert "[ $i -lt 120 ]" in t, "bounded wait <=120s required (R227)"
    assert "-auth /var/run/slim.auth" in t and "exec /usr/bin/x11vnc" in t
    assert "-display :0" in t


# ---------------- envstart oneshot ----------------

def test_envstart_bounded_and_oneshot_semantics():
    t = _read("start_envstart.sh")
    assert "[ $i -lt 60 ]" in t, "bounded wait <=60s"
    assert "exec sleep infinity" in t, "oneshot semantics: no churn after init"
    exec_calls = [ln for ln in t.splitlines()
                  if ln.strip().startswith("winecfg") and not ln.strip().startswith("#")]
    assert len(exec_calls) == 1, "winecfg runs at most once"


# ---------------- supervisord patch ----------------

def test_patch_values_enforce_r227():
    mod = _load("supervisord_boot_patch.py")
    assert mod.VALUES[("envstart", "autorestart")] == "false"
    assert mod.VALUES[("v62_watchdog", "autorestart")] == "true"
    # v68 IA0 CONTRACT UPGRADE (disclosed, R241): startretries RAISED 10 -> 20
    # for the X/wine-coupled programs — stricter, not weaker; boot-order
    # priorities are pinned in test_boot_order_v68.py.
    assert mod.VALUES[("slim", "startretries")] == "20"
    assert mod.VALUES[("x11vnc", "startretries")] == "20"


def test_patch_backup_before_write_and_additive(tmp_path):
    mod = _load("supervisord_boot_patch.py")
    conf = tmp_path / "supervisord.conf"
    conf.write_text(
        "[program:sshd]\ncommand=/usr/sbin/sshd -D\nautorestart=true\n\n"
        "[program:slim]\ncommand=/usr/bin/slim\nautorestart=false\n\n"
        "[program:foreign_app]\ncommand=/bin/foreign\nsomeday=1\n"
    )
    import argparse
    rc = subprocess.run([sys.executable, str(BOOT / "supervisord_boot_patch.py"),
                         "--conf", str(conf), "--dry-run"],
                        capture_output=True, text=True)
    assert rc.returncode == 0, rc.stdout + rc.stderr
    before = conf.read_text()
    rc = subprocess.run([sys.executable, str(BOOT / "supervisord_boot_patch.py"),
                         "--conf", str(conf)], capture_output=True, text=True)
    assert rc.returncode == 0, rc.stdout + rc.stderr
    after = conf.read_text()
    # backup exists (backup-first)
    baks = list(tmp_path.glob("supervisord.conf.bak_v62rb1_*"))
    assert len(baks) == 1 and baks[0].read_text() == before
    # foreign sections byte-identical, managed keys applied
    assert "[program:foreign_app]\ncommand=/bin/foreign\nsomeday=1" in after
    assert "command=/bin/sh /root/slim-safe.sh" in after
    assert "[program:sshd]" in after and "command=/usr/sbin/sshd -D" in after
    # watchdog section created
    assert "[program:v62_watchdog]" in after
    # idempotent second run: no changes, no new backup
    rc = subprocess.run([sys.executable, str(BOOT / "supervisord_boot_patch.py"),
                         "--conf", str(conf)], capture_output=True, text=True)
    assert rc.returncode == 0 and "already compliant" in rc.stdout
    assert len(list(tmp_path.glob("supervisord.conf.bak_v62rb1_*"))) == 1


# ---------------- watchdog ----------------

def test_watchdog_no_order_path():
    t = _read("v62_watchdog.py")
    for bad in ORDER_FORBIDDEN:
        assert bad not in t.lower(), "watchdog must contain no order code"
    # the ONLY recovery action is a supervisor restart of metatrader
    assert '"restart", "metatrader"' in t


def test_watchdog_fail_closed_caps():
    mod = _load("v62_watchdog.py")
    assert mod.RESTART_CAP_PER_EPISODE == 1
    assert mod.REALERT_S >= 600


def test_watchdog_dark_episode_triggers_single_restart(tmp_path, monkeypatch):
    mod = _load("v62_watchdog.py")
    monkeypatch.setattr(mod, "LOG", tmp_path / "w.jsonl")
    monkeypatch.setattr(mod, "ENV_PATH", str(tmp_path / "noenv"))
    sent = []
    monkeypatch.setattr(mod, "tg_send", lambda txt, env: sent.append(txt) or True)
    monkeypatch.setattr(mod, "ports_listening",
                        lambda: {"15557": False, "15558": False})
    monkeypatch.setattr(mod, "supervisor_ok", lambda: True)
    monkeypatch.setattr(mod, "restart_metatrader", lambda: "mock-restart")
    monkeypatch.setattr(mod.time, "sleep", lambda s: None)
    # simulate a long-dark episode: dark_since far in the past
    orig_time = mod.time.time
    monkeypatch.setattr(mod.time, "time", lambda: orig_time() + 10_000)
    sys_argv = sys.argv
    sys.argv = ["v62_watchdog.py", "--once", "--down-limit", "-1"]
    try:
        mod.main()
    finally:
        sys.argv = sys_argv
    assert sent, "dark episode must alert"
    assert any("re-attach attempt" in s for s in sent)
    recs = [l for l in (tmp_path / "w.jsonl").read_text().splitlines() if l.strip()]
    assert any('"REATTACH_ATTEMPT"' in r for r in recs)


def test_watchdog_supervisor_dead_never_restarts(tmp_path, monkeypatch):
    mod = _load("v62_watchdog.py")
    monkeypatch.setattr(mod, "LOG", tmp_path / "w2.jsonl")
    monkeypatch.setattr(mod, "ENV_PATH", str(tmp_path / "noenv"))
    sent = []
    monkeypatch.setattr(mod, "tg_send", lambda txt, env: sent.append(txt) or True)
    monkeypatch.setattr(mod, "ports_listening",
                        lambda: {"15557": False, "15558": False})
    monkeypatch.setattr(mod, "supervisor_ok", lambda: False)
    calls = []
    monkeypatch.setattr(mod, "restart_metatrader",
                        lambda: calls.append(1) or "should-not-be-called")
    sys_argv = sys.argv
    sys.argv = ["v62_watchdog.py", "--once", "--down-limit", "-1"]
    try:
        mod.main()
    finally:
        sys.argv = sys_argv
    assert calls == [], "fail-closed: no restart attempts without supervisor"
    assert any("Owner action required" in s for s in sent)


# ---------------- apply + drill ----------------

def test_apply_script_never_touches_sshd_or_redeploys():
    t = _read("apply_boot_bundle.sh")
    for bad in ("restart sshd", "redeploy", "railway redeploy"):
        assert bad not in t.lower()
    assert "supervisorctl reread" in t and "supervisorctl update" in t


def test_drill_restart_only_and_writes_verdict():
    t = _read("restart_drill.sh")
    assert "restart slim x11vnc metatrader" in t
    for bad in ("redeploy", "DELETE", "rm -rf /"):
        assert bad not in t
    # v64 RA1 honest rewrite (45d7c9e): verdict file renamed v62->v64; the drill
    # got STRICTER, not weaker — contract upgraded accordingly:
    assert "v64_restart_drill.json" in t and '"orders_sent":0' in t
    assert "wineserver -k" in t                    # REAL dirty kill (supervisor
                                                   # stop alone is escaped by wine
                                                   # re-parenting — verbatim evidence)
    assert "terminal64_new_pid_differs" in t       # proves an actual restart happened
    assert "experts_init_after_start" in t         # EA INIT timestamp-gated vs drill start
    assert 'auth_up=1' in t                        # v62 bug (auth_up never set) fixed

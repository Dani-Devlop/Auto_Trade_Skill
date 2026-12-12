"""2I-PERSIST service contract tests (offline, no network).

Pins: persistent forward service (build commands, cycle order, V8 refusal
guard, no-order-code guarantee, heartbeat), MT5 bridge (file-IPC ingest,
byte-offset resume idempotency, symbol admission rules, bars-namespace
isolation, WAITING_FOR_EA honesty), bootstrap script contract (systemd
units, no order code, .env 600), pusher whitelist extension, prereg-MD
epoch erratum, counters untouched.
"""
import gzip
import json
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v14_mt5_bridge as br  # noqa: E402
import v14_pusher as v14p  # noqa: E402
import forward_execution as fe  # noqa: E402

BOOT = ROOT / "scripts" / "v14_vps_bootstrap.sh"


# ---------------------- persistent forward service ---------------------------

def test_service_cycle_order_and_commands():
    assert fe.PLAN_ORDER == ("collector", "executor")
    c = fe.build_cmd("collector")
    e = fe.build_cmd("executor")
    assert c[-2:] == ["--once", "--resume"] and c[-3].endswith("v14_collector.py")
    assert e[-1] == "--once" and e[-2].endswith("v14_executor.py")
    assert "v14_mt5_bridge.py" not in " ".join(c + e)  # bridge is its own unit


def test_service_contains_no_order_code():
    src = (ROOT / "scripts" / "forward_execution.py").read_text()
    for banned in ("order_send", "OrderSend", "place_order", "send_order",
                   "trade.PositionOpen", "requests.post"):
        assert banned not in src
    assert "PAPER" in src and "rc=7" in src or "return 7" in src


def test_service_refuses_order_enabling_env(tmp_path):
    env = {"PATH": "/usr/bin:/bin", "ATS_ALLOW_ORDERS": "1",
           "ATS_FORCE_ORDERS": "1", "HOME": str(tmp_path)}
    r = subprocess.run([sys.executable, str(ROOT / "scripts" /
                                          "forward_execution.py"), "--once"],
                       capture_output=True, text=True, env=env, timeout=60)
    assert r.returncode == 7
    assert "V8 REFUSAL" in (r.stdout + r.stderr)


def test_service_heartbeat_written(tmp_path, monkeypatch):
    hb_path = tmp_path / "forward_service_heartbeat.json"
    monkeypatch.setattr(fe, "HEARTBEAT", hb_path)
    fe.write_heartbeat({"cycles": 3, "collector_rc": 0, "executor_rc": 0,
                        "forward_start_utc": "2026-12-12T16:53:54Z"})
    hb = json.loads(hb_path.read_text())
    assert hb["cycles"] == 3 and "PAPER" in hb["mode"]
    assert hb["forward_start_utc"] == "2026-12-12T16:53:54Z"
    assert hb_path.exists()


# ------------------------------- MT5 bridge ----------------------------------

@pytest.fixture()
def bridge_root(tmp_path):
    """Minimal repo skeleton for bridge --root runs."""
    r = tmp_path / "atsroot"
    (r / "data" / "preregistration").mkdir(parents=True)
    (r / "data" / "forward").mkdir(parents=True)
    (r / "data" / "preregistration" / "prereg_v14.json").write_text(
        json.dumps({"forward_start_utc": "2026-12-12T16:53:54Z",
                    "forward_start_epoch_s": 1797094434}))
    return r


def _ea_file(root: pathlib.Path, rows: list[str]) -> None:
    d = root / "data" / "forward" / "mt5" / "bridge"
    d.mkdir(parents=True, exist_ok=True)
    (d / "M1_XAUUSD.csv").write_text("ts,o,h,l,c,v\n" + "\n".join(rows) + "\n")


def test_bridge_ingest_then_idempotent(bridge_root):
    # rows are forward (>= 1797094434): 2026-12-13 00:00, 00:01, 00:02 UTC
    base = 1797094434 + 86400
    rows = ["%d,2000.1,2001.2,1999.3,2000.5,123" % (base + i * 60)
            for i in range(3)]
    _ea_file(bridge_root, rows)
    for run in range(2):
        r = subprocess.run([sys.executable, str(ROOT / "scripts" /
                                                  "v14_mt5_bridge.py"),
                            "--once", "--root", str(bridge_root)],
                           capture_output=True, text=True, timeout=60)
        assert r.returncode == 0, (r.stdout + r.stderr)[-400:]
    stores = list((bridge_root / "data" / "forward" / "broker").glob("mt5b_XAUUSD_m1_*.csv.gz"))
    assert len(stores) == 1
    with gzip.open(stores[0], "rt") as fh:
        lines = [l for l in fh.read().strip().splitlines() if l]
    assert len(lines) == 3  # idempotent: re-run ingested 0 new rows
    st = json.loads((bridge_root / "data" / "forward" / "mt5_bridge_status.json").read_text())
    assert st["verdict"] == "IDLE" and st["rows_ingested_total"] == 3
    assert st["mode"].startswith("DATA-ONLY")
    man = json.loads((bridge_root / "data" / "forward" / "manifest.json").read_text())
    key = [k for k in man if k.startswith("broker/mt5b_XAUUSD")]
    assert key and man[key[0]]["kind"] == "broker_m1"
    log_lines = (bridge_root / "data" / "forward" / "mt5_ingest_log.jsonl").read_text().strip().splitlines()
    assert len(log_lines) == 2  # one per run, verbatim


def test_bridge_waiting_for_ea_is_honest(bridge_root):
    r = subprocess.run([sys.executable, str(ROOT / "scripts" /
                                              "v14_mt5_bridge.py"),
                        "--once", "--root", str(bridge_root)],
                       capture_output=True, text=True, timeout=60)
    assert r.returncode == 0
    st = json.loads((bridge_root / "data" / "forward" / "mt5_bridge_status.json").read_text())
    assert st["verdict"] == "WAITING_FOR_EA"
    assert "M7" in st["m7_note"] and "nothing faked" in st["m7_note"]
    assert not (bridge_root / "data" / "forward" / "broker").exists() or \
        not list((bridge_root / "data" / "forward" / "broker").glob("*"))


def test_bridge_unmapped_symbol_skipped_verbatim(bridge_root):
    d = bridge_root / "data" / "forward" / "mt5" / "bridge"
    d.mkdir(parents=True, exist_ok=True)
    base = 1797094434 + 86400
    (d / "M1_EURUSD.csv").write_text("ts,o,h,l,c,v\n%d,1.1,1.2,1.0,1.15,10\n" % base)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "v14_mt5_bridge.py"),
                    "--once", "--root", str(bridge_root)],
                   capture_output=True, text=True, timeout=60)
    st = json.loads((bridge_root / "data" / "forward" / "mt5_bridge_status.json").read_text())
    assert st["verdict"] in ("IDLE", "INGESTING")
    assert st["rows_ingested_total"] == 0
    assert any(r.get("symbol_skipped") == "EURUSD" for r in st["last_records"])


def test_bridge_stores_isolated_from_executor_namespace():
    """broker stores must live OUTSIDE the executor's bars/context globs."""
    src = (ROOT / "scripts" / "v14_mt5_bridge.py").read_text()
    assert 'BROKER = FWD / "broker"' in src
    # the bridge may DISCUSS the bars namespace (never write it)
    body = src.replace('data/forward/bars/ —', '').replace(
        'data/forward/bars/ (NEVER', '')
    assert 'data/forward/bars' not in body
    exec_src = (ROOT / "scripts" / "v14_executor.py").read_text()
    assert 'FWD / "bars"' in exec_src          # executor only reads bars/
    assert 'FWD / "broker"' not in exec_src    # and never broker/


def test_bridge_refuses_order_enabling_env(tmp_path):
    env = {"PATH": "/usr/bin:/bin", "ATS_CONNECT_MT5": "1", "HOME": str(tmp_path)}
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "v14_mt5_bridge.py"),
                        "--once"], capture_output=True, text=True, env=env, timeout=60)
    assert r.returncode == 7 and "V8 REFUSAL" in (r.stdout + r.stderr)


# --------------------------- bootstrap script --------------------------------

def test_bootstrap_script_contract():
    assert BOOT.exists()
    r = subprocess.run(["bash", "-n", str(BOOT)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    txt = BOOT.read_text()
    assert "forward_execution.py" in txt          # owner's ExecStart target
    assert "v14_pusher.py --every 300 --resume" in txt
    assert "Restart=always" in txt and "RestartSec=10" in txt  # owner's unit
    assert "chmod 600 .env" in txt                # secrets hygiene
    for banned in ("order_send", "OrderSend", "ATS_ALLOW_ORDERS=",
                   "ATS_FORCE_ORDERS="):
        assert banned not in txt          # never sets/enables order env
    cl_lines = [l for l in txt.splitlines() if "CONNECT LIVE" in l]
    assert cl_lines, "V8 reminder must be present"
    assert all(("absent" in l or "require" in l) for l in cl_lines), cl_lines
    assert "FALLBACK_NO_SYSTEMD" in txt and "nohup" in txt


# --------------------------- pusher whitelist --------------------------------

def test_pusher_whitelist_covers_service_and_bridge_status():
    for w in ("data/forward/forward_service_heartbeat.json",
              "data/forward/mt5_bridge_status.json",
              "data/forward/mt5_ingest_log.jsonl"):
        assert w in v14p.WHITELIST
    for never in ("data/forward/bars/", "data/forward/broker/",
                  "data/forward/mt5/", ".env"):
        assert not any(w.rstrip("/") == never.rstrip("/") for w in v14p.WHITELIST)


# ------------------------- prereg MD epoch erratum ---------------------------

def test_prereg_md_epoch_erratum():
    md = (ROOT / "docs" / "preregistration_2I_v14.md").read_text()
    assert "1797094434" in md
    assert "1765560834" in md          # the erratum MUST disclose the typo verbatim
    assert "ERRATUM" in md
    assert "UNCHANGED" in md


def test_decisions_ad019_present():
    dec = (ROOT / "docs" / "decisions.md").read_text()
    assert "AD-019 (2026-12-13)" in dec
    assert "NO order code" in dec
    assert "ISOLATED namespace" in dec


def test_state_counters_untouched():
    st = json.loads((ROOT / "inbox" / "state.json").read_text())
    rec = st["phase2i_v14"]
    c = rec["counters"]
    assert c["forward_demo_trades"] == 0
    assert c["forward_paper_trades"] == 0
    assert c["research_trades"] == 0
    assert c["historical_replays_total_all_phases"] == 8125655
    assert c["forward_and_historical_never_summed"] is True
    # status progressed 2026-12-13: Track B activated on owner word +
    # EA authored; counters block above is the binding pin, unchanged
    assert rec["status"].startswith(("PERSIST-BUILD-COMPLETE", "TRACKB-ACTIVE-EA-COMMITTED"))

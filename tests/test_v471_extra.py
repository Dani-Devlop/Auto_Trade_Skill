"""v47.1 extra pins: reconcile regression (v44 NameError fix), ladder names,
idempotency multi-id, backoff fast path, heat-cap boundary, science edge cases."""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import numpy as np  # noqa: E402

import v471_science_lib as lib  # noqa: E402
import v471_trust_ladder as tl  # noqa: E402
from v471_order_hardening import OrderIdempotency, RetryBackoff  # noqa: E402
from v471_sizing import DDController, HeatCap  # noqa: E402


def test_reconcile_runs_without_nameerror():
    """v44 regression: _now was undefined and crashed every reconcile run.
    The fix is behavioral: the script must import cleanly and exit with a
    data-missing/ok code, never a NameError traceback."""
    env = {"PATH": "/usr/bin:/bin:/usr/local/bin", "HOME": "/tmp"}
    p = subprocess.run([sys.executable, "scripts/v45_reconcile.py", "--root", "/nonexistent"],
                       capture_output=True, text=True, timeout=120,
                       cwd=str(ROOT), env=env)
    assert "NameError" not in (p.stderr or "")
    assert p.returncode in (0, 1, 3)


def test_reconcile_defines_now():
    src = (ROOT / "scripts" / "v45_reconcile.py").read_text()
    assert "def _now()" in src
    ns = {}
    exec(compile("import time\n" +
                 "\n".join(l for l in src.splitlines() if l.startswith("def _now") or
                          (l.startswith(" ") and "return time.strftime" in l)),
                 "now_extract", "exec"), ns)
    assert ns["_now"]().endswith("Z")


def test_ladder_names_match_rungs():
    assert tl.RUNG_NAMES == {0: "SHADOW", 1: "AUTONOMOUS_DEMO",
                             2: "TINY_SIZE_LIVE", 3: "SCALE"}


def test_idempotency_tracks_distinct_ids_independently():
    idem = OrderIdempotency()
    idem.place("a", "FILLED")
    r, out = idem.place("b", "REJECTED")
    assert r is False and out == "REJECTED" and idem.outcome("a") == "FILLED"


def test_retry_backoff_fast_path_no_sleep():
    sleeps = []
    rb = RetryBackoff(max_retries=3, base_delay_s=0.1, sleeper=sleeps.append)
    res = rb.run(lambda: ("OK", 42), lambda c: "ok")
    assert res == {"attempts": 1, "code": "OK", "result": 42, "retried": 0}
    assert sleeps == []


def test_heat_cap_exact_boundary_allowed():
    hc = HeatCap(10000, cap_frac=0.01)  # cap = 100
    assert hc.try_add(100.0) is True    # exactly at cap fits (1e-12 tolerance)
    assert hc.try_add(0.01) is False


def test_dd_controller_full_path():
    c = DDController()
    assert c.update(10.5) == "DERISK"
    assert c.update(12.9) == "PAUSED"
    assert c.update(13.5) == "PAUSED"
    assert c.update(7.0) == "NORMAL"


def test_daily_series_fills_missing_days_with_zero_in_align():
    # union of days = [0, 3]; track b missing day 3 -> zero-filled there
    _, days, M = lib.align_daily_matrix({"a": {0: 1.0, 3: 2.0}, "b": {0: -1.0}})
    assert list(days) == [0, 3] and M.shape == (2, 2)
    assert M[1, 0] == 2.0 and M[1, 1] == 0.0  # b zero-filled on day 3


def test_clusters_no_pairs_singletons():
    cl = lib.clusters_at(["x", "y", "z"], {}, threshold=0.5)
    assert sorted(cl) == [["x"], ["y"], ["z"]]


def test_unlock_leg1_fail_refuses():
    legs, dec = lib.unlock_legs(p_ruin=0.5, clusters=[["a"], ["b"], ["c"]],
                                track_n_by_track={"a": 90, "b": 90, "c": 90},
                                window_days=120, max_corr_over_90d=0.2)
    assert legs["leg1_p_ruin_lt_0.01"] is False and dec == "REFUSE"


def test_science_lib_corr_finite_only():
    # constant column yields NaN corr -> excluded from pairs (finite-only)
    _, _, M = lib.align_daily_matrix(
        {"a": {i: float(i) for i in range(6)}, "b": {i: 1.0 for i in range(6)}})
    assert lib.pairwise_corr(M) == {}

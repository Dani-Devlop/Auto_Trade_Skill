"""v48 VG1 test-isolation fix: restore executor/collector module globals around
every test. Root cause (disclosed in v48 VG checkpoint): legacy tests mutate
v14x.FWD / v14c.* to tmp roots via _setup()-style helpers WITHOUT teardown, so
subsequent tests that call select_scenarios() against the repo tree read a
stale tmp FWD -> retirements.json unreadable -> fail-open re-selects the 3
DD-breach retired cells -> composition 253 != pinned 250. Restore-before +
restore-after makes the suite order-independent (no behavior change to the
code under test; purely test hygiene)."""
import pathlib
import sys

import pytest

_ROOT = pathlib.Path(__file__).resolve().parents[1]

# v48 VG1: legacy test modules import from sub-package dirs (onboarding/,
# risk-manager/, execution/); make them importable for collection.
for _d in ("onboarding", "risk-manager", "execution"):
    _p = str(_ROOT / _d)
    if _p not in sys.path:
        sys.path.insert(0, _p)


def _restore():
    try:
        import v14_executor as ex  # noqa
        ex.FWD = _ROOT / "data" / "forward"
    except Exception:
        pass
    try:
        import v14_collector as vc  # noqa
        vc.ROOT = _ROOT
        vc.FWD = _ROOT / "data" / "forward"
        vc.BARS = vc.FWD / "bars"
        vc.CTX = vc.FWD / "context"
        vc.COTD = vc.FWD / "cot"
        vc.MANIFEST = vc.FWD / "manifest.json"
        vc.CHECKPOINTS = vc.FWD / "checkpoints.json"
        vc.BACKFILL_LOG = vc.FWD / "backfill_log.jsonl"
        vc.HEARTBEAT = vc.FWD / "collector_heartbeat.json"
    except Exception:
        pass


@pytest.fixture(autouse=True)
def _v48_restore_module_globals():
    _restore()
    yield
    _restore()


# v50.1 XK1: script-style QA files (v39-era, executed standalone as
# `python tests/<name>.py`, NOT pytest tests) must not be pytest-collected —
# their module-level sys.exit breaks collection (INTERNALERROR). This ignore
# keeps the canonical suite composition unchanged (no test inflation, no
# deflation: these files were never counted in the 640-suite).
collect_ignore_glob = ["test_paths_v39.py", "test_merge_integrity_v39.py"]

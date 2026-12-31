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


# v53.2 BF1 test-isolation fix (R159 minimality; FAILURE ATLAS lesson verbatim):
# the v53 staging test modules insert z4a_staging/scripts at sys.path[0] at
# COLLECTION time (module import), which shadows RUN-TIME module resolution for
# every later test in the same session (observed: test_v33_trackx
# test_executor_filter_parity_vs_miner imported v33_micro_ib1 from the staging
# copy whose ROOT lacks data/historical crypto single-file stores =>
# load_series_singlefile returned None => RuntimeError "series missing for
# V10-000611"). Snapshot/restore sys.path around EVERY test so collection-time
# path insertion cannot leak into run-time resolution (v48 VG1 pattern; purely
# test hygiene, no behavior change to the code under test).
# NOTE: purge (not freeze) — freezing the full sys.path snapshot taken at
# conftest-import time removed pytest's rootdir insertion and broke repo-module
# resolution (ModuleNotFoundError). Removing ONLY the staging entries (and any
# staging-rooted cached modules) is the minimal invariant we need.
_STAGING_MARK = "z4a_staging"
# v75 MN0: the v53.2 disease generalized — authoring-era scripts (v573_wa1_engine,
# v68_grid, ...) carry hardcoded authoring-sandbox ROOTs ("/home/z/my-project/
# repo-work/...") AND module-level sys.path.insert of those paths, which poisons
# RUN-TIME module resolution for every later test in any OTHER checkout (observed
# verbatim this cycle: import v14_pusher resolved to the stale repo-work copy
# lacking sync_and_push -> 2 R156 heal-fixture failures). Purge those entries +
# evict their cached modules exactly like the staging purge. Purely test hygiene.
_SHADOW_MARKS = (_STAGING_MARK, "repo-work")


def _restore_syspath():
    sys.path[:] = [p for p in sys.path if not any(m in str(p) for m in _SHADOW_MARKS)]
    for _name, _mod in list(sys.modules.items()):
        _f = getattr(_mod, "__file__", None)
        if _f and any(m in str(_f) for m in _SHADOW_MARKS):
            del sys.modules[_name]


@pytest.fixture(autouse=True)
def _v48_restore_module_globals():
    _restore_syspath()
    _restore()
    yield
    _restore()
    _restore_syspath()


# v50.1 XK1: script-style QA files (v39-era, executed standalone as
# `python tests/<name>.py`, NOT pytest tests) must not be pytest-collected —
# their module-level sys.exit breaks collection (INTERNALERROR). This ignore
# keeps the canonical suite composition unchanged (no test inflation, no
# deflation: these files were never counted in the 640-suite).
collect_ignore_glob = ["test_paths_v39.py", "test_merge_integrity_v39.py"]

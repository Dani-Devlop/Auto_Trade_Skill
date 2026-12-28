#!/usr/bin/env python3
"""v52 ZH1 regression pins: SEV-HEAL push-gate (R156), reconcile semantics
(R157), R159 hotfix (_m1_tail_rows), R135 rotation, R143 numpy-compat, and the
ZB0/ZB2 BIND AS/AT/AU pins (R158 accrual-only, lesson-26 mechanical bind).
Static source pins + functional fixture tests (diverged-repo heal + reconcile
re-read). All heavy compute sandbox-side (R143)."""
import hashlib
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

EXEC = (ROOT / "scripts" / "v14_executor.py").read_text()
PUSHER = (ROOT / "scripts" / "v14_pusher.py").read_text()
RECON = (ROOT / "scripts" / "v45_reconcile.py").read_text()
RNC = (ROOT / "scripts" / "v49_regime_nc.py").read_text()
GITATTR = (ROOT / ".gitattributes").read_text()


# ---------------------------------------------------------------- R156 push-gate heal
def test_r156_pusher_auto_heal_blocking_untracked():
    assert "R156 auto-heal" in PUSHER
    assert 'sh(["git", "ls-files", "--others", "--exclude-standard"])' in PUSHER
    assert "block rebase checkout" in PUSHER


def test_r156_pusher_no_silent_skip_and_rate_limited_alerts():
    assert "_alert(" in PUSHER
    assert "_LAST_PUSH_ALERT" in PUSHER
    assert "1800" in PUSHER
    assert "R156 sync FAILED verbatim" in PUSHER  # verbatim error logging
    assert "push-gate sync failed after rebase x2 + merge fallback" in PUSHER


def test_r156_pusher_ff_path_and_fallbacks():
    assert 'sh(["git", "rev-list", "--count", "HEAD..origin/main"])' in PUSHER
    assert 'sh(["git", "rebase", "-X", "theirs", "origin/main"])' in PUSHER  # device-wins
    assert 'sh(["git", "merge", "-X", "ours", "--no-edit", "origin/main"])' in PUSHER
    assert '"rebase", "--abort"' in PUSHER and '"merge", "--abort"' in PUSHER


def test_r156_verify_fresh_rc_semantics():
    # sh() returns git EXIT CODE: 0 == success (the 2026-12-24 mislabelling fix)
    assert "if ok == 0 and remote == head:" in PUSHER
    assert "PUSH-GATE FRESH: origin==device" in PUSHER
    assert 'sh(["git", "ls-remote", "origin", "-h", "refs/heads/main"])' in PUSHER


def test_r156_union_driver_gitattributes():
    assert "data/forward/audit/v36k_ledger.jsonl merge=union" in GITATTR


# ---------------------------------------------------------------- R157 reconcile
def test_r157_reconcile_bounded_reread():
    assert 'report["r157_reread_used"]' in RECON
    assert "time.sleep(3.0)" in RECON
    assert "check_counters_vs_cells(fwd)" in RECON


def test_r157_executor_pools_full_coverage():
    for tk in ("track_as", "track_at", "track_au", "track_ao", "track_aq",
               "track_ad", "track_aj", "track_ak", "track_z", "track_w",
               "track_v", "track_x", "track_ag", "track_y", "track_aa",
               "track_ab", "track_ac", "track_u2"):
        assert '"%s": []' % tk in EXEC, tk


def test_r157_attribution_chain_covers_all_meta_tracks():
    # the chain must route every track BEFORE the final else "track_c")
    tail = EXEC[EXEC.index('pools[track].append') - 2200: EXEC.index('pools[track].append')]
    for tk in ("track_z", "track_w", "track_u2", "track_v", "track_x", "track_ag",
               "track_y", "track_aa", "track_ab", "track_ac", "track_ad",
               "track_aj", "track_ak", "track_ao", "track_aq", "track_as",
               "track_at", "track_au"):
        assert '"%s" if scen["id"] in' % tk in tail, tk
    assert 'else "track_c")' in tail


# ---------------------------------------------------------------- R159 hotfix
def test_r159_tail_rows_init_at_function_top():
    init_at = EXEC.index("_m1_tail_rows: list = []")
    h4_at = EXEC.index('if tf == "h4":')
    assert init_at < h4_at, "_m1_tail_rows must init BEFORE the tf dispatch (all paths safe)"
    # and NOT re-declared inside the else-branch (the 2026-12-24 crash-loop bug)
    assert "        _m1_tail_rows: list = []" not in EXEC, \
        "the else-branch re-declaration must stay removed (R159)"


def test_r159_tail_rows_merge_and_disclosure():
    assert 'if _m1_tail_rows and tf == "h1":' in EXEC
    assert "bucket = 3600" in EXEC
    assert '"files+m1_tail"' in EXEC


# ---------------------------------------------------------------- R135 rotation
def test_r135_executor_cells_rotation():
    assert "_v52_rotate_cells" in EXEC
    assert "_MAX, _TAIL = 60 * 1024 * 1024, 10 * 1024 * 1024" in EXEC
    assert "cells_v14_full_" in EXEC


def test_r135_pusher_repo_rotation_guard():
    assert "90 * 1024 * 1024" in PUSHER
    assert "v52 R135 repo-mirror rotation" in PUSHER


# ---------------------------------------------------------------- R143 numpy compat
def test_r143_regime_nc_as_strided():
    assert "np.lib.stride_tricks.sliding_window_view(" not in RNC
    assert "as_strided" in RNC
    assert "numpy 1.19.5" in RNC


# ---------------------------------------------------------------- ZB binds (R158/R133)
def _sha16(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


def test_zb_spec_files_sha16_match():
    assert _sha16(ROOT / "data/preregistration/trackas_cells_v51.json") == "c8939121535e2e80"
    assert _sha16(ROOT / "data/preregistration/trackat_cells_v51.json") == "e9ce7255136a4c21"
    assert _sha16(ROOT / "data/preregistration/trackau_cells_v51.json") == "2ecb5b40d776eafe"


def test_zb_executor_spec_loads_fail_closed():
    assert 'hexdigest()[:16] == "c8939121535e2e80"' in EXEC
    assert 'hexdigest()[:16] == "e9ce7255136a4c21"' in EXEC
    assert 'hexdigest()[:16] == "2ecb5b40d776eafe"' in EXEC


def test_zb_bind_pins_lesson26():
    assert 'TRACK_AS_FORWARD_START_UTC = "2026-12-24T11:05:24Z"' in EXEC
    assert 'TRACK_AT_FORWARD_START_UTC = "2026-12-24T11:05:24Z"' in EXEC
    assert 'TRACK_AU_FORWARD_START_UTC = "2026-12-24T11:05:24Z"' in EXEC
    assert "R158 accrual-ONLY" in EXEC or "accrual-ONLY" in EXEC


def test_zb_r158_accrual_only_disclosure():
    assert "R158 accrual-ONLY" in EXEC
    assert "forward-gated R142/R145" in EXEC
    assert "no backtest promotion" in EXEC or "promotion STILL requires" in EXEC


def test_zb_gap_guard_and_d1_derive():
    assert "def _v52_gap_ok" in EXEC
    assert "3 * dur" in EXEC
    assert "def _v52_derive_d1_from_h1" in EXEC
    assert "86400" in EXEC


def test_zb_m15_derivation_gated():
    assert "allow_derive_m15" in EXEC
    assert "_V52_DERIVE_M15_IDS" in EXEC
    assert 'allow_derive_m15=scen["id"] in _V52_DERIVE_M15_IDS' in EXEC
    assert 'for _src in ("m1", "m5"):' in EXEC
    assert "900" in EXEC


def test_zb_au_weights_bias_last_layout():
    # fit_lr layout: w = [w1..w6, bias] — bias consumed as _TRACK_AU_W[-1]
    assert "_TRACK_AU_W[-1]" in EXEC
    assert "weights_w6_plus_bias" in EXEC
    spec = (ROOT / "data/preregistration/trackau_cells_v51.json").read_text()
    assert '"threshold": 0.5' in spec or '"threshold":0.5' in spec


def test_zb_counters_and_meta_registered():
    assert 'out["track_as_trades_forward"]' in EXEC
    assert 'out["track_at_cells_forward"]' in EXEC
    assert 'out["track_au_note"]' in EXEC
    assert '"track_as": [], "track_at": [], "track_au": []' in EXEC


# ---------------------------------------------------------------- functional: reconcile re-read
def test_r157_reread_functional(tmp_path, monkeypatch):
    import json
    import time as _time
    import v45_reconcile as rec

    fwd = tmp_path / "data" / "forward"
    (fwd / "reports").mkdir(parents=True)
    # counters say res=2, cells say 1 -> mismatch; after the re-read the cells
    # file gains the missing row -> mismatch clears (in-flight window closed)
    counters = {"scenarios_meta": {"track_c": ["S1"]}, "research_trades": 2,
                "forward_paper_trades": 0, "forward_execution": {"n": 0}}
    (fwd / "counters.json").write_text(json.dumps(counters))
    cells = [
        {"scenario": "S1", "n": 1},
    ]
    (fwd / "cells_v14.jsonl").write_text("\n".join(json.dumps(r) for r in cells) + "\n")

    sleeps = []
    monkeypatch.setattr(rec.time, "sleep", lambda s: sleeps.append(s))

    cv = rec.check_counters_vs_cells(fwd)
    assert cv["mismatch"], "precondition: mismatch present"

    # simulate the executor closing the window, then the reconcile re-read
    cells.append({"scenario": "S1", "n": 2})
    (fwd / "cells_v14.jsonl").write_text("\n".join(json.dumps(r) for r in cells) + "\n")
    cv2 = rec.check_counters_vs_cells(fwd)
    assert not cv2["mismatch"], "post-window: counters==cells"


# ---------------------------------------------------------------- functional: pusher heal fixture
@pytest.fixture()
def diverged_repos(tmp_path):
    base = tmp_path
    bare = base / "origin.git"
    dev = base / "device"
    san = base / "sandbox"
    def git(repo, *args):
        env_merge = ["-c", "user.name=T", "-c", "user.email=t@t"]
        r = subprocess.run(["git"] + env_merge + list(args), cwd=repo,
                           capture_output=True, text=True)
        assert r.returncode == 0, (args, r.stdout, r.stderr)
        return r.stdout
    subprocess.run(["git", "init", "--bare", "-b", "main", str(bare)], capture_output=True)
    for d in (dev, san):
        d.mkdir()
        git(d, "init", "-b", "main")
        git(d, "remote", "add", "origin", str(bare))
    # base commit on device -> push
    (dev / "state.json").write_text('{"v": 1, "side": "device"}')
    (dev / "ledger.jsonl").write_text('{"seq": 1}\n{"seq": 2}\n')
    (dev / ".gitattributes").write_text("data/forward/audit/v36k_ledger.jsonl merge=union\n")
    git(dev, "add", "-A")
    git(dev, "commit", "-m", "base")
    git(dev, "push", "origin", "main")
    git(san, "fetch", "origin", "main")
    git(san, "checkout", "-q", "-B", "main", "origin/main")
    # sandbox: commits a file the device ALSO holds untracked + appends ledger
    (san / "scripts").mkdir()
    (san / "scripts" / "patch_x.py").write_text("# sandbox version\n")
    (san / "data").mkdir()
    (san / "data" / "forward").mkdir()
    (san / "data" / "forward" / "audit").mkdir()
    (san / "data" / "forward" / "audit" / "v36k_ledger.jsonl").write_text(
        '{"seq": 1}\n{"seq": 2}\n{"seq": 3}\n')
    git(san, "add", "-A")
    git(san, "commit", "-m", "sandbox docs+patch+audit")
    git(san, "push", "origin", "main")
    # device: unique state commit + UNTRACKED blocking file
    (dev / "state.json").write_text('{"v": 2, "side": "device"}')
    (dev / "data").mkdir()
    (dev / "data" / "forward").mkdir()
    (dev / "data" / "forward" / "audit").mkdir()
    (dev / "data" / "forward" / "audit" / "v36k_ledger.jsonl").write_text(
        '{"seq": 1}\n{"seq": 2}\n')
    git(dev, "add", "-A")
    git(dev, "commit", "-m", "device state commit")
    (dev / "scripts").mkdir()
    (dev / "scripts" / "patch_x.py").write_text("# device version\n")  # UNTRACKED
    return {"bare": bare, "dev": dev, "san": san, "git": git}


def test_r156_heal_fixture_untracked_blocker_union_ledger(diverged_repos):
    import v14_pusher as pusher
    fx = diverged_repos
    dev = fx["dev"]
    # OLD code would fail here: the untracked file blocks the rebase checkout.
    pusher.ROOT = dev  # redirect the module's repo root to the fixture
    ok, msg = pusher.sync_and_push()
    assert ok == 0, msg  # rc 0 == success (R156 rc semantics)
    # device-wins state: the state.json content is the DEVICE's
    assert '"side": "device"' in (dev / "state.json").read_text()
    # the blocking untracked file got committed (device bytes preserved)
    assert "# device version" in (dev / "scripts" / "patch_x.py").read_text()
    # union ledger: BOTH sides' entries survived (refuse-newer semantics)
    led = (dev / "data" / "forward" / "audit" / "v36k_ledger.jsonl").read_text()
    assert '{"seq": 3}' in led
    # origin == device (freshness)
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=dev,
                          capture_output=True, text=True).stdout.strip()
    remote = subprocess.run(["git", "ls-remote", fx["bare"], "refs/heads/main"],
                            capture_output=True, text=True).stdout.split()[0]
    assert head == remote


def test_r156_heal_fixture_fast_forward_path(diverged_repos):
    import v14_pusher as pusher
    fx = diverged_repos
    dev = fx["dev"]
    pusher.ROOT = dev
    # second run: origin is now an ancestor -> plain fast-forward push path
    (dev / "state.json").write_text('{"v": 3, "side": "device"}')
    fx["git"](dev, "add", "-A")
    fx["git"](dev, "commit", "-m", "state v3")
    ok, msg = pusher.sync_and_push()
    assert ok == 0, msg
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=dev,
                          capture_output=True, text=True).stdout.strip()
    remote = subprocess.run(["git", "ls-remote", fx["bare"], "refs/heads/main"],
                            capture_output=True, text=True).stdout.split()[0]
    assert head == remote


# ---------------------------------------------------------------- executor import pins
def test_zb_executor_import_pins():
    import v14_executor as ex
    assert len(ex.TRACK_AS_IDS) == 18
    assert len(ex.TRACK_AT_IDS) == 2
    assert len(ex.TRACK_AU_IDS) == 1
    assert ex.TRACK_AS_FORWARD_START_UTC == "2026-12-24T11:05:24Z"
    assert ex.TRACK_AT_FORWARD_START_UTC == "2026-12-24T11:05:24Z"
    assert ex.TRACK_AU_FORWARD_START_UTC == "2026-12-24T11:05:24Z"
    assert len(ex._V52_DERIVE_M15_IDS) == 102  # MOVED 89->102 owner word ALL BINDS v55 AB1 (Track TY 13 forward-only cell ids staged v56.1 RE1 mined completed-bar added to the m15 derive set; sandbox-side cycle-1; lesson-26 UNBOUND; device activation in progress v55 AA) # MOVED 79->89 owner words RE-QUALIFY + BIND 10 (v56.1 RB3: Track TZ 10 forward-only staged v54.3 TE1 mined completed-bar added to the m15 derive set; sandbox-side cycle-1; lesson-26 UNBOUND; device activation PENDING) # MOVED 39->59 v54.1 ZC2 owner word BIND ALL SURVIVORS: AS 18 + AT 2 + AU 1 + CS 18 + BE1 3 + DA 17 (pins 2026-12-24T17:50:21Z verbatim executor.log '358 scenarios')
    assert len(ex._TRACK_AU_W) == 7  # [w1..w6, bias]
    # AU feature-order parity: spec features vs runner order
    spec = (ROOT / "data/preregistration/trackau_cells_v51.json").read_text()
    assert "vol_pct_rank(h1)" in spec and "adx14(h1)" in spec

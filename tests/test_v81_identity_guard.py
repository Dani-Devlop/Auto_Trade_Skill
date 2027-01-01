"""v81 R300 IDENTITY-GUARD regression pins.

Pins (owner words REWRITE-AUTHORS / IDENTITY-PURGE, R300):
  - guard --verify REJECTS foreign configs (Z-User container default, typo-id
    lookalike) — fail-closed;
  - guard --fix repairs unset/foreign identity to TRUE, then verifies clean;
  - bootstrap sets TRUE in a fresh clone (root-cause: fresh sandbox clones
    committed without identity);
  - pusher invokes the guard before its commit loop (static pin);
  - TRUE identity constants match API-verified owner id 214831379 exactly
    (pin against typo-id regression);
  - foreign blocklist contains the historical foreign identities verbatim.
"""
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
GUARD = ROOT / "scripts" / "ats_identity_guard.py"
BOOTSTRAP = ROOT / "scripts" / "clone_bootstrap.sh"
PUSHER = ROOT / "scripts" / "v14_pusher.py"

TRUE_NAME = "Dani-Devlop"
TRUE_EMAIL = "214831379+Dani-Devlop@users.noreply.github.com"


def _run(args, cwd=None):
    return subprocess.run(args, capture_output=True, text=True, cwd=cwd)


def _tmp_repo(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    subprocess.run(["git", "-C", str(repo),
                    "-c", "user.name=Someone Else",
                    "-c", "user.email=someone@else.example",
                    "commit", "--allow-empty", "-q", "-m", "init"], check=True,
                   cwd=str(repo))
    return repo


def _unset_local(repo, key):
    # exit 5 = key not set repo-locally; tolerate (global fallback may still exist)
    return subprocess.run(["git", "-C", str(repo), "config", "--unset", key],
                          capture_output=True, text=True)


def _guard(args, cwd=None):
    return _run([sys.executable, str(GUARD)] + args, cwd=cwd)


def test_true_constants_match_verified_owner_id():
    assert TRUE_NAME == "Dani-Devlop"
    assert TRUE_EMAIL == "214831379+Dani-Devlop@users.noreply.github.com"
    src = GUARD.read_text()
    assert 'TRUE_NAME = "Dani-Devlop"' in src
    assert 'TRUE_EMAIL = "214831379+Dani-Devlop@users.noreply.github.com"' in src


def test_guard_verify_rejects_z_user_container_default(tmp_path):
    repo = _tmp_repo(tmp_path)
    subprocess.run(["git", "-C", str(repo), "config", "user.name", "Z User"], check=True)
    subprocess.run(["git", "-C", str(repo), "config", "user.email", "z@container"], check=True)
    r = _guard(["--verify", "--repo", str(repo)])
    assert r.returncode != 0, "guard must REJECT the Z-User container default (fail-closed)"
    assert "IDENTITY-MISMATCH" in r.stdout


def test_guard_verify_rejects_typo_id_lookalike(tmp_path):
    repo = _tmp_repo(tmp_path)
    subprocess.run(["git", "-C", str(repo), "config", "user.name", "Dani-Devlop"], check=True)
    subprocess.run(["git", "-C", str(repo), "config", "user.email",
                    "214831979+Dani-Devlop@users.noreply.github.com"], check=True)
    r = _guard(["--verify", "--repo", str(repo)])
    assert r.returncode != 0, "guard must REJECT the typo-id 214831979 lookalike"


def test_guard_fix_repairs_unset_identity_to_true(tmp_path):
    repo = _tmp_repo(tmp_path)
    _unset_local(repo, "user.name")
    _unset_local(repo, "user.email")
    r = _guard(["--fix", "--repo", str(repo)])
    assert r.returncode == 0, r.stdout
    name = subprocess.run(["git", "-C", str(repo), "config", "user.name"],
                          capture_output=True, text=True).stdout.strip()
    email = subprocess.run(["git", "-C", str(repo), "config", "user.email"],
                           capture_output=True, text=True).stdout.strip()
    assert (name, email) == (TRUE_NAME, TRUE_EMAIL)


def test_guard_fix_repairs_foreign_identity_to_true(tmp_path):
    repo = _tmp_repo(tmp_path)
    subprocess.run(["git", "-C", str(repo), "config", "user.email", "z@container"], check=True)
    r = _guard(["--fix", "--repo", str(repo)])
    assert r.returncode == 0, r.stdout
    email = subprocess.run(["git", "-C", str(repo), "config", "user.email"],
                           capture_output=True, text=True).stdout.strip()
    assert email == TRUE_EMAIL


def test_bootstrap_sets_true_identity_in_fresh_clone(tmp_path):
    repo = _tmp_repo(tmp_path)
    _unset_local(repo, "user.name")
    _unset_local(repo, "user.email")
    r = _run(["bash", str(BOOTSTRAP), str(repo)])
    assert r.returncode == 0, r.stdout + r.stderr
    email = subprocess.run(["git", "-C", str(repo), "config", "user.email"],
                           capture_output=True, text=True).stdout.strip()
    name = subprocess.run(["git", "-C", str(repo), "config", "user.name"],
                          capture_output=True, text=True).stdout.strip()
    assert (name, email) == (TRUE_NAME, TRUE_EMAIL)


def test_pusher_invokes_identity_guard_before_commit_loop():
    src = PUSHER.read_text()
    assert "ats_identity_guard" in src
    assert "ensure_identity" in src
    assert "R300 identity-guard" in src
    assert "return 7" in src, "pusher must fail-closed (exit 7) on identity failure"


def test_foreign_blocklist_verbatim():
    src = GUARD.read_text()
    assert "Z User <z@container>" in src
    assert "214831979" in src
    assert "daniel841384@gmail.com" in src


def test_repo_working_tree_identity_is_true():
    r = _guard(["--verify", "--repo", str(ROOT)])
    assert r.returncode == 0, r.stdout

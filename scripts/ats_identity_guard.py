#!/usr/bin/env python3
"""v81 R300 IDENTITY-GUARD (fail-closed, permanent).

Every commit path (pusher, bootstrap, agent sessions) MUST assert the repo git
identity equals the owner's TRUE identity before committing. If unset or
mismatched (e.g. sandbox container default "Z User <z@container>", typo-id
lookalikes), the guard either FIXES it (repo-local config = TRUE) or ABORTS —
never allows a commit under a foreign identity.

TRUE identity is the API-verified owner identity (v81 IA0: GET /user with
owner token => login Dani-Devlop, id 214831379):
    Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>

Usage:
  python3 ats_identity_guard.py --verify    # strict: exit 1 on unset/mismatch
  python3 ats_identity_guard.py --fix       # set repo-local TRUE, then verify
  python3 ats_identity_guard.py --show      # print current effective identity
"""
import argparse
import subprocess
import sys

TRUE_NAME = "Dani-Devlop"
TRUE_EMAIL = "214831379+Dani-Devlop@users.noreply.github.com"
# Historical foreign identities this guard exists to block (regression pins):
FOREIGN_BLOCKLIST = [
    "Z User <z@container>",
    "Dani-Devlop <214831979+Dani-Devlop@users.noreply.github.com>",  # typo-id lookalike
    "Dani <daniel841384@gmail.com>",
    "GitHub <noreply@github.com>",
]


def _git(*args):
    return subprocess.run(["git", *args], capture_output=True)


def current_identity(repo=None):
    def get(key):
        args = ["config", key]
        if repo:
            args = ["-C", repo, "config", key]
        r = _git(*args)
        return r.stdout.decode().strip() if r.returncode == 0 else ""
    return get("user.name"), get("user.email")


def ensure_identity(fix=True, repo=None):
    """Fail-closed identity assert. Returns (ok, message). With fix=True, a
    unset/mismatched identity is repaired repo-locally to TRUE and re-verified;
    if repair fails, abort (never commit as container default)."""
    name, email = current_identity(repo)
    if (name, email) == (TRUE_NAME, TRUE_EMAIL):
        return True, "identity OK: %s <%s>" % (name, email)
    ident = "%s <%s>" % (name, email)
    if not fix:
        return False, "IDENTITY-MISMATCH: %r != TRUE; abort (strict mode)" % ident
    setargs = (["-C", repo] if repo else []) + ["config", "user.name", TRUE_NAME]
    r1 = _git(*setargs)
    setargs = (["-C", repo] if repo else []) + ["config", "user.email", TRUE_EMAIL]
    r2 = _git(*setargs)
    if r1.returncode != 0 or r2.returncode != 0:
        return False, "IDENTITY-ABORT: could not set TRUE identity (%r)" % ident
    name2, email2 = current_identity(repo)
    if (name2, email2) != (TRUE_NAME, TRUE_EMAIL):
        return False, "IDENTITY-ABORT: post-fix verification failed (%r)" % ("%s <%s>" % (name2, email2))
    return True, "identity repaired to TRUE (was %r)" % ident


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--verify", action="store_true")
    g.add_argument("--fix", action="store_true")
    g.add_argument("--show", action="store_true")
    ap.add_argument("--repo", default=None, help="repo path (default: cwd)")
    a = ap.parse_args()
    name, email = current_identity(a.repo)
    if a.show:
        print("%s <%s>" % (name, email))
        return 0
    if a.verify:
        ok, msg = ensure_identity(fix=False, repo=a.repo)
    else:
        ok, msg = ensure_identity(fix=True, repo=a.repo)
    print(msg)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""v39.1 AF1 — CENTRAL PATH RESOLUTION (single source for path config; R37-adjacent).

Resolves roots the same way everywhere:
  - repo_root()      : the checkout that CONTAINS this file (script-location based,
                       never cwd-based) — works identically on the sandbox and device.
  - state_root()     : forward-state root. Precedence: explicit arg > $ATS_STATE_ROOT
                       > /root/forward_state (device default).
  - fetch_root()     : sha-verified state fetch dir. Precedence: explicit arg >
                       $ATS_FETCH_ROOT > /tmp/v37fetch (historical convention).
  - sandbox flag     : is_sandbox() detects the sandbox layout so device-only defaults
                       are never applied there by accident.

No behavior change for existing callers unless they adopt these helpers; the AF1
regression test (tests/test_paths_v39.py) enforces the invariants:
  1. device-deployed pipeline scripts contain NO sandbox-hardcoded paths;
  2. the resolver honors env overrides;
  3. script-location resolution is cwd-independent.
"""
import os
import pathlib

REPO_MARKERS = ("scripts", "data", "docs")
DEVICE_STATE_DEFAULT = "/root/forward_state"
FETCH_DEFAULT = "/tmp/v37fetch"
SANDBOX_STRAYS = ("/home/z/my-project", "/tmp/v37fetch", "/tmp/v38fetch")


def is_sandbox() -> bool:
    return pathlib.Path("/home/z/my-project").exists() and \
        not pathlib.Path("/root/forward_state").exists()


def repo_root() -> pathlib.Path:
    """The checkout containing THIS file (parents[1] of scripts/paths_v39.py)."""
    p = pathlib.Path(__file__).resolve().parents[1]
    if not (p / "scripts").is_dir():
        raise RuntimeError("paths_v39.repo_root(): script-location resolution failed at %s" % p)
    return p


def state_root(explicit=None) -> pathlib.Path:
    if explicit:
        return pathlib.Path(explicit)
    env = os.environ.get("ATS_STATE_ROOT")
    if env:
        return pathlib.Path(env)
    return pathlib.Path(DEVICE_STATE_DEFAULT)


def fetch_root(explicit=None) -> pathlib.Path:
    if explicit:
        return pathlib.Path(explicit)
    env = os.environ.get("ATS_FETCH_ROOT")
    if env:
        return pathlib.Path(env)
    return pathlib.Path(FETCH_DEFAULT)


def assert_no_strays(text: str, where: str = "") -> list:
    """Return stray path occurrences found in `text` (device-deployed scripts must be empty)."""
    return [ln for ln in text.splitlines() if any(s in ln for s in SANDBOX_STRAYS)
            and not ln.strip().startswith("#") and "stray" not in ln.lower()]

#!/usr/bin/env python3
# Minimal no-op bootstrap (path setup only). NOTE (P7 disclosure): this module
# was used by v10_battery in prior phases as a sandbox-local UNTRACKED helper
# (never committed, lost on sandbox recycle). Recreated 2026-12-29 as a no-op:
# no callers reference any bootstrap attribute (rg verified) - import is pure
# side-effect. Engine semantics unchanged.
import os
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "scripts")):
    if p not in sys.path:
        sys.path.insert(0, p)

"""Import bootstrap: puts every module dir on sys.path so tests and tools can
do plain `import gate_engine`, `import paper_broker`, etc. despite hyphenated
folder names. Stdlib only, no package installs needed.
"""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent

MODULE_DIRS = [
    "common", "onboarding", "market-regime", "chart-surgery", "strategy-library",
    "gate-engine", "signal-ingest", "backtest-engine", "risk-manager",
    "money-manager", "execution", "journal", "learning", "alerts", "scheduler",
    "scripts", "intel", "intel/fetchers",
]


def setup() -> pathlib.Path:
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    for name in MODULE_DIRS:
        p = ROOT / name
        if p.is_dir() and str(p) not in sys.path:
            sys.path.insert(0, str(p))
    return ROOT


setup()

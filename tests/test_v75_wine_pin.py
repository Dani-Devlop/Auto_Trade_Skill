"""v75 MB8 — wine restore regression pin: committed evidence must report
wine 11.x and must never report the superseded 4.0.3 (R278/R272)."""
from __future__ import annotations
import pathlib
EV = pathlib.Path(__file__).resolve().parents[1] / "docs" / "bridge" / "v75_checkpoints" / "MB3_wine_version.txt"

def test_wine_version_evidence_is_11x():
    text = EV.read_text()
    first = text.splitlines()[0].strip()
    assert first.startswith("wine-11"), "wine version evidence drifted: %r" % first
    assert "4.0.3" not in first, "superseded 4.0.3 reappeared in evidence"

def test_wrapper_semantics_documented():
    text = EV.read_text()
    assert "wrapper" in text

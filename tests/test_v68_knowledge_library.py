"""v68 ID0/ID1 ADDITIVE PINS — knowledge library + prereg-first candidates (R245).

Rules pinned: prereg BEFORE candidates; sha16 consistent; every template maps
to an existing engine primitive; style coverage per directive; candidate count
fixed before any backtest; no fabricated metrics in the library.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
LIB = ROOT / "data" / "knowledge" / "knowledge_library_v68.json"
CAND = ROOT / "data" / "knowledge" / "knowledge_candidates_v68.jsonl"
PREREG = ROOT / "docs" / "preregistration" / "v68_knowledge_mining_prereg.json"
PREREG_SHA = ROOT / "docs" / "preregistration" / "v68_knowledge_mining_prereg.sha16"


def _lib():
    return json.loads(LIB.read_text())


def test_prereg_before_candidates():
    """Prereg sha16 file must match the prereg bytes AND be stamped in every
    candidate row (generation order: prereg -> sha -> candidates)."""
    sha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    assert PREREG_SHA.read_text().strip() == sha
    lib = _lib()
    assert lib["prereg_sha16"] == sha
    rows = [json.loads(l) for l in CAND.read_text().splitlines() if l.strip()]
    assert rows and all(r["prereg_sha16"] == sha for r in rows)


def test_prereg_declares_bar_and_engine():
    p = json.loads(PREREG.read_text())
    assert p["declared_before_backtest"] is True
    assert p["bar"] == {"wr": 0.55, "pf": 1.5, "dd_pct": 15.0, "min_n": 30}
    assert "engine-exact" in p["engine"] and "completed-bar" in p["engine"]
    assert "BH-FDR" in p["multiplicity_control"]


def test_style_coverage_directive():
    lib = _lib()
    for style in ("tec", "ict", "pa", "wyckoff", "vol"):
        assert style in lib["style_coverage"], style


def test_templates_map_to_real_primitives():
    import p2b_primitives as prim
    lib = _lib()
    for t in lib["templates"]:
        assert t["primitive"] in prim.PRIMITIVES, t["template_id"]


def test_candidates_hundreds_and_valid():
    rows = [json.loads(l) for l in CAND.read_text().splitlines() if l.strip()]
    assert 300 <= len(rows) < 5000, len(rows)  # "hundreds" per directive
    lib = _lib()
    assert len(rows) == lib["candidates_generated"]
    tids = {t["template_id"] for t in lib["templates"]}
    assert all(r["template_id"] in tids for r in rows)
    assert all(r["status"] == "NEW" for r in rows)
    assert all(r["tf"] in ("m15", "m30", "h1", "h4", "d1") for r in rows)


def test_count_discrepancies_disclosed():
    lib = _lib()
    s = lib["sources"]
    assert s["book_anchors_committed"] == 42
    assert "45 books/papers" in s["directive_count_disclosure"]
    assert s["total_knowledge_sources"] == 84

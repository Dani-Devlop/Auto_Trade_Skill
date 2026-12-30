"""v68 II0 ADDITIVE PINS — repaired-cells walk-forward + stats (R199/R224).

Honest contract: WF machinery reused verbatim from v57.3 engine; gate identical;
BH-FDR alpha 0.05 across the full evaluated grid; CSCV PBO disclosed; DSR is a
NORMAL APPROXIMATION (disclosed); thin n<30 passers cannot promote to live.
"""
from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
RUN = ROOT / "data" / "battery" / "v68_wf_run.json"
PREREG = ROOT / "docs" / "preregistration" / "v68_wf_repaired_prereg.json"
PREREG_SHA = ROOT / "docs" / "preregistration" / "v68_wf_repaired_prereg.sha16"


def test_wf_prereg_before_run():
    import hashlib
    sha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    assert PREREG_SHA.read_text().strip() == sha
    d = json.loads(RUN.read_text())
    assert d["prereg_sha16"] == sha
    p = json.loads(PREREG.read_text())
    assert p["declared_before_backtest"] is True


def test_wf_honest_zero_discipline():
    d = json.loads(RUN.read_text())
    assert d["cells_declared"] == 50 and d["resolvable_evaluated"] == 50
    # LIVE-PASS remains 0: the single gate passer is THIN (n_test<30) — disclosed
    assert d["gate_passers"] == 1
    for b in d["bh_survivors"]:
        assert b["n_test"] < 30, "any n>=30 BH survivor would change LIVE-PASS state"
        assert b.get("thin_n") is not False


def test_pbo_and_multiplicity_disclosed():
    d = json.loads(RUN.read_text())
    assert d["cscv_pbo"] is not None and 0.0 <= d["cscv_pbo"] <= 1.0
    assert any("BH-FDR" in x for x in d["disclosures"])
    assert any("normal approximation" in x for x in d["disclosures"])
    assert any("budget cap" in x for x in d["disclosures"])

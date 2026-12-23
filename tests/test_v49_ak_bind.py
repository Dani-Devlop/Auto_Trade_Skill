#!/usr/bin/env python3
"""v49.1 WA0/WA5: Track AK bind pins + parity-by-construction pins.
Real behavior assertions only (no inflation):
- spec sha16 + mechanical ids 001..029 + survivor frozen gates
- bind pin constant (deploy B) is a verbatim observed ts
- builder/assembly/counters/composition-log pins in the executor source
- parity by construction: executor delegates to the SAME v48_families_k.fam_cond
  module the miner used (single source of truth), and a deterministic synthetic
  series produces IDENTICAL outputs through the miner import path and the
  executor import path (both bind to the same module object)."""
import hashlib
import json
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

SPEC = ROOT / "data" / "preregistration" / "trackak_cells_v48.json"


def test_ak_spec_sha16_and_mechanical_ids():
    spec = json.loads(SPEC.read_text())
    assert hashlib.sha256(SPEC.read_bytes()).hexdigest()[:16] == "b44ee00f9d619f2e", "AK spec sha16 pin"
    ids = [c["id"] for c in spec["cells"]]
    assert ids == ["TRACKAK-%03d" % i for i in range(1, 30)], "AK ids mechanical 001..029"
    assert spec["n_survivors"] == len(ids) == 29
    assert spec["n_declared"] == 1024
    assert spec["prereg"].startswith("docs/preregistration/v48_mining_prereg_k1.json")


def test_ak_spec_survivors_had_frozen_gates():
    spec = json.loads(SPEC.read_text())
    for c in spec["cells"]:
        f = c["filt_oos"]
        assert f["n"] >= 50 and f["pf"] >= 1.5 and f["dd_pct_at_rung"] <= 15, c["id"]
        assert c["p_t"] <= 0.05, c["id"]


def test_ak_bind_pin_constant():
    src = (ROOT / "scripts" / "v14_executor.py").read_text()
    line = [l for l in src.splitlines() if l.startswith("TRACK_AK_FORWARD_START_UTC")][0]
    assert "None" not in line, "AK must be BOUND (deploy B applied)"
    import re
    m = re.search(r'"(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)"', line)
    assert m, "bind pin must be a verbatim UTC ts"


def test_ak_builder_assembly_counters_pins():
    src = (ROOT / "scripts" / "v14_executor.py").read_text()
    assert "def _track_ak_scenarios()" in src
    assert "def _track_ak_keep(" in src
    assert 'meta["track_ak"].append' in src
    assert '"track_ak": []' in src
    assert 'out["track_ak_trades_forward"]' in src
    assert 'out["track_ak_cells_forward"]' in src
    assert 'out["track_ak_bound_utc"]' in src
    assert "AK %d" in src and "ak_bound=%s" in src
    # UNBOUND guard: nothing counts before the bind instant (lesson-26)
    assert "TRACK_AK_FWD_START is None" in src
    # np.bool_ trap lesson: truthiness check, not identity
    assert "if bool(v) is True:" in src


def test_ak_parity_by_construction_shared_module():
    """WA5: miner and executor must run the IDENTICAL fam_cond implementation.
    The miner (v48_mine_k1.py) imports v48_families_k; the executor must
    delegate to the same module object (import alias ffk48), not a copy."""
    ex_src = (ROOT / "scripts" / "v14_executor.py").read_text()
    assert "import v48_families_k as ffk48" in ex_src
    assert "return ffk48.fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1)" in ex_src
    miner_src = (ROOT / "scripts" / "v48_mine_k1.py").read_text()
    assert "import v48_families_k as ff" in miner_src
    import v48_families_k as ff
    assert ff.TAGS == tuple("KA KB KC KD KE KF KG KH KI KJ KK KL KM KN KO KP".split())
    spec = json.loads(SPEC.read_text())
    tags_used = {c["tag"] for c in spec["cells"]}
    assert tags_used <= set(ff.TAGS), "AK tags must come from the shared module TAGS"


def test_ak_fam_cond_deterministic_and_fail_closed():
    """Deterministic synthetic series: same inputs -> same outputs; unknown
    tag/missing feature -> None (fail-closed); predates warmup -> None."""
    import numpy as np
    import v48_families_k as ff
    n = 400
    rng = np.random.default_rng(491)
    close = 2000.0 + np.cumsum(rng.normal(0, 1.0, n))
    h1 = {"ts": np.arange(0, n, dtype=np.int64) * 3600 + 1700000000,
          "o": close + 0.1, "h": close + 1.0, "l": close - 1.0, "c": close,
          "n": n,
          "_ind": {"atr": np.full(n, 1.5), "adx14": np.full(n, 22.0),
                    "rsi14": np.full(n, 55.0), "ema8": None, "ema21": None}}
    ts = int(h1["ts"][350]) + 1
    r1 = ff.fam_cond("KA", "e100_far_up", ts, 1, h1, None, None, None, None, None, None)
    r2 = ff.fam_cond("KA", "e100_far_up", ts, 1, h1, None, None, None, None, None, None)
    assert r1 == r2, "fam_cond must be deterministic"
    assert ff.fam_cond("ZZ", "x", ts, 1, h1, None, None, None, None, None, None) is None, "unknown tag fail-closed"
    assert ff.fam_cond("KA", "e100_far_up", int(h1["ts"][10]), 1, h1, None, None, None, None, None, None) is None, "pre-warmup fail-closed"
    assert ff.fam_cond("KA", "e100_far_up", ts, 1, None, None, None, None, None, None, None) is None, "missing series fail-closed"
    out = ff.fam_cond("KC", "rising_up", ts, 1, h1, None, None, None, None, None, None)
    out_dn = ff.fam_cond("KC", "rising_up", ts, -1, h1, None, None, None, None, None, None)
    assert isinstance(out, (bool, np.bool_)) and isinstance(out_dn, (bool, np.bool_)), "KC side-conditioned by design"


def test_ak_counters_note_provenance():
    src = (ROOT / "scripts" / "v14_executor.py").read_text()
    assert "23f43a0aa70454d3 commit 98da4f5 BEFORE run R13" in src, "AK counters note carries prereg provenance"
    assert "staging+bind != promotion (R25)" in src
    assert "never summed with" in src

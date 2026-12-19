"""PHASE 3L (v31) IE1 — TRACK Z ENQUEUE TESTS (params pinned / parity / fail-closed / composition)."""
import hashlib
import json
import pathlib
import sys

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v14_executor as ex  # noqa: E402
import v39_registry_sync as sync  # noqa: E402

PARAMS = ROOT / "data" / "scenarios" / "trackz_gmm_ref_v313l.json"
STATES = ROOT / "data" / "battery" / "v313k_ia1_states.npz"


def test_params_file_pinned():
    assert PARAMS.exists()
    assert hashlib.sha256(PARAMS.read_bytes()).hexdigest()[:16] == "a7b30f6e7a85f0df"
    p = json.loads(PARAMS.read_text())
    assert p["gmm"]["k"] == 3 and p["entry_gate"]["keep_state"] == 2
    assert len(p["state_remap_orig_component_to_state"]) == 3
    assert p["provenance"]["refit_reproduction_check"].startswith("625/625")


def test_state_sequence_parity_vs_frozen():
    """Deterministic pinned-params assignment on the histdata series reproduces the
    frozen 3K artifact EXACTLY (the staging provenance claim, re-verified by test)."""
    import v10_battery as vb
    p = json.loads(PARAMS.read_text())
    s = vb.load_series("XAUUSD", "d1")
    ind = vb.indicators(s)
    n = s["n"]
    vol = np.nan_to_num(ind["atr"] / s["c"], nan=np.nan, posinf=np.nan)
    adx = np.nan_to_num(ind["adx14"], nan=np.nan)
    ret24 = np.full(n, np.nan)
    ret24[24:] = np.abs(s["c"][24:] / s["c"][:-24] - 1.0)
    F = np.vstack([vol, adx, ret24]).T
    mu = np.asarray(p["normalization"]["mu"])
    sd = np.where(np.asarray(p["normalization"]["sd"]) < 1e-12, 1.0,
                  np.asarray(p["normalization"]["sd"]))
    okm = np.isfinite(F).all(axis=1)
    Z = (F - mu) / sd
    w = np.asarray(p["gmm"]["weights"])
    gmu = np.asarray(p["gmm"]["means_zspace"])
    gvar = np.asarray(p["gmm"]["vars_zspace"])
    remap = {int(k): int(v) for k, v in p["state_remap_orig_component_to_state"].items()}
    st = np.full(n, -1, dtype=np.int64)
    comp = np.argmin(0.5 * ((Z[okm][:, None, :] - gmu[None]) ** 2 / gvar[None]).sum(-1)
                     + 0.5 * np.log(2 * np.pi * gvar[None]).sum(-1)
                     - np.log(w)[None], axis=1)
    st[okm] = [remap[int(c)] for c in comp]
    frozen = np.load(STATES, allow_pickle=True)["XAUUSD_d1_gmm"].astype(np.int64)
    assert int((st == frozen).sum()) == len(frozen) == 625


def test_track_z_scenarios_family_verbatim():
    import v10_battery as vb
    fams = {f["family_id"]: f for f in json.loads((vb.REG).read_text())["families"]}
    f = fams[ex.TRACK_Z_FAM]
    scens = ex._track_z_scenarios()
    assert [s["id"] for s in scens] == ex.TRACK_Z_IDS == \
        ["TRACKZ-001-GS2-XAUUSD", "TRACKZ-002-GS2-XAGUSD"]
    for s in scens:
        assert s["tf"] == "d1" and s["regime"] == "all" and s["intel_gate"] == "none"
        assert s["params"] == f["params"] and s["primitive"] == f["primitive"]
        assert s["exit_family"] == f["exit_family"] and s["dir"] == f["dir"] == "long"
        assert "RG3-GMM" in s["parent_cite"]


def test_gate_helper_failclosed(tmp_path, monkeypatch):
    ex._TRACK_Z_STATE_CACHE.clear()
    # no forward d1 store available in sandbox -> fail-closed drop (-1)
    monkeypatch.setattr(ex, "load_forward_series", lambda *a, **k: None)
    assert ex._track_z_ref_state_at(1797094434) == -1
    ex._TRACK_Z_STATE_CACHE.clear()


def test_gate_helper_state_from_synthetic(tmp_path, monkeypatch):
    """With a synthetic d1 series the helper returns the pinned-model state of the
    last COMPLETED day at the entry ts (3M IA0 C3: the ENTRY day's own state is
    NOT computable at entry — the 3M_00 disclosure fix; matches the 3L atlas
    semantics: signal bar day-D state consumed by the D+1 00:00 entry). Entries
    before the first completed bar return -1 (fail-closed)."""
    import v10_battery as vb
    ex._TRACK_Z_STATE_CACHE.clear()
    s = vb.load_series("XAUUSD", "d1")
    monkeypatch.setattr(ex, "load_forward_series", lambda *a, **k: dict(s))
    ts_first, ts_mid = int(s["ts"][0]), int(s["ts"][s["n"] // 2])
    st_mid = ex._track_z_ref_state_at(ts_mid)
    frozen = np.load(STATES, allow_pickle=True)["XAUUSD_d1_gmm"].astype(np.int64)
    # independent C1 expectation: last stamp strictly <= ts_mid - 86399
    j_exp = int(np.searchsorted(s["ts"], ts_mid - 86399, side="right")) - 1
    assert j_exp == s["n"] // 2 - 1  # a d1 stamp entry -> previous day
    assert st_mid == int(frozen[j_exp])
    assert ex._track_z_ref_state_at(ts_first - 86400) == -1
    ex._TRACK_Z_STATE_CACHE.clear()


def test_attribution_and_composition():
    meta = {"track_b": [], "track_e": [], "track_t": [], "track_t2": [], "track_u2": []}
    assert ex._v45_shadow_track({"id": "TRACKZ-001-GS2-XAUUSD"}, meta) == "track_z"
    assert ex.TRACK_Z_FWD_START is None  # UNBOUND (lesson-26) at staging
    assert sync.EXPECTED.get("track_z") == 2 and sync.EXPECTED_TOTAL == 128  # 43 + 37 W v2 + 46 V + 2 X (3M)

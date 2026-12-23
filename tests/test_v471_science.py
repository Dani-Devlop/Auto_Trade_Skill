"""v47.1 UE/UF — science lib parity pins + unlock rule (R112)."""
import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v471_science_lib as lib  # noqa: E402


def _mk_matrix(rows):
    a = np.array(rows, dtype=np.float64)
    assert a.shape[1] == 14
    return a


def test_daily_r_series_aggregates_by_utc_day():
    A = _mk_matrix([
        (1000.0, 1, 0, 0, 0, 0, 0, 1.0, 0, 0, 0, 0, 0, 0),
        (90000.0, 1, 0, 0, 0, 0, 0, 2.0, 0, 0, 0, 0, 0, 0),
        (95000.0, 1, 0, 0, 0, 0, 0, -0.5, 0, 0, 0, 0, 0, 0),
    ])
    d = lib.daily_r_series(A)
    assert d == {0: 1.0, 1: 1.5}  # day 0: +1R; day 1: 2R - 0.5R


def test_align_matrix_union_of_days():
    m = lib.align_daily_matrix({"a": {0: 1.0, 1: 2.0}, "b": {1: -1.0}})
    tracks, days, M = m
    assert tracks == ["a", "b"] and list(days) == [0, 1]
    assert M[0, 0] == 1.0 and M[0, 1] == 0.0 and M[1, 1] == -1.0


def test_pairwise_corr_prefect_and_insufficient_days():
    tracks, days, M = lib.align_daily_matrix(
        {"a": {0: 1.0, 1: 2.0, 2: 1.0, 3: 2.0, 4: 1.0},
         "b": {0: 2.0, 1: 4.0, 2: 2.0, 3: 4.0, 4: 2.0}})
    pairs = lib.pairwise_corr(M)
    assert pairs and abs(pairs[(0, 1)]) == 1.0
    _, _, M2 = lib.align_daily_matrix({"a": {0: 1.0}, "b": {0: 1.0}})
    assert lib.pairwise_corr(M2) == {}  # <5 days -> no corr (disclosed)


def test_clusters_union_at_threshold():
    tracks = ["t1", "t2", "t3"]
    pairs = {(0, 1): 0.9, (0, 2): 0.1}
    cl = lib.clusters_at(tracks, pairs, threshold=0.5)
    assert ["t1", "t2"] in cl and ["t3"] in cl and len(cl) == 2


def test_inverse_vol_weights_sum_to_one():
    r1 = np.array([1.0, -1.0, 1.0, -1.0])           # vol 1
    r2 = np.array([2.0, -2.0, 2.0, -2.0]) * 0.1     # vol 0.2
    w = lib.inverse_vol_weights([r1, r2])
    assert abs(w.sum() - 1.0) < 1e-12
    assert w[1] > w[0]  # lower vol gets bigger weight


def test_quarter_kelly_none_when_no_edge():
    zero = np.zeros(10)
    assert lib.quarter_kelly_weights([zero, zero]) is None
    pos = np.array([0.5, -0.5, 0.5, -0.5, 0.5])
    w = lib.quarter_kelly_weights([pos, zero])
    assert w is not None and abs(w.sum() - 1.0) < 1e-12 and w[0] == 1.0


def test_mv_proxy_none_when_no_edge():
    zero = np.zeros(10)
    assert lib.mv_proxy_weights([zero, zero]) is None


def test_boot_deterministic_seeded_and_sane():
    rng = np.random.default_rng(7)
    r = np.array([1.0, -1.0] * 50)
    a = lib.boot_portfolio([1.0], [r], np.random.default_rng(7), iters=500)
    b = lib.boot_portfolio([1.0], [r], np.random.default_rng(7), iters=500)
    assert a == b
    assert 0.0 <= a["p_ruin"] <= 1.0 and 0.0 <= a["p_killswitch_breach"] <= 1.0


def test_boot_fires_breach_on_fat_losses():
    r = np.array([-3.0] * 40 + [1.0] * 10)  # heavy losers
    res = lib.boot_portfolio([1.0], [r], np.random.default_rng(3), iters=500)
    assert res["p_killswitch_breach"] > 0.5


def test_unlock_rule_refuse_until_all_legs():
    legs, dec = lib.unlock_legs(p_ruin=0.005, clusters=[["a"], ["b"], ["c"]],
                                track_n_by_track={"a": 30, "b": 30, "c": 30},
                                window_days=95, max_corr_over_90d=0.4)
    assert dec == "UNLOCK" and all(legs.values())


def test_unlock_leg2_fails_small_cluster():
    legs, dec = lib.unlock_legs(p_ruin=0.005, clusters=[["a"], ["b"], ["c"]],
                                track_n_by_track={"a": 30, "b": 30, "c": 10},
                                window_days=95, max_corr_over_90d=0.4)
    assert legs["leg2_clusters_ge3_each_n30"] is False and dec == "REFUSE"


def test_unlock_leg3_untestable_under_90d():
    legs, dec = lib.unlock_legs(p_ruin=0.005, clusters=[["a"], ["b"], ["c"]],
                                track_n_by_track={"a": 30, "b": 30, "c": 30},
                                window_days=9.0, max_corr_over_90d=None)
    assert legs["leg3_max_corr_lt_0.60_over_90d"] is False and dec == "REFUSE"


def test_committed_science_artifact_internal_consistency():
    p = ROOT / "data" / "battery" / "v471_ue_uf_science.json"
    assert p.exists()
    d = json.loads(p.read_text())
    # decision consistency: REFUSE unless every leg True
    legs = d["ue8_unlock"]["legs_now"]
    bools = [legs["leg1_p_ruin_lt_0.01"], legs["leg2_clusters_ge3_each_n30"],
             legs["leg3_max_corr_lt_0.60_over_90d"]]
    assert (d["ue8_unlock"]["decision"] == "UNLOCK") == all(bools)
    # weights normalize
    for wset in ("quarter_kelly", "mean_variance_proxy"):
        w = d["ue4_weights"][wset]["weights"]
        assert abs(sum(w.values()) - 1.0) < 1e-3
    # retired cells excluded from ledgers used
    used = d["ledgers_used"]
    for rid in ("TRACKK-001-ML-SHORT-XAUUSD", "V10-019296", "V10-022762"):
        assert rid not in used

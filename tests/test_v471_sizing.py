"""v47.1 UC3/UF7 — sizing, heat cap, vol targeting, DD-control (locked constants)."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import pytest  # noqa: E402

import v471_sizing as sz  # noqa: E402


def test_risk_usd_fixed_fractional():
    assert sz.risk_usd(10000, 0.0025) == 25.0


def test_risk_usd_refuses_bad_inputs():
    with pytest.raises(ValueError):
        sz.risk_usd(0)
    with pytest.raises(ValueError):  # >2% risk frac forbidden (R10 no bar raising)
        sz.risk_usd(10000, 0.05)
    with pytest.raises(ValueError):
        sz.risk_usd(10000, 0.0)


def test_lots_from_risk_bounds():
    floor = sz.lots_from_risk(25.0, stop_distance=0.5, contract_size=5000, price=41.7)
    assert floor == 0.01  # 25/(0.5*5000)=0.01 exactly -> floor holds
    big = sz.lots_from_risk(5000.0, stop_distance=0.001, contract_size=5000, price=41.7)
    assert big == 100.0  # capped at lots_max
    mid = sz.lots_from_risk(250.0, stop_distance=0.01, contract_size=5000, price=41.7)
    assert abs(mid - 5.0) < 1e-12 and 0.01 < mid < 100.0


def test_lots_from_risk_refuses_zero_stop():
    with pytest.raises(ValueError):
        sz.lots_from_risk(25.0, 0.0, 5000, 41.7)


def test_heat_cap_refuses_over_cap():
    hc = sz.HeatCap(10000, cap_frac=0.01)  # 100 USD cap
    assert hc.try_add(60.0) is True
    assert hc.try_add(60.0) is False  # would exceed
    assert hc.open_risk == 60.0


def test_heat_cap_release_frees_budget():
    hc = sz.HeatCap(10000)
    hc.try_add(80.0)
    hc.release(40.0)
    assert hc.try_add(25.0) is True


def test_vol_target_scale_clamped():
    assert sz.vol_target_scale(0.0, 0.01) == sz.VOL_TARGET_MIN
    assert sz.vol_target_scale(None, 0.01) == sz.VOL_TARGET_MIN
    assert sz.vol_target_scale(0.005, 0.01) == 1.5  # clamped high
    assert sz.vol_target_scale(0.04, 0.01) == 0.5   # clamped low
    assert abs(sz.vol_target_scale(0.02, 0.01) - 0.5) < 1e-12
    assert abs(sz.vol_target_scale(0.0125, 0.01) - 0.8) < 1e-12


def test_dd_controller_normal_to_derisk_to_pause():
    c = sz.DDController()
    assert c.update(5.0) == "NORMAL"
    assert c.update(10.0) == "DERISK" and c.risk_multiplier() == 0.5
    assert c.update(12.6) == "PAUSED" and c.risk_multiplier() == 0.0
    assert c.may_enter() is False


def test_dd_controller_pause_only_fully_resumes():
    c = sz.DDController()
    c.update(13.0)
    assert c.update(9.0) == "PAUSED"   # hysteresis: no partial resume from PAUSED
    assert c.update(7.9) == "NORMAL"   # below RESUME_DD
    assert c.risk_multiplier() == 1.0 and c.may_enter() is True


def test_dd_controller_derisk_resumes_below_resume():
    c = sz.DDController()
    c.update(11.0)
    assert c.update(7.5) == "NORMAL"


def test_dd_controller_locked_constants():
    assert (sz.DERISK_DD, sz.PAUSE_DD, sz.RESUME_DD, sz.DERISK_FACTOR) == (10.0, 12.5, 8.0, 0.5)

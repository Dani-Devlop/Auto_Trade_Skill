"""v75 MM3/MM4/MM5 — cost-floor pins (R252): edge<=2x cost must be rejected;
missing metrics fail-closed; structure sl>=2*cost enforced."""
from __future__ import annotations
import os, sys
import pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from v70_dispatcher import cost_floor

SI = {"data": {"point": 0.0001, "spread_median_price": 0.0001}}

def test_pass_healthy():
    ok, why, d = cost_floor("EURUSD", 1, 1.1000, 0.0020, 0.5, SI)
    assert ok and why == "ok"

def test_reject_thin_sl():
    # sl_dist = 0.0001 < 2*cost = 2*0.0001*1.5=0.0003 -> structural reject
    ok, why, d = cost_floor("EURUSD", 1, 1.1000, 0.0001, 0.5, SI)
    assert not ok and "cost_floor_struct" in why

def test_reject_edge_below_2x_cost():
    # sl ok but exp_r < 2*cost_r
    ok, why, d = cost_floor("EURUSD", 1, 1.1000, 0.0020, 0.01, SI)
    assert not ok and "cost_floor_edge" in why

def test_fail_closed_missing_metrics():
    ok, why, d = cost_floor("EURUSD", 1, 1.1000, 0.0020, 0.5, {"data": {"point": 0, "spread_median_price": 0}})
    assert not ok and why == "no_symbol_metrics"

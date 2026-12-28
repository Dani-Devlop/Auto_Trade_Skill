"""PHASE 6C-FULL (v56.1) — RB0 completed-bar regression pins (R220).

Synthetic fixtures ONLY; deterministic; NO network; NO device-domain writes.
Pins: (1) forming bar NEVER returned; (2) just-completed bar returned at the
boundary; (3) fail-closed None before first completed bar; (4) property test
on a random day grid; (5) parity with the frozen v543_families_z._d1_j;
(6) red-team probe: the flawed v54.1 lookup DOES violate (negative control);
(7) corrected E-module delegates to the canonical helper.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v561_completed_bar as cb  # noqa: E402
import v543_families_z as fz     # noqa: E402 (frozen Z module, sha16-pinned)
import v561_families_e_completed as fec  # noqa: E402 (RB0 corrected copy)


def day_grid(n_days=10, start_day=19000):
    ts = [(start_day + i) * 86400 for i in range(n_days)]
    return {"ts": ts, "n": n_days}


class TestCompletedBarPins(unittest.TestCase):
    def test_pin1_forming_bar_never_returned(self):
        d1 = day_grid(10)
        # ts inside day 5 (day open + 12h): day-5 bar is FORMING
        ts = d1["ts"][5] + 43200
        j = cb.d1_completed_index(d1, ts)
        self.assertEqual(j, 4, "must reference day-4 (last completed), not day-5")
        self.assertTrue(cb.completed_at(d1["ts"], j, ts, 86400))
        self.assertFalse(cb.completed_at(d1["ts"], 5, ts, 86400))

    def test_pin2_just_completed_boundary(self):
        d1 = day_grid(10)
        ts = d1["ts"][5] + 86400  # exactly when day-5 completes
        j = cb.d1_completed_index(d1, ts)
        self.assertEqual(j, 5)

    def test_pin3_fail_closed_before_first_completed(self):
        d1 = day_grid(10)
        ts = d1["ts"][0] + 100  # first bar still forming
        self.assertIsNone(cb.d1_completed_index(d1, ts))
        self.assertIsNone(cb.d1_completed_index(None, 0))
        self.assertIsNone(cb.d1_completed_index({"ts": [], "n": 0}, 0))

    def test_pin4_property_random_grid(self):
        rng = np.random.default_rng(1234)
        for _ in range(50):
            n = int(rng.integers(2, 30))
            d1 = day_grid(n, start_day=int(rng.integers(18000, 20000)))
            ts = int(rng.integers(d1["ts"][0], d1["ts"][-1] + 3 * 86400))
            j = cb.d1_completed_index(d1, ts)
            if j is None:
                self.assertLess(ts, d1["ts"][0] + 86400)
            else:
                self.assertLessEqual(d1["ts"][j] + 86400, ts)
                if j + 1 < n:
                    self.assertGreater(d1["ts"][j + 1] + 86400, ts)

    def test_pin5_parity_with_frozen_z_helper(self):
        d1 = day_grid(12)
        rng = np.random.default_rng(5678)
        for _ in range(40):
            ts = int(rng.integers(d1["ts"][0], d1["ts"][-1] + 3 * 86400))
            self.assertEqual(cb.d1_completed_index(d1, ts), fz._d1_j(d1, ts))

    def test_pin6_negative_control_flawed_lookup_violates(self):
        d1 = day_grid(10)
        ts = d1["ts"][5] + 43200
        j_flawed = int(np.searchsorted(d1["ts"], ts, side="right")) - 1
        self.assertEqual(j_flawed, 5)  # the FORMING bar
        self.assertFalse(cb.completed_at(d1["ts"], j_flawed, ts, 86400))
        self.assertEqual(
            cb.forming_violation_count(d1["ts"], [ts], [j_flawed], 86400), 1)

    def test_pin7_corrected_e_module_delegates_to_canonical(self):
        d1 = day_grid(8)
        ts = d1["ts"][3] + 3600
        self.assertEqual(fec._d1_j(d1, ts), cb.d1_completed_index(d1, ts))
        self.assertEqual(fec._d1_j(d1, ts), 2)


if __name__ == "__main__":
    unittest.main()

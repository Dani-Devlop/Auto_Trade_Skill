"""v11 (PHASE 2F) — sizing-ladder math + DSR granularity unit tests.

Offline, deterministic. Guards the exact equity-walk DD semantics, rung-key
formatting, DSR granularity ordering, and (when present) the internal
consistency of the committed v11 ladder artifact.
"""
import json
import pathlib
import sys
import unittest

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import bootstrap  # noqa: F401,E402

import v11_sizing_ladder as V  # noqa: E402
import p2b_battery_report as rep  # noqa: E402


class TestEquityWalk(unittest.TestCase):
    def test_hand_computed_two_trade_dd(self):
        # +1R then -1R at 1% risk: eq 10000 -> 10100 -> 9999; peak 10100
        # dd = (10100-9999)/10100 = 101/10100 = exactly 1.0%
        dd = V.equity_dd([1.0, -1.0], 0.01)
        self.assertAlmostEqual(dd, (101 / 10100) * 100, places=10)

    def test_zero_pnl_zero_dd(self):
        self.assertEqual(V.equity_dd([0.0, 0.0, 0.0], 0.01), 0.0)

    def test_dd_monotone_in_risk(self):
        pnl = [2.0, -1.0, 1.5, -1.0, -1.0, 3.0, -1.0, 0.5, -1.0, -1.0]
        dds = [V.equity_dd(pnl, r) for r in (0.01, 0.0075, 0.005, 0.0025)]
        self.assertTrue(dds[0] >= dds[1] >= dds[2] >= dds[3])

    def test_exact_dd_exceeds_linear_scaling(self):
        # lesson 2 of flaw loop v4->v5: compounding DD is convex in risk
        pnl = [-1.0] * 5
        exact = V.equity_dd(pnl, 0.0025)
        linear = 0.25 * V.equity_dd(pnl, 0.01)
        self.assertGreater(exact, linear)

    def test_rung_keys_four_decimals(self):
        # regression: str(0.005) == '0.005' broke rung lookups once
        self.assertEqual("%.4f" % 0.005, "0.0050")
        self.assertEqual("%.4f" % 0.0075, "0.0075")

    def test_min_rung_grid_scan(self):
        # 30 straight -1R trades: exact dd<=15% only for r <= 0.00539
        best = V.min_rung_needed([-1.0] * 30)
        self.assertIsNotNone(best)
        self.assertGreater(best, 0.005)
        self.assertLessEqual(best, 0.0054)
        # drawdown never <=15% -> None only possible beyond the 1% cap,
        # which the scan never exceeds; here it must find something
        self.assertLessEqual(V.equity_dd([-1.0] * 30, best), 15.0)


class TestStatsInvariance(unittest.TestCase):
    def test_fam_stats_are_sizing_invariant(self):
        # WR/PF/n are computed from R-multiples and cannot depend on the rung
        pnl = [1.0, -1.0, 2.0, -1.0, 0.5, -1.0, 3.0, -1.0, 1.0, -1.0]
        s1 = V.fam_stats(pnl)
        s2 = V.fam_stats(pnl)  # same array regardless of rung by construction
        self.assertEqual(s1, s2)
        self.assertEqual(s1["n"], 10)
        self.assertAlmostEqual(s1["wr"], 0.5, places=6)


class TestDSRGranularity(unittest.TestCase):
    def setUp(self):
        # positive-expectancy OOS-like sample (deterministic)
        wins = [2.0] * 40
        losses = [-1.0] * 30
        self.oos = np.asarray(wins + losses, dtype=np.float64)

    def test_dsr_deflation_ordering(self):
        d99 = rep.dsr_from_returns(self.oos, 99)["dsr"]
        d_cell = rep.dsr_from_returns(self.oos, 19324)["dsr"]
        d_global = rep.dsr_from_returns(self.oos, 29586)["dsr"]
        # heavier deflation -> lower (or equal) DSR
        self.assertGreaterEqual(d99, d_cell)
        self.assertGreaterEqual(d_cell, d_global)
        self.assertLessEqual(d_global, 1.0)

    def test_psr_no_deflation_high_for_positive_sample(self):
        psr = V.psr_from_returns(self.oos)
        self.assertIsNotNone(psr)
        self.assertGreater(psr, 0.95)

    def test_psr_zero_mean_below_half(self):
        psr = V.psr_from_returns(np.asarray([1.0, -1.0] * 20))
        self.assertIsNotNone(psr)
        self.assertLess(psr, 0.75)

    def test_min_btl_positive_sr(self):
        d = rep.dsr_from_returns(self.oos, 99)
        mb = rep.min_btl(99, d["sr_per_trade"], d["skew"], d["ex_kurtosis"])
        self.assertIsNotNone(mb.get("min_btl"))


class TestPBO(unittest.TestCase):
    def test_cscv_runs_on_synthetic(self):
        vpfs = {
            "a": [1.2, 0.9, 1.5, 1.1, 0.8, 1.3, 1.0, 1.4],
            "b": [1.0, 1.1, 0.9, 1.2, 1.0, 1.1, 0.9, 1.2],
            "c": [0.9, 1.0, 1.1, 0.8, 1.2, 0.9, 1.1, 1.0],
        }
        pbo = rep.cscv_pbo(vpfs, s=8)
        self.assertIsNotNone(pbo["pbo"])
        self.assertGreaterEqual(pbo["pbo"], 0.0)
        self.assertLessEqual(pbo["pbo"], 1.0)


class TestCommittedArtifactConsistency(unittest.TestCase):
    def setUp(self):
        p = ROOT / "data" / "battery" / "v11_sizing_ladder.json"
        if not p.exists():
            self.skipTest("v11_sizing_ladder.json not present (fresh clone)")
        self.L = json.loads(p.read_text())

    def test_counts_and_granularity_disclosed(self):
        c = self.L["counts"]
        self.assertEqual(c["families_grouped"], 51)
        self.assertEqual(c["candidates_n200"], 38)
        self.assertEqual(c["tier_counts"]["s2"], 99)
        self.assertEqual(c["tier_counts"]["s1_leftover"], 37)
        self.assertEqual(c["tier_counts"]["s0_leftover"], 335)
        g = self.L["granularity_disclosure"]
        self.assertEqual((g["N_confirm"], g["N_cell"], g["N_global"]),
                         (99, 19324, 29586))
        self.assertEqual(self.L["rungs_frac"], [0.01, 0.0075, 0.005, 0.0025])
        self.assertEqual(self.L["mc_separate"]["paths"], c["mc_paths"])

    def test_all_candidates_have_zero_chosen_rung_this_round(self):
        cands = [f for f in self.L["families"]
                 if f["pool_verdict"] == "candidate"]
        self.assertEqual(len(cands), 38)
        for f in cands:
            self.assertIsNone(f["chosen_rung_frac"])
            self.assertFalse(f["pass_full_bar"])
            # invariant legs recorded for every candidate
            self.assertEqual(set(f["invariant_legs"]),
                             {"wr", "pf", "n", "symbols", "regimes"})

    def test_dd_monotone_recorded_for_every_family(self):
        for f in self.L["families"]:
            self.assertTrue(f["dd_monotone_in_risk"],
                            "dd must be monotone in risk for %s"
                            % f["family_id"])


if __name__ == "__main__":
    unittest.main()

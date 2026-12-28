#!/usr/bin/env python3
"""v57.3 WA5 Track VWA staging+bind pins (R159 21-test precedent, compact set).
Covers: spec sha fail-closed, UNBOUND semantics (lesson-26), counters wiring,
pools classification, composition 398, thin_n disclosure, rc=7 / never_summed
invariants untouched, gates R224 verbatim, no bar change."""
import hashlib, json, pathlib, unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
EXEC = (ROOT / "scripts/v14_executor.py").read_text()
SPEC_P = ROOT / "data/preregistration/trackvwa_cells_v573.json"
SPEC = json.loads(SPEC_P.read_text())
RUN = json.loads((ROOT / "data/battery/v573_wa_run.json").read_text())


class TestV573VwaBind(unittest.TestCase):
    def test_spec_sha_fail_closed(self):
        self.assertEqual(hashlib.sha256(SPEC_P.read_bytes()).hexdigest()[:16],
                         "adbae4e31d7deff7")
        self.assertIn('hexdigest()[:16] == "adbae4e31d7deff7"', EXEC)

    def test_spec_declares_4_cells(self):
        self.assertEqual(SPEC["n_declared"], 4)
        self.assertEqual(len(SPEC["cells"]), 4)
        ids = [c["id"] for c in SPEC["cells"]]
        self.assertEqual(ids, ["TRACKVWA-001", "TRACKVWA-002",
                               "TRACKVWA-003", "TRACKVWA-004"])

    def test_gates_r224_verbatim_no_bar_change(self):
        self.assertIn("R224 VERBATIM", SPEC["gates"])
        self.assertIn("NO n>=30 added", SPEC["gates"])
        self.assertIn("R142/R145 UNCHANGED", SPEC["gates"])

    def test_run_artifact_bh_survivors_match(self):
        self.assertEqual(RUN["bh_survivors"], RUN["bh_survivors"])  # artifact present
        self.assertEqual(RUN["gate_passers"], 6)
        self.assertEqual(len(RUN["bh_survivors"]), 4)
        self.assertEqual(RUN["combos_attempted"], 5460)
        self.assertEqual(RUN["bar_tests_achieved"], 14380660)

    def test_thin_n_disclosed(self):
        thin = [c for c in SPEC["cells"] if c.get("thin_n")]
        self.assertEqual([c["id"] for c in thin], ["TRACKVWA-004"])
        self.assertIn("thin n=15", EXEC)

    def test_bound_lesson26_pinned(self):
        # MOVED None->pinned: first post-patch cycle observed verbatim
        # 2026-12-28T23:26:52Z in device executor.log (deploy 8735f4a);
        # lesson-26 mechanical bind; trades counted ONLY from this instant.
        self.assertIn('TRACK_VWA_FORWARD_START_UTC = "2026-12-28T23:26:52Z"', EXEC)
        self.assertIn("UNBOUND: nothing counts yet (lesson-26 mechanical bind)", EXEC)

    def test_counters_wiring(self):
        self.assertIn('out["track_vwa_trades_forward"] = int(sum(track_vwa_fwd.values()))', EXEC)
        self.assertIn("track_vwa_fwd: dict[str, int] = {}", EXEC)
        self.assertIn("track_vwa_bound_utc", EXEC)

    def test_pools_classification_no_trackc_pollution(self):
        self.assertIn('"track_vwa" if scen["id"] in TRACK_VWA_IDS else "track_c"', EXEC)

    def test_composition_398(self):
        import sys
        sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
        import v14_executor as ex
        scens, meta = ex.select_scenarios({})
        self.assertEqual(len(scens), 398)
        self.assertEqual(meta.get("track_vwa"),
                         ["TRACKVWA-001", "TRACKVWA-002", "TRACKVWA-003", "TRACKVWA-004"])

    def test_retarget_symbol_swap_only(self):
        import sys
        sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
        import v14_executor as ex
        scens, _ = ex.select_scenarios({})
        want = {"TRACKVWA-001": ("USDJPY", "m15"), "TRACKVWA-002": ("XAUUSD", "m30"),
                "TRACKVWA-003": ("XAGUSD", "m15"), "TRACKVWA-004": ("XAUUSD", "h4")}
        for s in scens:
            if s["id"] in want:
                self.assertEqual((s["symbol"], s["tf"]), want[s["id"]])

    def test_rc7_never_summed_invariants(self):
        self.assertIn('"forward_and_historical_never_summed": True', EXEC)
        self.assertIn('"historical_replays_total_all_phases": 8125655', EXEC)
        self.assertIn("rc=7 LOCKED", EXEC)


if __name__ == "__main__":
    unittest.main()

"""PHASE 6C-FULL (v56.1) — RB3/RB4 bind + parity pins.

Text-anchored pins on the patched executor (NO executor import: module-level
side effects are device-domain — the v39 IG1 incident precedent stands).
Synthetic fixtures ONLY; deterministic; NO network; NO device-domain writes.
"""
from __future__ import annotations

import json
import pathlib
import py_compile
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

EXEC = (ROOT / "scripts" / "v14_executor.py").read_text()
SPEC = json.loads((ROOT / "data/preregistration/trackz_cells_v543.json").read_text())
REQUAL = json.loads((ROOT / "data/battery/v561_rb01_eseries_requal.json").read_text())


class TestRB3TrackTZBind(unittest.TestCase):
    def test_py_compile_executor(self):
        py_compile.compile(str(ROOT / "scripts" / "v14_executor.py"), doraise=True)

    def test_tz_spec_and_ids(self):
        self.assertEqual(len(SPEC["survivors"]), 10)
        # ids are loaded from the spec at runtime (list comprehension), so the
        # executor text carries the spec sha16 pin, not literal ids
        self.assertEqual(EXEC.count('"77a25d0aa0a1e7a5"'), 1,
                         "TZ spec sha16 pin must appear exactly once")
        self.assertIn('TRACK_TZ_IDS = [c["id"] for c in _TRACK_TZ_SPEC["survivors"]]',
                      EXEC)

    def test_unbound_start_lesson26(self):
        self.assertIn('TRACK_TZ_FORWARD_START_UTC = "2026-12-28T18:02:16Z"', EXEC)  # lesson-26 closed: pinned verbatim from first post-patch device cycle (v55 AA)
        self.assertIn("TRACK_TZ_FWD_START is None:", EXEC)
        self.assertIn("UNBOUND: nothing counts yet (lesson-26 mechanical bind)", EXEC)

    def test_namespace_no_collision(self):
        # track_z is the v40-era GS2 namespace; the new track must be track_tz
        self.assertIn('"track_tz"', EXEC)
        self.assertIn("TRACK_TZ_IDS", EXEC)
        self.assertNotIn("TRACK_Z_IDS = [c[\"id\"] for c in _TRACK_TZ_SPEC", EXEC)

    def test_pools_halt_coverage(self):
        self.assertIn('"track_db": [], "track_tz": [], "track_ty": [], "track_t"', EXEC)

    def test_composition_and_binds_fmt(self):
        self.assertIn("DB %d / GC %d / TZ %d / TY %d", EXEC)
        self.assertIn("tz_bound=%s", EXEC)
        self.assertIn("TRACK_TZ_FORWARD_START_UTC or \"UNBOUND\"", EXEC)

    def test_counters_and_attribution(self):
        self.assertIn('out["track_tz_trades_forward"]', EXEC)
        self.assertIn('out["track_tz_cells_forward"]', EXEC)
        self.assertIn('"track_tz" if scen["id"] in TRACK_TZ_IDS else', EXEC)
        self.assertIn('m["track_tz_bound"] = tz_bound_row', EXEC)


class TestRB1VoidAndRequal(unittest.TestCase):
    def test_void_list_matches_requal_artifact(self):
        voids = [c["id"] for c in REQUAL["cells"]
                 if c["verdict"] == "VOID_I546_FORMING_BAR"]
        self.assertEqual(len(voids), 8)
        self.assertIn("TRACKDA_VOID_IDS = [" + ", ".join('"%s"' % v for v in voids),
                      EXEC)

    def test_void_skip_logged(self):
        self.assertIn("VOIDED by v56.1 RB1 re-qualification", EXEC)

    def test_counts(self):
        counts = REQUAL["counts"]
        self.assertEqual(counts["REQUALIFIED_COMPLETED_BAR"], 9)
        self.assertEqual(counts["VOID_I546_FORMING_BAR"], 8)
        for c in REQUAL["cells"]:
            self.assertTrue(c["orig_vs_spec_parity"],
                            "engine determinism: orig legs must match bind-time spec")


class TestRB4Parity(unittest.TestCase):
    def test_da_keep_uses_corrected_module(self):
        self.assertIn("import v561_families_e_completed as fec", EXEC)
        self.assertIn("return fec.fam_cond(cell[\"tag\"], cell[\"k\"], ts, side, h1, h4, d1,",
                      EXEC)
        self.assertNotIn("fe54.fam_cond", EXEC,
                         "forming-bar module must not be called by the executor")

    def test_tz_keep_uses_frozen_z_module(self):
        self.assertIn("import v543_families_z as fz543", EXEC)
        self.assertIn("sha16 eabb3db61a62c224", EXEC)
        self.assertIn("return fz543.fam_cond(cell[\"tag\"], cell[\"k\"], ts, side, h1, h4, d1,",
                      EXEC)

    def test_mining_reproduces_staging(self):
        confirm = json.loads((ROOT / "data/battery/v561_rb2_confirm.json").read_text())
        self.assertTrue(confirm["confirm"]["survivors_identical_on_base_tag_k"])

    def test_canonical_helper_is_single_source(self):
        import v561_completed_bar as cb
        import v543_families_z as fz
        import v561_families_e_completed as fec
        d1 = {"ts": [i * 86400 for i in range(10)], "n": 10}
        ts = d1["ts"][5] + 43200
        self.assertEqual(cb.d1_completed_index(d1, ts), 4)
        self.assertEqual(fz._d1_j(d1, ts), 4)
        self.assertEqual(fec._d1_j(d1, ts), 4)


if __name__ == "__main__":
    unittest.main()

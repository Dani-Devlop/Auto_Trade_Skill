"""PHASE 7A-FULL (v55) AB1 — Track TY bind pins (mirror of v56.1 RB3 RB4 pins).

Pins the 13-survivor forward-only bind: spec sha16, predicates module sha16,
UNBOUND lesson-26 semantics, composition plumbing (meta/pools/attribution),
counters + note, and rc=7 shadow invariants. Owner word: ALL BINDS (v55).
"""
import hashlib
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
EXEC = (ROOT / "scripts" / "v14_executor.py").read_text()
SPEC_PATH = ROOT / "data" / "preregistration" / "tracky_cells_v561.json"
SPEC = json.loads(SPEC_PATH.read_text())


class TestV55AB1BindTrackY(unittest.TestCase):
    def test_spec_shape_13_survivors(self):
        self.assertEqual(SPEC.get("schema"), "tracky_cells_v561")
        self.assertEqual(len(SPEC["survivors"]), 13)
        ids = [c["id"] for c in SPEC["survivors"]]
        self.assertEqual(len(set(ids)), 13)
        for c in SPEC["survivors"]:
            self.assertIn("base", c)
            self.assertIn("tag", c)
            self.assertIn("k", c)

    def test_spec_sha16_pinned_in_executor(self):
        h = hashlib.sha256(SPEC_PATH.read_bytes()).hexdigest()[:16]
        self.assertEqual(h, "27a1f82b7db491b0")
        # executor text carries the spec sha16 pin, not literal ids
        self.assertEqual(EXEC.count('"27a1f82b7db491b0"'), 1,
                         "TY spec sha16 pin must appear exactly once")

    def test_predicates_module_sha16_pinned(self):
        h = hashlib.sha256((ROOT / "scripts" / "v561_families_y.py")
                           .read_bytes()).hexdigest()[:16]
        self.assertEqual(h, "9aecea2d0d1b6309")
        self.assertEqual(EXEC.count('"9aecea2d0d1b6309"'), 1,
                         "TY predicates sha16 asserted at spec load (fail-closed)")

    def test_executor_binding_structure(self):
        self.assertIn('TRACK_TY_IDS = [c["id"] for c in _TRACK_TY_SPEC["survivors"]]',
                      EXEC)
        self.assertIn('TRACK_TY_FORWARD_START_UTC = "2026-12-28T18:02:16Z"', EXEC)  # lesson-26 closed: pinned verbatim from first post-patch device cycle (v55 AA)
        self.assertIn("TRACK_TY_FWD_START is None:", EXEC)
        self.assertIn("UNBOUND: nothing counts yet (lesson-26 mechanical bind)",
                      EXEC)
        self.assertIn("for scen_ty in _track_ty_scenarios():", EXEC)

    def test_executor_plumbing(self):
        self.assertIn('"track_ty"', EXEC)
        self.assertIn('"track_ty": []', EXEC)
        self.assertIn('out["track_ty_trades_forward"]', EXEC)
        self.assertIn('out["track_ty_cells_forward"]', EXEC)
        self.assertIn('"track_ty" if scen["id"] in TRACK_TY_IDS else', EXEC)
        self.assertIn('m["track_ty_bound"] = ty_bound_row', EXEC)
        self.assertIn("ty_bound=%s", EXEC)
        self.assertIn('TRACK_TY_FORWARD_START_UTC or "UNBOUND"', EXEC)
        self.assertIn("GC %d / TZ %d / TY %d", EXEC)

    def test_no_track_y_namespace_collision(self):
        # Track Y namespace belongs to the v46-era 59 Y cells (3L IB1);
        # the new track must be Track TY (track_ty), mirroring the TZ rule.
        self.assertNotIn('TRACK_Y_IDS = [c["id"] for c in _TRACK_TY_SPEC',
                         EXEC)

    def test_forward_only_shadow_invariants(self):
        # rc=7 LOCKED: no order path introduced by the bind; the executor
        # must keep the refusal contract and never_summed invariant intact.
        self.assertIn('"forward_and_historical_never_summed": True', EXEC)
        self.assertIn('out["forward_paper_trades"]', EXEC)
        self.assertIn('"historical_replays_total_all_phases": 8125655', EXEC)

    def test_composition_math_398(self):
        # 394 (v55 AB1 final) + 4 VWA = 398; pinned across 12 test files.
        # (history: 381 + 13 TY = 394 v55 AB1; 4 VWA = v57.3 WA5 BIND PASSERS)
        n = 0
        for f in (ROOT / "tests").glob("test_*.py"):
            n += f.read_text().count("len(scens) == 398")
        self.assertGreaterEqual(n, 11)
        stale = [f.name for f in (ROOT / "tests").glob("test_*.py")
                 if f.name != "test_v55_ab1_bind_tracky.py"
                 and "len(scens) == 394" in f.read_text()]
        self.assertEqual(stale, [], "stale 394 composition pins: %s" % stale)


if __name__ == "__main__":
    unittest.main()

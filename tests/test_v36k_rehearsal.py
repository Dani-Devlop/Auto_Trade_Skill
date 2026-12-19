"""PHASE 3K (v36k) HB5 — DEMO PIPELINE MOCK REHEARSAL tests (R59/R52/R49).

Covers: order-module structural rc=7 refusal (env + non-MOCK mode), rehearsal
summary invariants (kill-switch fired, post-halt blocks, chain verified,
all-MOCK modes), journal chain verification of the committed rehearsal
artifact, and forward-counter non-touchment.
"""
import importlib.util
import json
import pathlib
import sys
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))


def _load(name):
    spec = importlib.util.spec_from_file_location(
        name, str(REPO / "scripts" / ("%s.py" % name)))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


REHEARSAL_DIR = REPO / "data" / "forward" / "demo_rehearsal_v36k"


class TestHB5Rehearsal(unittest.TestCase):
    def test_rehearsal_artifacts_committed_and_passing(self):
        summary = json.loads((REHEARSAL_DIR / "rehearsal_summary.json").read_text())
        self.assertEqual(summary["schema"], "v36k-HB5-demo-rehearsal")
        self.assertTrue(summary["passed"])
        self.assertEqual(summary["mode"], "MOCK_REHEARSAL_R59")
        self.assertGreaterEqual(summary["dd_final_pct"], 15.0)

    def test_rehearsal_journal_chain_verified(self):
        import v45_shadow_engine as se
        v = se.journal_verify(REHEARSAL_DIR / "rehearsal_journal.jsonl")
        self.assertTrue(v["ok"], v)
        lines = [json.loads(l) for l in
                 (REHEARSAL_DIR / "rehearsal_journal.jsonl").read_text().splitlines()
                 if l.strip()]
        self.assertTrue(all(l.get("mode") == "MOCK" for l in lines))
        events = [l["event"] for l in lines]
        self.assertEqual(events.count("HALT"), 1)
        self.assertEqual(events.count("ORDER_CLOSE"), 1)

    def test_no_order_after_halt_invariant(self):
        lines = [json.loads(l) for l in
                 (REHEARSAL_DIR / "rehearsal_journal.jsonl").read_text().splitlines()
                 if l.strip()]
        seen_halt = False
        for rec in lines:
            if rec["event"] == "HALT":
                seen_halt = True
            self.assertNotEqual(rec["event"], "ORDER_PLACE") if seen_halt else None
            if seen_halt:
                self.assertNotIn(rec["event"], ("ORDER_PLACE",))

    def test_order_module_refusal_paths(self):
        om = _load("v36k_order_module")
        with self.assertRaises(om.RefusalError):
            om._guard("LIVE")
        with self.assertRaises(om.RefusalError):
            om._guard("DEMO")

    def test_forward_counters_untouched(self):
        counters = json.loads((REPO / "data/forward/counters.json").read_text())
        self.assertEqual(int(counters["forward_demo_trades"]), 0)
        self.assertTrue(counters["forward_and_historical_never_summed"])


if __name__ == "__main__":
    unittest.main()

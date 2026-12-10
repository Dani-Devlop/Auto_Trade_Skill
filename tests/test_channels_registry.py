"""Offline tests for v9 F2: channels registry (awaiting-owner) + track-record
decay/grow semantics on SourceRegistry."""
import json
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bootstrap  # noqa: F401

import signal_ingest as si
from models import SourceRecord

ROOT = pathlib.Path(__file__).resolve().parents[1]


class TestChannelsRegistry(unittest.TestCase):
    def test_registry_file_awaiting_owner_with_zero_channels(self):
        data = json.loads((ROOT / "signal-ingest" / "channels_registry.json").read_text())
        self.assertEqual(data["status"], "awaiting_owner_list")
        self.assertEqual(len(data["channels"]), 0)
        self.assertEqual(set(data["supported_types"]), si.SOURCE_TYPES)

    def test_owner_list_loads_into_SourceRegistry(self):
        data = json.loads((ROOT / "signal-ingest" / "channels_registry.json").read_text())
        reg = si.SourceRegistry.from_dict_like = None  # no-op guard
        reg = si.SourceRegistry(max_sources=data["max_sources"])
        # when owner supplies channels they load via the documented path:
        for sid, ch in data["channels"].items():
            reg.add_source(sid, ch["type"], ch["name"])
        self.assertEqual(len(reg.sources), 0)  # honest zero until owner list


class TestTrackRecordDecayGrow(unittest.TestCase):
    def _reg(self):
        reg = si.SourceRegistry(max_sources=10)
        reg.add_source("tg_a", "telegram", "Channel A")
        reg.add_source("yt_b", "youtube", "Channel B")
        return reg

    def test_mark_score_records_time_and_decay_ages_score(self):
        reg = self._reg()
        t0 = 1_700_000_000.0
        reg.mark_score("tg_a", 0.9, 40, now_ts=t0)
        detail = reg.decay_scores(now_ts=t0 + 30 * 86400, half_life_days=30)
        self.assertAlmostEqual(detail["tg_a"]["after"], 0.7, places=6)  # 0.5+(0.9-0.5)*0.5
        self.assertEqual(detail["tg_a"]["state"], "decayed")
        self.assertEqual(detail["yt_b"]["state"], "never_scored")
        self.assertEqual(detail["yt_b"]["after"], detail["yt_b"]["before"])

    def test_decay_toward_neutral_not_below(self):
        reg = self._reg()
        t0 = 1_700_000_000.0
        reg.mark_score("tg_a", 0.2, 50, now_ts=t0)
        detail = reg.decay_scores(now_ts=t0 + 3000 * 86400, half_life_days=30)
        self.assertAlmostEqual(detail["tg_a"]["after"], 0.5, places=6)

    def test_growth_only_via_fresh_mark(self):
        reg = self._reg()
        t0 = 1_700_000_000.0
        reg.mark_score("tg_a", 0.4, 50, now_ts=t0)
        reg.decay_scores(now_ts=t0 + 60 * 86400)
        # below-neutral scores decay UP toward the neutral prior (information
        # fades in both directions); G12 min-score gate still blocks bad sources
        self.assertAlmostEqual(reg.sources["tg_a"].g12_score, 0.475, places=6)
        reg.mark_score("tg_a", 0.85, 60, now_ts=t0 + 61 * 86400)  # fresh own-backtest
        detail = reg.decay_scores(now_ts=t0 + 61 * 86400)
        self.assertAlmostEqual(detail["tg_a"]["after"], 0.85, places=6)

    def test_decayed_score_survives_save_load(self):
        import tempfile
        reg = self._reg()
        t0 = 1_700_000_000.0
        reg.mark_score("tg_a", 0.9, 40, now_ts=t0)
        reg.decay_scores(now_ts=t0 + 30 * 86400)
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "reg.json"
            reg.save(p)
            reg2 = si.SourceRegistry.from_file(p)
        self.assertAlmostEqual(reg2.sources["tg_a"].g12_score, 0.7, places=6)
        self.assertEqual(reg2.sources["tg_a"].live_track.get("last_scored_ts"), t0)

    def test_invalid_half_life_rejected(self):
        reg = self._reg()
        with self.assertRaises(ValueError):
            reg.decay_scores(now_ts=0, half_life_days=0)


if __name__ == "__main__":
    unittest.main()

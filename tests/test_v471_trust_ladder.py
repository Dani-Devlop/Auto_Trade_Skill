"""v47.1 UD2 — trust ladder gates: never skip rungs, owner words required."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v471_trust_ladder as tl  # noqa: E402


def test_rung0_passes_on_24h_leg():
    assert tl.rung0_pass(sustain_hours=24.0, real_signals=10) is True


def test_rung0_passes_on_100_signal_leg():
    assert tl.rung0_pass(sustain_hours=5.0, real_signals=100) is True


def test_rung0_fails_below_both():
    assert tl.rung0_pass(sustain_hours=23.9, real_signals=99) is False


def test_rung0_fails_on_missing_data():
    assert tl.rung0_pass(None, 500) is False
    assert tl.rung0_pass(30.0, None) is False


def test_first_confirm_requires_any_true():
    assert tl.first_confirm_confirmed([False, False]) is False
    assert tl.first_confirm_confirmed([]) is False
    assert tl.first_confirm_confirmed([False, True]) is True


def test_rung1_requires_everything():
    assert tl.can_enter_rung1(0, True, True, True, "AUTONOMOUS DEMO") is True
    assert tl.can_enter_rung1(0, False, True, True, "AUTONOMOUS DEMO") is False
    assert tl.can_enter_rung1(0, True, False, True, "AUTONOMOUS DEMO") is False
    assert tl.can_enter_rung1(0, True, True, False, "AUTONOMOUS DEMO") is False  # pass_set=0 locked
    assert tl.can_enter_rung1(0, True, True, True, "CONNECT LIVE") is False      # wrong word
    assert tl.can_enter_rung1(1, True, True, True, "AUTONOMOUS DEMO") is False   # already rung1


def test_rung2_requires_rung1_and_positive_demo():
    assert tl.can_enter_rung2(1, 120, 0.01, 5.0, 15.0, 0.4, 0.5, "TINY-SIZE-ACK") is True
    assert tl.can_enter_rung2(0, 120, 0.01, 5.0, 15.0, 0.4, 0.5, "TINY-SIZE-ACK") is False  # skip
    assert tl.can_enter_rung2(1, 99, 0.01, 5.0, 15.0, 0.4, 0.5, "TINY-SIZE-ACK") is False   # <100
    assert tl.can_enter_rung2(1, 120, -0.01, 5.0, 15.0, 0.4, 0.5, "TINY-SIZE-ACK") is False  # neg exp
    assert tl.can_enter_rung2(1, 120, 0.01, 16.0, 15.0, 0.4, 0.5, "TINY-SIZE-ACK") is False  # DD breach
    assert tl.can_enter_rung2(1, 120, 0.01, 5.0, 15.0, 0.6, 0.5, "TINY-SIZE-ACK") is False   # slippage
    assert tl.can_enter_rung2(1, 120, 0.01, 5.0, 15.0, 0.4, 0.5, "AUTONOMOUS DEMO") is False  # word


def test_rung3_requires_rung2_and_300_live():
    assert tl.can_enter_rung3(2, 310, 0.005, "SCALE-ACK") is True
    assert tl.can_enter_rung3(1, 310, 0.005, "SCALE-ACK") is False
    assert tl.can_enter_rung3(2, 299, 0.005, "SCALE-ACK") is False
    assert tl.can_enter_rung3(2, 310, -0.001, "SCALE-ACK") is False
    assert tl.can_enter_rung3(2, 310, 0.005, "TINY-SIZE-ACK") is False


def test_owner_word_sets_are_exact():
    assert tl.OWNER_WORDS[1] == {"AUTONOMOUS DEMO"}
    assert tl.OWNER_WORDS[2] == {"TINY-SIZE-ACK"}
    assert "AUTONOMOUS LIVE" in tl.OWNER_WORDS[3] and "SCALE-ACK" in tl.OWNER_WORDS[3]

#!/usr/bin/env python3
"""R292 pin: README safety banner must exist, be FIRST, ENGLISH-ONLY, and link
docs/SAFETY_WARNING.md. Additive-only guarantee: the original README first heading
must still be present after the banner. Banner must never be silently removed."""
from __future__ import annotations

import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

README = os.path.join(REPO, "README.md")
SAFETY = os.path.join(REPO, "docs", "SAFETY_WARNING.md")


def _read(p):
    with open(p, encoding="utf-8") as fh:
        return fh.read()


def test_banner_is_first_block():
    text = _read(README)
    first = text.lstrip().splitlines()[0]
    assert "WARNING" in first and "TESTING ONLY" in first, (
        "README must START with the safety banner heading (R292); got: %r" % first)
    # banner block occupies the top of the file before the original title
    head = text[:4000]
    assert "EXPERIMENTAL / TESTING ONLY" in head
    assert "NOT READY FOR REAL-MONEY TRADING" in head.upper()


def test_banner_english_only():
    text = _read(README)
    banner = text.split("---", 1)[0]
    # ENGLISH-ONLY: reject non-ASCII beyond the explicitly required warning emoji
    # (⚠ 🚧) and the honest-status typographic characters (≈ — ’) used in EN text.
    allowed_non_ascii = set("⚠\ufe0f🚧≈—’“”…×")
    bad = [ch for ch in banner if ord(ch) > 127 and ch not in allowed_non_ascii]
    assert not bad, "banner must be ENGLISH-ONLY (R292); unexpected chars: %r" % bad
    # no CJK / RTL ranges anywhere in the banner
    for ch in banner:
        assert not (0x0600 <= ord(ch) <= 0x06FF), "RTL scripts forbidden in banner"
        assert not (0x4E00 <= ord(ch) <= 0x9FFF), "CJK scripts forbidden in banner"


def test_banner_link_resolves():
    text = _read(README)
    assert "docs/SAFETY_WARNING.md" in text.split("---", 1)[0], (
        "banner must link docs/SAFETY_WARNING.md")
    safety = _read(SAFETY)
    assert "NOT READY FOR REAL-MONEY TRADING" in safety.upper()
    assert "NOT FINANCIAL ADVICE" in safety.upper()
    assert "HIGH RISK OF LOSING MONEY" in safety.upper()
    assert "rc=7" in safety  # live-gate chain documented


def test_additive_only_original_content_present():
    text = _read(README)
    # the original README must survive the banner prepend (additive-only, R214)
    assert "# chart-surgeon · Auto_Trade_Skill" in text
    assert "## Core doctrine" in text
    assert "Paper trading by default" in text


def test_banner_contains_honest_status_table():
    text = _read(README)
    banner = text.split("---", 1)[0]
    for marker in ("LIVE", "rc=7", "77.0", "first-confirm", "REFUSE", "0.01"):
        assert marker in banner, "status table missing honest marker: %s" % marker

#!/usr/bin/env python3
"""v10 — historical COT weekly series (2024+2025) for CGATE.
TFF leveraged-money net per currency (fut_fin_txt_YYYY.zip) + disagg
money-manager net for GOLD/SILVER (fut_disagg_txt_YYYY.zip).
Same route as intel/fetchers/cot.py (probed HTTP 200 2026-12-11).
Output: data/universe/cot_history_v10.json
  {contract: [{d: 'YYYY-MM-DD', net: int}, ...]} weekly, release-lag handled
  downstream (+4 days anti-lookahead, as in registry_r2 CGATE).
"""
from __future__ import annotations

import io
import json
import pathlib
import sys
import time
import urllib.request
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "intel" / "fetchers"))
sys.path.insert(0, str(ROOT / "intel"))
OUT = ROOT / "data" / "universe" / "cot_history_v10.json"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) ATS-v10/1.0 (personal research)"}

YEARS = [2024, 2025]
TFF_URL = "https://www.cftc.gov/files/dea/history/fut_fin_txt_%d.zip"
DISAGG_URL = "https://www.cftc.gov/files/dea/history/fut_disagg_txt_%d.zip"

# FX pair base currency -> TFF contract substring (CME)
TFF_CONTRACTS = {
    "EUR": "EURO FX", "GBP": "BRITISH POUND", "JPY": "JAPANESE YEN",
    "CHF": "SWISS FRANC", "AUD": "AUSTRALIAN DOLLAR", "CAD": "CANADIAN DOLLAR",
    "NZD": "NZ DOLLAR",
}


def fetch_zip(url: str) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=90) as r:
        body = r.read()
    time.sleep(1.0)
    return body


def parse_rows(payload: bytes, keymap: dict) -> list[dict]:
    """keymap: normalized header -> field; reuse cot.py parser via monkey map."""
    from cot import parse_cot_zip  # noqa: E402  (same header normalization)
    return parse_cot_zip(payload)


def main() -> int:
    from cot import parse_cot_zip  # noqa: E402
    out: dict[str, list] = {}
    for year in YEARS:
        body = fetch_zip(TFF_URL % year)
        recs = parse_cot_zip(body)
        n = 0
        for cur, contract in TFF_CONTRACTS.items():
            rows = sorted([r for r in recs if contract.upper() in r["contract"].upper()
                           and r.get("lev_long") is not None
                           and r.get("lev_short") is not None],
                          key=lambda r: r["date"])
            for r in rows:
                out.setdefault(cur, []).append({"d": r["date"],
                                                "net": r["lev_long"] - r["lev_short"]})
            n += len(rows)
        print("TFF %d: %d leveraged-money rows over %d contracts" % (year, n, len(TFF_CONTRACTS)))
        time.sleep(2.0)
    for year in YEARS:
        body = fetch_zip(DISAGG_URL % year)
        recs = parse_cot_zip(body)
        n = 0
        for cur, contract in (("XAG", "SILVER"), ("XAU", "GOLD")):
            rows = sorted([r for r in recs if contract.upper() in r["contract"].upper()
                           and r.get("mm_long") is not None
                           and r.get("mm_short") is not None],
                          key=lambda r: r["date"])
            for r in rows:
                out.setdefault(cur, []).append({"d": r["date"],
                                                "net": r["mm_long"] - r["mm_short"]})
            n += len(rows)
        print("DISAGG %d: %d money-manager rows (gold+silver)" % (year, n))
        time.sleep(2.0)
    # dedupe by (contract, date) keeping last, sort
    clean = {}
    for cur, rows in out.items():
        seen = {}
        for r in rows:
            seen[r["d"]] = r["net"]
        clean[cur] = [{"d": d, "net": seen[d]} for d in sorted(seen)]
    meta = {"source": ["https://www.cftc.gov/files/dea/history/fut_fin_txt_2024.zip",
                       "https://www.cftc.gov/files/dea/history/fut_fin_txt_2025.zip",
                       "https://www.cftc.gov/files/dea/history/fut_disagg_txt_2024.zip",
                       "https://www.cftc.gov/files/dea/history/fut_disagg_txt_2025.zip"],
            "classes": {"FX": "tff_leveraged_money", "XAU/XAG": "disagg_money_manager"},
            "fetched_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "contracts": {k: len(v) for k, v in clean.items()}}
    payload = {"meta": meta, "series": clean}
    OUT.write_text(json.dumps(payload))
    print("-> cot_history_v10.json:", json.dumps(meta["contracts"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

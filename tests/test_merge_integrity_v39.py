#!/usr/bin/env python3
"""v39.1 AF2 — FEATURE-MERGE INTEGRITY REGRESSION SUITE (R35: MUST PASS).

Data-driven checks over the sha-verified fetch (/tmp/v37fetch) + repo data:
  T1 COT symbol map (no inverted map; PAIR2COT semantics; fresh-panel recency)
  T2 COT merge key normalization (forward 'date' -> panel 'd'; +166w property)
  T3 funding unit integrity (ms feed vs seconds engine) — POST-FIX behavior
  T4 session/timezone (UTC epoch math only; server UTC+2 reported, not assumed)
  T5 bar monotonicity + ts magnitude (engine loader contract)
  T6 yahoo/collector ts seconds
  T7 FGATE/CGATE missing-data semantics (registered structural drop, documented)
Run: python3 tests/test_merge_integrity_v39.py (exit 1 on any FAIL).
"""
import gzip
import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb  # noqa: E402

FETCH = pathlib.Path("/tmp/v37fetch")
results = []


def chk(name, ok, detail=""):
    results.append((name, bool(ok), str(detail)[:180]))
    print(("OK   " if ok else "FAIL ") + name + (" | " + str(detail)[:180] if detail else ""))


# T1 COT symbol map
PAIR = vb.PAIR2COT
chk("t1_pair2cot_metals", PAIR.get("XAGUSD") == "XAG" and PAIR.get("XAUUSD") == "XAU",
    {k: PAIR[k] for k in ("XAGUSD", "XAUUSD")})
ex = (ROOT / "scripts" / "v14_executor.py").read_text(errors="replace")
chk("t1_no_inverted_map", "contract_of = {v: k for k, v in vb.PAIR2COT.items()}" not in ex
    and "vb.PAIR2COT.get(sym.upper())" in ex, "v37 AC2 fix carried")
fresh = json.loads((ROOT / "data/forward/cot/cot_merged_v10.json").read_text())
xag = fresh["series"]["XAG"]
chk("t1_fresh_recency", len(xag) >= 140 and xag[-1]["d"] >= "2026-12-01",
    "rows=%d last=%s (AF2-repaired panel: degenerate zero-fills excluded)" % (len(xag), xag[-1]["d"]))

# T2 merge integrity: keys, strictly increasing dates, NO duplicate dates, and the ONLY
# permitted zero row is the disclosed pre-2E legacy XAU 2025-12-30 (cannot be re-verified)
ok_keys = all(("d" in r and "net" in r) for r in xag)
ok_sorted = all(xag[i]["d"] < xag[i + 1]["d"] for i in range(len(xag) - 1))
dups = len(xag) - len({r["d"] for r in xag})
zeros = [r["d"] for r in xag if r["net"] == 0]
xau = fresh["series"]["XAU"]
xau_dups = len(xau) - len({r["d"] for r in xau})
xau_zeros = [r["d"] for r in xau if r["net"] == 0]
chk("t2_merged_keys_sorted_nodup", ok_keys and ok_sorted and dups == 0 and xau_dups == 0,
    "XAG dups=%d XAU dups=%d (AF2 fix: seen updated per addition)" % (dups, xau_dups))
chk("t2_no_degenerate_zeros", zeros == [] and xau_zeros == ["2025-12-30"],
    "XAG zeros=%s XAU zeros=%s (legacy disclosed)" % (zeros, xau_zeros))

# T3 funding unit integrity (POST-FIX)
ce = vb.CostEngine()
fts = ce.funding["BTCUSDT"][0]
chk("t3_funding_ts_seconds", fts[0] < 1e11, "first ts=%d" % fts[0])
cost = ce.funding_cost_frac("BTCUSDT", 1, 1735689600, 1736294400)
chk("t3_funding_cost_nonzero", cost > 0, "7d BTC window cost=%.8f" % cost)
# engine ts bisect now finds entries (FGATE path)
i = int(np.searchsorted(fts, 1736000000))
chk("t3_funding_bisect_hits", 0 < i < len(fts), "bisect index=%d" % i)

# T4 session/timezone
chk("t4_session_utc_epoch", "(int(ts_in) % 86400) // 3600" in ex, "executor session math is UTC-epoch only")
chk("t4_no_localtime_in_executor", "localtime" not in ex, "no local-time feature code")
bridge = (ROOT / "mt5" / "AgentBridge.mq5")
if bridge.exists():
    btxt = bridge.read_text(errors="replace")
    chk("t4_bridge_reports_gmt_offset", "TimeGMT()-TimeCurrent()" in btxt, "server UTC+2 measured+reported, not assumed")
else:
    chk("t4_bridge_reports_gmt_offset", "server_gmt_offset_s" in (ROOT / "scripts" / "v14_mt5_bridge.py").read_text(errors="replace"),
        "contract reports offset")

# T5 bar monotonicity + magnitude (engine loader contract, repo histdata = engine input)
h = sorted((ROOT / "data/universe/histdata").glob("XAGUSD_m15_*.csv.gz"))
if h:
    arr = vb._read_csv_gz(h[-1])
    ts = arr[:, 0]
    chk("t5_ts_seconds_magnitude", 1.7e9 < ts[0] < 1.9e9, "first ts=%d (%s)" % (ts[0], h[-1].name))
    chk("t5_strictly_increasing", bool((np.diff(ts) > 0).all()), "file=%s" % h[-1].name)
    srs = vb.load_series("XAGUSD", "m15")
    chk("t5_load_series_dedupe", srs is not None and (np.diff(srs["ts"]) > 0).all(),
        "n=%d engine loader keeps strictly-increasing ts" % (srs["n"] if srs else -1))
else:
    chk("t5_histdata_present", False, "no repo histdata files")

# T6 collector stores context bars too (context dir contract)
ctx = FETCH / "data/forward/context"
if ctx.exists():
    cfiles = sorted(ctx.glob("*_XAUUSD_*_context.csv.gz"))
    chk("t6_context_store_present", len(cfiles) > 0, "%d files" % len(cfiles))
else:
    chk("t6_context_store_present", False, "no context dir in fetch")

# T7 registered missing-data semantics (structural, documented in preregs)
gf = (ROOT / "scripts" / "v10_battery.py").read_text(errors="replace")
chk("t7_cgate_missing_drops", "if cur and cur in cost_eng.cot:" in gf,
    "CGATE missing-contract drop is registered semantics")
chk("t7_fgate_missing_drops", "if sym in cost_eng.funding:" in gf,
    "FGATE missing-funding drop is registered semantics (O6 n=0 verdict stands; disclosed)")

fails = [n for n, ok, _ in results if not ok]
print("SUITE: %d/%d PASS | all_pass=%s" % (len(results) - len(fails), len(results), not fails))
sys.exit(1 if fails else 0)

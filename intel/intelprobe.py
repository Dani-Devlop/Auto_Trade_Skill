"""intel/intelprobe.py — live probe runner (v9 F1: 'live-tested or honestly degraded').

One polite pass over every feed; results -> intel/probe_report_<ts>.json with
verbatim statuses. Also refreshes intel/fixtures/*.json for live feeds so offline
tests stay structure-faithful. Payloads >300KB trimmed before fixture write.
"""
from __future__ import annotations

import datetime
import json
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "fetchers"))

import bootstrap  # noqa: F401  (also puts fetchers on path via MODULE_DIRS)

import httpc
from fetchers import cot as cot_f
from fetchers import crypto_news as cn_f
from fetchers import fx_calendar
from fetchers import onchain as oc_f
from fetchers import prediction as pr_f
from fetchers import sentiment as se_f

FIXTURES = pathlib.Path(__file__).resolve().parent / "fixtures"


def _fixture(name: str, obj) -> None:
    FIXTURES.mkdir(exist_ok=True)
    p = FIXTURES / name
    p.write_text(json.dumps(obj, indent=1)[:200_000])


def _fixture_raw(name: str, body: bytes) -> None:
    FIXTURES.mkdir(exist_ok=True)
    (FIXTURES / name).write_bytes(body[:200_000])


def main() -> int:
    report = {"probed_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
              "results": []}

    def record(fid: str, res: dict, t_ms: float):
        report["results"].append({"feed": fid, "elapsed_ms": round(t_ms), **{
            k: res.get(k) for k in ("status", "n", "detail", "dead_note")}})
        print("%-26s %-8s %6dms %s" % (fid, res.get("status", "-"), t_ms,
                                       (res.get("dead_note") or res.get("detail") or "")[:70]))

    t0 = time.time()
    # --- forex calendar (live) ---
    t = time.time(); cal = fx_calendar.fetch_calendar(force=True)
    record("ff_calendar_thisweek", cal, (time.time() - t) * 1000)
    if cal.get("n"):
        _fixture_raw("ff_calendar_thisweek.json",
                     (pathlib.Path(__file__).resolve().parent / "cache" / "ff_calendar_thisweek.json").read_bytes())

    # --- COT (live) ---
    for year in (2025, 2026):
        t = time.time()
        try:
            res = cot_f.fetch_cot_year(year, force=True)
            record("cftc_financial_%d" % year, {"status": res["status"], "n": len(res["records"]),
                                                "dead_note": res["dead_note"]}, (time.time() - t) * 1000)
        except httpc.FeedDead as e:
            record("cftc_financial_%d" % year, {"status": "wait", "dead_note": e.error}, (time.time() - t) * 1000)

    # --- sentiment: blocked verbatim (non-fapi) ---
    for fid, fn in (("myfxbook_outlook", se_f.myfxbook_outlook),
                    ("oanda_position_ratios", se_f.oanda_position_ratios),
                    ("dukascopy_swfx", se_f.dukascopy_swfx)):
        t = time.time(); res = fn()
        record(fid, res, (time.time() - t) * 1000)

    # --- crypto news (live + blocked) ---
    t = time.time(); ct = cn_f.fetch_cointelegraph(force=True)
    record("cointelegraph_rss", {"status": ct["status"], "n": ct.get("n"), "dead_note": ct.get("dead_note")},
           (time.time() - t) * 1000)
    t = time.time(); ba = cn_f.fetch_binance_announcements(force=True)
    record("binance_announcements", {"status": ba["status"], "n": ba.get("n"), "dead_note": ba.get("dead_note")},
           (time.time() - t) * 1000)
    t = time.time(); blocked_news = cn_f.crypto_news_bundle(force=True)["blocked_verbatim"]
    for fid, res in blocked_news:
        record(fid, res, 0)

    # --- onchain (live + blocked) ---
    t = time.time(); dl = oc_f.defillama_protocols(force=True)
    record("defillama_protocols", {"status": dl["status"], "n": dl.get("n_protocols"),
                                   "dead_note": dl.get("dead_note")}, (time.time() - t) * 1000)
    t = time.time(); tvl = oc_f.defillama_chain_tvl("Ethereum", force=True)
    record("defillama_chain_tvl_ethereum", {"status": tvl["status"], "n": tvl.get("n"),
                                            "dead_note": tvl.get("dead_note")}, (time.time() - t) * 1000)
    t = time.time(); es = oc_f.etherscan_stats(force=True)
    record("etherscan_stats", {"status": es["status"], "dead_note": es.get("dead_note")},
           (time.time() - t) * 1000)
    t = time.time(); mp = oc_f.mempool_fees()
    record("mempool_space_fees", mp, (time.time() - t) * 1000)
    t = time.time(); bc = oc_f.blockchair_stats()
    record("blockchair_stats", bc, (time.time() - t) * 1000)

    # --- prediction markets (live + blocked) ---
    t = time.time(); pm = pr_f.polymarket_gamma(force=True)
    record("polymarket_gamma", {"status": pm["status"], "n": pm.get("n"), "dead_note": pm.get("dead_note")},
           (time.time() - t) * 1000)
    t = time.time(); pc = pr_f.polymarket_clob(force=True)
    record("polymarket_clob", {"status": pc["status"], "n": pc.get("n"), "dead_note": pc.get("dead_note")},
           (time.time() - t) * 1000)
    t = time.time(); ks = pr_f.kalshi_markets(force=True)
    record("kalshi_markets", {"status": ks["status"], "n": ks.get("n"), "dead_note": ks.get("dead_note")},
           (time.time() - t) * 1000)
    t = time.time(); mf = pr_f.manifold(force=True)
    record("manifold_markets", {"status": mf["status"], "n": mf.get("n"), "dead_note": mf.get("dead_note")},
           (time.time() - t) * 1000)
    t = time.time(); mc = pr_f.metaculus(force=True)
    record("metaculus_forecasts", {"status": mc["status"], "n": mc.get("n"), "dead_note": mc.get("dead_note")},
           (time.time() - t) * 1000)
    t = time.time(); dt = pr_f.deribit_ticker()
    record("deribit_ticker_BTC-PERP", {"status": dt["status"], "dead_note": dt.get("dead_note")},
           (time.time() - t) * 1000)
    for fid, res in (("deribit_dvol", pr_f.deribit_dvol()),
                     ("predictit_all", pr_f.predictit()),
                     ("cme_fedwatch", pr_f.cme_fedwatch())):
        record(fid, res, 0)

    # --- binance fapi LAST (WAF politeness: ~45s of other traffic first) ---
    print("... cooling down 45s before Binance fapi calls (WAF 418 pacing) ...", flush=True)
    time.sleep(45)
    t = time.time(); fh = se_f.funding_history("BTCUSDT")
    record("binance_funding_history_BTCUSDT", {"status": fh["status"], "n": fh["n"],
                                               "first": fh["first"], "last": fh["last"],
                                               "dead_note": fh.get("dead_note")},
           (time.time() - t) * 1000)
    if fh["n"]:
        _fixture("binance_funding_sample.json", [
            {"fundingTime": fh["ts_ms"][0], "fundingRate": repr(fh["rate"][0])},
            {"fundingTime": fh["ts_ms"][-1], "fundingRate": repr(fh["rate"][-1])}])
    time.sleep(3)
    t = time.time(); pi = se_f.premium_index("BTCUSDT")
    record("binance_premium_BTCUSDT", pi, (time.time() - t) * 1000)
    time.sleep(3)
    t = time.time(); oi = se_f.open_interest("BTCUSDT")
    record("binance_open_interest_BTCUSDT", oi, (time.time() - t) * 1000)

    report["total_ms"] = round((time.time() - t0) * 1000)
    live = [r for r in report["results"] if r.get("status") == "ok"]
    stale = [r for r in report["results"] if r.get("status") == "stale"]
    wait = [r for r in report["results"] if r.get("status") == "wait"]
    report["summary"] = {"ok": len(live), "stale": len(stale), "wait": len(wait),
                         "total": len(report["results"])}
    out = pathlib.Path(__file__).resolve().parent / ("probe_report_%s.json"
                                                     % datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d"))
    out.write_text(json.dumps(report, indent=1, default=str))
    print("\nsummary: ok=%d stale=%d wait=%d total=%d -> %s"
          % (len(live), len(stale), len(wait), len(report["results"]), out.name))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

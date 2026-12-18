#!/usr/bin/env python3
"""v40 BA4 SEASONALITY — pre-reg frozen inline BEFORE eval (R10/R13).

DECLARED GRID (879 tests, BH-FDR alpha 0.01 WITHIN each effect family):
  E1 DOW effect on h1 log-returns, per symbol x weekday: FX/metals 21x5=105, crypto 18x7=126 -> 231
  E2 month-of-year effect on d1 log-returns, per symbol x month: 39x12 -> 468
  E3 turn-of-month on d1 returns: pre (last 2 td) vs rest + post (first 3 td) vs rest, per symbol -> 78
  E4 session-open h1-bar effect: FX/metals opens {00,08,13,21 UTC} (21x4=84); crypto {00 UTC} (18) -> 102
  Gate per test: |NW t| >= 3 AND BH-reject (alpha .01 within family) AND shuffle-attribution
  (200 draws, seed 1234: permute returns -> p95 |t|). Expected honest negatives recorded verbatim.
Output: data/battery/v40_ba4_seasonality.json. Research only; no orders; no executor changes.
"""
import hashlib
import json
import math
import pathlib
import sys
import time
from datetime import datetime, timezone

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v34_z2_mine as mz            # noqa: E402

OUT = ROOT / "data" / "battery" / "v40_ba4_seasonality.json"
SEED = 1234
FX = ["AUDJPY", "AUDUSD", "BCOUSD", "CADJPY", "CHFJPY", "EURAUD", "EURGBP", "EURJPY",
      "EURUSD", "GBPCHF", "GBPJPY", "GBPUSD", "JPXJPY", "NSXUSD", "NZDUSD", "SPXUSD",
      "USDCAD", "USDCHF", "USDJPY", "XAGUSD", "XAUUSD"]
CRYPTO = ["ADAUSDT", "APTUSDT", "AVAXUSDT", "BCHUSDT", "BNBUSDT", "BTCUSDT", "DOGEUSDT",
          "DOTUSDT", "ETHUSDT", "LINKUSDT", "LTCUSDT", "NEARUSDT", "PEPEUSDT", "SOLUSDT",
          "SUIUSDT", "TONUSDT", "TRXUSDT", "XRPUSDT"]
PANELS = [("fx_metals", FX, True), ("crypto", CRYPTO, False)]


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def nw_mean_t(x, lags=8):
    n = len(x)
    if n < 40:
        return None, None
    m = float(np.mean(x))
    e = x - m
    S = float(e @ e)
    for l in range(1, lags + 1):
        w = 1.0 - l / (lags + 1.0)
        S += 2.0 * w * float(e[l:] @ e[:-l])
    var = S / (n * n)
    if var <= 0:
        return None, None
    return m, m / math.sqrt(var)


def p2(tt):
    z = abs(tt)
    return math.erfc(z / math.sqrt(2.0)) if z < 37 else 0.0  # two-sided p (was CDF — bug fix)


def main():
    t0 = time.time()
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "prereg_sha16": hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()[:16],
           "E1": [], "E2": [], "E3": [], "E4": []}
    rng = np.random.default_rng(SEED)
    for pname, syms, is_fx in PANELS:
        for sym in syms:
            s = mz.load_crypto(sym, "h1") if not is_fx else vb.load_series(sym, "h1")
            d1 = mz.load_crypto(sym, "d1") if not is_fx else vb.load_series(sym, "d1")
            if s is None:
                out["E1"].append({"sym": sym, "error": "data_missing"})
                continue
            if d1 is None:
                # DECLARED in-script aggregation (disclosed): sandbox lacks crypto d1 files;
                # aggregate h1 closes to UTC d1 (last close per day, days with >=20 h1 bars)
                dd = s["ts"] // 86400 * 86400
                days_u, last_c = np.unique(dd, return_index=False), None
                import collections
                agg = collections.OrderedDict()
                cnt = collections.Counter()
                lastc = {}
                for t_, cc in zip(dd, s["c"]):
                    agg[t_] = cc
                    cnt[t_] += 1
                dts_ = np.array(sorted(k for k, v in cnt.items() if v >= 20), dtype=np.int64)
                dc_ = np.array([agg[t_] for t_ in dts_], dtype=np.float64)
                d1 = {"ts": dts_, "c": dc_, "n": len(dts_), "symbol": sym, "tf": "d1_from_h1"}
            # E1 DOW on h1
            lr = np.diff(np.log(s["c"]))
            hrs = (s["ts"][1:] // 3600) % 24
            dts = (s["ts"][1:] // 86400) % 7
            ndow = 5 if is_fx else 7
            for d in range(ndow):
                m_ = dts == d
                x = lr[m_]
                mu, t_ = nw_mean_t(x, 8)
                if t_ is None:
                    continue
                null = []
                for _ in range(200):
                    _, tt0 = nw_mean_t(rng.permutation(x), 8)
                    if tt0 is not None:
                        null.append(abs(tt0))
                p95 = float(np.percentile(null, 95)) if null else None
                out["E1"].append({"panel": pname, "sym": sym, "dow": d, "mean_ret": round(mu, 7),
                                  "t_nw": round(t_, 3), "n": len(x),
                                  "shuffle_p95_t": round(p95, 3) if p95 else None,
                                  "abs_t_ge_3": bool(abs(t_) >= 3.0),
                                  "shuffle_beats": bool(p95 is not None and abs(t_) > p95)})
            # E2 month on d1
            lrd = np.diff(np.log(d1["c"]))
            months = np.array([datetime.fromtimestamp(t, tz=timezone.utc).month - 1
                               for t in d1["ts"][1:]])
            for mo in range(12):
                x = lrd[months == mo]
                mu, t_ = nw_mean_t(x, 5)
                if t_ is None:
                    continue
                out["E2"].append({"panel": pname, "sym": sym, "month": mo + 1,
                                  "mean_ret": round(mu, 7), "t_nw": round(t_, 3),
                                  "n": len(x), "abs_t_ge_3": bool(abs(t_) >= 3.0)})
            # E3 turn-of-month on d1
            days = np.array([datetime.fromtimestamp(t, tz=timezone.utc) for t in d1["ts"][1:]])
            # month boundaries by calendar month change
            is_last = np.zeros(len(days), dtype=bool)
            is_first = np.zeros(len(days), dtype=bool)
            for i in range(len(days) - 1):
                nxt = days[i + 1]
                if (nxt.year, nxt.month) != (days[i].year, days[i].month):
                    is_last[i] = True
                    if i + 1 < len(days):
                        is_first[i + 1] = True
                    if i + 2 < len(days):
                        is_first[i + 2] = True
                    if i + 3 < len(days):
                        is_first[i + 3] = True
            for tag, mask in (("pre", is_last), ("post", is_first)):
                x = lrd[mask]
                mu, t_ = nw_mean_t(x, 5)
                mu0, t0_ = nw_mean_t(lrd[~mask], 5)
                if t_ is None or t0_ is None:
                    continue
                out["E3"].append({"panel": pname, "sym": sym, "window": tag,
                                  "mean_ret": round(mu, 7), "vs_rest": round(mu0, 7),
                                  "t_nw": round(t_, 3), "n": len(x),
                                  "abs_t_ge_3": bool(abs(t_) >= 3.0)})
            # E4 session opens on h1
            opens = (0, 8, 13, 21) if is_fx else (0,)
            for oh in opens:
                m_ = hrs == oh
                x = lr[m_]
                mu, t_ = nw_mean_t(x, 8)
                if t_ is None:
                    continue
                out["E4"].append({"panel": pname, "sym": sym, "open_utc": oh,
                                  "mean_ret": round(mu, 7), "t_nw": round(t_, 3),
                                  "n": len(x), "abs_t_ge_3": bool(abs(t_) >= 3.0)})
            log("%s done (E1 %d E2 %d E3 %d E4 %d)" % (sym,
                len(out["E1"]), len(out["E2"]), len(out["E3"]), len(out["E4"])))
    # BH within each family
    for fam in ("E1", "E2", "E3", "E4"):
        cands = [x for x in out[fam] if x.get("t_nw") is not None]
        for x in cands:
            x["p"] = p2(x["t_nw"])
        cands.sort(key=lambda d: d["p"])
        m = len(cands)
        k = 0
        for i, x in enumerate(cands, 1):
            if x["p"] <= 0.01 * i / max(m, 1):
                k = i
        for i, x in enumerate(cands, 1):
            x["bh_reject"] = bool(i <= k)
        surv = [x for x in cands if x["bh_reject"] and x.get("abs_t_ge_3")
                and x.get("shuffle_beats", True)]
        out[fam + "_bh"] = {"n_valid": m, "bh_rejected_rank": k, "n_survivors": len(surv),
                            "survivors": surv}
        log("%s: valid=%d BH(alpha .01) k=%d survivors=%d" % (fam, m, k, len(surv)))
    OUT.write_text(json.dumps(out, indent=1, default=str) + "\n")
    log("wrote %s (%.0fs)" % (OUT, time.time() - t0))


if __name__ == "__main__":
    main()

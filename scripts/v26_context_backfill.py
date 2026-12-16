#!/usr/bin/env python3
"""v26.1 DATA FIX P2 (owner word: AUTHORIZE DATA FIXES P1-P3) — context depth fix.

Rewrites Yahoo warmup CONTEXT stores (pre-forward, warmup-only, NEVER counted)
to the depth targets required by v14_universe.json warmup semantics:
  h1  -> 2400 bars  (feeds h4 derivation: 600 h4 warmup buckets)
  m15 -> 1200 bars  (m15 cells need >600 total bars incl. forward window)
  d1  -> 700 bars   (d1 bias map headroom)

Why: fetch_context sized the calendar window as n_bars*TF_sec, but Yahoo
FX/metals trade ~24/5 -> measured yield 1711-1986 h1 bars per 100 calendar days.
With h1 context at 1575-1692 the h4 derived series had <600 pre-forward buckets
so every h4 cell returned "insufficient forward/context bars yet" (verbatim
starvation). This script fetches with a 1.45x calendar-inflated chunked window,
dedupes by ts, trims to the target, and atomically REWRITES the context store,
updating the sha256-12 manifest. Shortfalls (Yahoo history depth) are logged
verbatim, never fabricated. Forward stores and all pre-registrations untouched
(R10: data fix only, no strategy/bar change).

Usage:
  python3 scripts/v26_context_backfill.py --root /root/forward_state
  python3 scripts/v26_context_backfill.py --root .   # repo-local test
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import pathlib
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import v14_collector as VC  # noqa: E402

TARGETS = {"h1": 2400, "m15": 1200, "d1": 700}
INFLATION = 1.75  # calendar-days inflation: 24/5 trading + ~1h/day COMEX maintenance gap (measured: 1.45 still short ~60 bars)


def bind_root(root: pathlib.Path) -> None:
    """Mirror v14_collector.main()'s --root redirect on the module globals."""
    VC.ROOT = root
    VC.FWD = root / "data" / "forward"
    VC.BARS, VC.CTX, VC.COTD = VC.FWD / "bars", VC.FWD / "context", VC.FWD / "cot"
    VC.MANIFEST, VC.CHECKPOINTS = VC.FWD / "manifest.json", VC.FWD / "checkpoints.json"
    VC.BACKFILL_LOG, VC.HEARTBEAT = VC.FWD / "backfill_log.jsonl", VC.FWD / "collector_heartbeat.json"


def rewrite_context(source: str, sym: str, tf: str, fwd_start: int, n_target: int,
                    ticker: str | None) -> None:
    need = int(n_target * VC.TF_SEC[tf] * INFLATION)
    t0 = time.time()
    rows = VC.fetch_yahoo(ticker or sym, tf, fwd_start - need, fwd_start)
    rows = [r for r in rows if r[0] < fwd_start]
    # dedupe by ts (keep first), strictly increasing
    seen: dict[int, tuple] = {}
    for r in rows:
        if r[0] not in seen:
            seen[r[0]] = r
    rows = [seen[k] for k in sorted(seen)][-n_target:]
    VC.CTX.mkdir(parents=True, exist_ok=True)
    p = VC.store_path(source, sym, tf, 0, ctx=True)
    tmp = p.with_suffix(".tmp.gz")
    if rows:
        with gzip.open(tmp, "wt") as fh:
            fh.write("ts,open,high,low,close,volume\n")
            for r in rows:
                fh.write("%.0f,%.10g,%.10g,%.10g,%.10g,%.10g\n" % r)
        h = hashlib.sha256(tmp.read_bytes()).hexdigest()[:12]
        tmp.replace(p)  # atomic rewrite
        VC.manifest_update({str(p.relative_to(VC.FWD)): {
            "sha256_12": h, "kind": "context_warmup", "bars": len(rows),
            "min_ts": rows[0][0], "max_ts": rows[-1][0],
            "target": n_target,
            "updated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}})
        short = "OK" if len(rows) >= n_target else "SHORTFALL %d < %d (Yahoo depth; verbatim, not fabricated)" % (len(rows), n_target)
        VC.log("ctx-rewrite %s %s: %d/%d bars (%s .. %s) %s [%.1fs]" % (
            sym, tf, len(rows), n_target,
            time.strftime("%Y-%m-%d", time.gmtime(rows[0][0])),
            time.strftime("%Y-%m-%d", time.gmtime(rows[-1][0])), short, time.time() - t0))
        VC.backfill_log({"kind": "context_depth_fix_p2", "source": source, "symbol": sym,
                         "tf": tf, "target": n_target, "rows": len(rows),
                         "from_ts": rows[0][0], "to_ts": rows[-1][0],
                         "never_counted": True})
    else:
        VC.log("ctx-rewrite FAIL %s %s: 0 rows (verbatim, no fabrication)" % (sym, tf))
        VC.backfill_log({"kind": "context_depth_fix_p2", "source": source, "symbol": sym,
                         "tf": tf, "target": n_target, "rows": 0, "failed": True})
    time.sleep(0.4)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    a = ap.parse_args()
    root = pathlib.Path(a.root).resolve()
    bind_root(root)
    prereg = json.loads((VC.ROOT / "data" / "preregistration" / "prereg_v14.json").read_text())
    fwd_start = int(prereg["forward_start_epoch_s"])
    uni = VC.load_universe(VC.ROOT)
    log_n = 0
    for tick, spec in uni["yahoo"]["mapping"].items():
        es = spec["engine_symbol"]
        for tf in spec["tfs"]:
            t = VC.norm_tf(tf)
            tgt = TARGETS.get(t)
            if tgt is None:
                VC.log("ctx-rewrite SKIP %s %s: no target (h4 derives from h1)" % (es, t))
                continue
            rewrite_context("yah", es, t, fwd_start, tgt, ticker=tick)
            log_n += 1
    VC.log("context depth fix complete: %d store rewrite attempts" % log_n)
    return 0


if __name__ == "__main__":
    sys.exit(main())

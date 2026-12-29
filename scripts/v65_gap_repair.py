#!/usr/bin/env python3
"""v65 SB1-ENABLER — XAGUSD FORWARD-STORE GAP REPAIR (R161 standing owner word).

Mission SB1 requires the TRACKAS-007 / XAGUSD m15 engine to be EVALUABLE on the live
forward stores. Device state (verified verbatim 2026-12-29): yah_XAGUSD bars existed for
m15 only from 2026-12-27 (h1 12-13..15 + 12-24,27..29; d1 12-14/15 + 12-28/29) ->
load_forward_series returned None (warmup=600 unmet) -> TRACKAS-007 forward_bars=0,
"insufficient forward/context bars yet" every cycle. The v52 disclosure ("FX/metals
stores end 2025-12-31 => fail-closed zero-accrual until data repair (owner fork)") and
the v54 ZH dossier ("owner word AUTHORIZE DATA BACKFILL remains the unlock") make this
repair the pre-authorized unlock path (v53 AA1 precedent; R161 verbatim: REAL public
data only, provenance logged, Yahoo deviation disclosed — the store's standing feed).

WINDOWS (fail-safe scoping, zero counted impact):
  m15: [2026-12-13T00:00Z, TRACK_AS_FWD_START=2026-12-24T11:05:24Z)  -> warmup ONLY
       (strictly pre-bind; the AS bind filter t[0]>=fwd_start excludes every repaired
       bar from counting BY CONSTRUCTION; the executor's ctx tail picks the last 600)
  h1 : [2026-12-13T00:00Z, 2026-12-27T00:00Z)  -> FEATURE-continuity repair so
       _v52_gap_ok(h1,320,3600) passes (12-24T11:05->12-27 gap would be ~65h > 53h
       allowance forever otherwise); h1 generates NO trades (filter context only)
  d1 : [2026-12-13T00:00Z, TRACK_AS_FWD_START) -> BL/d1rng_ext + bias context
       (residual 12-24->12-28 gap = 3.5d <= 4d d1 allowance)
  Bars in [bind, now) are NOT backfilled for the ENGINE tf (m15): filling them would
  create retroactively-counted candidate trades (R114 spirit). The 12-24..12-26 m15
  hole stays a disclosed data hole.

--bias-context mode (same R161 word): the D1BIAS plane (vb.d1_bias_map via the
executor's d1 load, warmup_d1=600) needs >600 USABLE d1 rows. The d1 context file's
1900 rows are 5-FIELD (no volume) => loader-skipped as malformed (v43 EA1 verbatim
behavior); only 262 rows were usable, so the bias NEVER loaded on this device and the
validated cell's bias gate was silently inert. Fix = append 6-field d1 rows for
2020-01-01..2024-03-04 (before the context's first data ts) so the usable series
exceeds 600 bars and ema20 converges (841+ bars deep ~= miner parity). Context is
warmup-only, NEVER counted (AD-017) — zero counted impact.

Mechanics: the collector's OWN functions (fetch_yahoo / closed_aligned_rows R48 /
append_rows / manifest_update / backfill_log) with the module data globals rebound to
the --root DATA tree. Duplicate-safe: rows whose ts already exist in the store are
skipped. Provenance JSON + backfill_log.jsonl entries.

Usage (device):
  python3 /root/ats/scripts/v65_gap_repair.py --root /root/forward_state [--dry-run] [--bias-context]
"""
from __future__ import annotations
import argparse, gzip, json, pathlib, sys, time

CODE_ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE_ROOT)); sys.path.insert(0, str(CODE_ROOT / "scripts"))
import v14_collector as vc  # noqa: E402

DAY = 86400
TRACK_AS_BIND_UTC = "2026-12-24T11:05:24Z"
TICKER = "SI=F"
SYMBOL = "XAGUSD"


def utc(s: str) -> int:
    import calendar
    return calendar.timegm(time.strptime(s, "%Y-%m-%dT%H:%M:%SZ"))


def windows_for() -> dict:
    """Fail-safe scoping, zero counted impact (see module docstring)."""
    bind = utc(TRACK_AS_BIND_UTC)
    lo_common = utc("2026-12-13T00:00:00Z")
    return {
        "m15": (lo_common, bind),                        # warmup ONLY (strictly pre-bind)
        "h1": (lo_common, utc("2026-12-27T00:00:00Z")),  # feature continuity
        "d1": (lo_common, bind),                         # BL/bias context
    }


def store_ts_set(paths) -> set:
    """Existing bar ts across the given store files (dedup guard)."""
    out = set()
    for p in paths:
        try:
            with gzip.open(p, "rt") as fh:
                for ln in fh:
                    a = ln.strip().split(",")
                    if a and a[0]:
                        try:
                            out.add(int(float(a[0])))
                        except ValueError:
                            pass
        except Exception:
            pass
    return out


def configure(root: pathlib.Path) -> None:
    fwd = root / "data" / "forward"
    # rebind the collector module's DATA globals to the live tree (collector code
    # always resolves from CODE_ROOT; --root redirects DATA only — forward_execution
    # precedent). Code plane stays /root/ats.
    vc.ROOT = root
    vc.FWD = fwd
    vc.BARS, vc.CTX = fwd / "bars", fwd / "context"
    vc.MANIFEST, vc.CHECKPOINTS = fwd / "manifest.json", fwd / "checkpoints.json"
    vc.BACKFILL_LOG, vc.HEARTBEAT = fwd / "backfill_log.jsonl", fwd / "collector_heartbeat.json"


def gap_repair(dry: bool, windows: dict) -> int:
    now = int(time.time())
    bind = windows["m15"][1]
    report = {"generated_utc": time.strftime("%FT%TZ", time.gmtime()),
              "owner_word": "AUTHORIZE DATA BACKFILL (v53 R161 standing; v54 ZH unlock)",
              "kind": "v65_sb_gap_repair_R161", "symbol": SYMBOL, "ticker": TICKER,
              "windows": {}}
    bdir = vc.BARS
    for tf, (lo, hi) in windows.items():
        files = sorted(bdir.glob("yah_%s_%s_*.csv.gz" % (SYMBOL, tf)))
        have = store_ts_set(files)
        rows = vc.fetch_yahoo(TICKER, tf, lo, hi)
        rows = [r for r in rows if lo <= r[0] < hi]
        if tf in ("m15", "h1"):
            rows = vc.closed_aligned_rows(rows, tf, now)  # R48 guard
        else:
            rows = list(rows)  # d1 passes through (pre-existing behavior)
        rows = [r for r in rows if r[0] not in have]
        rows.sort(key=lambda r: r[0])
        n_app = 0
        files_meta = {}
        if not dry:
            for r in rows:
                p = vc.store_path("yah", SYMBOL, tf, r[0])
                n = vc.append_rows(p, [r])
                if n:
                    n_app += n
                    files_meta[str(p.relative_to(vc.FWD))] = {
                        "sha256_12": vc.sha12(p),
                        "updated_utc": time.strftime("%FT%TZ", time.gmtime()),
                        "kind": "v65_sb_gap_repair_R161"}
            if files_meta:
                vc.manifest_update(files_meta)
            vc.backfill_log({"symbol": SYMBOL, "tf": tf, "kind": "v65_sb_gap_repair_R161",
                             "from_ts": rows[0][0] if rows else None,
                             "to_ts": rows[-1][0] if rows else None,
                             "rows": n_app,
                             "window_utc": [time.strftime("%FT%TZ", time.gmtime(lo)),
                                            time.strftime("%FT%TZ", time.gmtime(hi))],
                             "still_forward": bool(tf != "m15" and hi > bind)})
        report["windows"][tf] = {"lo_utc": time.strftime("%FT%TZ", time.gmtime(lo)),
                                 "hi_utc": time.strftime("%FT%TZ", time.gmtime(hi)),
                                 "fetched": len(rows), "appended": n_app,
                                 "pre_existing_bars": len(have)}
        print("[v65-repair] %s: fetched=%d appended=%d (window %s..%s)"
              % (tf, len(rows), n_app, report["windows"][tf]["lo_utc"],
                 report["windows"][tf]["hi_utc"]), flush=True)
        time.sleep(1.0)  # polite inter-window pause

    if not dry:
        prov_dir = vc.FWD / "backfill"
        prov_dir.mkdir(parents=True, exist_ok=True)
        (prov_dir / "v65_provenance.json").write_text(json.dumps(report, indent=1) + "\n")
        print("provenance written:", prov_dir / "v65_provenance.json")
    print(json.dumps(report["windows"], indent=1))
    return 0


def bias_context_backfill(dry: bool) -> int:
    """R161 (same standing word) — see module docstring --bias-context."""
    ctx_p = vc.CTX / ("yah_%s_d1_context.csv.gz" % SYMBOL)
    lo = utc("2020-01-01T00:00:00Z")
    hi = utc("2024-03-04T00:00:00Z")   # first ts of the existing context data rows
    have = store_ts_set([ctx_p] if ctx_p.exists() else [])
    rows = vc.fetch_yahoo(TICKER, "d1", lo, hi)
    rows = [r for r in rows if lo <= r[0] < hi and r[0] not in have]
    rows.sort(key=lambda r: r[0])
    n_app = 0
    if not dry:
        for r in rows:
            p = vc.store_path("yah", SYMBOL, "d1", r[0], ctx=True)
            n = vc.append_rows(p, [r])
            if n:
                n_app += n
        if n_app:
            vc.manifest_update({str(ctx_p.relative_to(vc.FWD)): {
                "sha256_12": vc.sha12(ctx_p), "kind": "v65_sb_bias_context_R161",
                "appended_rows": n_app,
                "updated_utc": time.strftime("%FT%TZ", time.gmtime())}})
        vc.backfill_log({"symbol": SYMBOL, "tf": "d1-context",
                         "kind": "v65_sb_bias_context_R161",
                         "from_ts": rows[0][0] if rows else None,
                         "to_ts": rows[-1][0] if rows else None, "rows": n_app,
                         "still_forward": False})
    print("[v65-bias-ctx] d1 context extended: fetched=%d appended=%d window 2020-01-01..2024-03-04"
          % (len(rows), n_app), flush=True)
    return 0


def fwd_d1_backfill(dry: bool) -> int:
    """R161 (same standing word): the executor's BIAS d1 load (skip_header=True,
    v14_executor.load_forward_series verbatim) drops line 1 of EVERY file (K-2,
    bound-track behavior preserved) — every 1-row d1 day file therefore
    contributes ZERO rows, and the d1 series had NO rows >= fwd_start =>
    `len(fwd) < 2 => return None` => the D1BIAS plane never loaded (bias None
    every cycle, verbatim verified 2026-12-29). Fix: write the REAL post-bind
    Yahoo SI=F d1 rows (fwd_start..now) into a NEW glob-matching bars file
    `yah65_XAGUSD_d1_<firstday>.csv.gz` whose FIRST line is a column header
    (v26 context-writer convention) that skip_header sacrifices, leaving all
    data rows readable on BOTH loader paths. Storage-format deviation
    (multi-day single file, yah65 source prefix) disclosed. d1 never generates
    trades — bias/filter context only; zero counted impact."""
    out_p = vc.BARS / ("yah65_%s_d1_%s.csv.gz" % (SYMBOL, "20261224"))
    lo = utc(TRACK_AS_BIND_UTC)
    hi = int(time.time())
    have = store_ts_set([out_p] if out_p.exists() else [])
    rows = vc.fetch_yahoo(TICKER, "d1", lo, hi)
    rows = [r for r in rows if lo <= r[0] < hi and r[0] not in have]
    rows.sort(key=lambda r: r[0])
    n_app = 0
    if not dry and rows:
        with gzip.open(out_p, "at") as fh:
            if not have:   # first write carries the sacrificial header line
                fh.write("ts,open,high,low,close,volume\n")
            for r in rows:
                fh.write("%.0f,%.10g,%.10g,%.10g,%.10g,%.10g\n" % r)
                n_app += 1
        if n_app:
            vc.manifest_update({str(out_p.relative_to(vc.FWD)): {
                "sha256_12": vc.sha12(out_p), "kind": "v65_sb_bias_fwd_R161",
                "appended_rows": n_app,
                "updated_utc": time.strftime("%FT%TZ", time.gmtime())}})
        vc.backfill_log({"symbol": SYMBOL, "tf": "d1-fwd", "kind": "v65_sb_bias_fwd_R161",
                         "from_ts": rows[0][0] if rows else None,
                         "to_ts": rows[-1][0] if rows else None, "rows": n_app,
                         "still_forward": False})
    print("[v65-fwd-d1] post-bind d1 rows: fetched=%d appended=%d -> %s"
          % (len(rows), n_app, out_p.name), flush=True)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="/root/forward_state")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--bias-context", action="store_true",
                    help="extend the d1 CONTEXT backwards with 6-field rows so the "
                         "D1BIAS plane can load (needs >600 usable d1 bars)")
    ap.add_argument("--fwd-d1", action="store_true",
                    help="write post-bind d1 rows (fwd_start..now) into a new "
                         "glob-matching bars file so the bias d1 load passes "
                         "len(fwd)>=2 under skip_header=True (K-2 disclosed)")
    a = ap.parse_args()
    configure(pathlib.Path(a.root))
    if a.bias_context:
        return bias_context_backfill(a.dry_run)
    if a.fwd_d1:
        return fwd_d1_backfill(a.dry_run)
    return gap_repair(a.dry_run, windows_for())


if __name__ == "__main__":
    sys.exit(main())

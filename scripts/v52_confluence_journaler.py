#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PHASE 5A (v52) OB1 — ON-CHAIN CONFLUENCE JOURNALER (R201, stricter-only).

Reads executor-emitted signal rows for CRYPTO symbols from
data/forward/shadow/signals_inbox.jsonl (the executor's fail-open signal feed),
joins on-chain features STRICTLY via v52_onchain_features.last_feature_before
(feature_ts < signal_ts), and appends per-signal confluence verdicts to
data/forward/onchain_confluence.jsonl.

DESIGN (disclosed):
  - The executor is NOT modified (zero counter risk). Confluence is recorded
    OUTSIDE the counters namespace; it is a PROMOTION-ELIGIBILITY layer:
    R201 says promotion for crypto tracks needs existing frozen gates AND
    on-chain confluence - the verdict sample for promotion = confluence-TRUE
    subset (disclosed; accrual continues for ALL signals either way).
  - STRICTER-ONLY: absence/stale/mismatched-side confluence NEVER relaxes or
    suppresses anything; it can only make promotion HARDER.
  - Fail-closed: missing feature -> CONFIRMED=false with reason=MISSING.
  - Crypto-only: BTCUSDT/ETHUSDT/SOLUSDT/... map to coins by stripping USDT.
  - Idempotent: offset file stores sha256 of last fully-processed line;
    torn trailing line (no newline) is re-read next cycle (R193 lesson).
"""
import hashlib
import json
import os
import sys
import time

sys.path.insert(0, "/root/ats/scripts")
from v52_onchain_features import load_features, last_feature_before, parse_ts_utc  # noqa: E402

STATE = sys.argv[sys.argv.index("--root") + 1] if "--root" in sys.argv else "/root/forward_state"
INBOX = os.path.join(STATE, "..", "ats", "data", "forward", "shadow", "signals_inbox.jsonl")
INBOX = "/root/ats/data/forward/shadow/signals_inbox.jsonl"
OFFSET = "/root/ats/data/forward/onchain_confluence.offset.json"
OUT = "/root/ats/data/forward/onchain_confluence.jsonl"
FEATS_CSV = "/root/ats/data/onchain/features_hourly.csv"
MAX_AGE_S = 5400

CRYPTO_SUFFIX = "USDT"
# confluence predicates (FROZEN, prereg v52_och_prereg.json + OB1 doc):
# LONG needs whale net > 0; SHORT needs whale net < 0; MISSING/unknown -> false.
CONFLUENCE_FEATURE = "hl_whale_net"


def coin_of(sym):
    s = str(sym).upper()
    if s.endswith(CRYPTO_SUFFIX):
        return s[:-len(CRYPTO_SUFFIX)]
    return None


def load_offset():
    try:
        with open(OFFSET) as f:
            return json.load(f)
    except Exception:
        return {"last_line_sha": None, "processed": 0}


def sha_line(b):
    return hashlib.sha256(b).hexdigest()


def main():
    off = load_offset()
    feats, meta = load_features(FEATS_CSV)
    new_off = off["last_line_sha"]
    processed = 0
    appended = 0
    with open(INBOX, "rb") as f:
        lines = f.read().split(b"\n")
    # trailing element after final newline is b""; a torn line has no newline yet
    torn = None
    if lines and lines[-1] == b"":
        complete = lines[:-1]
    elif lines:
        complete = lines[:-1]
        torn = lines[-1]                     # R193: re-read next cycle
    else:
        complete = []
    skipping = off["last_line_sha"] is not None
    for b in complete:
        if not b.strip():
            continue
        h = sha_line(b)
        if skipping:
            if h == off["last_line_sha"]:
                skipping = False
            continue
        try:
            row = json.loads(b.decode("utf-8", "replace"))
        except Exception:
            continue
        sym = row.get("symbol") or row.get("sym") or ""
        coin = coin_of(sym)
        if coin:
            ts_in = row.get("ts_in") or row.get("ts") or row.get("ts_utc")
            sig_epoch = None
            if isinstance(ts_in, (int, float)) and ts_in > 0:
                sig_epoch = float(ts_in)          # inbox schema: epoch seconds
            elif ts_in:
                try:
                    s = str(ts_in)
                    sig_epoch = parse_ts_utc(s) if s.endswith("Z") else \
                        parse_ts_utc(s.replace(" ", "T")[:19] + "Z")
                except Exception:
                    sig_epoch = None
            side_raw = row.get("side", row.get("dir", ""))
            if side_raw in (1, "1", "long", "buy"):
                side = "long"
            elif side_raw in (-1, "-1", "short", "sell"):
                side = "short"
            else:
                side = str(side_raw)
            verdict = {"event": "ONCHAIN_CONFLUENCE", "ts_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                       "signal_sha16": h[:16], "symbol": sym, "coin": coin,
                       "ts_in": ts_in, "side": side, "source_row": row.get("key") or row.get("scenario") or ""}
            confirmed = False
            reason = "MISSING_FEATURE"
            fval = None
            if sig_epoch is None:
                reason = "UNPARSEABLE_TS"
            else:
                r = last_feature_before(feats, CONFLUENCE_FEATURE, coin, sig_epoch, MAX_AGE_S)
                if r is None:
                    reason = "MISSING_OR_STALE"
                else:
                    fval = float(r[1])
                    verdict["feature_ts_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(r[0]))
                    verdict["feature_source"] = r[2]
                    verdict["hl_whale_net"] = fval
                    if side == "long":
                        confirmed = fval > 0
                        reason = "SIDE_ALIGNED" if confirmed else "SIDE_MISMATCH"
                    elif side == "short":
                        confirmed = fval < 0
                        reason = "SIDE_ALIGNED" if confirmed else "SIDE_MISMATCH"
                    else:
                        reason = "UNKNOWN_SIDE"
            verdict["confirmed"] = bool(confirmed)
            verdict["reason"] = reason
            with open(OUT, "a") as g:
                g.write(json.dumps(verdict) + "\n")
            appended += 1
        new_off = h
        processed += 1
    if torn is not None:
        # do NOT advance offset past a torn line
        pass
    elif new_off is not None:
        with open(OFFSET, "w") as f:
            json.dump({"last_line_sha": new_off, "processed": off["processed"] + processed}, f)
    print("confluence journaler: processed=%d appended=%d feats_rows=%d feats_skipped=%d torn=%s"
          % (processed, appended, meta["rows"], meta["skipped"], torn is not None))


if __name__ == "__main__":
    main()

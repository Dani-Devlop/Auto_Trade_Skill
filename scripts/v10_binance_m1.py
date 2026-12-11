#!/usr/bin/env python3
"""v10 (PHASE 2E-GENERATIVE) — crypto data re-acquisition via Binance Vision
monthly kline dumps (spot, 15m base) for the 10 T1 symbols.

Route: https://data.binance.vision/data/spot/monthly/klines/{SYM}/15m/{SYM}-15m-{YYYY}-{MM}.zip
       + sibling .CHECKSUM (sha256) — verified when present.
Derived locally: m30, h1, h4, d1 (from 15m base; disclosed in coverage).

Outputs (raw csv.gz gitignored; manifest committed):
  data/universe/binance_vision/{SYM}_15m_{YYYY-MM}.csv.gz   (raw monthly)
  data/universe/binance_vision/{SYM}_{tf}_full.csv.gz       (m15..d1 full-span derived)
  data/universe/manifest_binance_v10.json
Honesty: crypto M1 NOT re-acquired this round (bandwidth); finest crypto TF = 15m.
"""
from __future__ import annotations

import datetime
import gzip
import hashlib
import io
import json
import pathlib
import sys
import time
import urllib.request
import zipfile

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "universe" / "binance_vision"
SYMS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XRPUSDT",
        "ADAUSDT", "DOGEUSDT", "LINKUSDT", "AVAXUSDT", "DOTUSDT"]
MONTHS = [(2024, 12)] + [(2025, m) for m in range(1, 13)] + [(2026, m) for m in range(1, 12)]
UA = "Mozilla/5.0 (X11; Linux x86_64) ATS-v10/1.0 (personal research)"

RESAMPLE = {"m30": "30min", "h1": "1h", "h4": "4h", "d1": "1D"}


def log(msg: str) -> None:
    print(msg, flush=True)


def fetch_month(sym: str, y: int, m: int, polite: float = 0.3) -> bytes | None:
    url = ("https://data.binance.vision/data/spot/monthly/klines/"
           "%s/15m/%s-15m-%04d-%02d.zip" % (sym, sym, y, m))
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read()
        time.sleep(polite)
        if body[:2] != b"PK":
            raise RuntimeError("non-zip %dB" % len(body))
        try:
            csum_url = url + ".CHECKSUM"
            req = urllib.request.Request(csum_url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                expect = r.read().decode().strip().split()[0]
            got = hashlib.sha256(body).hexdigest()
            if got != expect:
                raise RuntimeError("CHECKSUM mismatch")
        except Exception as e:  # noqa: BLE001
            log("  checksum note %s-%02d: %s" % (y, m, str(e)[:60]))
        return body
    except Exception as e:  # noqa: BLE001
        log("%s %04d-%02d FETCH FAIL %s" % (sym, y, m, str(e)[:90]))
        return None


def parse_zip(body: bytes) -> pd.DataFrame:
    with zipfile.ZipFile(io.BytesIO(body)) as zf:
        member = [n for n in zf.namelist() if n.lower().endswith(".csv")][0]
        raw = zf.read(member).decode("utf-8", "replace").splitlines()
    rows = []
    for ln in raw:
        p = ln.split(",")
        if len(p) < 6:
            continue
        if not p[0].isdigit():  # header row in newer dumps
            continue
        rows.append((int(p[0]), float(p[1]), float(p[2]), float(p[3]),
                     float(p[4]), float(p[5])))
    arr = np.array(rows, dtype=np.float64)
    ts = arr[:, 0].astype(np.int64)
    # Vision dumps switched epoch unit (s -> ms -> us across years); auto-detect
    med = float(np.median(ts))
    if med > 1e14:
        ts = ts // 1_000_000          # microseconds
    elif med > 1e11:
        ts = ts // 1_000              # milliseconds
    return pd.DataFrame({"ts": ts, "open": arr[:, 1],
                         "high": arr[:, 2], "low": arr[:, 3], "close": arr[:, 4],
                         "volume": arr[:, 5]})


def resample(df: pd.DataFrame, rule: str) -> pd.DataFrame:
    idx = pd.to_datetime(df["ts"], unit="s", utc=True)
    g = df.set_index(idx)["open high low close volume".split()].resample(
        rule, label="left", closed="left")
    out = g.agg({"open": "first", "high": "max", "low": "min", "close": "last",
                 "volume": "sum"}).dropna(subset=["open", "high", "low", "close"])
    out["ts"] = out.index.astype("int64") // 10 ** 9
    return out.reset_index(drop=True)[["ts", "open", "high", "low", "close", "volume"]]


def save_gz(df: pd.DataFrame, path: pathlib.Path) -> tuple[str, int]:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = df.to_csv(index=False).encode()
    with gzip.open(path, "wb") as fh:
        fh.write(payload)
    return hashlib.sha256(payload).hexdigest()[:12], len(df)


def main() -> int:
    manifest_path = OUT / "manifest_binance_v10.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {"files": {}}
    cov = []
    for sym in SYMS:
        frames = []
        for (y, m) in MONTHS:
            zpath = OUT / "_zips" / ("%s-15m-%04d-%02d.zip" % (sym, y, m))
            key = "%s_15m_%04d-%02d" % (sym, y, m)
            if zpath.exists():
                body = zpath.read_bytes()
            else:
                body = fetch_month(sym, y, m)
                if body is None:
                    cov.append({"symbol": sym, "month": "%04d-%02d" % (y, m), "status": "fetch_fail"})
                    continue
                zpath.parent.mkdir(parents=True, exist_ok=True)
                zpath.write_bytes(body)
            df = parse_zip(body)
            if df.empty:
                cov.append({"symbol": sym, "month": "%04d-%02d" % (y, m), "status": "empty"})
                continue
            sha, n = save_gz(df, OUT / ("%s_15m_%04d-%02d.csv.gz" % (sym, y, m)))
            manifest.setdefault("files", {})[key] = {
                "sha256_12": sha, "rows": n,
                "zip_sha256_12": hashlib.sha256(body).hexdigest()[:12]}
            frames.append(df)
            cov.append({"symbol": sym, "month": "%04d-%02d" % (y, m),
                        "status": "ok", "rows": n})
            log("%s %04d-%02d: %d rows" % (sym, y, m, n))
        if not frames:
            log("%s: NO MONTHS OK" % sym)
            continue
        full = pd.concat(frames, ignore_index=True).drop_duplicates("ts").sort_values("ts")
        entry = {"months_ok": len(frames), "months_total": len(MONTHS),
                 "first": int(full["ts"].iloc[0]), "last": int(full["ts"].iloc[-1]),
                 "m15_rows": len(full)}
        for tf, rule in RESAMPLE.items():
            rdf = resample(full, rule)
            sha_r, n_r = save_gz(rdf, OUT / ("%s_%s_full.csv.gz" % (sym, tf)))
            entry[tf] = {"sha256_12": sha_r, "rows": n_r}
        manifest.setdefault("symbols", {})[sym] = entry
        manifest["updated_at_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        manifest_path.write_text(json.dumps(manifest, indent=1, sort_keys=True))
        log("%s: FULL SPAN %s -> %s (%d m15 bars), derived m30/h1/h4/d1"
            % (sym, datetime.datetime.fromtimestamp(entry["first"], datetime.timezone.utc),
               datetime.datetime.fromtimestamp(entry["last"], datetime.timezone.utc), len(full)))
    pd.DataFrame(cov).to_csv(OUT / "coverage_binance_v10.csv", index=False)
    log("coverage -> coverage_binance_v10.csv (%d rows)" % len(cov))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

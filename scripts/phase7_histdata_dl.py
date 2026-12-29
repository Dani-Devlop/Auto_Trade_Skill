#!/usr/bin/env python3
"""PHASE_7 WA0 — histdata.com M1 downloader + resampler + integrity validator.

Downloads missing histdata free-ASCII M1 year files for the 15 FX pairs
(P7 prereg section 3), converts them to the repo battery format
(ts,open,high,low,close,volume; ts=UTC epoch bar-open seconds), writes
{PAIR}_m1_{year}.csv.gz into data/universe/histdata/, then resamples the
downloaded years to m5/m15/m30/h1/h4/d1 and validates conventions by
re-resampling existing 2024 M1 vs the existing direct 2024 per-tf files.

Never prints credentials (none needed - histdata is free).
"""
from __future__ import annotations
import gzip, io, json, pathlib, re, sys, time, zipfile
import datetime as dt
import numpy as np
import requests

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
HIST = ROOT / "data" / "universe" / "histdata"
CKPT = ROOT / "docs" / "bridge" / "phase7_checkpoints"

PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD", "NZDUSD", "USDCHF",
         "EURJPY", "GBPJPY", "EURGBP", "AUDJPY", "CADJPY", "NZDJPY", "CHFJPY",
         "AUDCAD"]
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]
HAVE_24_25 = set(PAIRS) - {"NZDUSD", "AUDCAD"}   # these 13 already have 2024/2025

HDR = "ts,open,high,low,close,volume"
TF_SPEC = {"m5": 300, "m15": 900, "m30": 1800, "h1": 3600, "h4": 14400}

S = requests.Session()
S.headers.update({"User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:132.0) Gecko/20100101 Firefox/132.0"})


def fetch_m1_zip(pair: str, year: int) -> bytes | None:
    """histdata free download: GET page -> parse hidden form fields -> POST zip."""
    pl = pair.lower()
    page_url = f"https://www.histdata.com/download-free-data/{pl}/{year}/ascii/m1/"
    r = S.get(page_url, timeout=40)
    if r.status_code != 200:
        return None
    html = r.text
    fields = dict(re.findall(r'<input[^>]*name="([^"]+)"[^>]*value="([^"]*)"', html))
    if "tk" not in fields:
        return None
    action = re.search(r'<form[^>]*action="([^"]+)"', html)
    post_url = "https://www.histdata.com" + action.group(1) if action else \
        "https://www.histdata.com/download-free-data/"
    data = {"tk": fields["tk"], "date": str(year), "datemonth": fields.get("datemonth", "0"),
            "pair": pl, "platform": fields.get("platform", "1"), "timeframe": "M1",
            "fi": fields.get("fi", "")}
    r2 = S.post(post_url, data=data, timeout=120,
                headers={"Referer": page_url})
    if r2.status_code != 200 or not r2.content[:2] == b"PK":
        return None
    return r2.content


def zip_to_csv_rows(zb: bytes) -> np.ndarray | None:
    zf = zipfile.ZipFile(io.BytesIO(zb))
    name = next(n for n in zf.namelist() if n.lower().endswith(".csv"))
    with zf.open(name) as fh:
        raw = fh.read().decode("utf-8", "replace")
    rows = []
    for line in raw.splitlines():
        p = line.strip().split(";")
        if len(p) < 6:
            continue
        ts = int(dt.datetime.strptime(p[0], "%Y%m%d %H%M%S")
                 .replace(tzinfo=dt.timezone.utc).timestamp())
        rows.append((ts, float(p[1]), float(p[2]), float(p[3]), float(p[4]), float(p[5] or 0)))
    if not rows:
        return None
    arr = np.array(rows, dtype=np.float64)
    return arr[np.argsort(arr[:, 0], kind="stable")]


def write_gz(path: pathlib.Path, arr: np.ndarray) -> None:
    with gzip.open(path, "wt", compresslevel=6) as fh:
        fh.write(HDR + "\n")
        for r in arr:
            fh.write("%d,%.5f,%.5f,%.5f,%.5f,%.1f\n" % tuple(r))


def resample(arr: np.ndarray, step: int) -> np.ndarray:
    ts = arr[:, 0].astype(np.int64)
    b = ts // step
    # unique consecutive binning
    ub, idx = np.unique(b, return_inverse=True)
    out = np.empty((len(ub), 6), dtype=np.float64)
    out[:, 0] = ub * step
    o, h, l, c, v = arr[:, 1], arr[:, 2], arr[:, 3], arr[:, 4], arr[:, 5]
    firsts = np.zeros(len(ub), dtype=bool); firsts[idx] = True
    lasts = np.zeros(len(ub), dtype=bool); lasts[idx] = True
    # vectorized group aggregation
    order = np.argsort(b, kind="stable")
    bs = b[order]
    bounds = np.searchsorted(bs, ub)
    nxt = np.append(bounds[1:], len(bs))
    for i in range(len(ub)):
        a0, a1 = bounds[i], nxt[i]
        g = order[a0:a1]
        out[i, 1] = o[g[0]]
        out[i, 2] = h[g].max()
        out[i, 3] = l[g].min()
        out[i, 4] = c[g[-1]]
        out[i, 5] = v[g].sum()
    return out


def d1_resample(arr: np.ndarray) -> np.ndarray:
    return resample(arr, 86400)


def integrity(arr: np.ndarray, label: str) -> dict:
    ts = arr[:, 0].astype(np.int64)
    d = np.diff(ts)
    ok_mono = bool((d > 0).all())
    mode = int(np.bincount(d[d > 0]).argmax()) if len(d) else 0
    o, h, l, c = arr[:, 1], arr[:, 2], arr[:, 3], arr[:, 4]
    ok_ohlc = bool((h >= np.maximum(o, c) - 1e-9).all() and (l <= np.minimum(o, c) + 1e-9).all())
    return {"file": label, "rows": int(len(arr)), "mono": ok_mono, "mode_diff_s": mode,
            "ohlc_ok": ok_ohlc, "first": int(ts[0]) if len(ts) else None,
            "last": int(ts[-1]) if len(ts) else None}


def main() -> int:
    report = {"started_utc": dt.datetime.now(dt.timezone.utc).strftime("%FT%TZ"),
              "downloads": [], "derived": [], "integrity": [], "convention_check": {},
              "coverage": {}}
    # ---- 1. download missing M1 years ----
    todo = []
    for p in PAIRS:
        for y in YEARS:
            if p in HAVE_24_25 and y in (2024, 2025):
                continue
            if (HIST / f"{p}_m1_{y}.csv.gz").exists():
                continue
            todo.append((p, y))
    print(f"[WA0] M1 downloads needed: {len(todo)}", flush=True)
    for k, (p, y) in enumerate(todo):
        out = HIST / f"{p}_m1_{y}.csv.gz"
        zb = fetch_m1_zip(p, y)
        if zb is None:
            report["downloads"].append({"pair": p, "year": y, "ok": False, "note": "fetch_failed"})
            print(f"  [{k+1}/{len(todo)}] {p} {y} FETCH FAILED", flush=True)
            time.sleep(2.0)
            continue
        arr = zip_to_csv_rows(zb)
        if arr is None or len(arr) < 50000:
            report["downloads"].append({"pair": p, "year": y, "ok": False,
                                        "note": f"rows={0 if arr is None else len(arr)}"})
            print(f"  [{k+1}/{len(todo)}] {p} {y} BAD ({0 if arr is None else len(arr)} rows)", flush=True)
            continue
        write_gz(out, arr)
        report["downloads"].append({"pair": p, "year": y, "ok": True, "rows": int(len(arr))})
        print(f"  [{k+1}/{len(todo)}] {p} {y} OK rows={len(arr)}", flush=True)
        time.sleep(1.2)

    # ---- 2. resample downloaded years to all tfs ----
    derived = []
    for p in PAIRS:
        for y in YEARS:
            m1p = HIST / f"{p}_m1_{y}.csv.gz"
            if not m1p.exists():
                continue
            for tf, step in TF_SPEC.items():
                outp = HIST / f"{p}_{tf}_{y}.csv.gz"
                if outp.exists():
                    continue
                arr = np.genfromtxt(m1p, delimiter=",", skip_header=1)
                if arr.ndim == 1:
                    arr = arr.reshape(1, -1)
                if len(arr) < 300:
                    continue
                write_gz(outp, resample(arr, step))
                derived.append(f"{p}_{tf}_{y}")
            outp = HIST / f"{p}_d1_{y}.csv.gz"
            if not outp.exists():
                arr = np.genfromtxt(m1p, delimiter=",", skip_header=1)
                if arr.ndim == 1:
                    arr = arr.reshape(1, -1)
                if len(arr) >= 300:
                    write_gz(outp, d1_resample(arr))
                    derived.append(f"{p}_d1_{y}")
    report["derived"] = derived
    print(f"[WA0] derived tf files written: {len(derived)}", flush=True)

    # ---- 3. convention validation: resample existing 2024 M1 vs direct 2024 files ----
    conv = {}
    for tf, step in (("m15", 900), ("h1", 3600), ("d1", 86400)):
        m1p = HIST / "EURUSD_m1_2024.csv.gz"
        dtp = HIST / f"EURUSD_{tf}_2024.csv.gz"
        if not (m1p.exists() and dtp.exists()):
            continue
        a1 = np.genfromtxt(m1p, delimiter=",", skip_header=1)
        rs = d1_resample(a1) if tf == "d1" else resample(a1, step)
        a2 = np.genfromtxt(dtp, delimiter=",", skip_header=1)
        m = dict((int(r[0]), r) for r in rs)
        common = [int(t) for t in a2[:, 0] if int(t) in m]
        diffs = [float(np.max(np.abs(np.array([m[t][j] for t in common]) - a2[i, j])))
                 for i, t in enumerate(common) for j in range(1, 5)]
        conv[tf] = {"common_bars": len(common), "max_abs_ohlc_diff": max(diffs) if diffs else None,
                    "direct_rows": int(len(a2)), "resampled_rows": int(len(rs))}
    report["convention_check"] = conv

    # ---- 4. integrity + coverage of ALL M1 files for the 15 pairs ----
    cov = {}
    for p in PAIRS:
        years = []
        rows = 0
        for y in YEARS:
            f = HIST / f"{p}_m1_{y}.csv.gz"
            if not f.exists():
                continue
            a = np.genfromtxt(f, delimiter=",", skip_header=1, usecols=(0, 1, 2, 3, 4),
                              dtype=np.float64)
            if a.ndim == 1:
                a = a.reshape(1, -1)
            rep = integrity(a, f"{p}_m1_{y}")
            report["integrity"].append(rep)
            years.append(y)
            rows += int(len(a))
        cov[p] = {"years": years, "m1_rows_total": rows,
                  "meets_1m": rows >= 1_000_000}
    report["coverage"] = cov
    report["finished_utc"] = dt.datetime.now(dt.timezone.utc).strftime("%FT%TZ")

    CKPT.mkdir(parents=True, exist_ok=True)
    (CKPT / "P7_WA0_integrity.json").write_text(json.dumps(report, indent=1))
    print(json.dumps({p: c["m1_rows_total"] for p, c in cov.items()}, indent=1))
    bad = [i for i in report["integrity"] if not (i["mono"] and i["ohlc_ok"])]
    fails = [d for d in report["downloads"] if not d["ok"]]
    print(f"[WA0] integrity violations: {len(bad)}; download failures: {len(fails)}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

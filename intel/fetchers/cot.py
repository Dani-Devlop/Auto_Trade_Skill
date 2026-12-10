"""intel/fetchers/cot.py — CFTC weekly Traders-in-Financial-Futures (TFF) report.

Live: cftc.gov fut_fin_txt_YYYY.zip (HTTP 200 probe 2026-12-11). The LEGACY
noncommercial report (fut_txt_YYYY.zip) returns HTTP 404 verbatim for 2025/2026
(probe evidence) -> positioning series use the TFF "Leveraged Money" class
(Lev_Money_Positions_Long/Short_All) — the classic speculative category in the
financial-futures report — with explicit labels, never a pretend legacy mapping.

Honesty notes: released weekly (Tuesday positions, Friday ~15:30 ET); downstream
alignment = forward-fill weekly value onto bars. FX retail sentiment feeds are
blocked (verbatim probe evidence in feeds.json) so COT is the FX positioning
source for G11.
"""
from __future__ import annotations

import csv
import io
import zipfile

import httpc

CONTRACT_MAP = {
    "EURUSD": "EURO FX", "GBPUSD": "BRITISH POUND", "USDJPY": "JAPANESE YEN",
    "USDCHF": "SWISS FRANC", "AUDUSD": "AUSTRALIAN DOLLAR", "USDCAD": "CANADIAN DOLLAR",
    "NZDUSD": "NZ DOLLAR", "XAUUSD": "GOLD", "XAGUSD": "SILVER",
}

# XAUUSD/XAGUSD are NOT in the TFF financial report (only "PAX GOLD PERP STYLE");
# they live in the disaggregated futures report -> speculator class = Money Manager.
METALS_DISAGG = {"XAUUSD", "XAGUSD"}

# column-name normalization table (strip spaces/underscores to compare)
KEY_COLS = {
    "marketandexchangenames": "contract",
    "reportdateasyyyymmdd": "date",
    "asofdateinformyymmdd": "date_yymmdd",
    "noncommercialpositionslongall": "noncomm_long",
    "noncommercialpositionsshortall": "noncomm_short",
    "levmoneypositionslongall": "lev_long",
    "levmoneypositionsshortall": "lev_short",
    "mmondeypositionslongall": "mm_long",          # future-proofing
    "mmondeypositionsshortall": "mm_short",
    "mmoneypositionslongall": "mm_long",           # disaggregated M_Money_*
    "mmoneypositionsshortall": "mm_short",
    "otherreptpositionslongall": "otherrept_long",
    "otherreptpositionsshortall": "otherrept_short",
    "commercialpositionslongall": "comm_long",
    "commercialpositionsshortall": "comm_short",
    "nonreportablepositionslongall": "nonreport_long",
    "nonreportablepositionsshortall": "nonreport_short",
}


def _norm_header(h: str) -> str:
    out = []
    for ch in h.strip().lower():
        out.append(ch if ch.isalnum() else "")
    return "".join(out)


def _parse_date(rec: dict) -> str | None:
    d = (rec.get("date") or "").replace("-", "").strip()
    if len(d) >= 8 and d.isdigit():
        return "%s-%s-%s" % (d[0:4], d[4:6], d[6:8])
    dy = (rec.get("date_yymmdd") or "").replace("-", "").strip()
    if len(dy) >= 6 and dy.isdigit():
        yr = int(dy[0:2])
        yr += 1900 if yr > 60 else 2000
        return "%04d-%s-%s" % (yr, dy[2:4], dy[4:6])
    return None


def parse_cot_zip(payload: bytes) -> list[dict]:
    """Parse the single CSV member of a CFTC fin-futures zip -> record dicts."""
    with zipfile.ZipFile(io.BytesIO(payload)) as zf:
        name = zf.namelist()[0]
        text = zf.read(name).decode("latin-1")
    reader = csv.DictReader(io.StringIO(text))
    out = []
    for row in reader:
        rec = {}
        for k, v in row.items():
            if not k:
                continue
            norm = KEY_COLS.get(_norm_header(k))
            if norm:
                rec[norm] = (v or "").strip()
        date = _parse_date(rec)
        if not (rec.get("contract") and date):
            continue
        out.append({
            "contract": rec["contract"], "date": date,
            "lev_long": _int(rec.get("lev_long")),
            "lev_short": _int(rec.get("lev_short")),
            "mm_long": _int(rec.get("mm_long")),
            "mm_short": _int(rec.get("mm_short")),
            "noncomm_long": _int(rec.get("noncomm_long")),
            "noncomm_short": _int(rec.get("noncomm_short")),
            "otherrept_long": _int(rec.get("otherrept_long")),
            "otherrept_short": _int(rec.get("otherrept_short")),
        })
    return out


def _int(v) -> int | None:
    try:
        return int((v or "").replace(",", "").replace("+", "")) if v not in (None, "", "...") else None
    except ValueError:
        return None


def fetch_disagg_year(year: int, force: bool = False) -> dict:
    """Disaggregated futures-only report (GOLD/SILVER Money-Manager class)."""
    url = "https://www.cftc.gov/files/dea/history/fut_disagg_txt_%d.zip" % year
    r = httpc.cached_get("cftc_disagg_%d" % year, url, ttl_s=604800,
                         force=force, ext="zip")
    return {"status": "stale" if r.stale else "ok", "records": parse_cot_zip(r.payload),
            "stale": r.stale, "fetched_at": r.fetched_at, "sha256_12": r.sha256_12,
            "dead_note": r.dead_note}


def fetch_cot_year(year: int, force: bool = False) -> dict:
    """TFF financial futures report (FX leveraged-money class)."""
    url = "https://www.cftc.gov/files/dea/history/fut_fin_txt_%d.zip" % year
    r = httpc.cached_get("cftc_financial_%d" % year, url, ttl_s=604800,
                         force=force, ext="zip")
    return {"status": "stale" if r.stale else "ok", "records": parse_cot_zip(r.payload),
            "stale": r.stale, "fetched_at": r.fetched_at, "sha256_12": r.sha256_12,
            "dead_note": r.dead_note}


def series_for_contract(records: list[dict], contract_sub: str) -> list[dict]:
    """Weekly series; net = TFF Leveraged-Money long-short (legacy noncomm used
    only if present in older file generations). Explicit class labels kept."""
    rows = sorted([r for r in records if contract_sub.upper() in r["contract"].upper()],
                  key=lambda r: r["date"])
    out = []
    for r in rows:
        if r.get("lev_long") is not None and r.get("lev_short") is not None:
            net = r["lev_long"] - r["lev_short"]
            klass = "tff_leveraged_money"
            lo, sh = r["lev_long"], r["lev_short"]
        elif r.get("mm_long") is not None and r.get("mm_short") is not None:
            net = r["mm_long"] - r["mm_short"]
            klass = "disagg_money_manager"
            lo, sh = r["mm_long"], r["mm_short"]
        elif r.get("noncomm_long") is not None and r.get("noncomm_short") is not None:
            net = r["noncomm_long"] - r["noncomm_short"]
            klass = "legacy_noncommercial"
            lo, sh = r["noncomm_long"], r["noncomm_short"]
        else:
            continue
        out.append({"date": r["date"], "net": net, "class": klass,
                    "long": lo, "short": sh,
                    "noncomm_net": net})   # backward-compatible alias
    return out


def zscore_series(series: list[dict], window: int = 52) -> list[dict]:
    """Rolling z-score of net positioning (52 weeks default). Adds 'z' key."""
    for i, row in enumerate(series):
        seg = series[max(0, i - window + 1): i + 1]
        nets = [s["net"] for s in seg]
        mu = sum(nets) / len(nets)
        var = sum((x - mu) ** 2 for x in nets) / len(nets)
        sd = var ** 0.5
        row["z"] = (row["net"] - mu) / sd if sd > 1e-9 else 0.0
    return series


def fetch_symbol(symbol: str, years: tuple[int, ...] = (2025, 2026),
                 force: bool = False) -> dict:
    """Merged weekly series for one symbol across years + z-scores.

    FX -> TFF fin report (leveraged-money). Metals -> disaggregated report
    (money-manager) since TFF fin lacks COMEX gold/silver (only PAX gold perp)."""
    sym = symbol.upper()
    contract = CONTRACT_MAP.get(sym)
    if not contract:
        return {"status": "unsupported", "series": [], "detail": "no COT contract mapping for %s" % symbol}
    recs, notes = [], []
    fetcher = fetch_disagg_year if sym in METALS_DISAGG else fetch_cot_year
    for y in years:
        try:
            res = fetcher(y, force=force)
            recs.extend(res["records"])
            if res["stale"]:
                notes.append("year %d stale" % y)
        except httpc.FeedDead as e:
            notes.append("year %d dead: %s" % (y, e.error))
    ser = zscore_series(series_for_contract(recs, contract))
    status = "ok" if ser else ("wait" if notes else "empty")
    return {"status": status, "contract": contract, "series": ser,
            "last": ser[-1] if ser else None, "notes": notes,
            "report": "disagg" if sym in METALS_DISAGG else "tff_fin"}

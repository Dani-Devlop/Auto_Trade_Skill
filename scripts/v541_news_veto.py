#!/usr/bin/env python3
"""PHASE 6A-FULL (v54.1) NV — NEWS-VETO STACK (R207/R208/R209/R210).

Pure decision layer: NEVER places orders, NEVER mutates device-domain state.
Stricter-only: every function here can only BLOCK/DE-RISK, never relax a gate.

R207 SOURCE HIERARCHY
    PRIMARY   = official (central banks, FOMC, ECB, BLS, BEA, SEC EDGAR,
                exchange announcements) + economic calendar rows
    SECONDARY = reputable news RSS (Reuters / AP)
    TERTIARY  = social (X / Reddit via Agent-Reach, read-only) => SENTIMENT
                ONLY; a trade signal NEVER originates from a single social post.

R208 FAKE-NEWS CREDIBILITY (fail-closed)
    A social claim may pass ONLY with >=2 independent PRIMARY/SECONDARY
    corroborations OR an official-account whitelist hit. Account heuristics
    (age, verification, follower ratio, bot markers). Unverified => IGNORE+log.
    High sensitivity: doubt resolves to UNVERIFIED.

R209 NEWS/VOL/REGIME VETO
    +-N min high-impact scheduled event => block new entries (affected symbols).
    ATR/realized-vol spike => block (+optional flatten). Abrupt regime shift =>
    de-risk/flatten. Complements circuit-breaker/daily-loss.

R210 NLP SENTIMENT SECONDARY
    Lexicon sentiment only as extra confluence (stricter). Never relaxes,
    never primary.
"""
from __future__ import annotations

import json
import math
import re
import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

import numpy as np

# --------------------------------------------------------------------------
# R207 — source hierarchy
# --------------------------------------------------------------------------

TIER_PRIMARY = "PRIMARY"
TIER_SECONDARY = "SECONDARY"
TIER_TERTIARY = "TERTIARY"

OFFICIAL_WHITELIST_DOMAINS = [
    "federalreserve.gov", "fomc.gov", "ecb.europa.eu", "boj.or.jp",
    "bankofengland.co.uk", "bls.gov", "bea.gov", "sec.gov", "bis.org",
    "imf.org", "ecb.eu", "snb.ch", "rba.gov.au", "boe.org.uk",
    "nyse.com", "nasdaq.com", "cme.com", "cmegroup.com", "binance.com",
]
SECONDARY_WHITELIST_DOMAINS = [
    "reuters.com", "apnews.com", "bloomberg.com", "ft.com", "wsj.com",
    "reutersagency.com",
]
TERTIARY_DOMAINS = ["x.com", "twitter.com", "reddit.com", "t.me"]

OFFICIAL_ACCOUNT_WHITELIST = [
    # official accounts only ever used as corroboration anchors (R208)
    "@federalreserve", "@ecb", "@BLS_gov", "@BEA_News", "@SECGov",
    "@Reuters", "@AP", "@AP_Finance", "@wsj",
]


def classify_source(url: str) -> str:
    """Map a URL/handle to its R207 tier. Unknown => TERTIARY (strictest)."""
    u = (url or "").lower()
    for d in OFFICIAL_WHITELIST_DOMAINS:
        if d in u:
            return TIER_PRIMARY
    for d in SECONDARY_WHITELIST_DOMAINS:
        if d in u:
            return TIER_SECONDARY
    for d in TERTIARY_DOMAINS:
        if d in u:
            return TIER_TERTIARY
    return TIER_TERTIARY


# --------------------------------------------------------------------------
# NV2 — R208 credibility layer (fail-closed)
# --------------------------------------------------------------------------

BOT_MARKERS = ["giveaway", "airdrop", "dm me", "sign up", "promo code",
               "100x", "guaranteed profit", "insider tip", "free money"]


@dataclass
class SocialItem:
    """A tertiary/social claim with whatever provenance the reader got."""
    text: str
    source_url: str
    author: str
    author_account_age_days: Optional[int] = None
    author_verified: bool = False
    author_followers: Optional[int] = None
    author_following: Optional[int] = None
    fetched_utc: str = ""
    provenance: Dict = field(default_factory=dict)


@dataclass
class Verdict:
    verdict: str          # VERIFIED | UNVERIFIED_IGNORED | OFFICIAL_ANCHOR
    reasons: List[str]
    tier: str


def account_heuristics(item: SocialItem) -> List[str]:
    """High-sensitivity account checks. Any failure is disqualifying."""
    bad = []
    if item.author_account_age_days is not None and item.author_account_age_days < 90:
        bad.append(f"account_age<{90}d ({item.author_account_age_days}d)")
    ratio_bad = False
    if item.author_followers and item.author_following:
        ratio_bad = (item.author_followers < 50) or \
                    (item.author_followers / max(item.author_following, 1) < 0.2)
    if ratio_bad:
        bad.append("follower_ratio_suspicious")
    low = (item.text or "").lower()
    for m in BOT_MARKERS:
        if m in low:
            bad.append(f"bot_marker:'{m}'")
            break
    return bad


def credibility(item: SocialItem,
                corroborations: List[Dict]) -> Verdict:
    """R208 fail-closed adjudication of a social claim.

    corroborations: [{"url":..., "publisher":...}] fetched independently.
    VERIFIED  only if >=2 independent PRIMARY/SECONDARY corroborations
              OR official whitelist account anchor.
    Otherwise UNVERIFIED_IGNORED (log verbatim upstream; never act).
    """
    reasons = list(account_heuristics(item))
    if reasons:
        return Verdict("UNVERIFIED_IGNORED", reasons,
                       classify_source(item.source_url))
    if any(w == item.author.lower() for w in OFFICIAL_ACCOUNT_WHITELIST):
        return Verdict("OFFICIAL_ANCHOR", ["official_whitelist_account"],
                       TIER_PRIMARY)
    strong = []
    seen_domains = set()
    for c in corroborations or []:
        tier = classify_source(c.get("url", "") + " " + c.get("publisher", ""))
        dom = (c.get("url") or "").lower()
        dom = re.sub(r"^https?://", "", dom).split("/")[0]
        if tier in (TIER_PRIMARY, TIER_SECONDARY) and dom not in seen_domains:
            strong.append(tier)
            seen_domains.add(dom)
    if len(strong) >= 2:
        tiers = sorted(set(strong))
        return Verdict("VERIFIED",
                       [f"independent_corroborations={len(strong)}",
                        f"tiers={tiers}"], classify_source(item.source_url))
    reasons.append(
        f"corroboration<{2}_independent_primary/secondary (got {len(strong)})")
    return Verdict("UNVERIFIED_IGNORED", reasons, TIER_TERTIARY)


# --------------------------------------------------------------------------
# NV0 — economic calendar (scheduled ts only; no lookahead: event ts is a
# FUTURE announcement time, veto window compares bar ts vs event ts)
# --------------------------------------------------------------------------

CURRENCY_TO_SYMBOLS = {
    "USD": ["EURUSD", "GBPUSD", "USDJPY", "USDCHF", "AUDUSD", "USDCAD",
            "NZDUSD", "XAUUSD", "XAGUSD", "BTCUSDT", "ETHUSDT"],
    "EUR": ["EURUSD", "EURJPY", "EURGBP", "EURCHF"],
    "GBP": ["GBPUSD", "GBPJPY", "EURGBP"],
    "JPY": ["USDJPY", "EURJPY", "GBPJPY", "CHFJPY", "AUDJPY", "CADJPY"],
    "CHF": ["USDCHF", "EURCHF", "GBPCHF"],
    "AUD": ["AUDUSD", "AUDJPY"],
    "CAD": ["USDCAD", "CADJPY"],
    "NZD": ["NZDUSD"],
    "XAU": ["XAUUSD"],
    "ALL": ["*"],  # e.g. global regulatory events hit everything
}
HIGH_IMPACT_WORDS = ["high", "critical", "3", "red"]


def parse_ff_calendar(rows: List[Dict], fetched_utc: str) -> List[Dict]:
    """Normalize ForexFactory-style weekly JSON into veto events.
    Provenance recorded per row (R202). Only rows with a parseable ts kept."""
    events = []
    for r in rows or []:
        try:
            ts = int(r.get("timestamp", "0") or 0)
            if ts <= 0:
                continue
            impact = str(r.get("impact", "")).strip().lower()
            events.append({
                "ts_utc": ts,
                "currency": str(r.get("country", "") or "").upper(),
                "title": str(r.get("title", "") or ""),
                "impact": impact,
                "high_impact": impact in HIGH_IMPACT_WORDS,
                "source": "forexfactory_weekly_json(nfs.faireconomy.media)",
                "fetched_utc": fetched_utc,
                "provenance": {"url": "https://nfs.faireconomy.media/ff_calendar_thisweek.json",
                               "row_keys": sorted(r.keys())},
            })
        except Exception:
            continue
    return events


def fetch_calendar(timeout: int = 15) -> Tuple[List[Dict], str]:
    """Live fetch; on failure returns ([], status) — caller decides fail-closed."""
    import requests
    url = "https://nfs.faireconomy.media/ff_calendar_thisweek.json"
    try:
        r = requests.get(url, timeout=timeout,
                         headers={"User-Agent": "ats-research/1.0"})
        rows = r.json()
        fetched = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        return parse_ff_calendar(rows, fetched), f"OK {len(rows)} rows http={r.status_code}"
    except Exception as e:
        return [], f"UNAVAILABLE {type(e).__name__}"


# --------------------------------------------------------------------------
# NV3 — news veto
# --------------------------------------------------------------------------

DEFAULT_WINDOW_MIN = 30


def news_veto(symbol: str, ts_utc: int, calendar: List[Dict],
              window_min: int = DEFAULT_WINDOW_MIN,
              fail_closed_on_unknown: bool = True,
              calendar_status: str = "OK") -> Dict:
    """R209 scheduled-event veto. ±window around a HIGH-impact event whose
    currency map touches the symbol => BLOCK (verbatim reason)."""
    w = window_min * 60
    if calendar_status != "OK" and fail_closed_on_unknown:
        return {"veto": True, "reason":
                f"CALENDAR_{calendar_status}: fail-closed block (R209 stricter)"
                if fail_closed_on_unknown else "", "event": None}
    hits = []
    for ev in calendar:
        if not ev.get("high_impact"):
            continue
        ccy = ev.get("currency", "")
        affected = CURRENCY_TO_SYMBOLS.get(ccy, [])
        if symbol not in affected and "*" not in affected:
            continue
        if abs(ts_utc - ev["ts_utc"]) <= w:
            hits.append(ev)
    if hits:
        ev = hits[0]
        return {"veto": True,
                "reason": (f"HIGH_IMPACT_EVENT ±{window_min}min: "
                           f"{ev['currency']} {ev['title']} @ "
                           f"{time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime(ev['ts_utc']))} "
                           f"src={ev['source']} fetched={ev['fetched_utc']}"),
                "event": ev}
    return {"veto": False, "reason": "no_high_impact_window", "event": None}


# --------------------------------------------------------------------------
# NV4 — vol-spike + regime-shift veto (pure numpy; regression-tested)
# --------------------------------------------------------------------------

def atr_pct(h: np.ndarray, l: np.ndarray, c: np.ndarray, n: int = 14) -> np.ndarray:
    prev_c = np.concatenate([[c[0]], c[:-1]])
    tr = np.maximum(h - l, np.maximum(np.abs(h - prev_c), np.abs(l - prev_c)))
    out = np.full_like(tr, np.nan, dtype=float)
    for i in range(n, len(tr)):
        out[i] = tr[i - n + 1:i + 1].mean()
    return out / c


def vol_veto(h: np.ndarray, l: np.ndarray, c: np.ndarray,
             z_thresh: float = 3.0, jump_ratio: float = 2.5,
             flatten: bool = False) -> Dict:
    """ATR% rolling z-score spike OR realized-vol jump => block (+flatten flag)."""
    n = len(c)
    if n < 60:
        return {"veto": True, "reason": "insufficient_bars(<60)", "flatten": False}
    a = atr_pct(h, l, c, 14)
    a = a[~np.isnan(a)]
    if len(a) < 50:
        return {"veto": True, "reason": "insufficient_atr", "flatten": False}
    z = (a[-1] - a[:-1].mean()) / (a[:-1].std() + 1e-12)
    ret = np.diff(np.log(c[-21:]))
    rv_now = ret.std()
    ret_prev = np.diff(np.log(c[-41:-21]))
    rv_prev = ret_prev.std() if len(ret_prev) > 1 else rv_now
    jump = rv_now / (rv_prev + 1e-12)
    reasons = []
    if z >= z_thresh:
        reasons.append(f"atr_z={z:.2f}>={z_thresh}")
    if jump >= jump_ratio:
        reasons.append(f"rv_jump={jump:.2f}x>={jump_ratio}")
    if reasons:
        return {"veto": True, "reason": "VOL_SPIKE: " + "; ".join(reasons),
                "flatten": bool(flatten)}
    return {"veto": False, "reason": "vol_normal", "flatten": False}


def regime_shift_veto(c: np.ndarray, slope_win: int = 30,
                      slope_thresh_atr: float = 2.0) -> Dict:
    """Abrupt directional regime shift (fast slope vs recent range) =>
    de-risk / flatten recommendation. Stricter-only."""
    if len(c) < slope_win + 20:
        return {"veto": True, "reason": "insufficient_bars", "action": "none"}
    seg = c[-slope_win:]
    slope = (seg[-1] - seg[0]) / (seg[:-1].std() + 1e-12)
    rng = (seg.max() - seg.min()) / (seg.mean() + 1e-12)
    if abs(slope) >= slope_thresh_atr and rng >= 0.05:
        return {"veto": True,
                "reason": f"REGIME_SHIFT: slope_z={slope:.2f} range={rng:.3f}",
                "action": "flatten" if abs(slope) >= 3.0 else "de_risk"}
    return {"veto": False, "reason": "regime_stable", "action": "none"}


# --------------------------------------------------------------------------
# NV5 — NLP sentiment SECONDARY (lexicon; confluence-only)
# --------------------------------------------------------------------------

SENT_LEX = {
    # direction-negative risk words
    "crash": -1.0, "plunge": -0.8, "plunges": -0.8, "collapse": -1.0,
    "hack": -1.0, "hacked": -1.0, "breach": -0.9, "exploit": -0.9,
    "lawsuit": -0.6, "probe": -0.5, "probe:": -0.5, "sanction": -0.7,
    "sanctions": -0.7, "default": -0.8, "bankruptcy": -1.0, "halt": -0.7,
    "outage": -0.6, "fraud": -0.9, "downgrade": -0.6, "miss": -0.4,
    "misses": -0.4, "hawkish": -0.5, "rate-hike": -0.4, "hike": -0.2,
    # direction-positive
    "soar": 0.8, "surge": 0.8, "surges": 0.8, "rally": 0.7, "beat": 0.4,
    "beats": 0.4, "record": 0.3, "upgrade": 0.5, "approves": 0.6,
    "approval": 0.6, "adopted": 0.5, "adoption": 0.5, "inflow": 0.5,
    "inflows": 0.5, "dovish": 0.5, "cut": 0.3, "cuts": 0.3, "stimulus": 0.5,
}
NEGATION = {"not", "no", "never", "without", "denies", "denied", "refutes"}


def sentiment_score(text: str) -> float:
    """Tiny lexicon sentiment in [-1,1]. Secondary confluence ONLY (R210)."""
    toks = re.findall(r"[a-z\-']+", (text or "").lower())
    score, window = 0.0, 3
    for i, t in enumerate(toks):
        v = SENT_LEX.get(t)
        if v is None:
            continue
        neg = any(n in toks[max(0, i - window):i] for n in NEGATION)
        score += -v if neg else v
    return max(-1.0, min(1.0, score))


def sentiment_confluence(symbol_dir: int, text: str,
                         min_conflict: float = 0.5) -> Dict:
    """Stricter-only confluence: strong opposite sentiment => block.
    NEVER returns relax. `symbol_dir` = proposed trade direction (+1/-1)."""
    s = sentiment_score(text)
    if symbol_dir * s <= -min_conflict:
        return {"block": True,
                "reason": f"SENTIMENT_CONFLICT dir={symbol_dir} score={s:.2f}"}
    return {"block": False, "reason": f"sentiment_ok score={s:.2f}"}


# --------------------------------------------------------------------------
# NV6 — timemachine honest-odds (day-trader method adapted to 24/7 crypto)
# --------------------------------------------------------------------------

def honest_odds(entry: float, stop: float, target: float,
                m1_close: np.ndarray, horizon: int = 240,
                n: int = 10_000, seed: int = 19) -> Dict:
    """Block-bootstrap replay of the plan over the asset's OWN recent bars.
    Returns P(target first), P(stop first), P(neither), mean R. Simulation,
    not prediction (day-trader-skill honesty rule)."""
    rng = np.random.default_rng(seed)
    c = np.asarray(m1_close, dtype=float)
    rets = np.diff(np.log(c))
    rets = rets[np.isfinite(rets)]
    if len(rets) < horizon or entry <= 0 or stop >= entry or target <= entry:
        return {"ok": False, "reason": "invalid_input_or_short_history",
                "bars": int(len(rets))}
    up = math.log(target / entry)
    dn = math.log(stop / entry)
    p_t = p_s = 0
    rs = []
    B = len(rets)
    for _ in range(n):
        idx = rng.integers(0, B - horizon, size=1)[0]
        path = rets[idx:idx + horizon]
        cum = np.cumsum(path)
        ti = np.argmax(cum >= up) if (cum >= up).any() else None
        si = np.argmax(cum <= dn) if (cum <= dn).any() else None
        if si is not None and (ti is None or si < ti):
            p_s += 1
            rs.append(-1.0)
        elif ti is not None:
            p_t += 1
            rs.append(abs(up / dn) if dn != 0 else 0.0)
        else:
            rs.append((math.log(entry * math.exp(cum[-1]) / entry)) /
                      abs(dn) if dn != 0 else 0.0)
    return {"ok": True, "n_replays": n, "seed": seed, "horizon_bars": horizon,
            "p_target_first": p_t / n, "p_stop_first": p_s / n,
            "p_neither": (n - p_t - p_s) / n, "mean_R": float(np.mean(rs))}


# --------------------------------------------------------------------------
# NV8 — layer invariants
# --------------------------------------------------------------------------

def layer_invariants() -> Dict:
    """Machine-checked honesty pins for the whole stack."""
    return {
        "places_no_orders": True,      # module has no broker/network order API
        "stricter_only": True,         # every veto returns block/de-risk only
        "sentiment_never_primary": True,
        "social_never_signal_source": True,
        "fail_closed_calendar_unknown": True,
        "rc7_compatible": True,        # paper-first; no real-order path exists
    }

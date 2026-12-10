"""intel/fetchers/onchain.py — on-chain / whale feeds (v9 F1).

Live-tested: DeFiLlama api.llama.fi protocols + historicalChainTvl (200 probes),
Etherscan v2 keyless basic stats (200 probe). Blocked verbatim: mempool.space
'unreachable', Blockchair 430. Keyed OFF: WhaleAlert, Etherscan whale watchlist.
"""
from __future__ import annotations

import json

import httpc


def defillama_protocols(force: bool = False, top_n: int = 25) -> dict:
    """Protocol registry; extract top-N by TVL + aggregate stats (payload cached)."""
    try:
        r = httpc.cached_get("defillama_protocols", "https://api.llama.fi/protocols",
                             ttl_s=3600, force=force)
        d = json.loads(r.payload)
        protos = sorted(d, key=lambda p: -(p.get("tvl") or 0.0))
        top = [{"name": p.get("name"), "tvl": p.get("tvl"),
                "chain": (p.get("chain") or (p.get("chains") or [""])[0]),
                "change_1d": (p.get("change_1d") or None),
                "change_7d": (p.get("change_7d") or None)} for p in protos[:top_n]]
        return {"status": "stale" if r.stale else "ok", "n_protocols": len(d),
                "total_tvl_top_%d" % top_n: round(sum(p["tvl"] or 0 for p in top), 2),
                "top": top, "fetched_at": r.fetched_at, "sha256_12": r.sha256_12,
                "dead_note": r.dead_note}
    except httpc.FeedDead as e:
        return {"status": "wait", "detail": e.error}


def defillama_chain_tvl(chain: str = "Ethereum", force: bool = False) -> dict:
    """Historical chain TVL series [{date, tvl}]."""
    url = "https://api.llama.fi/v2/historicalChainTvl/" + chain
    try:
        r = httpc.cached_get("defillama_tvl_%s" % chain.lower(), url, ttl_s=3600,
                             force=force)
        d = json.loads(r.payload)
        if not isinstance(d, list) or not d:
            return {"status": "empty", "chain": chain}
        last, prev7 = d[-1], d[-8] if len(d) >= 8 else d[0]
        return {"status": "stale" if r.stale else "ok", "chain": chain,
                "n": len(d), "first_date": d[0].get("date"), "last_date": last.get("date"),
                "tvl_last": last.get("tvl"), "tvl_7d_ago": prev7.get("tvl"),
                "fetched_at": r.fetched_at, "dead_note": r.dead_note}
    except httpc.FeedDead as e:
        return {"status": "wait", "chain": chain, "detail": e.error}


def etherscan_stats(chainid: int = 1, force: bool = False) -> dict:
    """Keyless basic stats (live probe 200). Returns raw stat payload excerpt."""
    url = ("https://api.etherscan.io/v2/api?chainid=%d&module=stats&action=ethsupply"
           % chainid)
    try:
        r = httpc.cached_get("etherscan_stats_%d" % chainid, url, ttl_s=3600, force=force)
        return {"status": "stale" if r.stale else "ok", "payload": r.payload[:300],
                "fetched_at": r.fetched_at, "dead_note": r.dead_note}
    except httpc.FeedDead as e:
        return {"status": "wait", "detail": e.error}


def _blocked(fid: str, url: str, timeout: float = 6.0, retries: int = 0,
             force: bool = False) -> dict:
    """Known-blocked feeds: verbatim WAIT from registry tier without network
    unless force=True (explicit probe run); then one short attempt."""
    import intelcore
    tier = intelcore.load_feeds().get("feeds", {}).get(fid, {}).get("tier")
    if tier == "blocked" and not force:
        return {"status": "wait", "detail": "registry tier=blocked (probe evidence verbatim in feeds.json); no network attempt"}
    try:
        r = httpc.cached_get(fid, url, ttl_s=900, timeout=timeout, retries=retries)
        return {"status": "stale" if r.stale else "ok", "fetched_at": r.fetched_at}
    except httpc.FeedDead as e:
        return {"status": "wait", "detail": e.error}


def mempool_fees() -> dict:
    return _blocked("mempool_space_fees", "https://mempool.space/api/fees/recommended")


def blockchair_stats() -> dict:
    return _blocked("blockchair_stats", "https://api.blockchair.com/bitcoin/stats")


def whale_alert(key_cfg: str | None = None, min_value: int = 10_000_000) -> dict:
    """WhaleAlert free tier — key-gated OFF; probe also DNS-failed (verbatim)."""
    if not key_cfg:
        return {"status": "key_off", "detail": "WHALEALERT_KEY absent; probe DNS fail verbatim: "
                                              "'Temporary failure in name resolution'"}
    try:
        r = httpc.cached_get("whale_alert",
                             "https://api.whale-alert.com/v1/transactions?api_key=%s&min_value=%d"
                             % (key_cfg, min_value), ttl_s=600)
        return {"status": "stale" if r.stale else "ok", "payload": r.payload[:1000],
                "fetched_at": r.fetched_at}
    except httpc.FeedDead as e:
        return {"status": "wait", "detail": e.error}


def onchain_bundle(force: bool = False) -> dict:
    return {"defillama_protocols": defillama_protocols(force),
            "defillama_chain_tvl_ethereum": defillama_chain_tvl("Ethereum", force),
            "defillama_chain_tvl_bsc": defillama_chain_tvl("BNB Smart Chain", force),
            "etherscan_stats": etherscan_stats(force=force),
            "mempool_fees": mempool_fees(force=force),
            "blockchair_stats": blockchair_stats(force=force)}

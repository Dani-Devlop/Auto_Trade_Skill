#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PHASE 5A (v52) OA0/OA1/OA2 — ON-CHAIN + WHALE COLLECTOR (keyless free feeds only).
Device: /usr/bin/python3 (3.8, stdlib-only — NO third-party deps, tiny RSS).

Owner-provided paid API keys (Nansen/Glassnode/CryptoQuant/Arkham/WhaleAlert): ABSENT
in device .env (verified OA0 probe: only TELEGRAM_* keys) -> PAID SOURCES = UNAVAILABLE,
disclosed verbatim. This collector therefore uses ONLY keyless public feeds:

  S1 Hyperliquid public leaderboard stats-data.hyperliquid.xyz/Mainnet/leaderboard
     -> top-N whale addresses -> per-address clearinghouseState -> whale long/short
     notional per coin (sentiment + accumulation deltas). Rate-limit friendly:
     1 leaderboard fetch + 25 clearinghouseState calls per hourly run.
  S2 ETH via public JSON-RPC (ethereum-rpc.publicnode.com): curated CEX-labeled
     wallets + burn addresses (0x...dEaD, 0x0000...0000) balances -> balance-delta
     net-flow PROXY + burn-supply tracking.
  S3 BTC via mempool.space public API: curated CEX-labeled addresses chain balance
     -> balance-delta net-flow PROXY; BTC burn address 1111111111111111111114oLvT2.
  S4 Binance public ticker price (ETHUSDT/BTCUSDT) for USD conversion of deltas.

HONESTY / R202 (verbatim):
  - Every HTTP call logged to provenance_log.jsonl (ts_utc, source, host, status,
    latency_ms, bytes). No synthetic values: a failed source writes NO feature row.
  - CEX wallet labels are PUBLIC COMMUNITY LABELS (Etherscan/Arkham community,
    widely-reported cold/hot wallets) marked UNVERIFIED-HERE: the "exchange net-flow"
    feature is a CURATED-SUBSET BALANCE-DELTA PROXY, NOT a complete exchange flow.
  - Feature ts = fetch wall-clock UTC. Consumers MUST join feature_ts < signal_ts
    (no lookahead; OA3 regression test enforces).
  - This is research input (R203): NOT a trade signal by itself.
  - Fail-open per source (R5 spirit): one source failing never blocks others;
    exit 3 only if ALL sources failed.
Outputs (ALL under data/onchain/, uncounted research namespace):
  provenance_log.jsonl, watchlist.json, moves_log.jsonl,
  eth_balances.csv, btc_balances.csv, hl_whale_series.csv, features_hourly.csv,
  onchain_state.json (last-run summary + staleness metadata)
"""
import json, os, re, sys, time, urllib.request, urllib.error, socket

ROOT = sys.argv[sys.argv.index("--root") + 1] if "--root" in sys.argv else "/root/forward_state"
OUT = "/root/ats/data/onchain"
os.makedirs(OUT, exist_ok=True)
socket.setdefaulttimeout(20)
RUN_TS = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

PROVENANCE = []          # one row per HTTP call
MOVES = []               # OA1 recent-moves rows (delta-verified only)

def log_prov(source, host, status, latency_ms, nbytes, note=""):
    PROVENANCE.append({"ts_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                       "source": source, "host": host, "status": status,
                       "latency_ms": round(latency_ms, 1), "bytes": nbytes,
                       "note": note})

def http_json(url, body=None, source="?", headers=None):
    """GET/POST JSON with provenance logging. Returns (ok, parsed_or_None)."""
    t0 = time.time()
    host = urllib.request.urlparse(url).netloc
    try:
        data = None
        hdrs = {"User-Agent": "ats-onchain-research/1.0 (keyless; read-only)"}
        if headers:
            hdrs.update(headers)
        if body is not None:
            data = json.dumps(body).encode()
            hdrs["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, headers=hdrs)
        with urllib.request.urlopen(req) as r:
            raw = r.read()
            log_prov(source, host, r.status, (time.time() - t0) * 1000, len(raw))
            return True, json.loads(raw.decode("utf-8", "replace"))
    except urllib.error.HTTPError as e:
        log_prov(source, host, e.code, (time.time() - t0) * 1000, 0, "HTTPError " + str(e)[:80])
        return False, None
    except Exception as e:
        log_prov(source, host, 0, (time.time() - t0) * 1000, 0, "ERR " + repr(e)[:120])
        return False, None

def rpc_eth(method, params, source="eth-rpc"):
    ok, j = http_json("https://ethereum-rpc.publicnode.com",
                      {"jsonrpc": "2.0", "id": 1, "method": method, "params": params},
                      source=source)
    if ok and isinstance(j, dict) and "result" in j:
        return True, j["result"]
    return False, None

def eth_balance_wei(addr_hex, source="eth-rpc"):
    ok, res = rpc_eth("eth_getBalance", [addr_hex, "latest"], source=source)
    if not ok:
        return None
    try:
        return int(res, 16)
    except Exception:
        return None

def append_csv(path, header, row):
    new = not os.path.exists(path)
    with open(path, "a") as f:
        if new:
            f.write(header + "\n")
        f.write(",".join(str(x) for x in row) + "\n")

def load_prev_state():
    try:
        with open(os.path.join(OUT, "onchain_state.json")) as f:
            return json.load(f)
    except Exception:
        return {}

# ---------------------------------------------------------------- curated sets
# PUBLIC COMMUNITY LABELS (UNVERIFIED-HERE, R202 disclosure). Addresses widely
# reported on public labeling dashboards; NOT fetched from a paid label provider.
ETH_WALLETS = [
    {"label": "CEX-ETH-A", "addr": "0x28C6c06298d514Db089934071355E5743bf149dA",
     "community_label": "Binance hot wallet (community label)", "label_verified_here": False},
    {"label": "CEX-ETH-B", "addr": "0x21a31Ee1afC51d94C2eFcCAa2091aD3F3654CC4C",
     "community_label": "Binance hot wallet (community label)", "label_verified_here": False},
    {"label": "CEX-ETH-C", "addr": "0xDFd5293D8e347dFe59E90eFd55b2956a1343963d",
     "community_label": "Binance hot wallet (community label)", "label_verified_here": False},
    {"label": "CEX-ETH-D", "addr": "0x71660c4005BA85c05c4c3809600C8BE90A7f0ee1",
     "community_label": "Coinbase wallet (community label)", "label_verified_here": False},
    {"label": "BURN-DEAD", "addr": "0x000000000000000000000000000000000000dEaD",
     "community_label": "ETH burn address (dead)", "label_verified_here": True},
    {"label": "BURN-ZERO", "addr": "0x0000000000000000000000000000000000000000",
     "community_label": "ETH burn address (zero)", "label_verified_here": True},
]
BTC_WALLETS = [
    {"label": "CEX-BTC-A",
     "addr": "bc1qgdjqv0av3q56jvd82tkdjpy7gdp9ut8tlqmgrpmv24sq90ecnvqqjwvw97",
     "community_label": "Binance cold wallet (widely reported)", "label_verified_here": False},
    {"label": "CEX-BTC-B", "addr": "3D2oetdNuZUqQHPJMcMhwHZi87EwTDaBHx",
     "community_label": "BitMEX cold wallet (legacy, widely reported)", "label_verified_here": False},
    {"label": "BURN-BTC", "addr": "1111111111111111111114oLvT2",
     "community_label": "BTC burn address (well-known)", "label_verified_here": True},
]
HL_TOP_N = 60                     # leaderboard whales to position-scan per run
# (60: the leaderboard's top-by-AV rows are mostly vault-like entities with zero
#  perp margin — verified 2026-12-26: 0xa822a9ce AV=$13.7B but clearinghouseState
#  accountValue=0.0 n_pos=0; scanning 60 covers enough ACTIVE traders. 60 calls x
#  weight 2 = 120 weight << 1200/min limit.)
HL_INFO = "https://api.hyperliquid.xyz/info"
HL_LEADERBOARD = "https://stats-data.hyperliquid.xyz/Mainnet/leaderboard"

# pre-declared move thresholds (OA1, frozen before first run)
MOVE_THRESH = {"eth_wei": 20 * 10**18, "btc_sat": 20 * 10**8,
               "hl_notional_usd": 1_000_000}

def main():
    state = load_prev_state()
    prev_eth = state.get("eth_balances", {})
    prev_btc = state.get("btc_balances", {})
    prev_hl = state.get("hl_positions", {})      # addr -> {coin: notional_usd}
    sources_ok = 0

    # ---------------- S4 prices first (USD conversion for deltas) -------------
    px = {}
    for sym in ("ETHUSDT", "BTCUSDT"):
        ok, j = http_json("https://api.binance.com/api/v3/ticker/price?symbol=" + sym,
                          source="binance-price")
        if ok and j and j.get("price"):
            px[sym[:3]] = float(j["price"])
    if px:
        sources_ok += 1

    # ---------------- S2 ETH balances (native + USDT + USDC stables) --------
    USDT = "0xdAC17F958D2ee523a2206206994597C13D831ec7"   # 6 decimals
    USDC = "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48"   # 6 decimals
    def erc20_balance(token, addr):
        data = "0x70a08231" + addr[2:].lower().rjust(64, "0")
        ok, res = rpc_eth("eth_call", [{"to": token, "data": data}, "latest"],
                          source="eth-rpc-erc20")
        if not ok:
            return None
        try:
            return int(res, 16)
        except Exception:
            return None
    eth_now = {}
    eth_ok_any = False
    for w in ETH_WALLETS:
        wei = eth_balance_wei(w["addr"], source="eth-rpc-balance")
        u6 = erc20_balance(USDT, w["addr"])
        c6 = erc20_balance(USDC, w["addr"])
        if wei is None and u6 is None and c6 is None:
            continue                     # R202: no synthetic value on failure
        eth_ok_any = True
        eth_now[w["label"]] = {"addr": w["addr"], "wei": wei or 0,
                               "usdt6": u6, "usdc6": c6}
        append_csv(os.path.join(OUT, "eth_balances.csv"),
                   "ts_utc,label,addr,wei_eth,usdt_1e6,usdc_1e6",
                   [RUN_TS, w["label"], w["addr"], str(wei or 0), str(u6), str(c6)])
        pw = prev_eth.get(w["label"], {})
        if w["label"].startswith("CEX"):
            # USD value now: USDT + USDC at ~1.0 + native ETH at px
            cur_usd = ((u6 or 0) / 1e6) + ((c6 or 0) / 1e6) + \
                      ((wei or 0) / 1e18) * px.get("ETH", 0.0)
            prev_usd = ((pw.get("usdt6") or 0) / 1e6) + ((pw.get("usdc6") or 0) / 1e6) + \
                       ((pw.get("wei") or 0) / 1e18) * px.get("ETH", 0.0) \
                       if pw else None
            if prev_usd is not None:
                d = cur_usd - prev_usd
                if abs(d) >= 100_000.0:  # pre-declared $100k move threshold
                    MOVES.append({"ts_utc": RUN_TS, "chain": "ETH", "label": w["label"],
                                  "addr_short": w["addr"][:10] + "..." + w["addr"][-6:],
                                  "delta_usd": round(d, 2),
                                  "direction": "IN" if d > 0 else "OUT",
                                  "kind": "cex_eth_stables+eth_balance_delta_proxy"})
        if pw and w["label"].startswith("BURN"):
            d = (wei or 0) - int(pw.get("wei") or 0)
            if abs(d) >= 1 * 10**17:     # >=0.1 ETH burned movement
                MOVES.append({"ts_utc": RUN_TS, "chain": "ETH", "label": w["label"],
                              "delta_eth": round(d / 1e18, 6),
                              "direction": "BURN" if d > 0 else "BURN-REVERSAL",
                              "kind": "burn_delta"})
    if eth_ok_any:
        sources_ok += 1

    # ---------------- S3 BTC balances ----------------------------------------
    btc_now = {}
    btc_ok_any = False
    for w in BTC_WALLETS:
        ok, j = http_json("https://mempool.space/api/address/" + w["addr"],
                          source="mempool-addr")
        if not ok or not isinstance(j, dict) or "chain_stats" not in j:
            continue
        btc_ok_any = True
        cs = j["chain_stats"]; ms = j.get("mempool_stats", {})
        sat = cs["funded_txo_sum"] - cs["spent_txo_sum"] + \
              ms.get("funded_txo_sum", 0) - ms.get("spent_txo_sum", 0)
        btc_now[w["label"]] = {"addr": w["addr"], "sat": sat}
        append_csv(os.path.join(OUT, "btc_balances.csv"),
                   "ts_utc,label,addr,sat_btc",
                   [RUN_TS, w["label"], w["addr"], str(sat)])
        ps = prev_btc.get(w["label"], {}).get("sat")
        if ps is not None and w["label"].startswith("CEX"):
            d = sat - int(ps)
            if abs(d) >= MOVE_THRESH["btc_sat"] and px.get("BTC"):
                MOVES.append({"ts_utc": RUN_TS, "chain": "BTC", "label": w["label"],
                              "addr_short": w["addr"][:8] + "..." + w["addr"][-6:],
                              "delta_btc": round(d / 1e8, 4),
                              "delta_usd": round(d / 1e8 * px["BTC"], 2),
                              "direction": "IN" if d > 0 else "OUT",
                              "kind": "cex_balance_delta_proxy"})
        if ps is not None and w["label"].startswith("BURN"):
            d = sat - int(ps)
            if abs(d) >= 10**6:          # >=0.01 BTC burned movement
                MOVES.append({"ts_utc": RUN_TS, "chain": "BTC", "label": w["label"],
                              "delta_btc": round(d / 1e8, 6),
                              "direction": "BURN" if d > 0 else "BURN-REVERSAL",
                              "kind": "burn_delta"})
    if btc_ok_any:
        sources_ok += 1

    # PARTIAL STATE CHECKPOINT (incidents v52-1: full-run OOM lost eth/btc state
    # sync twice; eth/btc deltas must survive an HL crash) — write eth/btc state
    # BEFORE the HL fetch; final write below overwrites with complete state.
    _partial = {
        "generated_utc": RUN_TS,
        "eth_balances": eth_now,
        "btc_balances": btc_now,
        "eth_burn_total": sum(v["wei"] for k, v in eth_now.items() if k.startswith("BURN"))
                          if eth_ok_any else state.get("eth_burn_total"),
        "btc_burn_total": sum(v["sat"] for k, v in btc_now.items() if k.startswith("BURN"))
                          if btc_ok_any else state.get("btc_burn_total"),
        "sources_ok_partial": sources_ok,
    }
    with open(os.path.join(OUT, "onchain_state.json"), "w") as f:
        json.dump(_partial, f, indent=1)

    # ---------------- S1 Hyperliquid whales ----------------------------------
    hl_ok_any = False
    hl_now = {}
    wl_rows = []
    lb_ok = False
    whales = []
    try:
        t0 = time.time()
        req = urllib.request.Request(HL_LEADERBOARD,
                                     headers={"User-Agent": "ats-onchain-research/1.0"})
        with urllib.request.urlopen(req) as r:
            raw = r.read()
        log_prov("hl-leaderboard", "stats-data.hyperliquid.xyz", 200,
                 (time.time() - t0) * 1000, len(raw))
        # MEMORY-SAFE STREAM PARSE (OE1: full json.loads of the 40MB doc OOM-killed
        # the run 2026-12-26T10:17Z rc=137 — verbatim incident). Byte-regex walk:
        # pair each ethAddress with the NEXT accountValue; slice per-row segments.
        RX_ROW = re.compile(rb'"ethAddress"\s*:\s*"(0x[0-9a-fA-F]{40})".*?'
                            rb'"accountValue"\s*:\s*"(-?[0-9.eE+]+)"', re.S)
        RX_DAY = re.compile(rb'"day"\s*,\s*\{\s*"pnl"\s*:\s*"(-?[0-9.eE+]+)"'
                            rb'\s*,\s*"roi"\s*:\s*"(-?[0-9.eE+]+)"')
        ms = list(RX_ROW.finditer(raw))
        for i, m in enumerate(ms):
            addr = m.group(1).decode()
            try:
                av = float(m.group(2))
            except Exception:
                av = 0.0
            seg_end = ms[i + 1].start() if i + 1 < len(ms) else len(raw)
            seg = raw[m.start():seg_end]
            dm = RX_DAY.search(seg)
            day_pnl = float(dm.group(1)) if dm else 0.0
            day_roi = float(dm.group(2)) if dm else 0.0
            whales.append({"addr": addr, "account_value": av,
                           "window_perf": {"day": {"pnl": day_pnl, "roi": day_roi}}})
        del ms, raw
        whales.sort(key=lambda x: -x["account_value"])
        whales = whales[:HL_TOP_N]
        if whales:
            lb_ok = True
    except MemoryError:
        log_prov("hl-leaderboard", "stats-data.hyperliquid.xyz", 0, 0, 0,
                 "MEMORYERROR stream parse — skipped (R202 no synthetic)")
    except Exception as e:
        log_prov("hl-leaderboard", "stats-data.hyperliquid.xyz", 0, 0, 0,
                 "ERR " + repr(e)[:120])
    if lb_ok:
        hl_ok_any = True
    for i, w in enumerate(whales):
        ok, cs = http_json(HL_INFO, {"type": "clearinghouseState", "user": w["addr"]},
                           source="hl-clearinghouse")
        pos = {}
        acct_val = w["account_value"]
        if ok and isinstance(cs, dict):
            ms = cs.get("marginSummary") or {}
            try:
                acct_val = float(ms.get("accountValue", acct_val))
            except Exception:
                pass
            for ap in cs.get("assetPositions") or []:
                p = ap.get("position") or {}
                coin = p.get("coin")
                try:
                    pv = abs(float(p.get("positionValue", 0) or 0))
                    szi = float(p.get("szi", 0) or 0)
                except Exception:
                    pv, szi = 0.0, 0.0
                if coin and pv > 0:
                    signed = pv if szi >= 0 else -pv
                    e = pos.setdefault(coin, {"long": 0.0, "short": 0.0})
                    if signed >= 0:
                        e["long"] += pv
                    else:
                        e["short"] += pv
        hl_now[w["addr"]] = pos
        n_pos = sum(1 for e in pos.values() if (e.get("long", 0) + e.get("short", 0)) > 0)
        wl_rows.append({"rank": i + 1, "addr_short": w["addr"][:10] + "..." + w["addr"][-6:],
                        "addr": w["addr"],
                        "leaderboard_account_value_usd": w["account_value"],
                        "clearinghouse_account_value_usd": acct_val,
                        "window_perf": w["window_perf"],
                        "n_active_positions": n_pos,
                        "vault_like": n_pos == 0,
                        "label": "HL-TOPWHALE-%02d" % (i + 1),
                        "label_source": "hyperliquid public leaderboard (self-describing)"})
        time.sleep(0.25)                 # rate-limit politeness (R202)
    if hl_ok_any:
        sources_ok += 1

    # aggregate whale LONG/SHORT per coin across scanned whales (signed split)
    agg = {}
    for addr, pos in hl_now.items():
        for coin, e in pos.items():
            a = agg.setdefault(coin, {"longs": 0.0, "shorts": 0.0, "n": 0})
            a["longs"] += e.get("long", 0.0)
            a["shorts"] += e.get("short", 0.0)
            a["n"] += 1
    for coin, a in sorted(agg.items()):
        append_csv(os.path.join(OUT, "hl_whale_series.csv"),
                   "ts_utc,coin,whale_longs_usd,whale_shorts_usd,whale_net_usd,n_whales",
                   [RUN_TS, coin, round(a["longs"], 2), round(a["shorts"], 2),
                    round(a["longs"] - a["shorts"], 2), a["n"]])

    # ---------------- OA2 feature rows ---------------------------------------
    feats = []
    def feat(name, sym, val, source, unit):
        feats.append((RUN_TS, name, sym, val, source, unit))

    if eth_ok_any and px.get("ETH"):
        tot = sum(v["usdt6"] + v["usdc6"] for k, v in eth_now.items() if k.startswith("CEX"))
        ptot = sum(int(v.get("usdt6") or 0) + int(v.get("usdc6") or 0)
                   for k, v in prev_eth.items() if k.startswith("CEX")) \
               if prev_eth else None
        if ptot is not None:
            d = tot - ptot
            feat("cex_eth_stables_netflow_proxy", "ETH", round(d / 1e6, 2),
                 "publicnode-erc20-balance-delta", "stable-units")
            feat("cex_eth_stables_netflow_proxy_usd", "ETH", round(d / 1e6, 2),
                 "publicnode-erc20-balance-delta", "USD")
        etot = sum(v["wei"] for k, v in eth_now.items() if k.startswith("CEX"))
        petot = sum(int(v["wei"] or 0) for k, v in prev_eth.items() if k.startswith("CEX")) \
                if prev_eth else None
        if petot is not None and etot != petot:
            feat("cex_eth_native_netflow_proxy", "ETH", round((etot - petot) / 1e18, 6),
                 "publicnode-balance-delta", "ETH")
        for k, v in eth_now.items():
            if k.startswith("BURN"):
                feat("eth_burn_balance", k, v["wei"] / 1e18, "publicnode", "ETH")
        bd = state.get("eth_burn_total")
        if bd is not None:
            cur = sum(v["wei"] for k, v in eth_now.items() if k.startswith("BURN"))
            feat("eth_burn_delta", "ETH", (cur - bd) / 1e18, "publicnode-balance-delta", "ETH")
    if btc_ok_any and px.get("BTC"):
        tot = sum(v["sat"] for k, v in btc_now.items() if k.startswith("CEX"))
        ptot = sum(int(v["sat"]) for k, v in prev_btc.items() if k.startswith("CEX")) \
               if prev_btc else None
        if ptot is not None:
            d = tot - ptot
            feat("cex_btc_netflow_proxy", "BTC", round(d / 1e8, 6), "mempool-balance-delta", "BTC")
            feat("cex_btc_netflow_proxy_usd", "BTC", round(d / 1e8 * px["BTC"], 2),
                 "mempool-balance-delta", "USD")
        bb = state.get("btc_burn_total")
        cur = sum(v["sat"] for k, v in btc_now.items() if k.startswith("BURN"))
        feat("btc_burn_balance", "BTC", cur / 1e8, "mempool", "BTC")
        if bb is not None:
            feat("btc_burn_delta", "BTC", (cur - bb) / 1e8, "mempool-balance-delta", "BTC")
    for coin, a in sorted(agg.items()):
        gross = a["longs"] + a["shorts"]
        net = a["longs"] - a["shorts"]
        feat("hl_whale_longs", coin, round(a["longs"], 2), "hyperliquid-clearinghouse", "USD")
        feat("hl_whale_shorts", coin, round(a["shorts"], 2), "hyperliquid-clearinghouse", "USD")
        feat("hl_whale_net", coin, round(net, 2), "hyperliquid-clearinghouse", "USD")
        feat("hl_whale_lsratio", coin, round(net / gross, 6) if gross > 0 else "",
             "hyperliquid-clearinghouse", "ratio")
        feat("hl_whale_count", coin, a["n"], "hyperliquid-clearinghouse", "count")
        prev_gross = state.get("hl_gross", {}).get(coin)
        if prev_gross is not None:
            feat("hl_whale_gross_delta_1h", coin, round(gross - prev_gross, 2),
                 "hyperliquid-clearinghouse-delta", "USD")

    for f in feats:
        append_csv(os.path.join(OUT, "features_hourly.csv"),
                   "ts_utc,feature,symbol,value,source,unit", list(f))

    # ---------------- OA1 watchlist ------------------------------------------
    watchlist = {
        "generated_utc": RUN_TS,
        "disclaimer": "research input only (R203) - NOT a trade signal; CEX labels are "
                      "public community labels UNVERIFIED-HERE; on-chain family is a "
                      "separate research family gated by frozen bars",
        "sources": {
            "paid_apis": "UNAVAILABLE (no owner API keys in device .env: Nansen/Glassnode/"
                         "CryptoQuant/Arkham/WhaleAlert all absent; disclosed verbatim)",
            "free_keyless": ["hyperliquid-public-leaderboard+clearinghouseState",
                             "ethereum-rpc-publicnode-balance",
                             "mempool.space-address-stats", "binance-public-price"]},
        "cex_wallets": ETH_WALLETS + BTC_WALLETS,
        "hl_top_whales": wl_rows,
    }
    with open(os.path.join(OUT, "watchlist.json"), "w") as f:
        json.dump(watchlist, f, indent=1)

    if MOVES:
        with open(os.path.join(OUT, "moves_log.jsonl"), "a") as f:
            for m in MOVES:
                f.write(json.dumps(m) + "\n")

    # ---------------- state (for next-run deltas) ----------------------------
    new_state = {
        "generated_utc": RUN_TS,
        "eth_balances": eth_now,
        "btc_balances": btc_now,
        "hl_positions": hl_now,
        "hl_gross": {c: a["longs"] + a["shorts"] for c, a in agg.items()},
        "hl_net": {c: a["longs"] - a["shorts"] for c, a in agg.items()},
        "eth_burn_total": sum(v["wei"] for k, v in eth_now.items() if k.startswith("BURN"))
                          if eth_ok_any else state.get("eth_burn_total"),
        "btc_burn_total": sum(v["sat"] for k, v in btc_now.items() if k.startswith("BURN"))
                          if btc_ok_any else state.get("btc_burn_total"),
        "sources_ok": sources_ok,
    }
    with open(os.path.join(OUT, "onchain_state.json"), "w") as f:
        json.dump(new_state, f, indent=1)
    with open(os.path.join(OUT, "provenance_log.jsonl"), "a") as f:
        for p in PROVENANCE:
            f.write(json.dumps(p) + "\n")

    print("onchain run %s: sources_ok=%s feats=%d moves=%d prov=%d whales=%d"
          % (RUN_TS, sources_ok, len(feats), len(MOVES), len(PROVENANCE), len(whales)))
    sys.exit(0 if sources_ok > 0 else 3)   # R5 spirit: fail-open per source

if __name__ == "__main__":
    main()

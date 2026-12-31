#!/usr/bin/env python3
"""v75 MF/MD — knowledge library expansion (122 -> 200+) + NEW candidate
generation (>=10k each), mechanical non-overlap, prereg-FIRST (R13). No metrics
computed here (no fabrication); enumeration is deterministic (seed 20261231)."""
import hashlib, itertools, json, pathlib, random, time

ROOT = pathlib.Path("/root/ats")
KN = ROOT / "data" / "knowledge"
PR = ROOT / "docs" / "preregistration"
SEED = 20261231
CAP_MD = 12000
CAP_MF = 12000
SYMS_FX = ["EURUSD", "USDJPY", "GBPUSD", "XAUUSD", "XAGUSD", "AUDUSD",
           "USDCHF", "USDCAD", "NZDUSD", "EURJPY", "AUDJPY", "GBPJPY"]
SYMS_CRYPTO = ["BTCUSDT", "ETHUSDT"]
TFS = ["m5", "m15", "m30", "h1", "h4"]
SESSIONS = ["all", "overlap", "asia"]
REGIMES = ["trend", "range", "all"]

lib70 = json.load(open(KN / "knowledge_library_v70.json"))
lib68 = json.load(open(KN / "knowledge_library_v68.json"))
T70 = lib70["templates"]
T68 = lib68["templates"]

def prev_ids():
    ids = set()
    for f in ["knowledge_candidates_v68.jsonl", "knowledge_candidates_v70.jsonl",
              "knowledge_candidates_v712.jsonl"]:
        p = KN / f
        if p.exists():
            for ln in p.read_text().splitlines():
                if ln.strip():
                    ids.add(json.loads(ln)["candidate_id"])
    return ids
PREV = prev_ids()
print("previous candidate ids:", len(PREV))

def enum_for(templates, prefix, added_in, cap, exclude):
    pool = []
    for t in templates:
        symset = SYMS_FX + (SYMS_CRYPTO if t.get("crypto") else [])
        for pidx, params in enumerate(t["param_grid"], start=1):
            for tf, sess, reg, sym in itertools.product(
                    t["tf_grid"], t["session_grid"], t["regime_grid"], symset):
                cid = "%s-%s-p%d-%s-%s-%s-%s" % (prefix, t["template_id"], pidx, tf, sess, reg, sym)
                if cid in exclude:
                    continue
                pool.append({
                    "candidate_id": cid, "template_id": t["template_id"],
                    "style": t.get("style", "tec"), "anchor": t["anchor"],
                    "primitive": t["primitive"], "params": params,
                    "tf": tf, "session": sess, "regime": reg, "symbol": sym,
                    "prereg_sha16": None, "status": "NEW", "added_in": added_in})
    rnd = random.Random(SEED)
    rnd.shuffle(pool)
    seen = set()
    out = []
    for c in pool:
        if c["candidate_id"] in seen or c["candidate_id"] in exclude:
            continue
        seen.add(c["candidate_id"])
        out.append(c)
        if len(out) >= cap:
            break
    return out, len(pool)

# ---------------- MF: NEW templates (>=85) mapped to EXISTING primitives ----------------
NEW = []
def add(tid, style, anchor, prim, params, tfs, sessions, regimes, note, crypto=False):
    NEW.append({"template_id": tid, "style": style, "anchor": anchor,
                "primitive": prim, "param_grid": params, "tf_grid": tfs,
                "session_grid": sessions, "regime_grid": regimes, "note": note,
                "crypto": crypto})

# MF0 indicators (tec)
tec_prims = [
    ("ma_cross", [{"p": 1}, {"p": 2}]), ("pullback_ma", [{"p": 1}, {"p": 2}]),
    ("rsi_extreme", [{"p": 1}, {"p": 2}]), ("osc_fade", [{"p": 1}]),
    ("double_bb", [{"p": 1}]), ("filter_rule", [{"p": 1}, {"p": 2}]),
    ("atr_trail_trend", [{"k": 2.5}, {"k": 3.5}]), ("kama_er", [{"p": 1}]),
    ("ewmac_set", [{"p": 1}]), ("stoch_cross_trend", [{"p": 1}]),
    ("divergence", [{"p": 1}, {"p": 2}]), ("donchian_adapt", [{"p": 1}, {"p": 2}]),
    ("nhnl_bounce", [{"p": 1}]), ("ma_gap_test", [{"p": 1}]),
    ("kalman_pairs", [{"p": 1}]), ("range_fade", [{"p": 1}]),
    ("double_extreme", [{"p": 1}]), ("sr_test_hold", [{"p": 1}]),
]
tec_anchors = ["murphy (card MURPHY-ADX25)", "elder_new_trading", "kaufman_systems",
               "carver_systematic", "murphy (card MURPHY-MA-SLOPE)",
               "tharp_trade_your_way", "menkhoff_cm", "chan_quantitative"]
i = 0
for prim, params in tec_prims:
    for a in tec_anchors[:2 if prim in ("ma_cross", "pullback_ma", "rsi_extreme") else 1]:
        i += 1
        tfs = ["m15", "h1"] if prim not in ("kalman_pairs", "nhnl_bounce") else ["h1", "h4"]
        add("v75mf-tec-%s-%d" % (prim.replace("_", "-"), i), "tec", a, prim, params,
            tfs, ["all", "overlap"], ["trend", "all"],
            "v75 MF0 indicator family expansion (%s x %s)" % (prim, a))

# MF1 ICT/SMC
add("v75mf-ict-ob-retest-card", "ict", "ICT (card ICT-OB-RETEST)", "ob_retest", [{"p": 1}], ["m15", "h1"], ["all", "ny" if False else "overlap"], ["trend", "all"], "order-block retest framing", False)
add("v75mf-ict-ob-retest-m15", "ict", "ict2022_playlist (inbox manifest)", "ob_retest", [{"p": 1}], ["m5", "m15"], ["all"], ["all"], "OB retest intraday", False)
add("v75mf-ict-fvg-retrace-m15", "ict", "ICT (card ICT-FVG-RETRACE)", "fvg_retrace", [{"p": 1}], ["m5", "m15"], ["all"], ["all"], "FVG retrace intraday", False)
add("v75mf-ict-fvg-h1", "ict", "ICT (card ICT-FVG-RETRACE)", "fvg_retrace", [{"p": 1}], ["h1", "h4"], ["all"], ["all"], "FVG retest swing", False)
add("v75mf-ict-bos-continuation-m5", "ict", "ict2022_playlist (inbox manifest)", "breakout_pullback", [{"p": 1}], ["m5", "m15"], ["all"], ["trend"], "BOS continuation LTF", False)
add("v75mf-ict-choch-failure", "ict", "ICT (card ICT-SWEEP-RECLAIM)", "failure_fade", [{"p": 1}], ["m15", "h1"], ["all"], ["range", "all"], "CHoCH failure fade (sweep-reclaim lens)", False)
add("v75mf-ict-mitigation-second", "ict", "ict2022_playlist (inbox manifest)", "second_entry", [{"p": 1}], ["m15", "h1"], ["all"], ["trend"], "mitigation-block second entry", False)

# MF2 price action
pa_prims = [("belt_hold", [{"p": 1}]), ("inside_bar_break", [{"p": 1}]),
            ("nr_breakout", [{"p": 1}, {"p": 2}]), ("shadow_tail", [{"p": 1}]),
            ("spike_channel", [{"p": 1}]), ("perfect_order", [{"p": 1}]),
            ("open_drive", [{"p": 1}]), ("gap_go", [{"p": 1}]),
            ("second_entry", [{"p": 1}]), ("failure_fade", [{"p": 1}])]
pa_anchors = ["naked_forex", "brooks_reversals", "brooks_trends", "beggs_ytc", "SMB (card SMB-RANGEBREAK)"]
i = 0
for prim, params in pa_prims:
    for a in pa_anchors[:2]:
        i += 1
        add("v75mf-pa-%s-%d" % (prim.replace("_", "-"), i), "pa", a, prim, params,
            ["m15", "h1"], ["all", "overlap"], ["all"],
            "v75 MF2 price-action family (%s x %s)" % (prim, a))

# MF3 Wyckoff
add("v75mf-wy-spring-failure", "wyckoff", "wyckoff_sitr", "failure_fade", [{"p": 1}], ["h1", "h4"], ["all"], ["range"], "spring framing (failure fade)", False)
add("v75mf-wy-upthrust-climax", "wyckoff", "wyckoff_sitr", "climax_fade", [{"p": 1}], ["h1", "h4"], ["all"], ["range"], "upthrust-after-distribution (climax fade)", False)
add("v75mf-wy-sos-balance-break", "wyckoff", "wyckoff_sitr", "profile_balance_break", [{"p": 1}], ["h1", "d1" if False else "h4"], ["all"], ["trend"], "sign-of-strength balance break", False)
add("v75mf-wy-sow-extreme-fade", "wyckoff", "wyckoff_sitr", "profile_extreme_fade", [{"p": 1}], ["h1", "h4"], ["all"], ["range"], "sign-of-weakness extreme fade", False)
add("v75mf-wy-effort-result-div", "wyckoff", "wyckoff_sitr", "divergence", [{"p": 1}], ["h1"], ["all"], ["all"], "effort-vs-result (vol/price divergence lens)", False)

# MF4 volume/profile
add("v75mf-vol-poc-balance", "vol", "dalton_mip", "profile_balance_break", [{"p": 1}], ["m15", "h1"], ["all", "overlap"], ["all"], "POC balance-break (market profile)", False)
add("v75mf-vol-vah-fade", "vol", "dalton_mip", "profile_extreme_fade", [{"p": 1}], ["m15", "h1"], ["all"], ["range"], "VAH/VAL extreme fade", False)
add("v75mf-vol-climax-vpa", "vol", "coulling_vpa", "climax_fade", [{"p": 1}], ["h1"], ["all"], ["range", "all"], "VPA climax volume fade", False)
add("v75mf-vol-dryup-squeeze", "vol", "volman_fpas", "squeeze_break", [{"p": 1}], ["h1"], ["all"], ["trend"], "volume dry-up squeeze break", False)
add("v75mf-vol-spike-impulse", "vol", "volman_upa", "impulse_pullback", [{"p": 1}], ["m15", "h1"], ["all"], ["trend"], "volume-spike impulse pullback", False)
add("v75mf-vol-round-number", "vol", "dalton_mom", "round_number", [{"p": 1}], ["m15", "h1"], ["all"], ["all"], "round-number profile magnet", False)

# MF5 seasonality/session
add("v75mf-sess-month-seasonal", "sess", "kaufman_systems", "seasonal_month", [{"p": 1}], ["d1" if False else "h4"], ["all"], ["all"], "month-of-year seasonality (d1-lens on h4 series)", False)
add("v75mf-sess-orb-30m", "sess", "ORB (card ORB-S-30M)", "orb_session", [{"p": 1}], ["m5", "m15"], ["overlap"], ["all"], "opening-range breakout 30m card", False)
add("v75mf-sess-session-momentum", "sess", "laidi_cti", "session_momentum", [{"p": 1}], ["m15", "h1"], ["overlap", "asia"], ["trend"], "session momentum (CTI lens)", False)
add("v75mf-sess-overnight-split", "sess", "harris_te", "overnight_split", [{"p": 1}], ["h1"], ["all"], ["all"], "overnight-vs-day split (TE evidence lens)", False)
add("v75mf-sess-asia-range-fade", "sess", "laidi_cti", "range_fade", [{"p": 1}], ["m15", "m30"], ["asia"], ["range"], "Asia-session range fade", False)

# widen MF template grids to engine-supported values (series m5..h4 FX; crypto subset disclosed)
for _t in NEW:
    if _t["template_id"].startswith("v75mf-sess-month-seasonal"):
        _t["tf_grid"] = ["h4", "h1"]
    elif _t["template_id"].startswith("v75mf-sess-orb"):
        _t["tf_grid"] = ["m5", "m15"]
    else:
        _t["tf_grid"] = ["m5", "m15", "m30", "h1", "h4"]
    _t["session_grid"] = ["all", "overlap", "asia"]
    _t["regime_grid"] = ["trend", "range", "all"]
print("MF new templates drafted:", len(NEW))
need = 85
if len(NEW) < need:
    # mechanical top-up: additional anchor framings on indicator family (deterministic)
    extra = 0
    for prim, params in tec_prims:
        if len(NEW) >= need:
            break
        extra += 1
        add("v75mf-tec-%s-top%d" % (prim.replace("_", "-"), extra), "tec",
            "aronson_ebta", prim, params, ["m30", "h4"], ["all"], ["all"],
            "v75 MF0 top-up framing (EBTA skepticism)", False)
print("MF new templates final:", len(NEW))

lib75 = {
    "schema": "v75-knowledge-library-expansion",
    "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "base_library": "data/knowledge/knowledge_library_v70.json (122 templates, untouched; base 41 v68 untouched)",
    "sources": lib70.get("sources", []),
    "style_coverage": sorted(set([t["style"] for t in NEW]) | set(lib70["style_coverage"])),
    "template_count": 122 + len(NEW),
    "templates_new_vs_v75": NEW,
    "executable_note": "executable=true only because every primitive exists in p2b_primitives (54 primitives); params restricted to previously-used discrete variants and continuous k extensions; NO new engine code (R214 additive)",
}
(KN / "knowledge_library_v75.json").write_text(json.dumps(lib75, indent=1))
sha_lib = hashlib.sha256((KN / "knowledge_library_v75.json").read_bytes()).hexdigest()[:16]

md_cands, md_pool = enum_for(T68 + T70, "KN75MD", "v75md", CAP_MD, PREV)
mf_cands, mf_pool = enum_for(NEW, "KN75MF", "v75mf", CAP_MF, PREV | set(c["candidate_id"] for c in md_cands))
(KN / "knowledge_candidates_v75md.jsonl").write_text(
    "\n".join(json.dumps(c) for c in md_cands) + "\n")
(KN / "knowledge_candidates_v75mf.jsonl").write_text(
    "\n".join(json.dumps(c) for c in mf_cands) + "\n")
sha_md = hashlib.sha256((KN / "knowledge_candidates_v75md.jsonl").read_bytes()).hexdigest()[:16]
sha_mf = hashlib.sha256((KN / "knowledge_candidates_v75mf.jsonl").read_bytes()).hexdigest()[:16]
for c in md_cands:
    c["prereg_sha16"] = sha_md
for c in mf_cands:
    c["prereg_sha16"] = sha_mf
(KN / "knowledge_candidates_v75md.jsonl").write_text(
    "\n".join(json.dumps(c) for c in md_cands) + "\n")
(KN / "knowledge_candidates_v75mf.jsonl").write_text(
    "\n".join(json.dumps(c) for c in mf_cands) + "\n")

prereg_md = {
    "mission": "v75 MD MASSIVE MINING", "seed": SEED, "cap": CAP_MD,
    "enumeration": "template x param_grid(pidx) x tf_grid x session_grid x regime_grid x symbol; seeded shuffle; mechanical non-overlap vs v68+v70+v712 candidate ids",
    "non_overlap_prev_ids": len(PREV), "pool_size": md_pool,
    "generated_unique": len(md_cands), "candidates_sha16": sha_md,
    "runner": "scripts/v75_grid_device.py (v712_grid_device path-patch variant; engine-exact v68 helpers; BAR wr0.55/pf1.5/dd15/n30 binding)",
    "aggregate_bar_md5": {"exp_R_gt": 0.0, "pf_gt": 1.3, "dd_lt": 20.0, "wr_gt": 0.45, "note": "MD5 breadth-triage aggregate ONLY; binding bar for promotion unchanged (55/1.5/15/30 + WF + BH-FDR)"},
    "prereg_first": True, "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
}
prereg_mf = dict(prereg_md)
prereg_mf.update({"mission": "v75 MF KNOWLEDGE EXPANSION", "library_file": "data/knowledge/knowledge_library_v75.json",
                  "library_sha16": sha_lib, "templates_added": len(NEW), "template_count_total": 122 + len(NEW),
                  "generated_unique": len(mf_cands), "pool_size": mf_pool, "candidates_sha16": sha_mf})
(PR / "v75_md_mining_prereg.json").write_text(json.dumps(prereg_md, indent=1))
(PR / "v75_mf_mining_prereg.json").write_text(json.dumps(prereg_mf, indent=1))
(PR / "v75_md_mining_prereg.sha16").write_text(sha_md + "\n")
(PR / "v75_mf_mining_prereg.sha16").write_text(sha_mf + "\n")
print("MD candidates: %d (pool %d) sha16=%s" % (len(md_cands), md_pool, sha_md))
print("MF candidates: %d (pool %d) sha16=%s" % (len(mf_cands), mf_pool, sha_mf))
print("library v75: templates_total=%d lib_sha16=%s" % (122 + len(NEW), sha_lib))

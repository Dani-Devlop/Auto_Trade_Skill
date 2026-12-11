#!/usr/bin/env python3
"""v10 (PHASE 2E-GENERATIVE) G2 — GENERATIVE HYPOTHESIS REGISTRY.

Builds registry_v10.json: >=10,000 executable entry scenarios as a
deterministic, disclosed composition of

  FAMILIES  = primitive (55, parent-cited from B1 registry) x param sets
              (B1-derived, deduped, capped 2 per primitive) x exit family
              (class-appropriate: R-targets / ATR-trail / chandelier-lite /
              BE@1R+time-stop / partial-TP ladder / measured-move) x
              direction (long/short) x HTF-bias variant (trend class only)
  NICHES    = symbol x TF x session window x regime filter
  SCENARIOS = family x niche, eligibility-gated, then stratified deterministic
              sampling: per family, niches shuffled by seeded hash, first
              K = max(rate*eligible, MIN_PER_FAMILY) kept (K <= eligible).
  + intel-gate variants (FGATE crypto h1/h4 on measured funding;
    CGATE FX h1/h4 on COT weekly) — derived scenarios, post-filter at replay.

Dedupe: dedupe_key = primitive+params+exit+dir+bias+symbol+tf+session+regime
(+gate). Verified unique over the whole registry (SITR/TY-04 lesson).
Parent cites: every scenario carries the B1 parent anchor + source_cite;
origin label agent_derived_v10 for the new combinations.
Trial count N disclosed for DSR/PBO/MinBTL/BH-FDR.
"""
from __future__ import annotations

import json
import pathlib
import zlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "scenarios" / "registry_v10.json"

MIN_PER_FAMILY = 25
RATE_BP = 190          # fallback sampling rate (bp) if family eligible < target

MEANREV = {"second_entry", "pullback_ma", "impulse_pullback", "wedge_reversal",
           "climax_fade", "range_fade", "failure_fade", "sweep_reclaim",
           "double_extreme", "double_bb", "osc_fade", "rsi_extreme", "zscore_mr",
           "vpa_no_supply", "sr_test_hold", "shadow_tail", "belt_hold",
           "nhnl_bounce", "value_zone", "profile_extreme_fade", "round_number_fade",
           "round_number", "divergence", "stoch_cross_trend", "fvg_retrace",
           "ob_retest", "breakout_pullback", "kalman_pairs"}
SESSION_P = {"orb_session", "session_momentum", "overnight_split"}
DAILY_P = {"tsmom_daily", "seasonal_month"}
BREAKOUT_P = {"breakout_donchian", "squeeze_break", "inside_bar_break",
              "nr_breakout", "gap_go", "profile_balance_break", "vol_breakout_lowvol"}

EXITS = {"meanrev": ["R2", "be1r_t"], "session": ["R2", "partial"],
         "daily": ["R4", "atr_trail"], "breakout": ["R3", "mm"],
         "trend": ["R3", "atr_trail"]}

FX_TFS = ["m15", "m30", "h1", "h4"]
CRYPTO_TFS = ["m15", "h1", "h4"]
SESSIONS = ["all", "london", "ny", "overlap", "kill_london", "kill_ny", "asia"]
REGIMES = ["all", "trend", "range"]


def klass_of(primitive: str) -> str:
    if primitive in MEANREV:
        return "meanrev"
    if primitive in SESSION_P:
        return "session"
    if primitive in DAILY_P:
        return "daily"
    if primitive in BREAKOUT_P:
        return "breakout"
    return "trend"


def shard(s: str) -> int:
    return int(zlib.crc32(s.encode()) % 10_000)


def main() -> int:
    b1 = json.loads((ROOT / "data" / "scenarios" / "registry.json").read_text())
    costs = json.loads((ROOT / "data" / "universe" / "cost_model_v10.json").read_text())
    hd_manifest = json.loads(
        (ROOT / "data" / "universe" / "histdata" / "manifest_histdata.json").read_text())

    # symbols actually on disk (FX from histdata manifest, crypto from binance manifest)
    fx_syms = sorted({k.rsplit("_m1_", 1)[0] for k in hd_manifest.get("files", {})})
    bn = json.loads(
        (ROOT / "data" / "universe" / "binance_vision" / "manifest_binance_v10.json").read_text())
    crypto_syms = sorted(bn.get("symbols", {}).keys())
    print("symbols: %d FX/CFD (histdata) + %d crypto (binance vision)"
          % (len(fx_syms), len(crypto_syms)))

    # families from B1 parents
    by_prim: dict[str, list[dict]] = {}
    for s in b1:
        if not s.get("exec"):
            continue
        by_prim.setdefault(s["primitive"], []).append(s)

    families = []
    for primitive in sorted(by_prim):
        parents = by_prim[primitive]
        seen_params, psets = set(), []
        for p in parents:
            pj = json.dumps(p.get("params", {}), sort_keys=True)
            if pj not in seen_params:
                seen_params.add(pj)
                psets.append(p)
            if len(psets) >= 2:
                break
        kl = klass_of(primitive)
        for pi, parent in enumerate(psets):
            exits = EXITS[kl]
            for exit_name in exits:
                for direction in ("long", "short"):
                    bias_variants = ["any", "d1"] if (kl == "trend" and exit_name == exits[0]) else ["any"]
                    for bias in bias_variants:
                        fam_id = "%s__p%d__%s__%s%s" % (
                            primitive, pi, exit_name, direction,
                            "" if bias == "any" else "__D1BIAS")
                        families.append({
                            "family_id": fam_id, "primitive": primitive,
                            "params": parent.get("params", {}),
                            "exit_family": exit_name, "dir": direction, "bias": bias,
                            "klass": kl,
                            "parent_cite": {
                                "b1_id": parent["id"], "anchor": parent.get("anchor"),
                                "book": parent.get("book"),
                                "source_cite": parent.get("source_cite")},
                        })

    # niches
    niches = []
    for sym in fx_syms:
        cls = "crypto" if False else "fx"
        for tf in FX_TFS:
            for sess in SESSIONS:
                for reg in REGIMES:
                    niches.append({"symbol": sym, "asset_class": "fx", "tf": tf,
                                   "session": sess, "regime": reg})
    for sym in crypto_syms:
        for tf in CRYPTO_TFS:
            for sess in SESSIONS:
                for reg in REGIMES:
                    niches.append({"symbol": sym, "asset_class": "crypto", "tf": tf,
                                   "session": sess, "regime": reg})
    # d1 niches for daily primitives (FX + crypto)
    for sym in fx_syms:
        niches.append({"symbol": sym, "asset_class": "fx", "tf": "d1",
                       "session": "all", "regime": "all"})
        for reg in REGIMES[1:]:
            niches.append({"symbol": sym, "asset_class": "fx", "tf": "d1",
                           "session": "all", "regime": reg})
    for sym in crypto_syms:
        for reg in REGIMES:
            niches.append({"symbol": sym, "asset_class": "crypto", "tf": "d1",
                           "session": "all", "regime": reg})
    niche_keys = {"%s@%s|%s|%s" % (n["symbol"], n["tf"], n["session"], n["regime"])
                  for n in niches}
    niche_by_key = {"%s@%s|%s|%s" % (n["symbol"], n["tf"], n["session"], n["regime"]): n
                    for n in niches}

    def eligible(fam: dict, n: dict) -> bool:
        kl, tf, sess = fam["klass"], n["tf"], n["session"]
        if kl == "daily":
            return tf == "d1" and sess == "all"
        if kl == "session" and sess != "all":
            return False
        if kl == "session" and tf == "d1":
            return False
        if tf == "d1":
            return False
        if n["asset_class"] == "crypto" and kl == "session" and tf == "m15":
            return False   # session prims need intraday FX hours or >=h1 crypto
        return True

    scenarios = []
    for fi, fam in enumerate(families):
        elig = []
        for nk in sorted(niche_keys):
            n = niche_by_key[nk]
            if eligible(fam, n):
                elig.append(nk)
        k_target = max(int(len(elig) * RATE_BP / 10_000), MIN_PER_FAMILY)
        k = min(k_target, len(elig))
        # deterministic shuffle by family hash
        order = sorted(elig, key=lambda x: shard(fam["family_id"] + "|" + x))
        picked = order[:k]
        for nk in picked:
            n = niche_by_key[nk]
            scenarios.append((fam, n, "none"))
            # intel-gate variant: tf h1/h4 only (holding >= gate cadence)
            if n["tf"] in ("h1", "h4"):
                gate = "FGATE" if n["asset_class"] == "crypto" else "CGATE"
                scenarios.append((fam, n, gate))

    entries, seen = [], set()
    for fam, n, gate in scenarios:
        dk = "%s|%s@%s|%s|%s|%s" % (fam["family_id"], n["symbol"], n["tf"],
                                    n["session"], n["regime"], gate)
        if dk in seen:
            continue
        seen.add(dk)
        entries.append({
            "id": "V10-%06d" % len(entries),
            "dedupe_key": dk,
            "family_id": fam["family_id"],
            "primitive": fam["primitive"],
            "params": fam["params"],
            "exit_family": fam["exit_family"],
            "dir": fam["dir"], "bias": fam["bias"], "klass": fam["klass"],
            "symbol": n["symbol"], "asset_class": n["asset_class"],
            "tf": n["tf"], "session": n["session"], "regime": n["regime"],
            "intel_gate": gate,
            "origin": "agent_derived_v10",
            "parent_cite": fam["parent_cite"],
        })

    # dedupe verification over the whole registry
    assert len(entries) == len(seen), "dedupe_key collision"
    prim_list = sorted({e["primitive"] for e in entries})
    header = {
        "version": "v10",
        "generated_from": "B1 registry (451 scenarios / 211 executable, 42 anchors) "
                          "+ cost_model_v10.json + data manifests on disk",
        "composition": {
            "families": len(families),
            "niches_total": len(niches),
            "sampling_policy": "per family: eligible niches sorted by seeded crc32 "
                               "hash, first K=min(max(rate*eligible, %d), eligible) "
                               "kept; RATE_BP=%d; intel-gate variants appended for "
                               "h1/h4 niches (FGATE=crypto funding p90-contra, "
                               "CGATE=FX COT TFF z-align)" % (MIN_PER_FAMILY, RATE_BP),
            "sessions": SESSIONS, "regimes": REGIMES,
            "exit_families": sorted({f["exit_family"] for f in families}),
            "exit_semantics": {
                "R2/R3/R4": "fixed R target, SL original, 400-bar safety cap",
                "atr_trail": "2xATR(14) trail from extreme, no TP, 400-bar cap",
                "be1r_t": "stop to breakeven at +1R, 24-bar time stop",
                "partial": "50% off at +1R, 50% at +3R, SL exits both",
                "mm": "measured-move target = 20-bar range height projected, SL original",
            },
            "primitives": len(prim_list),
        },
        "counts": {
            "scenarios_total": len(entries),
            "scenarios_base": sum(1 for e in entries if e["intel_gate"] == "none"),
            "scenarios_gate_variants": sum(1 for e in entries if e["intel_gate"] != "none"),
            "trial_count_for_dsr": sum(1 for e in entries if e["intel_gate"] == "none"),
            "trial_count_note": "gate variants are post-filters of base replays "
                                "(zero additional replay trades generated); N for "
                                "DSR/PBO/MinBTL/BH-FDR = base scenario count",
        },
        "primitives_used": prim_list,
        "symbols": {"fx": fx_syms, "crypto": crypto_syms},
        "parent_cite_contract": "every scenario parent_cite -> B1 anchor + "
                                "source_cite in Learned4BookBeforeBackTest.md; "
                                "origin=agent_derived_v10 for new combinations",
        "windows": {"fx": "histdata 2024-01-01..2025-12-31 (bid-only M1 derived)",
                    "crypto": "binance vision 2024-12-01..2026-11-30 (15m base derived)"},
        "is_oos_split": "IS = first 75% of symbol span; OOS = last 25% "
                        "(FX OOS=2025-07..12; crypto OOS=2026-06..11); stage-0/1 "
                        "selection uses IS only; stage-2 confirms on OOS",
    }
    reg = {"header": header, "scenarios": entries}
    OUT.write_text(json.dumps(reg, separators=(",", ":"), sort_keys=False))
    print("registry_v10.json: %d scenarios (%d base + %d gate variants), "
          "%d families, %d primitives" % (
              len(entries), header["counts"]["scenarios_base"],
              header["counts"]["scenarios_gate_variants"], len(families), len(prim_list)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

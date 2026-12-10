#!/usr/bin/env python3
"""PHASE 2B / B1 — SCENARIO REGISTRY.

Converts ALL playbook candidates enumerated in Learned4BookBeforeBackTest.md
(398 across 42 books) into scenario specs:
  - executable scenarios: entry trigger / invalidation / stop / targets /
    layer plan / sizing rule / session window / gate requirements / cites
  - non-executable candidates: disclosed conversion route
    (battery_gate | policy:<module> | data:<reason>) — never silently dropped
PLUS agent_derived hypotheses (agent's own doctrine combos), tested identically.
Output: data/scenarios/registry.json + registry_summary.json.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
LEDGER = ROOT / "Learned4BookBeforeBackTest.md"
OUTDIR = ROOT / "data" / "scenarios"
REGISTRY_OLD = ROOT / "learning" / "rules_registry.json"

# --------------------------------------------------------------------------
# 1. parse ledger candidate lines
# --------------------------------------------------------------------------
def parse_ledger() -> list[dict]:
    text = LEDGER.read_text()
    # canonical ledger ends at the COMPLETE banner; everything after
    # (verification records + duplicate-run archive listings) must NOT be parsed
    cut = text.find("# Learned4BookBeforeBackTest.md COMPLETE")
    if cut > 0:
        text = text[:cut]
    books = {}          # slug -> dict
    cur = None
    for line in text.splitlines():
        m = re.match(r"^## Book (\d+) [-\u2014] ([a-z0-9_]+):", line)
        if m:
            cur = m.group(2)
            books[cur] = {"anchor": int(m.group(1))}
            continue
        m = re.match(r"^- playbook candidates \((\d+),[^)]*\): (.*)$", line)
        if m and cur:
            books[cur]["count"] = int(m.group(1))
            books[cur]["raw"] = m.group(2).strip()
            books[cur]["ledger_line"] = line.strip()[:220]
    out = []
    for slug, b in books.items():
        out.append({"book": slug, "anchor": b.get("anchor"), **b})
    return out


def split_ids(raw: str) -> list[str]:
    """Expand the candidate list; handles 'A, B C D' and 'ZN-1..14 (names...)'
    ranges where the parenthetical enumerates the names."""
    rng = re.match(r"^([A-Za-z0-9]+?)-(\d+)\.\.(\d+)\s*(\((.*)\))?$", raw)
    if rng:
        pfx, a, b = rng.group(1), int(rng.group(2)), int(rng.group(3))
        names = []
        if rng.group(5):
            for part in rng.group(5).split(","):
                part = part.strip()
                if re.match(r"^[A-Za-z]", part):
                    names.append(part)
        out = []
        for i in range(a, b + 1):
            nm = names[i - a] if i - a < len(names) else ""
            out.append("%s-%02d%s" % (pfx, i, ("|" + nm) if nm else ""))
        return out
    # drop trailing parenthetical note
    raw2 = re.sub(r"\s*\([^)]*\)\s*$", "", raw)
    # comma-separated OR space-separated; normalize
    if "," in raw2:
        parts = [p.strip() for p in raw2.split(",")]
    else:
        parts = raw2.split()
    return [p for p in parts if p and re.match(r"^[A-Za-z]", p)]


# --------------------------------------------------------------------------
# 2. classification tables (authored by the agent from learned doctrine)
# --------------------------------------------------------------------------
# primitive -> default spec (engine implements each primitive identically for
# every scenario mapped to it; params may be overridden per scenario)
P = {
 "second_entry": dict(trend_ema=20, attempts=2, stop="signal_bar_extreme", tp_r=2.0,
                      invalidation="trend EMA flip or stop", layers=1),
 "pullback_ma": dict(trend_ema=20, pullback_atr=1.0, stop="signal_bar_extreme", tp_r=2.0, layers=1),
 "ma_gap_test": dict(trend_ema=20, gap_atr=0.5, stop="ma_touch_bar_low", tp_r=2.0, layers=1),
 "breakout_pullback": dict(n_break=20, retest_bars=12, stop="level", tp_r=2.0, layers=1),
 "breakout_donchian": dict(n_break=20, trend_ema=50, stop="opposite_channel", tp_r=2.0, layers=1),
 "impulse_pullback": dict(impulse_atr=2.0, stop="impulse_origin", tp_r=2.5, layers=1),
 "spike_channel": dict(spike_atr=2.0, stop="channel_low", tp_r=2.5, layers=1),
 "wedge_reversal": dict(pushes=3, stop="push_extreme", tp_r=2.0, layers=1),
 "climax_fade": dict(bars_n=4, atr_mult=1.8, close_locus=0.25, second_entry=False,
                     stop="climax_extreme", tp_r=2.0, layers=1),
 "range_fade": dict(range_n=20, edge_atr=0.5, stop="range_edge_break", tp_r=1.5, layers=1),
 "failure_fade": dict(range_n=20, stop="failure_extreme", tp_r=1.8, layers=1),
 "sweep_reclaim": dict(swing_n=10, buffer_atr=0.1, stop="sweep_extreme", tp_r=2.0, layers=1),
 "double_extreme": dict(tol_atr=0.5, stop="second_extreme", tp_r=2.0, layers=1),
 "inside_bar_break": dict(trend_ema=20, stop="mother_bar", tp_r=2.0, layers=1),
 "squeeze_break": dict(bb_n=20, bb_k=2.0, pctile=25, stop="opposite_bb", tp_r=2.5, layers=1),
 "orb_session": dict(range_min=30, buffer_atr=0.2, stop="range_opposite", tp_r=2.0, layers=1),
 "sr_test_hold": dict(swing_n=10, tol_atr=0.4, stop="swing_extreme", tp_r=2.0, layers=1),
 "shadow_tail": dict(body_pct=0.35, sr_swing_n=10, stop="tail_extreme", tp_r=2.0, layers=1),
 "belt_hold": dict(body_pct=0.70, sr_swing_n=10, stop="bar_extreme", tp_r=2.0, layers=1),
 "ma_cross": dict(fast=10, slow=20, stop="atr_2", tp_r=2.5, layers=1),
 "ma_cross_50_200": dict(fast=50, slow=200, stop="atr_3", tp_r=3.0, layers=1),
 "ewmac_set": dict(horizons=[8, 16, 32, 64], vol_n=32, stop="atr_trail_2", tp_r=0,
                   trail=True, layers=1),
 "kama_er": dict(n=10, fast=2, slow=30, stop="atr_2", tp_r=2.5, layers=1),
 "supertrend": dict(atr_n=10, mult=3.0, stop="st_line", tp_r=0, trail=True, layers=1),
 "donchian_adapt": dict(n_break=55, exit_n=20, stop="exit_channel", tp_r=0, trail=True, layers=1),
 "rsi_extreme": dict(rsi_n=2, buy=10, sell=90, trend_ema=200, stop="atr_2", tp_r=1.5, layers=1),
 "osc_fade": dict(rsi_n=14, buy=30, sell=70, range_adx_max=25, stop="atr_2", tp_r=1.5, layers=1),
 "filter_rule": dict(pct=0.05, lookback=20, stop="atr_2", tp_r=3.0, layers=1),
 "tsmom_daily": dict(lookback_days=252, skip_days=21, horizon_cap=252, stop="atr_3",
                     tp_r=0, trail=True, layers=1),
 "vol_regime_hold": dict(vol_n=20, vol_pctile=50, stop="vol_flip", tp_r=0, trail=True, layers=1),
 "zscore_mr": dict(z_n=30, entry_z=2.0, exit_z=0.5, stop="z_3.5", tp_r=0, layers=1),
 "vpa_no_supply": dict(trend_ema=50, vol_ma_n=20, narrow_atr=0.7, stop="signal_low", tp_r=2.0, layers=1),
 "vpa_climax": dict(vol_ma_n=20, vol_mult=2.0, wide_atr=1.8, stop="climax_bar", tp_r=2.0, layers=1),
 "session_momentum": dict(first_hours=1, hold_hours=7, min_ret_atr=0.3, stop="open", tp_r=0,
                          eod_exit=True, layers=1),
 "overnight_split": dict(session="overnight", stop="day_extreme", tp_r=0, eod_exit=True, layers=1),
 "seasonal_month": dict(mode="best_months", stop="atr_3", tp_r=0, trail=True, layers=1),
 "triple_screen": dict(weekly_ema=30, daily_stoch_n=14, trigger="h1", stop="atr_1.5", tp_r=2.5, layers=1),
 "round_number": dict(mode="breakout", grid=0.0100, stop="level", tp_r=2.0, layers=1),
 "round_number_fade": dict(mode="fade", grid=0.0100, stop="level_break", tp_r=1.5, layers=1),
 "divergence": dict(osc_n=14, lookback=30, stop="atr_1.5", tp_r=2.0, layers=1),
 "fvg_retrace": dict(displacement_atr=1.5, max_wait=40, stop="fvg_far", tp_r=1.5, layers=1),
 "ob_retest": dict(displacement_atr=1.2, max_wait=48, stop="ob_far", tp_r=1.5, layers=1),
 "nr_breakout": dict(nr_n=7, stop="nr_bar", tp_r=2.5, layers=1),
 "atr_trail_trend": dict(trend_ema=50, atr_n=14, mult=2.5, stop="atr_trail", tp_r=0, trail=True, layers=1),
 "value_zone": dict(ema_n=20, band_atr=1.0, stop="zone_far", tp_r=2.0, layers=1),
 "nhnl_bounce": dict(nhnl_n=20, stop="swing_low", tp_r=2.0, layers=1),
 "double_bb": dict(bb_n=20, k1=2.0, k2=3.0, mode="trend", stop="outer_band", tp_r=2.0, layers=1),
 "perfect_order": dict(mas=[20, 50, 150], stop="atr_2", tp_r=3.0, layers=1),
 "trend_3rules": dict(ma_n=50, hh_n=20, stop="atr_2", tp_r=2.5, layers=1),
 "profile_extreme_fade": dict(range_n=20, pctile=90, stop="profile_extreme", tp_r=1.5, layers=1),
 "profile_balance_break": dict(range_n=20, pctile=90, stop="balance_edge", tp_r=2.0, layers=1),
 "gap_go": dict(gap_atr=0.5, stop="gap_fill", tp_r=2.0, eod_exit=True, layers=1),
 "open_drive": dict(first_bar=True, drive_atr=0.8, stop="open", tp_r=2.0, eod_exit=True, layers=1),
 "kalman_pairs": dict(pair="EURUSD/GBPUSD", halflife=20, z_entry=2.0, z_exit=0.5,
                      stop="z_3.5", tp_r=0, layers=1),
 "vol_breakout_lowvol": dict(range_n=20, vol_pctile=30, stop="range_edge", tp_r=2.5, layers=1),
 "stoch_cross_trend": dict(stoch_n=14, trend_ema=50, stop="atr_1.5", tp_r=2.0, layers=1),
}

# non-executable routes: code -> (route_class, detail)
NON_EXEC = {
 "PROCESS": "process/psychology discipline — converted to checklist/journal/onboarding doctrine, no price entry semantics",
 "GOVERNANCE": "money/position/portfolio policy — routed to money-manager/risk-manager policy verdicts (B5) not entry scenarios",
 "MICROSTRUCTURE": "requires order-flow/L2/depth/tick data absent from universe — honest UNTESTED",
 "MACRO_DATA": "requires macro/news/calendar/rates series outside price universe — honest UNTESTED",
 "CROSS_SECTIONAL": "requires cross-sectional multi-asset portfolio harness outside per-symbol replay scope — honest UNTESTED",
 "OPTIONS": "requires options-chain data absent from universe — honest UNTESTED",
 "ML_HARNESS": "requires supervised meta-labeling training harness — out of 2B replay scope, honest UNTESTED",
 "PAIR_DATA": "requires companion series (ETF/index) outside universe — honest UNTESTED",
 "MT5_DATA": "broker-dependent symbol available only via MT5 feed (2C) — UNTESTED until 2C",
 "AMBIGUOUS": "semantics cannot be converted to a faithful entry rule without owner input — flagged, never guessed",
}

# battery gates: implemented at battery level in B3/B5 (not per-symbol scenarios)
BATTERY_GATES = {
 "BD-DSR-GATE": "deflated Sharpe ratio computed on trial count in battery report",
 "BD-TRIAL-LOG": "trial count (N = all scenario x symbol x tf cells) disclosed in every report",
 "BD-N-EST": "expected-max-Sharpe floor reported from N (Bailey Prop 1)",
 "BP-CSCV-S16": "PBO via CSCV combinatorial splits across scenario variants",
 "BP-TRIAL-DISCLOSURE": "all reports carry trial-count disclosure",
 "BP-DEGRADATION": "IS->OOS degradation tracked per scenario family",
 "BPA-PBO-SENSITIVITY": "PBO recomputed at S=8/S=16 splits",
 "AE-PERM-TEST": "permutation null on per-scenario trade returns",
 "AE-MINING-NULL": "mining null (max Sharpe under N trials) reported",
 "AE-WALKFORWARD-3": "3-fold walk-forward enforced per scenario",
 "AE-DETREND-BENCH": "results also reported vs detrended benchmark series",
 "LDP-PURGED-CV": "purged/embargoed folds in walk-forward (1-bar purge + 5% embargo)",
 "CS-COST-SPEEDLIMIT": "turnover cost speed limit: scenario rejected if costs > 1/3 gross edge",
 "CS-BOOTSTRAP-WEIGHTS": "bootstrap CI on expectancy reported per scenario",
 "KS-SHOCK-AUDIT": "shock-day exclusion robustness check at battery level",
 "LIE-overview-sheet": "PROCESS (pre-market overview sheet)",
 "MIM-spread-cost-gate": "cost gate: cells with cost-adjusted expectancy <= 0 are pruned before Stage 2",
 "MIM-monthend-skip": "date filter variant applied to session-momentum family",
 "HAR-mkt-vs-limit": "execution-choice policy recorded; both market+limit fills modeled in engine",
 "BPM-TRIAL-LOG": "trial count disclosed (same as BD-TRIAL-LOG)",
 "BPM-MINBTL": "MinBTL minimum track length reported from N trials",
 "BPM-EVALMAX-FLOOR": "expected-max floor: promotion requires PF above expected-max null",
 "BPM-DISCLOSURE": "full-disclosure reporting (this registry + battery report)",
 "BPM-PSR-INSUFFICIENT": "PSR insufficient-sample warning when n < MinBTL",
 "BPM-MEMORY-OOS": "OOS memory check: AR(1) of trade returns reported",
 "FB-snoop-variant-log": "every registry variant is logged before testing (this file)",
}

# per-candidate classification. key: scenario id -> (kind, value)
# kind 'X': primitive name (exec). kind 'G': battery gate id. kind 'N': reason code.
MAP = {}

def m(kind, value, third=None, note=None, overrides=None):
    """third: dict -> overrides, str -> note (authoring convenience)."""
    if isinstance(third, dict):
        overrides = third
    elif isinstance(third, str) and note is None:
        note = third
    return {"kind": kind, "value": value, "note": note, "overrides": overrides or {}}

BOOK_MAP = {
 # ---- Brooks trends (BT-) ----
 "brooks_trends": {
  "BT-high2-ma-pullback": m("X", "second_entry", "Brooks high-2 in MA trend (B1)"),
  "BT-wedge-flag-continuation": m("X", "impulse_pullback", "wedge/flag continuation after 3 pushes"),
  "BT-breakout-pullback": m("X", "breakout_pullback"),
  "BT-first-pullback-spike": m("X", "impulse_pullback", {"impulse_atr": 2.5}),
  "BT-ma-gap-bar-test": m("X", "ma_gap_test"),
  "BT-micro-line-failure": m("X", "wedge_reversal", "micro line = 3-touch line, failure fade"),
  "BT-climax-tcl-second-entry-reversal": m("X", "climax_fade", {"second_entry": True}),
  "BT-spike-and-channel-day": m("X", "spike_channel"),
  "BT-trending-tr-day-breakout": m("X", "breakout_donchian", {"n_break": 5}),
  "BT-range-fail-fade": m("X", "range_fade"),
  "BT-gap-first-bar-breakout": m("X", "gap_go"),
  "BT-double-bottom-bull-flag": m("X", "double_extreme", {"flag_pullback": True}),
 },
 # ---- Brooks ranges (BR-) ----
 "brooks_ranges": {
  "BR-high2-ma-pullback": m("X", "second_entry", "high-2 style pullback in range-to-trend context"),
  "BR-ll-reversal-long": m("X", "second_entry", {"attempts": 2}),
  "BR-spike-measured-move": m("X", "impulse_pullback", "target = measured move of spike"),
  "BR-range-extreme-fade": m("X", "range_fade"),
  "BR-breakout-pullback": m("X", "breakout_pullback"),
  "BR-20gapbar-ma-test": m("X", "ma_gap_test", {"gap_bars": 20}),
  "BR-final-flag-trendline-break": m("X", "wedge_reversal"),
  "BR-barbwire-whipsaw-fade": m("X", "range_fade", {"overlap_min": 0.6}),
  "BR-stoprun-midday-trap": m("X", "sweep_reclaim"),
  "BR-double-bottom-bull-flag": m("X", "double_extreme", {"flag_pullback": True}),
  "BR-tight-range-breakout-mode": m("X", "squeeze_break"),
 },
 # ---- Brooks reversals (BX-) ----
 "brooks_reversals": {
  "BX-ll-reversal-long": m("X", "second_entry"),
  "BX-lh-reversal-short": m("X", "second_entry"),
  "BX-final-flag-reversal": m("X", "wedge_reversal"),
  "BX-climax-reversal-fade": m("X", "climax_fade"),
  "BX-wedge-tcl-reversal": m("X", "wedge_reversal"),
  "BX-failed-breakout-stoprun": m("X", "sweep_reclaim"),
  "BX-micro-double-extreme": m("X", "double_extreme", {"tol_atr": 0.25}),
  "BX-opening-reversal-swing": m("X", "orb_session", {"mode": "reversal"}),
  "BX-always-in-flip-pullback": m("X", "pullback_ma", {"flip": True}),
  "BX-double-bottom-pullback-long": m("X", "double_extreme", {"pullback_entry": True}),
  "BX-capitulation-gap-long": m("X", "climax_fade", {"gap": True}),
  "BX-hs-fail-continuation": m("X", "failure_fade", {"pattern": "hs"}),
 },
 # ---- Volman UPA (VU-) ----
 "volman_upa": {
  "VU-squeeze-break": m("X", "squeeze_break"),
  "VU-combi-break": m("X", "squeeze_break", {"require_pattern": True}),
  "VU-pattern-break-pullback": m("X", "breakout_pullback"),
  "VU-pullback-reversal-25ema": m("X", "pullback_ma", {"trend_ema": 25}),
  "VU-trade-for-failure": m("X", "failure_fade"),
  "VU-ww-mm-breakout": m("X", "double_extreme", {"measured_target": True}),
  "VU-bracket-20-10-base": m("X", "breakout_pullback", {"n_break": 20, "retest_bars": 10}),
  "VU-resistance-exit-scalp": m("X", "pullback_ma", "exit at measured resistance (exit-mode variant)"),
  "VU-reversal-exit-manager": m("X", "pullback_ma", "exit managed on reversal signals (exit-mode variant)"),
  "VU-news-flat-window": m("N", "MACRO_DATA", "needs news calendar for flat windows"),
  "VU-lowvol-tick-scalp": m("N", "MICROSTRUCTURE", "tick scalping needs tick data"),
  "VU-futures-open-scalp": m("X", "orb_session", {"range_min": 15}, note="ES-open approximation on own symbol open"),
 },
 # ---- Volman FPAS (VF-) ----
 "volman_fpas": {
  "VF-sb-mw-second-break": m("X", "breakout_pullback", "sweep-break w/ middle-wick second attempt"),
  "VF-fb-shock-pullback-first-break": m("X", "failure_fade", "failed-break shock then first-break re-entry"),
  "VF-dd-20ema-double-doji": m("X", "double_extreme", {"doji_filter": True}),
  "VF-bb-block-break-tension": m("X", "breakout_pullback", {"block_levels": True}),
  "VF-rb-squeeze-range-break": m("X", "squeeze_break"),
  "VF-irb-boomerang-midrange": m("X", "failure_fade", "inside-range-boomerang fade at midrange"),
  "VF-arb-pullback-barrier": m("X", "sr_test_hold", "acceptance-rejection-barrier pullback"),
  "VF-arb-cluster-rebreak": m("X", "breakout_pullback", {"cluster_rebreak": True}),
  "VF-countertrend-odd-event-break": m("N", "MACRO_DATA", "odd-event calendar required"),
  "VF-missed-break-retest": m("X", "breakout_pullback"),
 },
 # ---- Beggs YTC (BY-) ----
 "beggs_ytc": {
  "BY-tst-sr-hold": m("X", "sr_test_hold"),
  "BY-bof-trap": m("X", "failure_fade"),
  "BY-bpb-continuation": m("X", "breakout_pullback"),
  "BY-pb-weak-pullback": m("X", "pullback_ma", {"weak_filter": True}),
  "BY-cpb-undercut": m("X", "sweep_reclaim", "close-pullback-undercut variant"),
  "BY-climax-fade": m("X", "climax_fade"),
  "BY-news-exhaustion": m("N", "MACRO_DATA"),
  "BY-lwp-limit-protocol": m("X", "sr_test_hold", {"limit_entry": True}),
  "BY-session-open-read": m("X", "orb_session", {"range_min": 15}, note="session-open approximation"),
  "BY-range-boundary-set": m("X", "range_fade"),
 },
 # ---- Naked Forex (NF-) ----
 "naked_forex": {
  "NF-big-shadow": m("X", "shadow_tail"),
  "NF-kangaroo-tail": m("X", "shadow_tail", {"body_pct": 0.25}),
  "NF-big-belt": m("X", "belt_hold"),
  "NF-wammie": m("X", "double_extreme", {"tl_break": True}),
  "NF-moolah": m("X", "double_extreme", {"tl_break": True, "moolah": True}),
  "NF-last-kiss": m("X", "breakout_pullback", {"sr_retest": True}),
  "NF-trendy-kangaroo": m("X", "shadow_tail", {"trend_filter": True}),
  "NF-mech-shadow": m("X", "shadow_tail", {"mechanical": True}),
  "NF-yen-basket": m("X", "tsmom_daily", "JPY-basket via per-pair TSMOM on JPY crosses"),
 },
 # ---- Dalton Market Profile (MP-) ----
 "dalton_mom": {
  "MP-open-drive": m("X", "open_drive"),
  "MP-open-test-drive": m("X", "open_drive", {"test": True}),
  "MP-open-rejection-reverse": m("X", "open_drive", {"rejection": True}),
  "MP-open-auction-imbalance": m("X", "open_drive", {"imbalance": True}),
  "MP-trend-day-ride": m("X", "atr_trail_trend"),
  "MP-ddt-reentry-fade": m("X", "profile_extreme_fade"),
  "MP-value-area-rule": m("X", "profile_extreme_fade", {"value_area": True}),
  "MP-spike-acceptance": m("X", "breakout_pullback", {"spike": True}),
  "MP-balance-breakout": m("X", "profile_balance_break"),
  "MP-gap-go": m("X", "gap_go"),
 },
 "dalton_mip": {
  "MIP-balance-extreme-fade": m("X", "profile_extreme_fade"),
  "MIP-balance-breakout": m("X", "profile_balance_break"),
  "MIP-excess-reversal": m("X", "profile_extreme_fade", {"excess": True}),
  "MIP-shape-continuation": m("X", "profile_balance_break", {"shape": True}),
  "MIP-volume-divergence-exit": m("X", "atr_trail_trend", "volume-divergence exit variant"),
  "MIP-anchor-mean-reversion": m("X", "zscore_mr"),
  "MIP-7030-diversification": m("N", "GOVERNANCE", "portfolio split policy -> money-manager"),
 },
 # ---- Coulling VPA (VPA-) ----
 "coulling_vpa": {
  "VPA-test-long": m("X", "vpa_no_supply"),
  "VPA-upthrust-fade": m("X", "vpa_climax", {"mode": "upthrust"}),
  "VPA-no-supply-pullback": m("X", "vpa_no_supply"),
  "VPA-stopping-volume-reversal": m("X", "vpa_climax", {"mode": "stopping"}),
  "VPA-buying-climax-reversal": m("X", "vpa_climax", {"mode": "climax"}),
  "VPA-breakout-clear-water": m("X", "breakout_pullback", {"clear_water": True}),
  "VPA-congestion-pivot-follow": m("X", "sr_test_hold"),
  "VPA-momentum-warning": m("X", "atr_trail_trend", "momentum-warning exit variant"),
 },
 # ---- Livermore (RSO-) ----
 "livermore_rso": {
  "RSO-round-number-breakout": m("X", "round_number"),
  "RSO-pyramid-trailing": m("X", "atr_trail_trend", {"pyramid": True}, note="layer plan = add on 1R profit"),
  "RSO-confirm-then-scale": m("X", "breakout_pullback", {"scale_in": True}, note="layer plan = 50/50 confirmation add"),
  "RSO-leaders-fail-rotate": m("N", "CROSS_SECTIONAL"),
  "RSO-news-lag-fade": m("N", "MACRO_DATA"),
  "RSO-liquidity-exit": m("X", "atr_trail_trend", "liquidity-aware exit variant"),
 },
 # ---- Wyckoff (SITR-) ----
 "wyckoff_sitr": {
  "SITR-dull-market-breakout": m("X", "vol_breakout_lowvol"),
  "SITR-resistance-stop": m("X", "atr_trail_trend", "resistance-anchored stop variant"),
  "SITR-volume-test-leader": m("N", "CROSS_SECTIONAL"),
  "SITR-least-resistance-break": m("X", "breakout_donchian"),
  "SITR-composite-trend-filter": m("X", "trend_3rules"),
  "SITR-leader-rotation": m("N", "CROSS_SECTIONAL"),
  "SITR-hourly-swing-catch": m("X", "sr_test_hold", {"tf_bias": "H1"}),
 },
 # ---- Chan/quant (CQ-) ----
 "chan_quantitative": {
  "CQ-PAIR-GLDGDX": m("N", "PAIR_DATA", "needs GDX series"),
  "CQ-REV-1D-OPEN": m("X", "zscore_mr", {"anchor": "daily_open"}),
  "CQ-BOUL-ES-5M": m("N", "MT5_DATA", "ES data via MT5 only (2C)"),
  "CQ-CPO-REGIME": m("X", "osc_fade", {"regime_gate": True}),
  "CQ-KELLY-HALF": m("N", "GOVERNANCE", "half-Kelly sizing policy -> money-manager"),
  "CQ-SEASON-RB-NG": m("N", "PAIR_DATA", "needs RB/NG energy series"),
 },
 # ---- Bailey DSR (BD-) ----
 "bailey_dsr": {
  "BD-DSR-GATE": m("G", "BD-DSR-GATE"),
  "BD-TRIAL-LOG": m("G", "BD-TRIAL-LOG"),
  "BD-N-EST": m("G", "BD-N-EST"),
 },
 # ---- TSMOM (MT-) ----
 "moskowitz_tsmom": {
  "MT-TSMOM-12-1": m("X", "tsmom_daily"),
  "MT-HORIZON-CAP": m("X", "tsmom_daily", {"horizon_cap": 126}),
 },
 # ---- Moreira vol (MV-) ----
 "moreira_vol": {
  "MV-VOLTGT-22": m("X", "vol_regime_hold", {"vol_pctile": 60}),
  "MV-CAP-1.5": m("N", "GOVERNANCE", "leverage cap policy -> risk-manager (10x cap wired)"),
  "MV-ITM-CALLS": m("N", "OPTIONS"),
 },
 # ---- Chan 'Machine Trading' (CM-) ----
 "chan_machine": {
  "CM-KALMAN-PAIRS": m("X", "kalman_pairs"),
  "CM-PCA-FACTORS": m("N", "CROSS_SECTIONAL"),
  "CM-GARCH-SHORTVOL": m("X", "vol_regime_hold", {"short_vol": True}),
  "CM-BTC-MR": m("X", "zscore_mr", {"symbol": "BTCUSDT"}),
  "CM-OFLOW-THRESH": m("N", "MICROSTRUCTURE"),
 },
 # ---- Carver leveraged (CL-) ----
 "carver_leveraged": {
  "CL-MAC-16-64": m("X", "ma_cross", {"fast": 16, "slow": 64}),
  "CL-STOP-TRAIL-0.5": m("X", "atr_trail_trend", {"mult": 1.0}),
  "CL-IDM-DIVERSIFY": m("N", "GOVERNANCE"),
  "CL-FORECAST-SCALE": m("X", "ewmac_set", {"forecast_scaled": True}),
  "CL-BROKER-CHECK": m("N", "PROCESS", "broker-feasibility check -> 2C checklist"),
 },
 # ---- Bailey PBO (BP-/BPA-) ----
 "bailey_pbo_main": {
  "BP-CSCV-S16": m("G", "BP-CSCV-S16"),
  "BP-TRIAL-DISCLOSURE": m("G", "BP-TRIAL-DISCLOSURE"),
  "BP-DEGRADATION": m("G", "BP-DEGRADATION"),
 },
 "bailey_pbo_appx": {"BPA-PBO-SENSITIVITY": m("G", "BPA-PBO-SENSITIVITY")},
 # ---- Carver systematic (CS-) ----
 "carver_systematic": {
  "CS-FCAP-BUFFER": m("N", "GOVERNANCE"),
  "CS-HALFKELLY-VOLTGT": m("N", "GOVERNANCE"),
  "CS-EWMAC-SET": m("X", "ewmac_set"),
  "CS-IDM-CORR": m("N", "GOVERNANCE"),
  "CS-COST-SPEEDLIMIT": m("G", "CS-COST-SPEEDLIMIT"),
  "CS-BOOTSTRAP-WEIGHTS": m("G", "CS-BOOTSTRAP-WEIGHTS"),
 },
 # ---- Lopez de Prado (LDP-) ----
 "ldp_afml": {
  "LDP-TRIPLE-BARRIER": m("X", "atr_trail_trend", {"triple_barrier": True},
                          note="vertical barrier 5d, profit 2R, loss 1R"),
  "LDP-META-LABEL": m("N", "ML_HARNESS"),
  "LDP-PURGED-CV": m("G", "LDP-PURGED-CV"),
  "LDP-FFD": m("N", "ML_HARNESS"),
  "LDP-OTR": m("N", "MICROSTRUCTURE"),
  "LDP-HRP": m("N", "CROSS_SECTIONAL"),
  "LDP-BETSIZE-PROB": m("N", "GOVERNANCE", "prob-scaled sizing policy"),
 },
 # ---- Aronson evidence (AE-) ----
 "aronson_ebta": {k: m("G", k) for k in
  ["AE-PERM-TEST", "AE-MINING-NULL", "AE-WALKFORWARD-3", "AE-DETREND-BENCH"]},
 # ---- Kaufman (KS-) ----
 "kaufman_systems": {
  "KS-DONCHIAN-ADAPT": m("X", "donchian_adapt"),
  "KS-OSC-FADE": m("X", "osc_fade"),
  "KS-DIVERGENCE": m("X", "divergence"),
  "KS-KAMA-ER": m("X", "kama_er"),
  "KS-TRIPLE-SCREEN": m("X", "triple_screen"),
  "KS-KURTOSIS-SKEW": m("X", "vol_regime_hold", {"kurtosis_gate": True}),
  "KS-SHOCK-AUDIT": m("G", "KS-SHOCK-AUDIT"),
  "KS-GASP-ALLOC": m("N", "GOVERNANCE"),
 },
 # ---- Elder (EL-) ----
 "elder_new_trading": {
  "EL-2pct-6pct-gates": m("N", "GOVERNANCE", "risk gates -> risk-manager (limits 3/7 wired)"),
  "EL-atr-trailing-stop": m("X", "atr_trail_trend"),
  "EL-cuffing-breakeven": m("X", "atr_trail_trend", {"breakeven_cuff": True}),
  "EL-divergence-zero-cross": m("X", "divergence"),
  "EL-false-breakout-divergence": m("X", "failure_fade", {"divergence": True}),
  "EL-impulse-pullback": m("X", "impulse_pullback"),
  "EL-iron-triangle-sizing": m("N", "GOVERNANCE"),
  "EL-kangaroo-tail": m("X", "shadow_tail", {"body_pct": 0.25}),
  "EL-nhnl-spike-bounce": m("X", "nhnl_bounce"),
  "EL-nic-second-extreme-stop": m("X", "double_extreme", {"second_extreme_stop": True}),
  "EL-safezone-stop": m("X", "atr_trail_trend", {"safezone": True}),
  "EL-stairstep-3atr-exits": m("X", "atr_trail_trend", {"stairstep": True}),
  "EL-trade-apgar": m("N", "PROCESS"),
  "EL-triple-screen-WS-fade": m("X", "triple_screen", {"mode": "fade"}),
  "EL-value-zone-entry": m("X", "value_zone"),
 },
 # ---- Harris microstructure (HAR-) ----
 "harris_te": {k: m("N", "MICROSTRUCTURE", "L2/depth/order-flow required") for k in
  ["HAR-spread-regime", "HAR-spread-decomp-check", "HAR-depth-min", "HAR-adverse-sel-markers",
   "HAR-mkt-vs-limit", "HAR-limit-payoff", "HAR-impact-cap", "HAR-exec-cost-budget",
   "HAR-cost-iceberg", "HAR-block-discipline", "HAR-crossing-use", "HAR-session-venue",
   "HAR-stop-guard", "HAR-info-event-window", "HAR-uninformed-gate"]},
 # ---- Lien day trading swing (LIE-) ----
 "lien_dts": {
  "LIE-20d-breakout": m("X", "breakout_donchian", {"n_break": 20}),
  "LIE-channel-break": m("X", "breakout_donchian", {"n_break": 10}),
  "LIE-double-bb-fade": m("X", "double_bb", {"mode": "fade"}),
  "LIE-double-bb-trend": m("X", "double_bb", {"mode": "trend"}),
  "LIE-double-zero": m("X", "round_number_fade"),
  "LIE-fader": m("X", "zscore_mr", {"intraday": True}),
  "LIE-inside-days": m("X", "inside_bar_break", {"trend_ema": 0}),
  "LIE-mt-breakout": m("X", "breakout_donchian", {"n_break": 55}),
  "LIE-mt-range": m("X", "range_fade"),
  "LIE-mt-trend": m("X", "trend_3rules"),
  "LIE-overview-sheet": m("N", "PROCESS"),
  "LIE-perfect-order": m("X", "perfect_order"),
  "LIE-range-2of3": m("X", "range_fade", {"confirm_bars": 2}),
  "LIE-real-deal": m("X", "breakout_pullback", {"volume_confirm": True}),
  "LIE-trend-3rules": m("X", "trend_3rules"),
 },
 # ---- Laidi macro (LAI-) ----
 "laidi_cti": {
  "LAI-boldest-cutter-regime": m("N", "MACRO_DATA"),
  "LAI-carry-unwind-yen-chf": m("N", "MACRO_DATA", "needs rates/carry data"),
  "LAI-commodity-basket-split": m("N", "CROSS_SECTIONAL"),
  "LAI-contrarian-carry-top": m("N", "MACRO_DATA"),
  "LAI-copper-aud-gate": m("N", "PAIR_DATA", "needs copper series"),
  "LAI-curve-inversion-usd": m("N", "MACRO_DATA"),
  "LAI-eurusd-spread-gate": m("G", "CS-COST-SPEEDLIMIT"),
  "LAI-gold-breadth-usd": m("N", "CROSS_SECTIONAL"),
  "LAI-gold-mcu-rank": m("N", "CROSS_SECTIONAL"),
  "LAI-goldoil-recession-gate": m("N", "MACRO_DATA"),
  "LAI-junk-spread-lag": m("N", "MACRO_DATA"),
  "LAI-oil-break-dollar": m("N", "MT5_DATA", "XTIUSD broker-only until 2C"),
  "LAI-partisan-secretary-filter": m("N", "MACRO_DATA"),
  "LAI-spread-peak-hike": m("N", "MACRO_DATA"),
  "LAI-vix-equity-confirm": m("N", "PAIR_DATA", "needs VIX/SPY series"),
 },
 # ---- Menkhoff cross-section (CM-xs-) ----
 "menkhoff_cm": {k: m("N", "CROSS_SECTIONAL", "FX 40-pair cross-sectional portfolio harness out of scope; crypto adaptation would change the hypothesis") for k in
  ["CM-xs-1-1", "CM-xs-12-1-spot-control", "CM-xs-sextile-6-1", "CM-universe-N40-EM",
   "CM-horizon-cap-12m", "CM-ivol-tilt", "CM-countryrisk-both-ends", "CM-cost-scenario-set",
   "CM-turnover-cost-budget", "CM-filter-battery", "CM-carry-combo", "CM-momentum2-overlay"]},
 # ---- Menkhoff intraday FX (OP-) ----
 "menkhoff_op": {
  "OP-horizon-weight": m("N", "GOVERNANCE"),
  "OP-intraday-sentiment-scope": m("N", "MICROSTRUCTURE", "sentiment/orderflow data required"),
  "OP-round-figure-exits": m("X", "round_number", {"exit_mode": True}),
  "OP-ma-band-510-150": m("X", "perfect_order", {"mas": [10, 50, 150], "band": True}),
  "OP-filter-rule-xpct": m("X", "filter_rule"),
  "OP-rsi-7030-reversal": m("X", "rsi_extreme", {"rsi_n": 14, "buy": 30, "sell": 70}),
  "OP-breakout-momentum": m("X", "breakout_donchian", {"momentum_confirm": True}),
  "OP-news-underreaction-window": m("N", "MACRO_DATA"),
  "OP-intervention-session-gate": m("N", "MACRO_DATA"),
  "OP-vol-regime-activation": m("X", "vol_regime_hold"),
  "OP-complement-pair": m("N", "PAIR_DATA"),
  "OP-ir-validation-horizon": m("N", "PROCESS", "out-of-sample horizon validation = battery gate practice"),
 },
 # ---- Gao intraday momentum (MIM-) ----
 "gao_mim": {
  "MIM-session-momentum-r1": m("X", "session_momentum"),
  "MIM-sign-agreement-flat": m("X", "session_momentum", {"sign_agree": True}),
  "MIM-overnight-signal": m("X", "overnight_split"),
  "MIM-vol-tercile-filter": m("X", "session_momentum", {"vol_filter": True}),
  "MIM-volume-tercile-filter": m("X", "session_momentum", {"volume_filter": True}),
  "MIM-news-day-boost": m("N", "MACRO_DATA"),
  "MIM-up-morning-only": m("X", "session_momentum", {"up_morning": True}),
  "MIM-illiquid-etf-set": m("N", "CROSS_SECTIONAL"),
  "MIM-spread-cost-gate": m("G", "MIM-spread-cost-gate"),
  "MIM-monthend-skip": m("X", "session_momentum", {"monthend_skip": True}),
  "MIM-r12-regime-gate": m("X", "session_momentum", {"regime_gate": True}),
  "MIM-recession-gate": m("N", "MACRO_DATA"),
 },
 # ---- Douglas (ZN-) ----
 "douglas_zone": {("ZN-%02d" % i): m("N", "PROCESS", "trading psychology discipline") for i in range(1, 15)},
 # ---- Steenbarger (TP2-) ----
 "steenbarger_tp2_es": {("TP2-%02d" % i): m("N", "PROCESS", "trader-development process") for i in range(1, 16)},
 # ---- Bellafiore OGT (OGT-) ----
 "bellafiore_ogt": {
  "OGT-seven-fundamentals-check": m("N", "PROCESS"), "OGT-sip-selection-gate": m("N", "PROCESS"),
  "OGT-two-second-plan-test": m("N", "PROCESS"), "OGT-tape-confirm-entry": m("N", "MICROSTRUCTURE"),
  "OGT-1x5-setup-gate": m("N", "PROCESS"), "OGT-fade-competence-gate": m("N", "PROCESS"),
  "OGT-if-then-approval": m("N", "PROCESS"), "OGT-max-intraday-loss": m("N", "GOVERNANCE"),
  "OGT-tier-ladder": m("N", "GOVERNANCE"), "OGT-time-of-day-sizing": m("N", "GOVERNANCE"),
  "OGT-no-double-down": m("N", "GOVERNANCE"), "OGT-stopped-out-slump-protocol": m("N", "PROCESS"),
  "OGT-prebell-ideas-sheet": m("N", "PROCESS"), "OGT-review-cadence-journal": m("N", "PROCESS"),
 },
 # ---- Bellafiore playbook (PB-) ----
 "bellafiore_playbook": {
  "PB-playbook-archive-loop": m("N", "PROCESS"), "PB-five-checks-confluence": m("N", "PROCESS"),
  "PB-setup-grading-ABC": m("N", "PROCESS"), "PB-stock-in-play-catalysts": m("N", "PROCESS"),
  "PB-level-score-7of10": m("N", "PROCESS"), "PB-fomo-veto": m("N", "PROCESS"),
  "PB-30pct-rule-sizing": m("N", "GOVERNANCE"), "PB-tier-ladder-profit-gated": m("N", "GOVERNANCE"),
  "PB-giveback-rule": m("N", "GOVERNANCE"), "PB-reasons2sell-exit-list": m("N", "PROCESS"),
  "PB-daily-review-rubric": m("N", "PROCESS"), "PB-review-cadence-dwm": m("N", "PROCESS"),
  "PB-pippen-path-graduation": m("N", "PROCESS"), "PB-facts-not-vilification-journal": m("N", "PROCESS"),
  "PB-setup-ladder-no-made-up-plays": m("N", "PROCESS"),
 },
 # ---- Taleb fooled (FB-) ----
 "taleb_fooled": {
  "FB-cohort-track-record-screen": m("N", "PROCESS"), "FB-max-distribution-debias": m("N", "PROCESS"),
  "FB-snoop-variant-log": m("G", "FB-snoop-variant-log"), "FB-refute-never-confirm": m("N", "PROCESS"),
  "FB-adverse-selection-screen": m("N", "PROCESS"), "FB-ludic-regime-check": m("N", "PROCESS"),
  "FB-skewness-expectation-rule": m("X", "vol_regime_hold", {"skew_gate": True}),
  "FB-calm-waters-guard": m("N", "GOVERNANCE"), "FB-ruin-cap-supremacy": m("N", "GOVERNANCE"),
  "FB-premium-tail-kill-switch": m("N", "GOVERNANCE"), "FB-pascal-wager-stops": m("N", "GOVERNANCE"),
  "FB-noise-signal-reporting": m("N", "PROCESS"), "FB-alternative-histories-log": m("N", "PROCESS"),
 },
 # ---- Taleb black swan (BS-) ----
 "taleb_blackswan": {
  "BS-regime-classify": m("X", "vol_regime_hold", {"regime_classify": True}),
  "BS-error-band-forecast": m("N", "PROCESS"), "BS-tetlock-record": m("N", "PROCESS"),
  "BS-narrative-flag": m("N", "PROCESS"), "BS-silent-evidence-screen": m("N", "PROCESS"),
  "BS-falsify-log": m("N", "PROCESS"), "BS-ludic-probability-gate": m("N", "PROCESS"),
  "BS-casino-circuit-breaker": m("N", "GOVERNANCE", "kill-switch policy (wired in risk-manager)"),
  "BS-bleed-dd-ladder": m("N", "GOVERNANCE", "DD de-risk ladder (wired in risk-manager)"),
  "BS-never-full-kelly": m("N", "GOVERNANCE"), "BS-barbell-structure": m("N", "GOVERNANCE"),
  "BS-vol-decline-alarm": m("X", "vol_regime_hold", {"vol_decline_alarm": True}),
  "BS-ten-duplication-test": m("N", "PROCESS"), "BS-tail-metric-blacklist": m("N", "PROCESS"),
  "BS-record-length-screen": m("G", "BPM-MINBTL"),
 },
 # ---- Bailey pseudo-math (BPM-) ----
 "bailey_pseudo_math": {
  "BPM-TRIAL-LOG": m("G", "BPM-TRIAL-LOG"), "BPM-EVALMAX-FLOOR": m("G", "BPM-EVALMAX-FLOOR"),
  "BPM-MINBTL": m("G", "BPM-MINBTL"), "BPM-SEASONAL-FLAG": m("X", "seasonal_month"),
  "BPM-MEMORY-OOS": m("G", "BPM-MEMORY-OOS"), "BPM-FILTER-BUDGET": m("N", "GOVERNANCE"),
  "BPM-DISCLOSURE": m("G", "BPM-DISCLOSURE"), "BPM-CHARLATAN-LEXICON": m("N", "PROCESS"),
  "BPM-PSR-INSUFFICIENT": m("G", "BPM-PSR-INSUFFICIENT"),
 },
 # ---- Tharp TY / TPS ----
 "tharp_trade_your_way": {
  "TY-01": m("N", "PROCESS"), "TY-02": m("N", "PROCESS"), "TY-03": m("X", "nr_breakout", "NR setup"),
  "TY-04": m("X", "vol_breakout_lowvol", "volatility breakout"),
  "TY-05": m("X", "atr_trail_trend", "noise-estimate stop variant"),
  "TY-06": m("N", "GOVERNANCE"), "TY-07": m("N", "GOVERNANCE"), "TY-08": m("N", "GOVERNANCE"),
  "TY-09": m("N", "GOVERNANCE"), "TY-10": m("N", "GOVERNANCE"), "TY-11": m("N", "PROCESS"),
  "TY-12": m("N", "PROCESS"), "TY-13": m("N", "PROCESS"), "TY-14": m("N", "PROCESS"),
 },
 "tharp_position_sizing": {("TPS-%s" % s): m("N", "GOVERNANCE", "position-sizing policy -> money-manager variants (B6 wiring)") for s in
  ["AVOID-LIST", "CPR", "FRPS-MAXDD", "HEAT-GOVERNANCE", "MC-VALIDATION", "MM-SPLIT",
   "PCTRISK-CAPS", "R-BOOK", "RDD-SIZING", "REBALANCE-SQN", "REGIME-SQN", "SCALE-OUT-MONITOR",
   "SQN-GATE", "TWOTIER", "VOL-EXPOSURE"]},
 # ---- Vince / Thorp / Kelly governance ----
 "vince_portfolio_math": {("VP-%s" % s): m("N", "GOVERNANCE", "portfolio-math policy -> money-manager") for s in
  ["CORR-GUARD", "DC-ALLOC", "DD-BUDGET", "DEPENDENCY-DEFAULT", "F-SIZING", "GRADIENT-SWITCH",
   "HORIZON-T", "LIQUIDITY-DEFAULT", "MARGIN-CAP", "ME-GATE", "SCENARIO-GATE", "SPLIT-EQUITY", "WEIGHT"]},
 "thorp_kelly": {("TK-%s" % s): m("N", "GOVERNANCE", "Kelly policy -> money-manager variants") for s in
  ["half-kelly-band", "dd-exponent-check", "edge-shade", "overbet-ban", "goal-time-min",
   "joint-dist-req", "waiting-bet-dilution", "significance-time", "input-sensitivity", "no-deploy-extreme"]},
}

# ---- curriculum cards (R-phase, 20 ids) re-tested identically ----
CURRICULUM = {
 "RY-MA-CROSS-50-200": ("ma_cross_50_200", {}, "curriculum: MA 50/200 cross"),
 "RY-MA-CROSS-50-200-STAGE": ("ma_cross_50_200", {"staged": True}, "curriculum: staged MA cross"),
 "BP-MA-CROSS-10-20": ("ma_cross", {"fast": 10, "slow": 20}, "curriculum: 10/20 cross"),
 "BP-MA-RIBBON-10-20-50": ("perfect_order", {"mas": [10, 20, 50]}, "curriculum: MA ribbon"),
 "RY-MAE-20MA-CANDLE": ("pullback_ma", {"trend_ema": 20}, "curriculum: candle vs 20MA"),
 "RY-INSIDEBAR-BREAK": ("inside_bar_break", {}, "curriculum: inside bar break"),
 "TV-SUPERTREND-10-3": ("supertrend", {}, "curriculum: Supertrend 10/3"),
 "ICT-SWEEP-RECLAIM": ("sweep_reclaim", {}, "curriculum: liquidity sweep + reclaim"),
 "ICT-FVG-RETRACE": ("fvg_retrace", {}, "curriculum: FVG 50% retrace"),
 "ICT-OB-RETEST": ("ob_retest", {}, "curriculum: order block retest"),
 "SMB-RANGEBREAK": ("breakout_donchian", {"n_break": 15}, "curriculum: range break"),
 "SMB-RETEST-RECLAIM": ("sr_test_hold", {}, "curriculum: retest reclaim"),
 "SMB-FAILED-BREAK": ("failure_fade", {}, "curriculum: failed break fade"),
 "ORB-S-30M": ("orb_session", {"range_min": 30}, "curriculum: 30m ORB"),
 "MURPHY-MA-SLOPE": ("trend_3rules", {"ma_n": 100}, "curriculum: MA slope trend"),
 "MURPHY-ADX25": ("osc_fade", {"adx_gate": True}, "curriculum: ADX 25 regime"),
 "ELDER-TRIPLE-SCREEN": ("triple_screen", {}, "curriculum: Elder triple screen"),
 "BROOKS-2ND-ENTRY": ("second_entry", {}, "curriculum: Brooks 2nd entry"),
 "QP-FX-MOM-12M": ("tsmom_daily", {"lookback_days": 252, "skip_days": 0}, "curriculum: FX 12m momentum"),
 "QP-CARRY": (None, {}, "curriculum: carry — needs rates data"),
}

AGENT_DERIVED = [
 ("AD-sweep-fvg-confluence", "sweep_reclaim entry gated by FVG retrace confluence", "sweep_reclaim", {"confluence_fvg": True}),
 ("AD-high2-session-window", "Brooks 2nd-entry gated to London/NY sessions", "second_entry", {"session_gate": "LDN_NY"}),
 ("AD-orb-regime-gate", "ORB with EMA200 regime gate", "orb_session", {"regime_ema": 200}),
 ("AD-tsmom-voltgt", "TSMOM 12-1 with vol-target exposure scaling", "tsmom_daily", {"vol_target": True}),
 ("AD-ewmac-cost-gate", "EWMAC set with cost speed-limit filter", "ewmac_set", {"cost_gate": True}),
 ("AD-climax-second-entry", "climax fade requiring second-entry confirmation", "climax_fade", {"second_entry": True}),
 ("AD-gapgo-volconfirm", "MP gap-go with volume tercile confirmation", "gap_go", {"volume_confirm": True}),
 ("AD-session-mom-volfilter", "MIM r1 with realized-vol tercile filter", "session_momentum", {"vol_filter": True}),
 ("AD-donchian-seasonal", "Donchian 55/20 with seasonal month gate", "donchian_adapt", {"seasonal_gate": True}),
 ("AD-vpa-trend-pullback", "VPA no-supply within Brooks pullback structure", "vpa_no_supply", {"structure": True}),
 ("AD-kangaroo-sr-tail", "kangaroo tail only at S/R swing extremes", "shadow_tail", {"require_sr": True}),
 ("AD-btc-mr-triplebarrier", "BTC z-score MR with triple-barrier exits", "zscore_mr", {"triple_barrier": True}),
 ("AD-triple-barrier-ewmac", "EWMAC signal with LDP triple-barrier exits", "ewmac_set", {"triple_barrier": True}),
 ("AD-rsi-fade-regime", "oscillator fade only in range regime (ADX<25)", "osc_fade", {"regime_gate": True}),
 ("AD-roundnumber-sweep", "round-number sweep + reclaim combo", "round_number", {"sweep_confirm": True}),
 ("AD-inside-squeeze-combo", "inside-day breakout within squeeze regime", "inside_bar_break", {"squeeze_gate": True}),
 ("AD-overnight-regime-split", "overnight session signal with vol regime gate", "overnight_split", {"regime_gate": True}),
 ("AD-double-bb-band-trend", "double-Bollinger trend with MA band confirmation", "double_bb", {"ma_band": True}),
 ("AD-gapsurge-valuearea", "gap-go with value-area positioning", "gap_go", {"value_area": True}),
 ("AD-pullback-barrier-layered", "MA pullback with barrier exits + 50/50 layered add", "pullback_ma", {"triple_barrier": True, "layers": 2}),
 ("AD-fx-mom-cost-gate", "FX 12m momentum with hard cost gate", "tsmom_daily", {"cost_gate": True}),
 ("AD-smallcap-liquidity-gate", "T3 small-cap momentum behind liquidity + spread gate (G12)", "tsmom_daily", {"liquidity_gate": True, "universe": "crypto_t3"}),
]

# --------------------------------------------------------------------------
def build():
    books = parse_ledger()
    scenarios = []
    n_ledger = 0
    for b in books:
        raw = b.get("raw")
        if not raw:
            continue
        ids = split_ids(raw)
        book_map = BOOK_MAP.get(b["book"], {})
        for tok in ids:
            if "|" in tok:
                sid, nm = tok.split("|", 1)
            else:
                sid, nm = tok, ""
            n_ledger += 1
            entry = book_map.get(sid)
            if entry is None:      # prefix-level fallback for unmapped ids
                entry = m("N", "AMBIGUOUS", "no authored conversion for this id — flagged, never guessed")
            spec = {
                "id": sid, "name": nm, "book": b["book"], "anchor": b["anchor"],
                "origin": "playbook_candidate",
                "ledger_line": b.get("ledger_line"),
                "source_cite": "Learned4BookBeforeBackTest.md#Book-%d; docs/research/learned/%s.md" % (b["anchor"], b["book"]),
            }
            if entry["kind"] == "X":
                prim = dict(P[entry["value"]])
                prim.update(entry["overrides"])
                spec.update({
                    "exec": True, "primitive": entry["value"], "params": prim,
                    "note": entry.get("note"),
                    "entry_trigger": PRIM_TRIGGER[entry["value"]],
                    "session_window": PRIM_SESSION[entry["value"]],
                    "gate_requirements": ["G5 cost feasibility", "session window", "liquidity gate (T3)"],
                    "sizing_rule": "risk 1% equity / trade; leverage cap 10x; $5 min-notional + $1.40 cost floor",
                })
            elif entry["kind"] == "G":
                spec.update({"exec": False, "route": "battery_gate", "battery_gate": entry["value"],
                             "reason": BATTERY_GATES.get(entry["value"], NON_EXEC["PROCESS"]), "note": entry.get("note")})
            else:
                spec.update({"exec": False, "route": "data_or_policy",
                             "reason_code": entry["value"], "reason": NON_EXEC[entry["value"]],
                             "note": entry.get("note")})
            scenarios.append(spec)

    # curriculum cards
    reg_old = json.loads(REGISTRY_OLD.read_text())
    for rid, (prim, over, note) in CURRICULUM.items():
        old = next((r for r in reg_old["rules"] if r["id"] == rid), {})
        spec = {"id": rid, "name": note, "book": "curriculum_extractions", "anchor": 0,
                "origin": "curriculum_card", "source_cite": "docs/research/curriculum_extractions.md; prior card docs/research/cards/%s.json (R-phase evidence, all RETIRED on merit)" % rid,
                "prior_status_R_phase": old.get("status")}
        if prim:
            params = dict(P[prim]); params.update(over)
            spec.update({"exec": True, "primitive": prim, "params": params,
                         "entry_trigger": PRIM_TRIGGER[prim], "session_window": PRIM_SESSION[prim],
                         "gate_requirements": ["G5 cost feasibility", "session window"],
                         "sizing_rule": "risk 1% equity / trade; leverage cap 10x"})
        else:
            spec.update({"exec": False, "route": "data_or_policy", "reason_code": "MACRO_DATA",
                         "reason": NON_EXEC["MACRO_DATA"]})
        scenarios.append(spec)

    # agent derived
    for sid, desc, prim, over in AGENT_DERIVED:
        params = dict(P[prim]); params.update(over)
        scenarios.append({
            "id": sid, "name": desc, "book": "agent_derived", "anchor": 0,
            "origin": "agent_derived", "source_cite": "doctrine combos from learned files (see learned/*.md)",
            "exec": True, "primitive": prim, "params": params,
            "entry_trigger": PRIM_TRIGGER[prim], "session_window": PRIM_SESSION[prim],
            "gate_requirements": ["G5 cost feasibility", "session window", "liquidity gate (T3)"],
            "sizing_rule": "risk 1% equity / trade; leverage cap 10x",
        })

    exec_n = sum(1 for s in scenarios if s["exec"])
    summary = {
        "generated": "phase2b/B1",
        "ledger_candidates": n_ledger,
        "ledger_books_with_candidates": len(books),
        "ledger_banner_claim": 398,
        "ledger_discrepancy_note": "sum of per-book candidate lines = %d vs banner 398; registry enumerates every listed id (full coverage); discrepancy disclosed, never silently absorbed" % n_ledger,
        "total_scenarios": len(scenarios),
        "executable": exec_n,
        "non_executable": len(scenarios) - exec_n,
        "routes": {},
        "by_origin": {},
        "by_primitive": {},
        "registry_sha256_12": None,
    }
    for s in scenarios:
        key = s.get("route", "executable")
        summary["routes"][key] = summary["routes"].get(key, 0) + 1
        summary["by_origin"][s["origin"]] = summary["by_origin"].get(s["origin"], 0) + 1
        if s["exec"]:
            summary["by_primitive"][s["primitive"]] = summary["by_primitive"].get(s["primitive"], 0) + 1
    blob = json.dumps(scenarios, sort_keys=True).encode()
    summary["registry_sha256_12"] = hashlib.sha256(blob).hexdigest()[:12]

    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / "registry.json").write_text(json.dumps(scenarios, indent=1))
    (OUTDIR / "registry_summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))
    missing = sorted({s["id"] for s in scenarios if s.get("reason_code") == "AMBIGUOUS"})
    print("AMBIGUOUS ids (%d): %s" % (len(missing), ", ".join(missing)))
    return 0


PRIM_TRIGGER = {
 "second_entry": "trend via EMA(close,20); N-th consecutive attempt (N=2) closes beyond prior pullback swing; enter next open",
 "pullback_ma": "trend via EMA(20) slope; price pulls back to EMA +/- 1 ATR then closes back in trend direction; enter next open",
 "ma_gap_test": "price gaps/extends >=0.5 ATR beyond EMA(20) then a bar tests the MA and closes back with trend; enter next open",
 "breakout_pullback": "close breaks Donchian(n=20) extreme; within 12 bars price retests the broken level and holds; enter next open",
 "breakout_donchian": "close breaks Donchian(n=20) high/low with EMA(50) trend filter; enter next open",
 "impulse_pullback": "impulse leg >= 2.0 ATR in trend direction; first controlled pullback bar sequence closes in trend direction; enter next open",
 "spike_channel": "opening spike >= 2.0 ATR then channel; channel-low pullback closes up; enter next open",
 "wedge_reversal": "3 pushes with lower highs/lower lows (or mirror) into a micro trendline; reversal bar closes beyond prior push bar; enter next open",
 "climax_fade": ">=4 consecutive bars, range >= 1.8 ATR, close within 25% of extreme; fade next open (second-entry option waits for retest failure)",
 "range_fade": "20-bar balance range; price touches edge +/- 0.5 ATR with rejection close; fade next open",
 "failure_fade": "range break fails (close back inside within 2 bars); enter against the failed break next open",
 "sweep_reclaim": "price sweeps prior swing extreme by 0.1 ATR then closes back inside the level; enter next open",
 "double_extreme": "two tests of the same extreme within 0.5 ATR tolerance; reversal trigger close; enter next open",
 "inside_bar_break": "inside bar relative to mother bar; break of mother bar high/low; enter on break (stop order fill model)",
 "squeeze_break": "BB(20,2) width percentile <= 25%; break of squeeze envelope; enter next open",
 "orb_session": "session open range (first 30 min); stop-order break of range +/- 0.2 ATR buffer; intraday exit",
 "sr_test_hold": "prior swing level retested within 0.4 ATR and holds (no close beyond); enter next open",
 "shadow_tail": "reversal bar with body <= 35% of range at prior swing extreme; enter next open",
 "belt_hold": "belt-hold bar with body >= 70% of range at swing extreme; enter next open",
 "ma_cross": "EMA(fast) crosses EMA(slow); enter next open; ATR stop",
 "ma_cross_50_200": "EMA(50) crosses EMA(200); enter next open; ATR stop",
 "ewmac_set": "sum of EMA(8/16/32/64) crosses vs EMA(horizon), vol-scaled forecast > 0; enter next open; ATR trail",
 "kama_er": "KAMA(10,2,30) direction flip; enter next open",
 "supertrend": "Supertrend(10,3.0) line flip; enter next open; trail ST line",
 "donchian_adapt": "Donchian(55) break entry, Donchian(20) opposite-side exit; trail",
 "rsi_extreme": "RSI(2) < 10 in EMA(200) uptrend (long) / > 90 downtrend (short); enter next open",
 "osc_fade": "RSI(14) 30/70 fade only when ADX < 25 (range regime); enter next open",
 "filter_rule": "close moves >= 5% above 20-day high (or below low); enter next open",
 "tsmom_daily": "sign of 12m-1m return; position with trend; ATR trail; horizon cap",
 "vol_regime_hold": "realized vol (20d) below/above percentile gate flips exposure; trail",
 "zscore_mr": "z-score(30) beyond +/-2 with mean-reversion entry; exit at z 0.5; stop 3.5",
 "vpa_no_supply": "uptrend (EMA50); down/up bar with narrow spread <= 0.7 ATR and volume < 0.8x MA20 (no supply); enter next open",
 "vpa_climax": "volume >= 2x MA20 with wide spread >= 1.8 ATR climax bar; fade on reversal close",
 "session_momentum": "first r-session-hours return sign with |ret| >= 0.3 ATR; enter and hold to session close",
 "overnight_split": "overnight session return sign; enter at day open; exit at day close",
 "seasonal_month": "long in historically strong months (train-window defined), flat otherwise",
 "triple_screen": "weekly EMA(30) trend; daily stochastic(14) pullback; H1 trigger bar break; enter next open",
 "round_number": "close breaks round-number level (0.01 grid for FX, adaptive for crypto); enter next open",
 "round_number_fade": "price rejects double-zero level (two touches); fade next open",
 "divergence": "price makes new extreme while RSI(14) does not (30-bar window); reversal entry next open",
 "fvg_retrace": "displacement leg >= 1.5 ATR leaves FVG; 50% FVG retrace entry within 40 bars",
 "ob_retest": "displacement leg >= 1.2 ATR leaves opposing candle (OB); retest of OB zone within 48 bars; entry at zone touch",
 "nr_breakout": "Narrowest-range(7) day; break of NR bar high/low next day; enter on break",
 "atr_trail_trend": "EMA(50) trend; entry on trend-continuation close; ATR(14)x2.5 trailing stop",
 "value_zone": "EMA(20) +/- 1 ATR value zone; enter on zone touch with trend close; enter next open",
 "nhnl_bounce": "price bounces off 20-bar high/low pivot band with reversal close; enter next open",
 "double_bb": "BB(20,2) vs BB(20,3) double-band trend/fade modes; enter next open",
 "perfect_order": "MA(20/50/150) stacked in perfect order; enter on pullback to MA(20); enter next open",
 "trend_3rules": "MA(50) slope + higher highs/lows (20 bars) + close beyond MA; pullback entry",
 "profile_extreme_fade": "20-bar profile value-area 90% percentile edge rejection; fade next open",
 "profile_balance_break": "20-bar balance area break with acceptance (2 closes beyond); enter next open",
 "gap_go": "open gaps >= 0.5 ATR beyond prior day range and drives; enter continuation at first bar close; exit day close",
 "open_drive": "first session bar range >= 0.8 ATR closing near extreme; enter continuation; exit day close",
 "kalman_pairs": "Kalman-filter hedge ratio on EURUSD/GBPUSD; z-score of spread beyond +/-2; mean-revert both legs",
 "vol_breakout_lowvol": "range(20) breakout only when vol percentile <= 30; enter next open",
 "stoch_cross_trend": "stochastic(14) cross from extreme in EMA(50) trend; enter next open",
}

PRIM_SESSION = {
 "second_entry": "all sessions", "pullback_ma": "all sessions", "ma_gap_test": "all sessions",
 "breakout_pullback": "all sessions", "breakout_donchian": "all sessions",
 "impulse_pullback": "all sessions", "spike_channel": "day session", "wedge_reversal": "all sessions",
 "climax_fade": "all sessions", "range_fade": "all sessions", "failure_fade": "all sessions",
 "sweep_reclaim": "all sessions", "double_extreme": "all sessions", "inside_bar_break": "all sessions",
 "squeeze_break": "all sessions", "orb_session": "session-open only (first 2 hours)",
 "sr_test_hold": "all sessions", "shadow_tail": "all sessions", "belt_hold": "all sessions",
 "ma_cross": "all sessions", "ma_cross_50_200": "daily close", "ewmac_set": "daily close",
 "kama_er": "all sessions", "supertrend": "all sessions", "donchian_adapt": "daily close",
 "rsi_extreme": "daily close preferred", "osc_fade": "all sessions", "filter_rule": "daily close",
 "tsmom_daily": "daily close", "vol_regime_hold": "daily close", "zscore_mr": "daily close",
 "vpa_no_supply": "all sessions", "vpa_climax": "all sessions",
 "session_momentum": "regular session hours", "overnight_split": "overnight window",
 "seasonal_month": "daily close", "triple_screen": "weekly trend + H1 trigger",
 "round_number": "all sessions", "round_number_fade": "all sessions", "divergence": "all sessions",
 "fvg_retrace": "all sessions", "ob_retest": "all sessions", "nr_breakout": "day open",
 "atr_trail_trend": "all sessions", "value_zone": "all sessions", "nhnl_bounce": "all sessions",
 "double_bb": "all sessions", "perfect_order": "daily close", "trend_3rules": "daily close",
 "profile_extreme_fade": "day session", "profile_balance_break": "day session",
 "gap_go": "session open", "open_drive": "session open", "kalman_pairs": "daily close",
 "vol_breakout_lowvol": "all sessions", "stoch_cross_trend": "all sessions",
}

if __name__ == "__main__":
    raise SystemExit(build())

#!/usr/bin/env python3
"""2I-v14 FORWARD EXECUTOR (V5) — paper engine on VPS, research mode.

Runs the PRE-REGISTERED Track A cells (+ Track B when owner words arrive,
Track C research universe) through the UNCHANGED v10 engine pipeline over
FORWARD bars only (ts >= prereg_v14.json:forward_start_utc), with a
pre-forward warmup context (600 bars) for indicator convergence. Counted
trades require entry ts_in >= forward_start (warmup trades NEVER counted —
AD-017). Engine RISK stays 0.01 (trade-selection basis, Amendment A);
the 0.10% rung applies to SIZING/equity walk only.

Deterministic + idempotent: the whole forward window is recomputed each run
(same code path as v10/v11/v13 evidence); checkpoints track ingestion, not
trade state, so re-runs cannot drift. Counters are recomputed from the full
accepted set each run (never incremented across runs).

Counters: forward_paper_trades (Track A+B, VPS paper = research, V8) and
research_trades (Track C) — NEVER summed with the historical 8,125,655
replays; forward_demo_trades stays 0 (no MT5 demo connection).
"""
from __future__ import annotations

import argparse
import calendar
import gzip
import json
import math
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
_SCRIPT_ROOT = ROOT  # historical engine data always read from the script's repo
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb  # noqa: E402
import p2b_primitives as prim  # noqa: E402
import v33_conventions as cc  # noqa: E402 (3M IA0 corrected conventions, prereg 1a448c0)
import v46_families as ff46  # noqa: E402 (3L IB1 NEW 51 families, prereg 5b2115b33df399f1)
import v48_families as ff48  # noqa: E402 (3M v38 MB1 NEW 24 families, prereg f4b8f31b0045d7ec)
import v48_regime_mc as rmc  # noqa: E402 (3M v38 MC deterministic regime class, prereg e9110f2f757aeff3)
import v49_families as ff49  # noqa: E402 (3N v39 IB1 NEW 24 families, prereg b577f4119161ea8e)
import v471_families as ff471  # noqa: E402 (v47.1 UG1 J-series 16 families, prereg ca2a6bff4eb5a59b, commit e70649a BEFORE run)
import v48_families_k as ffk48  # noqa: E402 (v48 VE1 K-series 16 families, prereg 23f43a0aa70454d3, commit 98da4f5 BEFORE run; v49.1 WA0 BIND AK)
import v49_families_m as ffm49  # noqa: E402 (v49.1 WH2 O-series 16 families, prereg v49_wh2_mining_prereg_m1.json sha16 cb66f2894ea04ad8 commit 7313d2c BEFORE run; v50.1 XA0 BIND AO)
import v49_regime_nc as rnc  # noqa: E402 (3N v39 IC deterministic ADX-state regime class, prereg 8baf3e2a0a1ce901)

FWD = ROOT / "data" / "forward"
SHADOW_DIR = FWD / "shadow"  # v45.1 GB1 (R52): shadow-demo namespace (uncounted)
SHADOW_EMITTED = SHADOW_DIR / "emitted.json"
DEMO_EQUITY = 3000.0
DAY = 86400
LIMITS = {"max_concurrent_symbols": 3, "max_entries_per_utc_day": 7,
          "pause_after_consecutive_losses": 3,
          "kill_switch_dd_pct_at_rung": 15.0}
TRACK_A_IDS = ["V10-017850", "V10-017900", "V10-017853"]
# v27.1 Track E (regime/session-gated variants) — pre-registered AFTER full P1-P5 gate
# (docs/preregistration/trackE_v27.md; gate artifacts data/battery/tracke_b2_sweep.json;
# shuffle-attribution leg PASSED for these 5, unlike B1 near-bar candidates). Cells start
# accruing at their OWN forward_start (first executor cycle after device tarball refresh
# containing these ids); never retroactive; never summed with historical 8,125,655.
TRACK_E_IDS = ["V10-023912", "V10-024378", "V10-005713", "V10-016567", "V10-002209"]
# v28.1 INTEGRITY FIX (disclosed, verbatim in checkpoint + TG): trackE_v27.md registers
# Track E forward_start = "first executor cycle after the next device tarball refresh;
# nothing before that counts". Mechanics previously reused the GLOBAL v14 forward_start
# (2026-12-12T16:53:54Z) for Track E trades -> ~4 trades with entries PRE-dating the Track E
# pre-registration commit (2026-12-16T20:50:08Z) were counted for ~2 cycles. Fix bounds
# Track E trades to the refresh cycle below. Rules/params/costs UNCHANGED (counting
# integrity only; counters recomputed from accepted set each run by design).
TRACK_E_FORWARD_START_UTC = "2026-12-16T21:29:11Z"  # first executor cycle after v28.1 refresh
TRACK_E_FWD_START = __import__("calendar").timegm(time.strptime(TRACK_E_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
# v31 F4 ENQUEUE TRACK F (owner word F4 ENQUEUE TRACK F, 2026-12-17; terms per
# docs/preregistration/trackF_v28.md — 5 m5 mining survivors, BH-FDR-controlled over 836
# trials, data/battery/v28_d2_mining.json). Scenario objects are built from the registry
# family defs EXACTLY as mining built them (session=all regime=all intel_gate=none;
# params + tf=m5) — same eval path, NO re-fit, NO rule change (R15). Own forward_start:
# first executor cycle after the v31 refresh; UNBOUND (count 0) until that cycle timestamp
# is observed verbatim in the executor log and committed (lesson-26 mechanical bound,
# Track E v28.1 integrity-fix precedent). Never retroactive; never summed with the
# historical 8,125,655 replays; FULL B6 bar + n>=30/cell verdict gate + C3 PBO-aware
# gate UNCHANGED; forward m5 bars = Yahoo FX feed (engine counted source = exchange, R9;
# mining feed was histdata m1->m5 resample — source difference disclosed).
TRACK_F_SPEC = [
    ("TRACKF-001-EWMAC-EURJPY", "ewmac_set__p0__R3__long", "EURJPY"),
    ("TRACKF-002-PEF-AUDJPY", "profile_extreme_fade__p1__be1r_t__long", "AUDJPY"),
    ("TRACKF-003-PEF-CHFJPY", "profile_extreme_fade__p1__be1r_t__long", "CHFJPY"),
    ("TRACKF-004-PEF-GBPCHF", "profile_extreme_fade__p1__be1r_t__long", "GBPCHF"),
    ("TRACKF-005-PEF-USDJPY", "profile_extreme_fade__p1__be1r_t__long", "USDJPY"),
]
TRACK_F_IDS = [x[0] for x in TRACK_F_SPEC]
TRACK_F_FORWARD_START_UTC = "2026-12-17T09:32:37Z"  # v31 F4 bind: first executor cycle after the v31 refresh (observed verbatim in device executor.log at 09:32:37Z)
TRACK_F_FWD_START = (calendar.timegm(time.strptime(TRACK_F_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                     if TRACK_F_FORWARD_START_UTC else None)
# v32.1 H3 ENQUEUE TRACK G (owner word REHYDRATE H3 + AUTHORIZE META-LABEL PREREG,
# 2026-12-17; terms per docs/preregistration/trackG_metalabel_v32.md).
# Meta-label filter: logistic model trained on histdata 2024-2025 m15 with bar-OOS split
# + 64-entry boundary purge; theta=0.55 selected on TRAIN folds only; gate PASSED
# (pooled base PF 1.4089 n=4910 -> filtered PF 2.2372 n=976, expR +1.0941, DD 8.88%,
# cost2x robust, shuffle-attribution clean, p=0.0 both symbols, BH 2/2;
# data/battery/v32_ghij_gates.json + v32_trackG_model_params.json). Weights PINNED
# below verbatim (no re-fit on device, R10/R15: filter acts on ENTRY only, exits
# unchanged). Own forward_start: UNBOUND (count 0) until the first executor cycle
# after this patch is observed verbatim in executor.log and committed (lesson-26
# mechanical bound, Track E v28.1 / Track F v31 precedent). Never retroactive; never
# summed with the historical 8,125,655 replays; FULL B6 bar + n>=30/cell verdict gate
# + C3 PBO-aware gate UNCHANGED. Feature burn-in uses the same 600-bar warmup context
# as every registered cell (disclosed).
TRACK_G_MODEL = {
    "XAUUSD": {
        "w": [-0.063311, -0.046491, 0.023445, 0.102970, 0.228212],
        "mu": [0.493005, 0.403979, 1.060236, 0.350898, 0.478625],
        "sd": [0.436392, 0.328927, 0.237893, 0.936414, 0.128298],
        "theta": 0.55, "n_train": 4289,
    },
    "XAGUSD": {
        "w": [-0.004078, -0.007137, 0.016637, 0.087208, 0.136983],
        "mu": [0.391914, 0.414388, 0.982324, 0.321103, 0.460444],
        "sd": [0.432459, 0.348807, 0.217430, 0.947044, 0.120570],
        "theta": 0.55, "n_train": 8558,
    },
}
TRACK_G_SPEC = [
    ("TRACKG-001-ML-XAUUSD", "pullback_ma__p1__be1r_t__long", "XAUUSD", "m15"),
    ("TRACKG-002-ML-XAGUSD", "pullback_ma__p1__be1r_t__long", "XAGUSD", "m15"),
]
TRACK_G_IDS = [x[0] for x in TRACK_G_SPEC]
# v41.1 CA7 (owner word RECLASSIFY G RESEARCH, 2026-12-18; R47): Track G is
# reclassified RESEARCH — NOT COUNTED. Evidence: v40 BA5 power table (G verdict
# ETA 2028-01 for the XAG cell at 0.078 kept-trades/d; XAU cell 0 entries
# post-bind = DATA-STARVED); forward keep-rate drought (0/3 kept, binomial
# p=0.58 — not evidence against, but not evidence for either); historical side
# remains ROBUST 5/5 (v38 AD2). Data continues to accrue (research value,
# per-trade ledgers stay on, R36); the cells are excluded from counted verdict
# accounting (n>=30 gates, CONFIRM/REJECT paths, auto-fire) and from any
# promotion book. NOT a retirement: counters keep emitting (transparency),
# re-classification back to counted requires an explicit owner word.
TRACK_G_STATUS = "RESEARCH"  # owner word v41.1 RECLASSIFY G RESEARCH (R47); was counted
_TRACK_G_H1_CACHE: dict = {}  # per-cycle h1 series cache (perf only; values identical)
TRACK_G_FORWARD_START_UTC = "2026-12-17T13:13:52Z"  # v32.1 H3 bind: first executor cycle after the Track G patch (observed verbatim in device executor.log at 13:13:52Z: "47 scenarios (A 3 / B 14 / E 5 / F 5 / G 2 / C 18) ... g_bound=UNBOUND")
TRACK_G_FWD_START = (calendar.timegm(time.strptime(TRACK_G_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                     if TRACK_G_FORWARD_START_UTC else None)
# v34.1 Z2 ENQUEUE TRACK K + H34 (owner word MULTI-CANDIDATE MINING, 2026-12-18;
# terms per docs/preregistration/trackK_metalabel_v34.md + trackH34_regimealloc_v34.md).
# Track K = Track G meta-label architecture on NEW pre-registered bases (mining harness
# scripts/v34_z2_mine.py, artifact data/battery/v34_z2_mining.json; trial gates passed:
# K1 filt PF 1.6198 n=544 vs base 0.8275, cost2x 1.5754, shuffle collapse, p 5.3e-05;
# K3 filt PF 1.9166 n=1071 vs base 1.4426, cost2x 1.8514, shuffle clean, p 0.0;
# BH within K: rank 3/6 rejected). SHORT features MIRRORED per pre-reg
# (f4 = -sign(h1 ema50 slope); f5 = clip((70-rsi)/20,0,3)/3). Weights PINNED verbatim
# (no on-device fit, R10); filter ENTRY-side only (R15); exits unchanged. H34 =
# klass-regime rule (divergence meanrev long kept ONLY when entry-bar ADX < 25, regs 0/2;
# cond PF 2.2489 n=75 vs uncond 1.7724, cost2x 1.8711, shuffle clean, p 0.0119, BH 5/8).
# Own forward_start: UNBOUND (count 0) until the first executor cycle after this patch
# is observed verbatim in executor.log and committed (lesson-26 mechanical bind, Track
# E/F/G precedent). Never retroactive; never summed with historical 8,125,655; FULL B6
# bar + n>=30/cell verdict gate + C3 PBO-aware gate + R14 (B4 PBO 0.705) UNCHANGED.
TRACK_K_MODEL = {
    "TRACKK-001-ML-SHORT-XAUUSD": {
        "w": [-0.035252, -0.012204, -0.081876, 0.233904, 0.154213],
        "mu": [0.523890, 0.392515, 1.091577, 0.155614, 0.467009],
        "sd": [0.437643, 0.322688, 0.247776, 0.987818, 0.132627],
        "theta": 0.55, "side": -1,
    },
    "TRACKK-002-ML-XAUUSD": {
        "w": [-0.059041, -0.044801, 0.025038, 0.105216, 0.228249],
        "mu": [0.493984, 0.403825, 1.061578, 0.346599, 0.477826],
        "sd": [0.436199, 0.328701, 0.238585, 0.938013, 0.128600],
        "theta": 0.50, "side": 1,
    },
}
TRACK_K_SPEC = [
    ("TRACKK-001-ML-SHORT-XAUUSD", "pullback_ma__p1__be1r_t__short", "XAUUSD", "m15"),
    ("TRACKK-002-ML-XAUUSD", "pullback_ma__p0__be1r_t__long", "XAUUSD", "m15"),
]
TRACK_K_IDS = [x[0] for x in TRACK_K_SPEC]
TRACK_K_FORWARD_START_UTC = "2026-12-17T20:15:24Z"  # v34.1 Z2 bind: first post-patch cycle observed verbatim in device executor.log at 20:15:24Z ("50 scenarios (A 3 / B 14 / E 5 / F 5 / G 2 / K 2 / H34 1 / C 18) ... k_bound=UNBOUND, h34_bound=UNBOUND")
TRACK_K_FWD_START = (calendar.timegm(time.strptime(TRACK_K_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                     if TRACK_K_FORWARD_START_UTC else None)
TRACK_H34_SPEC = [
    ("TRACKH34-001-REGDIV-XAGUSD", "divergence__p0__be1r_t__long", "XAGUSD", "m15"),
]
TRACK_H34_IDS = [x[0] for x in TRACK_H34_SPEC]
TRACK_H34_KEEP_REGS = (0, 2)  # meanrev klass kept ONLY outside trend regime (pre-reg)
TRACK_H34_FORWARD_START_UTC = "2026-12-17T20:15:24Z"  # v34.1 Z2 bind: same first post-patch cycle (lesson-26 mechanical bind, E/F/G precedent)
TRACK_H34_FWD_START = (calendar.timegm(time.strptime(TRACK_H34_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                       if TRACK_H34_FORWARD_START_UTC else None)
# v36 AC1 ENQUEUE TRACK L2 (owner word ENQUEUE TRACK L2, 2026-12-18; terms per
# docs/preregistration/trackL2_htfalign_v35.md): HTF h1 slope-confirmation variant on
# registry cell V10-017853 (pullback_ma__p1__be1r_t__long, XAUUSD m15, session kill_ny,
# regime all, intel_gate none — registry_v10 unchanged). The ONLY change vs the base cell:
# at the entry bar require sign(EMA50 slope of H1 close) == +1 (long side), where slope =
# sign(ema50[t]-ema50[t-1]) on the H1 series, aligned by entry ts (searchsorted, forward-
# fill semantics identical to the v32/v34 HTF feature f4). No other parameter change; no
# exit change (R15); costs = v10 CostEngine unchanged. Gate PASSED pre-enqueue (frozen,
# method d806332 committed BEFORE evaluation): filt OOS PF 1.9390 n=147 vs base 1.4540
# n=187, DD 3.63% @0.10% rung, cost2x PF 1.8674 expR +0.8282, shuffle PF 1.6464 < 1.9390,
# p_t 0.001486, BH-reject within the declared 24-trial family (rank 13/20 valid).
# Scenario object = registry entry of V10-017853 COPIED VERBATIM with ONLY the id changed
# (masks/params/exit identical). Own counter track_l2_trades_forward; own forward_start
# UNBOUND (count 0) until the first post-patch cycle is observed verbatim in executor.log
# and committed (lesson-26 mechanical bind, Track E/F/G/K/H34 precedent). Never retroactive;
# never summed with the historical 8,125,655 replays; FULL B6 bar + n>=30/cell verdict gate
# + C3 PBO-aware gate UNCHANGED; verdict path P1 SPRT (bounds +3.466/-1.585, min-n30,
# DD-breach=reject) UNCHANGED.
TRACK_L2_BASE_ID = "V10-017853"
TRACK_L2_IDS = ["TRACKL2-001-HTF-XAUUSD"]
TRACK_L2_FORWARD_START_UTC = "2026-12-17T21:35:08Z"  # v36 AC1 bind: first post-patch cycle observed verbatim in device executor.log at 21:35:08Z ("51 scenarios (A 3 / B 14 / E 5 / F 5 / G 2 / K 2 / H34 1 / L2 1 / C 18) ... l2_bound=UNBOUND"; lesson-26 mechanical bind, Track E/F/G/K/H34 precedent)
TRACK_L2_FWD_START = (calendar.timegm(time.strptime(TRACK_L2_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_L2_FORWARD_START_UTC else None)
# v36 AC2 ENQUEUE TRACK M + N (owner conditional "enqueue if gate pass", 2026-12-18;
# terms per docs/preregistration/trackM_range_xau_v36.md + trackN_cot_xag_v36.md; mining
# artifact data/battery/v36_ac2_mine.json, family N=10 frozen before evaluation, BH
# rejected rank 7/9).
# Track M = range-ADX variant on registry cell V10-002209 (breakout_pullback__p1__be1r_t__long,
# XAUUSD m30, session all, regime range — registry mask STAYS): at entry bar require the
# frozen ADX class reg==2 (ADX14<20, same classification as Tracks G/H34/AB4); ADX NaN
# = dropped (conservative). Gate evidence: filt OOS PF 3.0388 n=52 vs base 2.3553 n=63,
# p_t 0.001823, BH-reject TRUE, cost2x + shuffle legs pass.
# Track N = COT z-alignment gate on registry cell V10-024378 (trend_3rules__p1__R3__long,
# XAGUSD m30): intel_gate none -> CGATE (the ENGINE's existing gate, semantics verbatim
# from vb.gate_filter: keep iff side*z(contract at entry)>0; missing COT = dropped).
# Gate evidence: gated OOS PF 5.3889 n=110 vs base 4.4593 n=301, p_t 0.0, BH-reject TRUE.
# Scenario objects = registry entries COPIED VERBATIM with ONLY the id changed (N also
# sets intel_gate=CGATE — the pre-registered change). Own counters track_m_/track_n_
# trades_forward; own forward_start UNBOUND (count 0) until the first post-patch cycle
# is observed verbatim in executor.log and committed (lesson-26 mechanical bind, Track
# E/F/G/K/H34/L2 precedent). Never retroactive; never summed with the historical
# 8,125,655 replays; FULL B6 bar + n>=30/cell verdict gate + C3 PBO-aware gate + R14
# rider UNCHANGED; verdict path P1 SPRT (bounds +3.466/-1.585, min-n30, DD-breach=reject,
# sigma default 3.0) UNCHANGED; entry-side only (R15).
TRACK_M_BASE_ID = "V10-002209"
TRACK_M_IDS = ["TRACKM-001-RNG2-XAUUSD"]
TRACK_M_FORWARD_START_UTC = "2026-12-17T21:52:16Z"  # v36 AC2 bind: first post-patch cycle observed verbatim in device executor.log at 21:52:16Z ("53 scenarios (A 3 / B 14 / E 5 / F 5 / G 2 / K 2 / H34 1 / L2 1 / M 1 / N 1 / C 18) ... m_bound=UNBOUND, n_bound=UNBOUND"; lesson-26 mechanical bind, Track E/F/G/K/H34/L2 precedent)
TRACK_M_FWD_START = (calendar.timegm(time.strptime(TRACK_M_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                     if TRACK_M_FORWARD_START_UTC else None)
TRACK_N_BASE_ID = "V10-024378"
TRACK_N_IDS = ["TRACKN-001-COT-XAGUSD"]

# v39.1 AE4 ENQUEUE TRACK P + TRACK R (owner word NEW-FEATURE MINING, 2026-12-18; terms per
# docs/preregistration/trackP_leadlag_xau_v39.md + trackR_leadlag_xag_v39.md; survivors of the
# FROZEN pre-registration data/preregistration/v39_mining_prereg.json sha16
# ab0661bac577e3e2: F2-V10-017853-k24 filt n=131 PF 1.9357 (XAG h1 24h-ret trend alignment
# on V10-017853) and F1-V10-017850-k24 filt n=76 PF 16.3527 (XAU h1 24h-ret trend alignment
# on V10-017850). Deterministic entry-side filters, NO learned weights, exits unchanged
# (R15). Track Q survivor (F3 UPX-inverse) NOT enqueued: forward feature unavailable
# (EURUSD/GBPUSD/USDCAD/USDCHF h1 not in collector universe) - research-only, disclosed.
# Own forward_start: UNBOUND (count 0) until the first executor cycle after this patch is
# observed verbatim in executor.log (lesson-26 mechanical bind). Never retroactive; never
# summed with the historical 8,125,655 replays; FULL B6 bar + n>=30/cell verdict gate +
# C3 PBO-aware gate + R14 rider UNCHANGED.
TRACK_P_IDS = ["TRACKP-001-LL2-XAUUSD"]
TRACK_P_BASE_ID = "V10-017853"
TRACK_R_IDS = ["TRACKR-001-LL2-XAGUSD"]
TRACK_R_BASE_ID = "V10-017850"
# v39.1 BIND PIN (lesson-26): first post-patch cycle observed verbatim in device
# executor.log at 2026-12-18T09:55:01Z ("41 scenarios (... P 1 / R 1 ...) p_bound=UNBOUND");
# nothing before that ts counts for Track P/R (mechanical bind, v32.1 precedent).
TRACK_P_FORWARD_START_UTC = "2026-12-18T09:55:01Z"
TRACK_R_FORWARD_START_UTC = "2026-12-18T09:55:01Z"
TRACK_P_FWD_START = (calendar.timegm(time.strptime(TRACK_P_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                     if TRACK_P_FORWARD_START_UTC else None)
TRACK_R_FWD_START = (calendar.timegm(time.strptime(TRACK_R_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                     if TRACK_R_FORWARD_START_UTC else None)
TRACK_PR_LL_K_BARS = 24  # pre-registered k=24 (v39 mining prereg F1/F2 survivors)
_TRACK_PR_H1_CACHE: dict = {}  # per-cycle h1 feature cache (perf only; values identical)

# v313l IE1 ENQUEUE TRACK Z (PHASE 3L owner word DEEP RESEARCH / GATE-FIRE MONITORING;
# terms per docs/preregistration/trackZ_refstate_v313l.md; survivors of the committed
# prereg docs/preregistration/v313l_regime_prereg_ie1.json (13f14a6 + amendment c21b26b):
# the 2 BH-FDR survivors of the N=12 market-wide reference-state POOLED grid are BOTH
# GMM ref-state s2 on tsmom_daily__p0__R4__long d1 metals (XAUUSD slice n=120 WR .7333
# PF 10.1796 DD 6.81 / XAGUSD slice n=108 WR .8333 PF 23.6509 DD 7.77; pooled n=228
# WR .7807 PF 15.0630 exp_R +2.3795; OOS n=127 PF 8.5452 WR .7008; sign-flip
# p=0.000999; BH-FDR q=0.10 reject over ALL 12). Lineage DISCLOSED: the two survivors
# are ONE underlying strategy (tsmom d1 long metals + GMM ref-state s2 gate) with two
# exit variants (base vs horizon_cap=126) - staged as ONE candidate family, no
# inflation. Cells carry the family config VERBATIM (regime=all, intel_gate=none,
# Track-F builder pattern) + the FROZEN entry gate: XAUUSD_d1 reference GMM state at
# entry == 2, params PINNED in data/scenarios/trackz_gmm_ref_v313l.json (sha16
# a7b30f6e7a85f0df; refit reproduces the frozen 3K artifact v313k_ia1_states.npz
# 625/625 - deterministic, no on-device refit, no lookahead). Entry-side only (R15);
# exits unchanged; per-cell n>=30 verdict gate + FULL B6 bar + C3 PBO-aware gate +
# R14 rider UNCHANGED. Own forward_start UNBOUND (count 0) until the first executor
# cycle after this patch is observed verbatim in executor.log (lesson-26 mechanical
# bind). Never retroactive; never summed with the historical 8,125,655 replays.
TRACK_Z_IDS = ["TRACKZ-001-GS2-XAUUSD", "TRACKZ-002-GS2-XAGUSD"]
TRACK_Z_FAM = "tsmom_daily__p0__R4__long"
TRACK_Z_SYMS = ["XAUUSD", "XAGUSD"]
TRACK_Z_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle (lesson-26)
TRACK_Z_FWD_START = (calendar.timegm(time.strptime(TRACK_Z_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                     if TRACK_Z_FORWARD_START_UTC else None)
_TRACK_Z_PARAMS_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "scenarios" / "trackz_gmm_ref_v313l.json"
_TRACK_Z_STATE_CACHE: dict = {}  # per-cycle reference state cache (perf only; values identical)

# v313l IE3 ENQUEUE TRACK W (PHASE 3L owner word DEEP RESEARCH / MINING; terms per
# data/preregistration/trackw_cells_v313l.json sha16 87a87c234cafba77, frozen; survivors
# of the committed mining prereg data/preregistration/v313l_mining_prereg_ie3.json
# (9076012 + amendments ac98157/N=228): the 47 BH-FDR survivors (alpha 0.05 across ALL
# 228 declared tests) of the 6-registry-base x 16-family entry-filter grid, enumerated
# in the prereg's mechanical order (NO selection). Gates VERBATIM v36/v39 (filt.n>=50,
# filt.pf>=1.5 AND >=1.2*base.pf, dd<=15, cost-2x pf>=1.5 expR>0, shuffle.pf<filt.pf,
# p_t<=0.05, BH reject). CAVEATS DISCLOSED: 2024-25 metals-bull regime concentration;
# filters inherit base edge (shuffle leg weak at high keep rates); STAGING != PROMOTION
# (R25). Each cell = its registry base scenario copied VERBATIM + the FROZEN entry-side
# filter applied in the cycle loop (R15; predicates identical to the miner, parity-tested
# by tests/test_v313l_trackw.py against the mining output). Own forward_start UNBOUND
# (lesson-26) until the first post-patch cycle is observed verbatim; never retroactive;
# never summed with the historical 8,125,655 replays; per-cell n>=30 verdict gate + FULL
# B6 + C3 PBO-aware + R14 rider UNCHANGED.
# 3M IA0 REMEDIATION (prereg docs/preregistration/v33_remediation_prereg_ia0.json,
# commit 1a448c0 BEFORE run): spec v2 = mechanical survivor re-derivation under the
# corrected completed-bar conventions (C1 filters; C2 bias-at-entry rows for the ONE
# bias-d1 base V10-005713; GP/SE/DW verbatim-safe). Supersedes the 3L v1 spec
# (sha16 87a87c234cafba77) whose searchsorted-right-1 filters included the bar
# CONTAINING the entry (incomplete => future close/ADX/EMA; 3M_00 disclosure).
# Cells loaded from the frozen spec file (single source of truth; fail-closed).
# All cells remain UNBOUND (lesson-26) - zero counted trades existed under v1.
_TRACK_W_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackw_cells_v313l_v2.json"
_TRACK_W_SPEC = json.loads(_TRACK_W_SPEC_PATH.read_text())
TRACK_W_IDS = [c["id"] for c in _TRACK_W_SPEC["cells"]]
TRACK_W_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}
                      for c in _TRACK_W_SPEC["cells"]}

TRACK_W_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle (lesson-26)
TRACK_W_FWD_START = (calendar.timegm(time.strptime(TRACK_W_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                     if TRACK_W_FORWARD_START_UTC else None)
_TRACK_W_SERIES_CACHE: dict = {}  # per-cycle feature series cache (perf only)
_TRACK_W_IDS_SET = set(TRACK_W_IDS)

# v33 IA1 ENQUEUE TRACK V (owner word AUTHORIZE MINING N=500+ / 4-CYCLE DEEP RESEARCH,
# PHASE 3M v33; terms per docs/preregistration/v33_mining_prereg_ia1.json sha-logged
# 0dfb34f + amendment 2c0e080, committed BEFORE run R13). 38 entirely NEW filter
# families (PA..QL) on the 6 registry bases; N=606 disclosed; BH-FDR alpha 0.05 across
# ALL 606 => 46 survivors (7.6% yield) => Track V staged (mechanical prereg
# enumeration order, NO selection). CORRECTED completed-bar conventions (C1) from the
# first line - predicates live in v33_conventions.fam_cond, SHARED with the miner
# (parity by construction; full parity also asserted per-cell by tests).
# Bias-d1 base V10-005713 rows replay under C2 bias-at-entry (same as miner evidence;
# bound tracks keep engine semantics UNCHANGED, R10/R50). Own forward_start UNBOUND
# (lesson-26) until the first post-patch cycle is observed verbatim and committed.
# Never retroactive; never summed with the historical 8,125,655 replays; per-cell
# n>=30 verdict gate + FULL B6 + C3 PBO-aware + R14 rider UNCHANGED.
_TRACK_V_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackv_cells_v33.json"
_TRACK_V_SPEC = json.loads(_TRACK_V_SPEC_PATH.read_text())
TRACK_V_IDS = [c["id"] for c in _TRACK_V_SPEC["cells"]]
TRACK_V_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}
                      for c in _TRACK_V_SPEC["cells"]}
TRACK_V_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle (lesson-26)
TRACK_V_FWD_START = (calendar.timegm(time.strptime(TRACK_V_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                     if TRACK_V_FORWARD_START_UTC else None)
_TRACK_V_SERIES_CACHE: dict = {}  # per-cycle feature series cache (perf only)
_TRACK_V_IDS_SET = set(TRACK_V_IDS)

# v33 IB1 ENQUEUE TRACK X (owner word AUTHORIZE MICROSTRUCTURE V4; terms per
# docs/preregistration/v33_micro_prereg_ib1.json sha-logged 49fc4fb, committed BEFORE
# run R13). Crypto BTCUSDT/ETHUSDT h1 registry bases x 5 device-computable
# microstructure filter families, N=240 eligible + BH-FDR alpha 0.05 => 2 survivors
# (MC funding-bottom-tercile on ONE strategy lineage: BTCUSDT h1
# atr_trail_trend__p1__R3__short, ids V10-000611/V10-000612 differ ONLY in
# intel_gate - ONE lineage staged as 2 cells, disclosed verbatim, no inflation).
# Taker/OBI families RESEARCH-ONLY (device stores carry NO taker columns - NEVER
# staged). Filter: last 8h funding observation at/before entry (predetermined, no
# lookahead) in the BOTTOM tercile of its trailing-90-obs window - computable from
# data/universe/funding_history_v10.json which SHIPS in-repo (already used by the
# cost engine). Own forward_start UNBOUND (lesson-26). Never retroactive; never
# summed with the historical 8,125,655 replays; per-cell n>=30 verdict gate + FULL
# B6 + C3 PBO-aware + R14 rider UNCHANGED.
_TRACK_X_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackx_cells_v33.json"
_TRACK_X_SPEC = json.loads(_TRACK_X_SPEC_PATH.read_text())
TRACK_X_IDS = [c["id"] for c in _TRACK_X_SPEC["cells"]]
TRACK_X_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}
                      for c in _TRACK_X_SPEC["cells"]}
TRACK_X_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle (lesson-26)
TRACK_X_FWD_START = (calendar.timegm(time.strptime(TRACK_X_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                     if TRACK_X_FORWARD_START_UTC else None)
_TRACK_X_IDS_SET = set(TRACK_X_IDS)

# ---------------------------------------------------------------------------
# v32.1 2W LB1 ENQUEUE TRACK AG (owner word DEEP RESEARCH meta-label + triple-
# barrier, 2026-12-20; prereg 472a965 + amendment 1 a0236d2 BEFORE run R13;
# run a35163e; N=18 mechanical 6 registry bases x TL1/TL2/TL3 barrier configs;
# 3 BH-FDR survivors). Meta-label filter predicting P(triple-barrier win):
# TB labels TRAIN-ONLY (forward keep-rule = features+model only => R45
# forward-computable); features f1-f5 = Track-G-arch family shape under C1/C2
# corrected conventions; p = sigmoid((X-mu)/sd @ w) >= theta; params FROZEN
# (NO device refit). UNBOUND (lesson-26). Never retroactive; never summed with
# the historical 8,125,655 replays; per-cell n>=30 verdict gate + FULL B6 +
# C3 PBO-aware + R14 rider UNCHANGED.
_TRACK_AG_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackag_cells_v321.json"
_TRACK_AG_SPEC = json.loads(_TRACK_AG_SPEC_PATH.read_text())
TRACK_AG_IDS = [c["id"] for c in _TRACK_AG_SPEC["cells"]]
TRACK_AG_CELL_BY_ID = {c["id"]: c for c in _TRACK_AG_SPEC["cells"]}
TRACK_AG_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle (lesson-26)
TRACK_AG_FWD_START = (calendar.timegm(time.strptime(TRACK_AG_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_AG_FORWARD_START_UTC else None)
_TRACK_AG_IDS_SET = set(TRACK_AG_IDS)
_TRACK_AG_SERIES_CACHE: dict = {}

# ---------------------------------------------------------------------------
# 3L IB1/IB3 ENQUEUE TRACK Y (owner word MASSIVE MINING (500+ candidates),
# 2026-12-20; prereg 5b2115b33df399f1 commit a77aa9b BEFORE run R13; run
# d7bbafa; N=612 mechanical = 51 NEW families (tags RA..RZ + SA..SZ minus SE,
# zero-collision vs 61 prior tags) x 2 ks x 6 SAME registry metals bases;
# gates VERBATIM frozen + shuffle seed 1234 + BH-FDR alpha 0.05 across ALL
# 612 => 59 survivors). Metals volume ABSENT (v=0) => NO volume predicate in
# the grid (disclosed); predicates = v46_families.fam_cond SHARED with miner
# (parity by construction + per-cell tests). C1/C2 corrected conventions
# from the first line. UNBOUND (lesson-26). Never retroactive; never summed
# with the historical 8,125,655 replays; per-cell n>=30 verdict gate + FULL
# B6 + C3 PBO-aware + R14 rider UNCHANGED; staging != promotion (R25).
_TRACK_Y_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "tracky_cells_v46.json"
_TRACK_Y_SPEC = json.loads(_TRACK_Y_SPEC_PATH.read_text())
TRACK_Y_IDS = [c["id"] for c in _TRACK_Y_SPEC["cells"]]
TRACK_Y_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}
                      for c in _TRACK_Y_SPEC["cells"]}
TRACK_Y_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle (lesson-26)
TRACK_Y_FWD_START = (calendar.timegm(time.strptime(TRACK_Y_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                     if TRACK_Y_FORWARD_START_UTC else None)
_TRACK_Y_SERIES_CACHE: dict = {}  # per-cycle feature series cache (perf only)
_TRACK_Y_IDS_SET = set(TRACK_Y_IDS)

# 3M v38 MB1/MB3 ENQUEUE TRACK AA (owner word MASSIVE MINING 500+ candidates,
# 2026-12-20; prereg f4b8f31b0045d7ec commit ed155ff BEFORE run R13; N=576
# mechanical = 24 NEW families (tags TA..TZ minus TF/TG, zero-collision vs 116
# prior tags) x 4 ks x 6 SAME registry metals bases; gates VERBATIM frozen +
# shuffle seed 1234 + BH-FDR alpha 0.05 across ALL 576 => 10 survivors).
# Metals volume ABSENT (v=0) => NO volume predicate in the grid (disclosed);
# predicates = v48_families.fam_cond SHARED with miner (parity by construction
# + per-cell tests). C1/C2 corrected conventions from the first line. UNBOUND
# (lesson-26). Never retroactive; never summed with the historical 8,125,655
# replays; per-cell n>=30 verdict gate + FULL B6 + C3 PBO-aware + R14 rider
# UNCHANGED; staging != promotion (R25).
_TRACK_AA_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackaa_cells_v48.json"
_TRACK_AA_SPEC = json.loads(_TRACK_AA_SPEC_PATH.read_text())
TRACK_AA_IDS = [c["id"] for c in _TRACK_AA_SPEC["cells"]]
TRACK_AA_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}
                       for c in _TRACK_AA_SPEC["cells"]}
TRACK_AA_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle (lesson-26)
TRACK_AA_FWD_START = (calendar.timegm(time.strptime(TRACK_AA_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_AA_FORWARD_START_UTC else None)
_TRACK_AA_SERIES_CACHE: dict = {}  # per-cycle feature series cache (perf only)
_TRACK_AA_IDS_SET = set(TRACK_AA_IDS)

# 3M v38 MC2 ENQUEUE TRACK AB (owner word DEEP REGIME RESEARCH, 2026-12-20;
# prereg e9110f2f757aeff3 commit bcc63dd BEFORE run R13; N=48 mechanical = 6 SAME
# registry metals bases x 2 states x 2 modes x 2 windows; DETERMINISTIC rolling
# ATR14 pctile(300) states - NO model params (unlike 3M IA2/3L IC2 frozen
# GMM/HMM classes whose survivors were RESEARCH-ONLY); gates VERBATIM frozen +
# BH-FDR alpha 0.05 across ALL 48 => 1 survivor). MC2 target 2-3 => 1 enqueued,
# honest shortfall disclosed. UNBOUND (lesson-26). Never retroactive; never
# summed with the historical 8,125,655 replays; per-cell n>=30 verdict gate +
# FULL B6 + C3 PBO-aware + R14 rider UNCHANGED; staging != promotion (R25).
_TRACK_AB_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackab_cells_v48.json"
_TRACK_AB_SPEC = json.loads(_TRACK_AB_SPEC_PATH.read_text())
TRACK_AB_IDS = [c["id"] for c in _TRACK_AB_SPEC["cells"]]
TRACK_AB_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "state": c["state"],
                                 "mode": c["mode"], "F": c["F"]}
                       for c in _TRACK_AB_SPEC["cells"]}
TRACK_AB_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle (lesson-26)
TRACK_AB_FWD_START = (calendar.timegm(time.strptime(TRACK_AB_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_AB_FORWARD_START_UTC else None)
_TRACK_AB_SERIES_CACHE: dict = {}  # per-cycle feature series cache (perf only)
_TRACK_AB_IDS_SET = set(TRACK_AB_IDS)

# 3N v39 IB3 ENQUEUE TRACK AC (owner word MASSIVE MINING 500+ candidates, 2026-12-20;
# prereg b577f4119161ea8e commit e596c71 BEFORE run R13; N=576 mechanical = 6 SAME
# registry metals bases x 24 NEW families UA..UX x 4 ks; gates VERBATIM frozen +
# BH-FDR alpha 0.05 across ALL 576 => 25 survivors; target >=10 EXCEEDED). Cells
# loaded from the frozen spec file (single source of truth; fail-closed). Metals
# volume ABSENT (v=0) => NO volume predicate in the grid (disclosed); predicates =
# v49_families.fam_cond SHARED with miner (parity by construction + per-cell
# tests). C1/C2 corrected conventions from the first line. UNBOUND (lesson-26).
# Never retroactive; never summed with the historical 8,125,655 replays; per-cell
# n>=30 verdict gate + FULL B6 + C3 PBO-aware + R14 rider UNCHANGED; staging !=
# promotion (R25).
_TRACK_AC_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackac_cells_v49.json"
_TRACK_AC_SPEC = json.loads(_TRACK_AC_SPEC_PATH.read_text())
TRACK_AC_IDS = [c["id"] for c in _TRACK_AC_SPEC["cells"]]
TRACK_AC_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}
                       for c in _TRACK_AC_SPEC["cells"]}

# v47.1 UG1 ENQUEUE TRACK AJ (owner word RESEARCH EXPANSION, 2026-12-23; prereg
# ca2a6bff4eb5a59b commit e70649a BEFORE run R13; N=1024 mechanical = 16 bases x 16
# NEW J-series tags x 4 ks; frozen gate set VERBATIM + shuffle + t-test + BH-FDR
# alpha 0.05 across ALL 1024 => 9 survivors; target >=10 => 9 = BELOW target,
# disclosed verbatim per R55). Cells loaded from the frozen spec file (single
# source of truth; fail-closed; spec sha16 asserted at load). C1/C2 corrected
# conventions. UNBOUND (lesson-26): TRACK_AJ_FORWARD_START_UTC=None until the
# bind commit after device-deploy verification. Never retroactive; never summed
# with the historical 8,125,655 replays; per-cell n>=30 verdict gate + FULL B6 +
# C3 PBO-aware + R14 rider UNCHANGED at live cross; staging != promotion (R25).
_TRACK_AJ_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackaj_cells_v471.json"
_TRACK_AJ_SPEC = json.loads(_TRACK_AJ_SPEC_PATH.read_text())
TRACK_AJ_IDS = [c["id"] for c in _TRACK_AJ_SPEC["cells"]]
TRACK_AJ_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}
                       for c in _TRACK_AJ_SPEC["cells"]}
TRACK_AJ_FORWARD_START_UTC = "2026-12-23T15:05:37Z"  # v48 VA0 bind: first post-patch cycle observed verbatim in device executor.log at 2026-12-23T15:05:37Z ("250 scenarios (... AC 25 / AD 2 / AJ 9 / T 5 / T2 7 / U2 4 / C 16) ... aj_bound=UNBOUND"; lesson-26 mechanical bind, Track E/F/G/K/H34/L2/M/N/P/R/AC/AD precedent); trades counted ONLY from this instant (R114); counters monotonic; never retroactive
TRACK_AJ_FWD_START = (calendar.timegm(time.strptime(TRACK_AJ_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_AJ_FORWARD_START_UTC else None)
_TRACK_AJ_SERIES_CACHE: dict = {}  # per-cycle feature series cache (perf only)
_TRACK_AJ_IDS_SET = set(TRACK_AJ_IDS)
# v48 VE1 STAGING -> v49.1 WA0 BIND AK (owner word BIND AK, 2026-12-23; prereg
# docs/preregistration/v48_mining_prereg_k1.json sha16 23f43a0aa70454d3, commit
# 98da4f5 BEFORE run R13; N=1024 mechanical = 7 bases x 16 NEW K-series tags
# KA..KP x 4 ks; frozen gate set VERBATIM + shuffle + t-test + BH-FDR alpha 0.05
# across ALL 1024 => 29 survivors >= target 10 MET). Cells loaded from the frozen
# spec file (single source of truth; fail-closed; spec sha16 asserted at load).
# C1/C2 corrected conventions; predicates = v48_families_k.fam_cond SHARED with
# the miner (parity by construction). UNBOUND (lesson-26):
# TRACK_AK_FORWARD_START_UTC=None until the bind commit after device-deploy
# verification. Never retroactive; never summed with the historical 8,125,655
# replays; per-cell n>=30 verdict gate + FULL B6 + C3 PBO-aware + R14 rider
# UNCHANGED at live cross; staging+bind != promotion (R25); kill-switch/
# halt-guard stay armed; rc=7 LOCKED.
_TRACK_AK_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackak_cells_v48.json"
import hashlib as _hashlib  # v49.1 WA0: AK spec sha16 fail-closed assert (module has no top-level hashlib import)
assert _hashlib.sha256(_TRACK_AK_SPEC_PATH.read_bytes()).hexdigest()[:16] == "b44ee00f9d619f2e", "Track AK spec sha16 drift (fail-closed)"
_TRACK_AK_SPEC = json.loads(_TRACK_AK_SPEC_PATH.read_text())
TRACK_AK_IDS = [c["id"] for c in _TRACK_AK_SPEC["cells"]]
TRACK_AK_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}
                       for c in _TRACK_AK_SPEC["cells"]}
TRACK_AK_FORWARD_START_UTC = "2026-12-23T17:24:11Z"  # v49.1 WA0 bind: first post-patch cycle observed verbatim in device executor.log at 2026-12-23T17:24:11Z ("279 scenarios (... AD 2 / AJ 9 / AK 29 / T 5 ...) ... ak_bound=UNBOUND"; lesson-26 mechanical bind, Track E/F/G/K/H34/L2/M/N/P/R/AC/AD/AJ precedent); trades counted ONLY from this instant (R114); counters monotonic; never retroactive
TRACK_AK_FWD_START = (calendar.timegm(time.strptime(TRACK_AK_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_AK_FORWARD_START_UTC else None)
_TRACK_AK_SERIES_CACHE: dict = {}  # per-cycle feature series cache (perf only)
_TRACK_AK_IDS_SET = set(TRACK_AK_IDS)

# =========================================================================
# v57.3 WA5 BIND PASSERS (owner word BIND PASSERS / WA5, R224+R162):
# Track VWA = 4 BH-FDR walk-forward survivors (v57.3 MASSIVE WALK-FORWARD,
# prereg docs/preregistration/v573_wa_walkforward_prereg.json sha16
# b7f1691b70023fe0 commit BEFORE run R13; run artifact data/battery/v573_wa_run.json
# 5460/5460 combos bar_tests=14,380,660; anchored purged+embargo WF train40/
# test20/step20/max8folds; NO-LOOKAHEAD regression v573_wa1_regression.json
# R1/R2/R3 PASS). Cells = (bound-cell x retargeted-symbol) pairs; registry base
# copied VERBATIM with ONLY id+symbol changed (AD/AJ/AK/AO/AQ/AS/AT/AU pattern);
# entry-side filters SHARED modules v51_families_q (AS) / v48_families_k (AK)
# parity by construction. Gates R224 VERBATIM + BH-FDR alpha 0.05; NO n>=30
# added at WF-verdict level (no bar change); forward per-cell n>=30 verdict
# gates R142/R145 UNCHANGED at live cross; R158 accrual-ONLY; kill-switch/
# halt-guard armed; rc=7 LOCKED; never summed with historical 8,125,655.
# TRACK_VWA_FORWARD_START_UTC=None (lesson-26 mechanical bind: UNBOUND until
# the first post-patch cycle is observed verbatim in device executor.log, then
# pinned by the bind commit; trades counted ONLY from that instant (R114);
# counters monotonic; never retroactive). FX/metals symbols fail-closed
# zero-accrual until the 2026 store gap is repaired (owner fork; AS-note
# precedent). TRACKAK-005 x XAUUSD thin n=15 WF pool flagged + disclosed.
# =========================================================================
_TRACK_VWA_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackvwa_cells_v573.json"
_TRACK_VWA_SPEC = json.loads(_TRACK_VWA_SPEC_PATH.read_text())
assert _hashlib.sha256(_TRACK_VWA_SPEC_PATH.read_bytes()).hexdigest()[:16] == "adbae4e31d7deff7", "Track VWA spec sha16 drift (fail-closed)"
TRACK_VWA_IDS = [c["id"] for c in _TRACK_VWA_SPEC["cells"]]
TRACK_VWA_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "symbol": c["symbol"],
                                  "src_track": c["src_track"], "tag": c["tag"], "k": c["k"],
                                  "thin_n": c.get("thin_n", False)}
                        for c in _TRACK_VWA_SPEC["cells"]}
_TRACK_VWA_IDS_SET = set(TRACK_VWA_IDS)
TRACK_VWA_FORWARD_START_UTC = "2026-12-28T23:26:52Z"  # v57.3 WA5 BIND PIN (lesson-26 mechanical bind, Track E/F/G/K/H34/L2/M/N/P/R/AC/AJ/AK/AO/AQ/AD/AS/AT/AU/CS/BE1/DA/DB/GC/TY/TZ precedent): first post-patch cycle observed verbatim in device executor.log at 2026-12-28T23:26:52Z ("398 scenarios (... VWA 4 ...)" vwa UNBOUND; deploy commit 8735f4a; counters track_vwa_trades_forward=0 UNBOUND); trades counted ONLY from this instant (R114); counters monotonic; never retroactive; R158 accrual-ONLY (promotion still forward-gated R142/R145); never summed with historical 8,125,655

# v49.1 WH2 STAGING -> v50.1 XA0 BIND AO (owner word BIND AO, 2026-12-24; prereg
# docs/preregistration/v49_wh2_mining_prereg_m1.json sha16 cb66f2894ea04ad8,
# commit 7313d2c BEFORE run R13; N=1024 = 16 bases x 16 NEW O-series tags
# OA..OP x 4 ks; frozen gate set VERBATIM + shuffle 1234 + t-test + BH-FDR
# alpha 0.05 across ALL 1024 => 19 survivors >= target 10 MET). Cells loaded
# from the frozen spec file (single source of truth; fail-closed; spec sha16
# asserted at load). Predicates = v49_families_m.fam_cond SHARED with the miner
# (parity by construction). UNBOUND (lesson-26): TRACK_AO_FORWARD_START_UTC=None
# until the bind commit after device-deploy verification. Never retroactive;
# never summed with the historical 8,125,655 replays; per-cell n>=30 verdict
# gate + FULL B6 + C3 PBO-aware + R14 rider UNCHANGED at live cross;
# staging+bind != promotion (R25); kill-switch/halt-guard stay armed; rc=7 LOCKED.
_TRACK_AO_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackao_cells_v49.json"
assert _hashlib.sha256(_TRACK_AO_SPEC_PATH.read_bytes()).hexdigest()[:16] == "9a2171488842fd5b", "Track AO spec sha16 drift (fail-closed)"
_TRACK_AO_SPEC = json.loads(_TRACK_AO_SPEC_PATH.read_text())
TRACK_AO_IDS = [c["id"] for c in _TRACK_AO_SPEC["cells"]]
TRACK_AO_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}
                       for c in _TRACK_AO_SPEC["cells"]}
TRACK_AO_FORWARD_START_UTC = "2026-12-23T22:11:25Z"  # v50.1 XA0 bind: first post-patch cycle observed verbatim in device executor.log at 2026-12-23T22:11:25Z ("298 scenarios (... AK 29 / AO 19 / T 5 ...) ... ao_bound=UNBOUND"; lesson-26 mechanical bind, Track E/F/G/K/H34/L2/M/N/P/R/AC/AD/AJ/AK precedent); trades counted ONLY from this instant (R114); counters monotonic; never retroactive
TRACK_AO_FWD_START = (calendar.timegm(time.strptime(TRACK_AO_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_AO_FORWARD_START_UTC else None)
_TRACK_AO_SERIES_CACHE: dict = {}  # per-cycle feature series cache (perf only)
_TRACK_AO_IDS_SET = set(TRACK_AO_IDS)

# =========================================================================
# v52 ZB0/ZB1/ZB2 BIND AS / BIND AT / BIND AU (owner words, v52 message
# 2026-12-24; R158 BIND-EXPLORATORY-ACCRUAL-ONLY): the three v51.1 INERT
# stagings activate as FORWARD-ACCRUAL-ONLY tracks. Promotion STILL requires
# the frozen forward gates R142/R145 on LIVE counters; SPA-fail => SERIES-
# PENDING; no backtest promotion; counters monotonic (idempotent recompute);
# never_summed intact; kill-switch/halt-guard armed; rc=7 LOCKED. UNBOUND
# (lesson-26 mechanical bind): TRACK_*_FORWARD_START_UTC=None until the first
# post-patch cycle is observed verbatim in device executor.log, then pinned by
# the bind commit; trades counted ONLY from that instant (R114); never
# retroactive. Shared predicate modules = parity by construction:
#   AS: v51_families_q.fam_cond (18 cells, spec sha16 c8939121535e2e80)
#   AT: v51_regime_rvol.vol_state (2 cells, spec sha16 e9ce7255136a4c21)
#   AU: meta_label_lr_v51 pinned weights (1 cell, spec sha16 2ecb5b40d776eafe)
# Device data disclosure: crypto h1 = bnv context (2024-12-27..2026-12-12) +
# collector m1 tail continuation; crypto h4 derived h1-resample (loader
# precedent); d1 derived h1-resample 86400s (feature path; prereg-declared
# derivation); FX/metals stores end 2025-12-31 => _v52_gap_ok fail-closed =>
# those cells accrue ZERO until data repair (owner fork). rc=7 LOCKED.
# =========================================================================
import v51_families_q as ffq  # noqa: E402 (v52 ZB0: AS shared predicates)
import v54_families_e as fe54  # noqa: E402 (v54.1 ZC2: DA E-series predicates, sha16 3b4d889ea0322884)
import v54_families_l as fl54  # noqa: E402 (v54.1 ZD2: DB L-series predicates, sha16 66b3dce6d02102e6)
import v543_families_z as fz543  # noqa: E402 (v56.1 RB3: TZ Z-series predicates, sha16 eabb3db61a62c224; completed-bar d1 semantics)
import v561_families_e_completed as fec  # noqa: E402 (v56.1 RB4: DA keep switches to the RB0 corrected copy — re-qualification semantics; predicates identical except completed-bar d1)
import v561_families_y as fy561  # noqa: E402 (v55 AB1: TY Y-series predicates, sha16 9aecea2d0d1b6309; completed-bar d1 semantics; mined POST-I-54.6-fix)
import v47c_families_book as fbGC  # noqa: E402 (v47c R166(4): GC BOOK-BASED strategies, sha16 084f632db207ff8f)
prim.PRIMITIVES.setdefault("p_book_bke_div5", fbGC.p_book_bke_div5)  # v47c GC: book primitive (device-parity, amendment_5)
import v51_regime_rvol as rvol  # noqa: E402 (v52 ZB1: AT shared state)

_TRACK_AS_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackas_cells_v51.json"
_TRACK_AS_SPEC = json.loads(_TRACK_AS_SPEC_PATH.read_text())
assert _hashlib.sha256(_TRACK_AS_SPEC_PATH.read_bytes()).hexdigest()[:16] == "c8939121535e2e80", "Track AS spec sha16 drift (fail-closed)"
TRACK_AS_IDS = [c["id"] for c in _TRACK_AS_SPEC["cells"]]
TRACK_AS_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}
                       for c in _TRACK_AS_SPEC["cells"]}
TRACK_AS_FORWARD_START_UTC = "2026-12-24T11:05:24Z"  # v52 ZB0 BIND AS (owner word BIND AS, v52.1 message 2026-12-24; R158/R133): first post-patch cycle observed verbatim in device executor.log at 2026-12-24T11:05:24Z ("320 scenarios (... AS 18 / AT 2 / AU 1 ...) ... as_bound=UNBOUND"); lesson-26 mechanical bind (Track E/F/G/K/H34/L2/M/N/P/R/AC/AJ/AK/AO/AQ/AD precedent); trades counted ONLY from this instant (R114); counters monotonic (idempotent recompute); never retroactive; R158 accrual-ONLY (promotion still forward-gated R142/R145); never summed with historical 8,125,655
TRACK_AS_FWD_START = (calendar.timegm(time.strptime(TRACK_AS_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_AS_FORWARD_START_UTC else None)
_TRACK_AS_SERIES_CACHE: dict = {}  # per-cycle feature series cache (perf only)
_TRACK_AS_IDS_SET = set(TRACK_AS_IDS)

_TRACK_AT_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackat_cells_v51.json"
_TRACK_AT_SPEC = json.loads(_TRACK_AT_SPEC_PATH.read_text())
assert _hashlib.sha256(_TRACK_AT_SPEC_PATH.read_bytes()).hexdigest()[:16] == "e9ce7255136a4c21", "Track AT spec sha16 drift (fail-closed)"
TRACK_AT_IDS = [c["id"] for c in _TRACK_AT_SPEC["cells"]]
TRACK_AT_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "state": c["state"], "fresh": c["fresh"]}
                       for c in _TRACK_AT_SPEC["cells"]}
TRACK_AT_FORWARD_START_UTC = "2026-12-24T11:05:24Z"  # v52 ZB1 BIND AT (owner word BIND AT; R158/R133): same observed instant 2026-12-24T11:05:24Z (lesson-26 mechanical bind); trades counted ONLY from this instant (R114); accrual-ONLY (R158); never summed with historical 8,125,655
TRACK_AT_FWD_START = (calendar.timegm(time.strptime(TRACK_AT_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_AT_FORWARD_START_UTC else None)
_TRACK_AT_SERIES_CACHE: dict = {}  # per-cycle feature series cache (perf only)
_TRACK_AT_IDS_SET = set(TRACK_AT_IDS)

_TRACK_AU_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackau_cells_v51.json"
_TRACK_AU_SPEC = json.loads(_TRACK_AU_SPEC_PATH.read_text())
assert _hashlib.sha256(_TRACK_AU_SPEC_PATH.read_bytes()).hexdigest()[:16] == "2ecb5b40d776eafe", "Track AU spec sha16 drift (fail-closed)"
TRACK_AU_IDS = [c["id"] for c in _TRACK_AU_SPEC["cells"]]
TRACK_AU_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "threshold": c.get("threshold", 0.5)}
                       for c in _TRACK_AU_SPEC["cells"]}
# weights_w6_plus_bias = [w1..w6, bias] (fit_lr layout: Xb=[X, ones], bias LAST;
# stage-script v51_yf_stage.py layout verified verbatim). PINNED, no on-device fit.
_TRACK_AU_W = [float(x) for x in _TRACK_AU_SPEC["weights_w6_plus_bias"]]
TRACK_AU_FORWARD_START_UTC = "2026-12-24T11:05:24Z"  # v52 ZB2 BIND AU (owner word BIND AU; R158/R133): same observed instant 2026-12-24T11:05:24Z (lesson-26 mechanical bind); meta_label_lr_v51 pinned weights (no on-device fit); trades counted ONLY from this instant (R114); accrual-ONLY (R158); never summed with historical 8,125,655
TRACK_AU_FWD_START = (calendar.timegm(time.strptime(TRACK_AU_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_AU_FORWARD_START_UTC else None)
_TRACK_AU_SERIES_CACHE: dict = {}  # per-cycle feature series cache (perf only)
_TRACK_AU_IDS_SET = set(TRACK_AU_IDS)

# =========================================================================
# v53 AA0 BIND CS (owner word BIND CS, v53 PHASE 4A message 2026-12-24;
# R162 CS BIND accrual-only): the 18 v52.1 ZG1 INERT stagings activate as
# FORWARD-ACCRUAL-ONLY Track CS. Promotion STILL requires the frozen forward
# gates R142/R145 on LIVE counters; SPA-fail => SERIES-PENDING; no backtest
# promotion; counters monotonic (idempotent recompute); never_summed intact;
# kill-switch/halt-guard armed; rc=7 LOCKED. UNBOUND (lesson-26 mechanical
# bind): TRACK_CS_FORWARD_START_UTC=None until the first post-patch cycle is
# observed verbatim in device executor.log (composition 338, cs_bound=UNBOUND),
# then pinned by the bind commit; trades counted ONLY from that instant (R114);
# never retroactive. Shared predicate module v51_families_q.fam_cond = parity
# by construction with the ZG1 miner (module sha16 7063dcdb844f4644 device==
# sandbox); the keep reuses the Track AS feature cache (IDENTICAL series
# needs: base h1/h4/d1 + XAUUSD/XAGUSD h1+d1 context). FX/metals/indices
# cells fail-closed zero-accrual until the 2026 store gap is repaired (owner
# word AUTHORIZE DATA BACKFILL, R161). rc=7 LOCKED.
# =========================================================================
_TRACK_CS_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackcs_cells_v52.json"
_TRACK_CS_SPEC = json.loads(_TRACK_CS_SPEC_PATH.read_text())
assert _hashlib.sha256(_TRACK_CS_SPEC_PATH.read_bytes()).hexdigest()[:16] == "8f0bb143e9fe5843", "Track CS spec sha16 drift (fail-closed)"
TRACK_CS_IDS = [c["id"] for c in _TRACK_CS_SPEC["cells"]]
TRACK_CS_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}
                       for c in _TRACK_CS_SPEC["cells"]}
TRACK_CS_FORWARD_START_UTC = "2026-12-24T14:01:14Z"  # v53 AA0 BIND CS PINNED: first post-patch cycle observed verbatim (lesson-26; 338 scenarios CS 18 cs_bound=UNBOUND at this ts in device executor.log; R114/R158 accrual-only from this instant)
TRACK_CS_FWD_START = (calendar.timegm(time.strptime(TRACK_CS_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_CS_FORWARD_START_UTC else None)
_TRACK_CS_IDS_SET = set(TRACK_CS_IDS)

# =========================================================================
# v54.1 ZC2 BIND BE1+DA (owner word BIND ALL SURVIVORS, v54.1 PHASE 3X-FULL
# message 2026-12-25 ZC2 verbatim; R167): the 3 v53.2 BE1 staged survivors
# (round-3 N=1024, prereg sha16 7299a1db3f1afdb8, spec sha16 a29a8c8393da89fa)
# and the 17 round-4 MASSIVE MINING survivors (N=5120, prereg sha16
# c8a0dd78d4b602b2 committed 5abf5bc BEFORE run R13; spec sha16 916126ff5dba4900;
# E-series module sha16 3b4d889ea0322884) activate as FORWARD-ACCRUAL-ONLY
# Tracks BE1 and DA. Promotion STILL requires the frozen forward gates
# R142/R145 on LIVE counters; SPA registered SERIES-PENDING per R158; no
# backtest promotion; counters monotonic (idempotent recompute); never_summed
# intact; kill-switch/halt-guard armed; rc=7 LOCKED. UNBOUND (lesson-26
# mechanical bind): TRACK_BE1_FORWARD_START_UTC / TRACK_DA_FORWARD_START_UTC
# = None until the first post-patch cycle is observed verbatim in device
# executor.log (composition 358, be1_bound=UNBOUND, da_bound=UNBOUND), then
# pinned by the bind commit; trades counted ONLY from that instant (R114);
# never retroactive. Keeps reuse the Track AS feature cache (identical series
# needs); unknown tag/k => fam_cond None => entry DROPPED (fail-closed).
# Cells on symbols without live stores accrue zero fail-closed (disclosed).
# R167 target >=50 survivors NOT MET: 17 (honest, verbatim disclosed).
# =========================================================================
_TRACK_BE1_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackbe1_cells_v53_2.json"
_TRACK_BE1_SPEC = json.loads(_TRACK_BE1_SPEC_PATH.read_text())
assert _hashlib.sha256(_TRACK_BE1_SPEC_PATH.read_bytes()).hexdigest()[:16] == "a29a8c8393da89fa", "Track BE1 spec sha16 drift (fail-closed)"
TRACK_BE1_IDS = [c["id"] for c in _TRACK_BE1_SPEC["cells"]]
TRACK_BE1_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}
                        for c in _TRACK_BE1_SPEC["cells"]}
TRACK_BE1_FORWARD_START_UTC = "2026-12-24T17:50:21Z"  # v54.1 ZC2 pin: first post-patch cycle observed verbatim in device executor.log at 17:50:21Z (composition 358, be1_bound=UNBOUND)
TRACK_BE1_FWD_START = (calendar.timegm(time.strptime(TRACK_BE1_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                       if TRACK_BE1_FORWARD_START_UTC else None)
_TRACK_BE1_IDS_SET = set(TRACK_BE1_IDS)

_TRACK_DA_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackda_cells_v54.json"
_TRACK_DA_SPEC = json.loads(_TRACK_DA_SPEC_PATH.read_text())
assert _hashlib.sha256(_TRACK_DA_SPEC_PATH.read_bytes()).hexdigest()[:16] == "916126ff5dba4900", "Track DA spec sha16 drift (fail-closed)"
TRACK_DA_IDS = [c["id"] for c in _TRACK_DA_SPEC["cells"]]
TRACK_DA_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}
                       for c in _TRACK_DA_SPEC["cells"]}
TRACK_DA_FORWARD_START_UTC = "2026-12-24T17:50:21Z"  # v54.1 ZC2 pin: first post-patch cycle observed verbatim in device executor.log at 17:50:21Z (composition 358, da_bound=UNBOUND)
TRACK_DA_FWD_START = (calendar.timegm(time.strptime(TRACK_DA_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_DA_FORWARD_START_UTC else None)
_TRACK_DA_IDS_SET = set(TRACK_DA_IDS)

# =========================================================================
# v54.1 ZD2 BIND DB (owner words MASSIVE MINING N=5000+ + BIND ALL SURVIVORS
# standing; R167 bind immediately): the 20 round-5 BH-FDR survivors (N=5504,
# prereg sha16 86d46332f4ee452c w/ amendments 1+2 disclosed BEFORE run; spec
# sha16 74a6778cf436ab8f; L-series module sha16 66b3dce6d02102e6) activate as
# FORWARD-ACCRUAL-ONLY Track DB. Promotion STILL requires the frozen forward
# gates R142/R145 on LIVE counters; SPA registered SERIES-PENDING per R158;
# no backtest promotion; counters monotonic; never_summed intact; kill armed;
# rc=7 LOCKED. UNBOUND (lesson-26): TRACK_DB_FORWARD_START_UTC=None until the
# first post-patch cycle is observed verbatim in executor.log (composition
# 378, db_bound=UNBOUND), then pinned by the bind commit; trades counted ONLY
# from that instant (R114); never retroactive. R167 target >=50 survivors NOT
# MET: round-4 17 + round-5 20 = 37 cumulative (honest, verbatim disclosed).
# =========================================================================
_TRACK_DB_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackdb_cells_v54.json"
_TRACK_DB_SPEC = json.loads(_TRACK_DB_SPEC_PATH.read_text())
assert _hashlib.sha256(_TRACK_DB_SPEC_PATH.read_bytes()).hexdigest()[:16] == "74a6778cf436ab8f", "Track DB spec sha16 drift (fail-closed)"
TRACK_DB_IDS = [c["id"] for c in _TRACK_DB_SPEC["cells"]]
TRACK_DB_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "tag": c["tag"], "k": c["k"]}
                       for c in _TRACK_DB_SPEC["cells"]}
TRACK_DB_FORWARD_START_UTC = "2026-12-24T18:44:19Z"  # v54.1 ZD2 pin: first post-patch cycle observed verbatim in device executor.log at 18:44:19Z (composition 378, db_bound=UNBOUND)  [I-47c.1 REPAIR: line consumed by GC-block anchor replace, restored verbatim 2026-12-24]
# =========================================================================
# v47c R166(4) BIND GC (owner instruction 'bind immediately' in the PHASE 4C
# message): the SG1 book-mining BH-FDR survivor BKE-div5-AVAXUSDT (RSI
# Divergence, Wilder 1978; module sha16 084f632db207ff8f; spec sha16 197827f47e00c040) activates as
# FORWARD-ACCRUAL-ONLY Track GC via the DEVICE-PARITY primitive construction
# (amendment_5 re-verification PASS p_t 5e-06 BEFORE bind). Promotion STILL
# requires the frozen forward gates R142/R145 on LIVE counters; counters
# monotonic; never_summed intact; kill armed; rc=7 LOCKED. UNBOUND
# (lesson-26): TRACK_GC_FORWARD_START_UTC=None until the first post-patch
# cycle is observed verbatim in executor.log (composition 379, gc_bound=
# UNBOUND), then pinned by the bind commit; trades counted ONLY from that
# instant (R114); never retroactive. NOTE: GC is a STANDALONE book strategy
# (not a registry-base overlay) — the scenario is the primitive construction
# itself, mined->bound parity by construction (same module, same engine).
# =========================================================================
_TRACK_GC_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackgc_cells_v47c.json"
_TRACK_GC_SPEC = json.loads(_TRACK_GC_SPEC_PATH.read_text())
assert _hashlib.sha256(_TRACK_GC_SPEC_PATH.read_bytes()).hexdigest()[:16] == "197827f47e00c040", "Track GC spec sha16 drift (fail-closed)"
assert _hashlib.sha256((pathlib.Path(__file__).resolve().parents[1] / "scripts" / "v47c_families_book.py").read_bytes()).hexdigest()[:16] == "084f632db207ff8f", "Track GC module sha16 drift (fail-closed)"
TRACK_GC_FORWARD_START_UTC = "2026-12-24T22:12:11Z"  # v47c R166(4) PIN: first post-patch cycle observed verbatim in device executor.log at 22:12:11Z (composition 379, gc_bound=UNBOUND; cycle completed counters 22:15:15Z with track_gc_trades_forward=0 UNBOUND); lesson-26 mechanical bind (E/F/G/K/H34/L2/M/N/P/R/AC/AJ/AK/AO/AQ/AS/AT/AU/CS/BE1/DA/DB precedent); trades counted ONLY from this instant (R114); never retroactive
TRACK_GC_FWD_START = (calendar.timegm(time.strptime(TRACK_GC_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_GC_FORWARD_START_UTC else None)
TRACK_GC_IDS = [c["id"] for c in _TRACK_GC_SPEC["cells"]]
_TRACK_GC_IDS_SET = set(TRACK_GC_IDS)
TRACK_DB_FWD_START = (calendar.timegm(time.strptime(TRACK_DB_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_DB_FORWARD_START_UTC else None)
_TRACK_DB_IDS_SET = set(TRACK_DB_IDS)

# =========================================================================
# v56.1 RB3 BIND TZ (owner word BIND 10 honest forward-only; R221/R142/R158):
# the 10 v54.3 TE1 Z-series BH-FDR survivors (N=5120 = 80 NEW zero-overlap
# bases x 16 ZA..ZP tags x 4ks; prereg v2 sha16 f2e6a11951cc48cb frozen
# BEFORE run; predicates v543_families_z sha16 eabb3db61a62c224 with the
# CORRECTED completed-bar d1 semantics — mined post-I-54.6-fix, so NO
# re-qualification needed (RB2 deterministic re-run 2026-12-28 reproduced
# the identical 10 survivors; staging spec sha16 77a25d0aa0a1e7a5).
# FORWARD-ACCRUAL-ONLY shadow (rc=7, no orders; demo/live owner-gated).
# Namespace NOTE: 'track_z' was ALREADY TAKEN by the v40-era GS2 cells
# (TRACKZ-001/002-GS2-XAUUSD/XAGUSD), so this track binds as TRACK TZ
# (track_tz). UNBOUND (lesson-26): TRACK_TZ_FORWARD_START_UTC = None until
# the first post-patch cycle is observed verbatim in device executor.log
# (composition 381, tz_bound=UNBOUND), then pinned by the bind commit;
# trades counted ONLY from that instant (R114); never retroactive.
# Keeps reuse the Track AS feature cache (identical series needs); unknown
# tag/k => fam_cond None => entry DROPPED (fail-closed).
# =========================================================================
_TRACK_TZ_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackz_cells_v543.json"
_TRACK_TZ_SPEC = json.loads(_TRACK_TZ_SPEC_PATH.read_text())
assert _hashlib.sha256(_TRACK_TZ_SPEC_PATH.read_bytes()).hexdigest()[:16] == "77a25d0aa0a1e7a5", "Track TZ spec sha16 drift (fail-closed)"
TRACK_TZ_IDS = [c["id"] for c in _TRACK_TZ_SPEC["survivors"]]
TRACK_TZ_CELL_BY_ID = {c["id"]: {"sid": c["base"], "tag": c["tag"], "k": c["k"]}
                       for c in _TRACK_TZ_SPEC["survivors"]}
TRACK_TZ_FORWARD_START_UTC = "2026-12-28T18:02:16Z"  # PINNED verbatim: first post-patch device cycle 2026-12-28T18:02:16Z executor.log "394 scenarios (... tz_bound=UNBOUND ...)" (lesson-26 closed; R114 accrual-only from this instant)
TRACK_TZ_FWD_START = (calendar.timegm(time.strptime(TRACK_TZ_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_TZ_FORWARD_START_UTC else None)
_TRACK_TZ_IDS_SET = set(TRACK_TZ_IDS)

# =========================================================================
# v55 AB1 BIND TY (owner word ALL BINDS honest forward-only; R221/R142/R158):
# the 13 v56.1 RE1 Y-series BH-FDR survivors (N=5100 = 85 NEW zero-overlap
# bases x 16 YA..YP tags x tags mechanically free w/ pollution scan; prereg
# sha16 83072f599e4db882 frozen BEFORE run; staging spec
# tracky_cells_v561.json sha16 27a1f82b7db491b0; predicates v561_families_y
# sha16 9aecea2d0d1b6309 with canonical completed-bar d1 semantics — mined
# POST-I-54.6-fix, so NO re-qualification needed (staging artifact verbatim);
# gate passers 54 -> 13 BH survivors). FORWARD-ACCRUAL-ONLY shadow (rc=7, no
# orders; demo/live owner-gated).
# (track_ty). UNBOUND (lesson-26): TRACK_TY_FORWARD_START_UTC = None until
# the first post-patch cycle is observed verbatim in device executor.log
# (composition 394, ty_bound=UNBOUND), then pinned by the bind commit;
# trades counted ONLY from that instant (R114); never retroactive.
# Keeps reuse the Track AS feature cache (identical series needs); unknown
# tag/k => fam_cond None => entry DROPPED (fail-closed).
# =========================================================================
_TRACK_TY_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "tracky_cells_v561.json"
_TRACK_TY_SPEC = json.loads(_TRACK_TY_SPEC_PATH.read_text())
assert _hashlib.sha256(_TRACK_TY_SPEC_PATH.read_bytes()).hexdigest()[:16] == "27a1f82b7db491b0", "Track TY spec sha16 drift (fail-closed)"
assert _hashlib.sha256(pathlib.Path(__file__).resolve().parents[1].joinpath("scripts", "v561_families_y.py").read_bytes()).hexdigest()[:16] == "9aecea2d0d1b6309", "Track TY predicates module sha16 drift (fail-closed)"
TRACK_TY_IDS = [c["id"] for c in _TRACK_TY_SPEC["survivors"]]
TRACK_TY_CELL_BY_ID = {c["id"]: {"sid": c["base"], "tag": c["tag"], "k": c["k"]}
                       for c in _TRACK_TY_SPEC["survivors"]}
TRACK_TY_FORWARD_START_UTC = "2026-12-28T18:02:16Z"  # PINNED verbatim: first post-patch device cycle 2026-12-28T18:02:16Z executor.log "394 scenarios (... TZ 10 / TY 13 ..., ty_bound=UNBOUND)" (lesson-26 closed; R114 accrual-only from this instant)
TRACK_TY_FWD_START = (calendar.timegm(time.strptime(TRACK_TY_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_TY_FORWARD_START_UTC else None)
_TRACK_TY_IDS_SET = set(TRACK_TY_IDS)
# v56.1 RB1 E-series re-qualification (R221): 8/17 Track DA cells VOID —
# I-54.6 forming-daily-bar lookahead polluted their selection AND their
# corrected-bar legs fail the VERBATIM frozen gates (artifact
# data/battery/v561_rb01_eseries_requal.json, module pair
# v54_families_e 3b4d889ea0322884 vs v561_families_e_completed
# 7b48f1d579f9c877). Retire/freeze verbatim; forward accrual counters
# unaffected (track_da_trades_forward=0 at void time); 9/17 REQUALIFIED.
TRACKDA_VOID_IDS = ["TRACKDA-001", "TRACKDA-003", "TRACKDA-004", "TRACKDA-005", "TRACKDA-007", "TRACKDA-010", "TRACKDA-011", "TRACKDA-016"]
TRACKDA_VOID_UTC = "2026-12-28T07:57:28Z"  # v561_rb01 requal run completion

_V52_DERIVE_M15_IDS = (set(TRACK_AS_IDS) | set(TRACK_AT_IDS) | set(TRACK_AU_IDS)
                       | set(TRACK_CS_IDS) | set(TRACK_BE1_IDS) | set(TRACK_DA_IDS)
                       | set(TRACK_DB_IDS) | set(TRACK_TZ_IDS) | set(TRACK_TY_IDS))  # v54.1 ZD2 + v56.1 RB3 + v55 AB1: DB/TZ/TY m15 bases included (harmless: FX m15 uses direct m15 stores)

TRACK_AC_FORWARD_START_UTC = None  # UNBOUND until first post-patch cycle (lesson-26)
TRACK_AC_FWD_START = (calendar.timegm(time.strptime(TRACK_AC_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_AC_FORWARD_START_UTC else None)
_TRACK_AC_SERIES_CACHE: dict = {}  # per-cycle feature series cache (perf only)
_TRACK_AC_IDS_SET = set(TRACK_AC_IDS)

# 3N v39 IC2 ENQUEUE TRACK AD (owner word DEEP REGIME RESEARCH, 2026-12-20;
# prereg 8baf3e2a0a1ce901 commit 6567a11 BEFORE run R13; N=48 mechanical = 6 SAME
# registry metals bases x 2 states (trend/range) x 2 modes (fresh/stale) x 2
# windows F{4,12}; DETERMINISTIC rolling ADX14 pctile(300) states - NO model params
# (unlike 3M IA2/3L IC2 frozen GMM/HMM classes); different state variable vs 3M MC
# ATR-pctile (trend-strength vs volatility, disclosed); gates VERBATIM frozen +
# BH-FDR alpha 0.05 across ALL 48 => 2 survivors; IC2 target 2-3 => 2 = TARGET MET).
# Cells loaded from the frozen spec file (single source of truth; fail-closed).
# C1 corrected conventions from the first line. UNBOUND (lesson-26). Never
# retroactive; never summed with the historical 8,125,655 replays; per-cell n>=30
# verdict gate + FULL B6 + C3 PBO-aware + R14 rider UNCHANGED; staging != promotion
# (R25).
_TRACK_AD_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackad_cells_v49.json"
_TRACK_AD_SPEC = json.loads(_TRACK_AD_SPEC_PATH.read_text())
assert _hashlib.sha256(_TRACK_AD_SPEC_PATH.read_bytes()).hexdigest()[:16] == "df66400fd5c96e27", "Track AD spec sha16 drift (fail-closed)"  # v51.1 YA0 hardening: same fail-closed pattern as Track AO bind
TRACK_AD_IDS = [c["id"] for c in _TRACK_AD_SPEC["cells"]]
TRACK_AD_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "state": c["state"],
                                 "mode": c["mode"], "F": c["F"]}
                       for c in _TRACK_AD_SPEC["cells"]}
TRACK_AD_FORWARD_START_UTC = "2026-12-23T23:32:26Z"  # v51.1 YA0 BIND CONFIRMATORY (owner word BIND CONFIRMATORY, v51.1 message 2026-12-24; R151): S3 regime confirmatory cells TRACKAD-001/002 (perm_p 0.0000 REJECT H0, XB2 validated; prereg docs/preregistration/v49_regime_prereg_nc.json sha16 8baf3e2a0a1ce901 commit 6567a11 BEFORE run R13) bound as FORWARD-ACCRUAL-ONLY tracks; promotion still requires forward gates R142 on LIVE counters (R151); machinery UNBOUND since v46 (first post-owner-word executor cycle 2026-12-23T23:32:26Z observed verbatim in device executor.log "ad_bound=UNBOUND"); lesson-26 mechanical bind (Track E/F/G/K/H34/L2/M/N/P/R/AC/AJ/AK/AO/AQ precedent); trades counted ONLY from this instant (R114); counters monotonic; never retroactive
TRACK_AD_FWD_START = (calendar.timegm(time.strptime(TRACK_AD_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_AD_FORWARD_START_UTC else None)
_TRACK_AD_SERIES_CACHE: dict = {}  # per-cycle feature series cache (perf only)
_TRACK_AD_IDS_SET = set(TRACK_AD_IDS)

# v41.1 CA1 ENQUEUE TRACK T (owner word ENQUEUE TRACK T, 2026-12-18; terms per
# data/preregistration/v40_track_st_queue.json = the 12 gate+BH survivors of the
# FROZEN pre-registration v40_ba1_prereg.json sha16 6f1a1100fe92c601, committed
# BEFORE eval in v40 BA1; deterministic entry-side lead-lag CO-MOVEMENT
# CONDITIONING filters "side*ret(lead h1,k)>0", NO learned weights, exits
# unchanged R15).
# R45 FORWARD-FEATURE-COMPUTABILITY SCREEN (v41.1, run BEFORE enqueue, result
# committed in docs/bridge/v41_checkpoints/CA1_track_t_enqueue.md): of the 12
# committed queue survivors only 5 have leads the collector actually fetches
# forward (XAUUSD h1, XAGUSD h1 = yah_*_h1 stores; collector universe
# data/forward/v14_universe.json). The other 7 are BLOCKED-FEATURE and NOT
# enqueued (Track Q precedent, v39.1 AE4 — enqueueing a cell whose lead cannot
# be computed forward would create a permanently-dead scenario; refused under
# R45): T-002/T-010 (SPXUSD lead — NO collector mapping), T-006/T-007/T-008
# (EURUSD lead — NO collector mapping), T-009 (USDJPY lead — universe maps
# USDJPY=X to 5m ONLY, no h1 store), T-003 (BTCUSDT lead — collector fetches
# binance m1 ONLY, no h1 store; deriving h1 from m1 would be an UNVERIFIED new
# feature pipeline, not prereg-exact). Owner fork to unlock the 7:
# AUTHORIZE COLLECTOR EXTENSION (new yahoo mappings + a VERIFIED h1-from-m1
# derivation) then a NEW pre-reg amendment BEFORE eval (R13/R10).
# Own forward_start: UNBOUND (count 0) until the first executor cycle after
# this patch is observed verbatim in executor.log, THEN committed in the
# follow-up deploy (lesson-26 TWO-DEPLOY bind, Track E/F/G/K/H34/L2/M/N/P/R
# precedent). Never retroactive; never summed with the historical 8,125,655
# replays; FULL B6 bar + n>=30/cell verdict gate + C3 PBO-aware gate + R14
# rider UNCHANGED.
TRACK_T_CELLS = [
    {"cell": "TRACKT-001-LLXAU-V10-017853-k24", "lead": "XAUUSD", "base": "V10-017853", "k": 24,
     "hist_oos_filt": {"n": 142, "pf": 1.7597, "exp_R": 0.7577, "dd_pct_at_rung": 5.77}, "hist_base_pf": 1.454},
    {"cell": "TRACKT-004-LLXAG-V10-017850-k12", "lead": "XAGUSD", "base": "V10-017850", "k": 12,
     "hist_oos_filt": {"n": 93, "pf": 9.7498, "exp_R": 3.3577, "dd_pct_at_rung": 2.65}, "hist_base_pf": 4.999},
    {"cell": "TRACKT-005-LLXAG-V10-017850-k24", "lead": "XAGUSD", "base": "V10-017850", "k": 24,
     "hist_oos_filt": {"n": 89, "pf": 8.9905, "exp_R": 3.539, "dd_pct_at_rung": 2.26}, "hist_base_pf": 4.999},
    {"cell": "TRACKT-011-LLXAU-V10-002209-k4", "lead": "XAUUSD", "base": "V10-002209", "k": 4,
     "hist_oos_filt": {"n": 60, "pf": 3.1076, "exp_R": 1.1371, "dd_pct_at_rung": 0.94}, "hist_base_pf": 2.3553},
    {"cell": "TRACKT-012-LLXAU-V10-002209-k24", "lead": "XAUUSD", "base": "V10-002209", "k": 24,
     "hist_oos_filt": {"n": 54, "pf": 3.8197, "exp_R": 1.2696, "dd_pct_at_rung": 0.83}, "hist_base_pf": 2.3553},
]
TRACK_T_IDS = [c["cell"] for c in TRACK_T_CELLS]
TRACK_T_CELL_BY_ID = {c["cell"]: c for c in TRACK_T_CELLS}
TRACK_T_BLOCKED_FEATURE = [
    {"cell": "TRACKT-002-LLSPX-V10-017850-k4", "lead": "SPXUSD", "reason": "NO collector mapping for SPXUSD (universe yahoo mapping has no SPX entry)"},
    {"cell": "TRACKT-003-LLBTC-V10-017850-k12", "lead": "BTCUSDT", "reason": "collector fetches binance m1 ONLY (no h1 store); m1->h1 derivation unverified, not prereg-exact"},
    {"cell": "TRACKT-006-LLEUR-V10-017853-k12", "lead": "EURUSD", "reason": "NO collector mapping for EURUSD"},
    {"cell": "TRACKT-007-LLEUR-V10-017853-k24", "lead": "EURUSD", "reason": "NO collector mapping for EURUSD"},
    {"cell": "TRACKT-008-LLEUR-V10-005713-k4", "lead": "EURUSD", "reason": "NO collector mapping for EURUSD"},
    {"cell": "TRACKT-009-LLJPY-V10-024378-k4", "lead": "USDJPY", "reason": "universe maps USDJPY=X to 5m ONLY (no h1 store)"},
    {"cell": "TRACKT-010-LLSPX-V10-005713-k4", "lead": "SPXUSD", "reason": "NO collector mapping for SPXUSD"},
]
TRACK_T_FORWARD_START_UTC = None  # UNBOUND (lesson-26 two-deploy bind; set AFTER first post-patch cycle observed verbatim)
TRACK_T_FWD_START = (calendar.timegm(time.strptime(TRACK_T_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                     if TRACK_T_FORWARD_START_UTC else None)
_TRACK_T_H1_CACHE: dict = {}  # per-cycle h1 feature cache (perf only; values identical)

# v43 EA1 COLLECTOR EXTENSION -> TRACK T2 (owner word AUTHORIZE COLLECTOR EXTENSION,
# prereg data/preregistration/v43_track_t2_prereg.json sha16 7d31c8d9144bb1ea,
# committed BEFORE eval R13/R10): the 7 R45-BLOCKED-FEATURE v40 BA1 queue survivors,
# cells copied VERBATIM from data/preregistration/v40_track_st_queue.json (committed
# v40 artifacts NOT edited). Feature sources AMENDED per the prereg (declared before
# eval): SPXUSD -> yahoo ES=F h1 (CME E-mini proxy, GC=F/SI=F precedent), EURUSD ->
# yahoo EURUSD=X h1, USDJPY -> yahoo USDJPY=X 1h (5m mapping UNCHANGED), BTCUSDT ->
# existing binance m1 store + executor-side m1->h1 derivation (left-closed 3600s
# bucket, engine-standard h4-from-h1/m30-from-m15 rule, h1-files-precedence,
# verified vs NATIVE binance 1h klines pre-enqueue). Lead features load through
# _load_h1_feature_series (closed/aligned trim; T/T2 feature path ONLY; zero
# counted-data impact disclosed pre-result). Own forward_start: UNBOUND (count 0)
# until the first post-patch cycle is observed verbatim in executor.log, THEN
# committed in the follow-up deploy (lesson-26 TWO-DEPLOY bind). Never retroactive;
# never summed with the historical 8,125,655 replays; FULL B6 bar + n>=30/cell
# verdict gate + C3 PBO-aware gate + R14 rider UNCHANGED.
TRACK_T2_CELLS = [
    {"cell": "TRACKT-002-LLSPX-V10-017850-k4", "lead": "SPXUSD", "base": "V10-017850", "k": 4,
     "hist_oos_filt": {"n": 73, "pf": 7.4958, "exp_R": 3.9431, "dd_pct_at_rung": 3.59}, "hist_base_pf": 4.999},
    {"cell": "TRACKT-003-LLBTC-V10-017850-k12", "lead": "BTCUSDT", "base": "V10-017850", "k": 12,
     "hist_oos_filt": {"n": 76, "pf": 6.4081, "exp_R": 3.6606, "dd_pct_at_rung": 3.77}, "hist_base_pf": 4.999},
    {"cell": "TRACKT-006-LLEUR-V10-017853-k12", "lead": "EURUSD", "base": "V10-017853", "k": 12,
     "hist_oos_filt": {"n": 99, "pf": 2.4844, "exp_R": 1.1558, "dd_pct_at_rung": 2.71}, "hist_base_pf": 1.454},
    {"cell": "TRACKT-007-LLEUR-V10-017853-k24", "lead": "EURUSD", "base": "V10-017853", "k": 24,
     "hist_oos_filt": {"n": 114, "pf": 2.8646, "exp_R": 1.2891, "dd_pct_at_rung": 2.75}, "hist_base_pf": 1.454},
    {"cell": "TRACKT-008-LLEUR-V10-005713-k4", "lead": "EURUSD", "base": "V10-005713", "k": 4,
     "hist_oos_filt": {"n": 51, "pf": 10.7397, "exp_R": 2.1255, "dd_pct_at_rung": 0.71}, "hist_base_pf": 6.7628},
    {"cell": "TRACKT-009-LLJPY-V10-024378-k4", "lead": "USDJPY", "base": "V10-024378", "k": 4,
     "hist_oos_filt": {"n": 126, "pf": 5.5326, "exp_R": 1.3753, "dd_pct_at_rung": 0.93}, "hist_base_pf": 4.4593},
    {"cell": "TRACKT-010-LLSPX-V10-005713-k4", "lead": "SPXUSD", "base": "V10-005713", "k": 4,
     "hist_oos_filt": {"n": 55, "pf": 9.538, "exp_R": 2.0428, "dd_pct_at_rung": 0.51}, "hist_base_pf": 6.7628},
]
TRACK_T2_IDS = [c["cell"] for c in TRACK_T2_CELLS]
TRACK_T2_CELL_BY_ID = {c["cell"]: c for c in TRACK_T2_CELLS}
TRACK_T2_PREREG_SHA16 = "7d31c8d9144bb1ea"
TRACK_T2_FORWARD_START_UTC = None  # UNBOUND (lesson-26 two-deploy bind; set AFTER first post-patch cycle observed verbatim)
TRACK_T2_FWD_START = (calendar.timegm(time.strptime(TRACK_T2_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_T2_FORWARD_START_UTC else None)
# v38 3J IB3 ENQUEUE TRACK U2 (prereg trackU2_tsmom_v383j.md; mining prereg
# v383j_mining_prereg_ib1.json committed 4415f38 BEFORE run, R13): the 2 BH-FDR
# survivors of the v383j N=294 mining run x their G1 base-pass symbols = 4 D1
# cells. tsmom_daily registry params VERBATIM (config B pins horizon_cap=126, the
# ONLY override); entry gate = trailing 500-bar percentile-40 of ATR14/price
# (mining vol_pctile_threshold verbatim, no lookahead R48); exits UNCHANGED (R4).
# Own forward_start: UNBOUND (count 0) until the first executor cycle after this
# patch is observed verbatim in executor.log (lesson-26 mechanical bind, Track
# E/F/G/K/H34/L2/M/N/P/R/T/T2 precedent). Never retroactive; never summed with the
# historical 8,125,655; n>=30/cell verdict gate + FULL B6 bar + SPRT UNCHANGED;
# no promotion (R25); no REAL orders (R1).
TRACK_U2_SPEC = [
    ("TRACKU2-001-TSMOML-VG40-XAUUSD", "tsmom_daily__p0__R4__long", "XAUUSD", {}),
    ("TRACKU2-002-TSMOML-VG40-XAGUSD", "tsmom_daily__p0__R4__long", "XAGUSD", {}),
    ("TRACKU2-003-TSMOML-HC126-XAUUSD", "tsmom_daily__p0__R4__long", "XAUUSD", {"horizon_cap": 126}),
    ("TRACKU2-004-TSMOML-HC126-XAGUSD", "tsmom_daily__p0__R4__long", "XAGUSD", {"horizon_cap": 126}),
]
TRACK_U2_IDS = [x[0] for x in TRACK_U2_SPEC]
TRACK_U2_VOL_PCTILE = 40.0
TRACK_U2_VOL_WINDOW = 500
TRACK_U2_VOL_MIN_OBS = 50
TRACK_U2_WARMUP_MIN = 1200  # >= 500 gate window + 273 momentum lookback (prereg: warmup=1200 D1 bars)
TRACK_U2_FORWARD_START_UTC = None  # UNBOUND (lesson-26 two-deploy bind; set AFTER first post-patch cycle observed verbatim)
TRACK_U2_FWD_START = (calendar.timegm(time.strptime(TRACK_U2_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_U2_FORWARD_START_UTC else None)
TRACK_T2_FEATURE_SOURCES = {
    "SPXUSD": "yahoo ES=F h1 (CME E-mini proxy, GC=F/SI=F precedent) -> yah_SPXUSD_h1",
    "EURUSD": "yahoo EURUSD=X h1 -> yah_EURUSD_h1",
    "USDJPY": "yahoo USDJPY=X 1h (5m mapping unchanged) -> yah_USDJPY_h1",
    "BTCUSDT": "binance m1 store + executor m1->h1 derivation (left-closed 3600s, engine-standard rule; h1 files precedence; verified vs native binance 1h klines)",
}

TRACK_N_FORWARD_START_UTC = "2026-12-17T21:52:16Z"  # v36 AC2 bind: same first post-patch cycle 21:52:16Z (lesson-26 mechanical bind, M/N shared bind ts)
TRACK_N_FWD_START = (calendar.timegm(time.strptime(TRACK_N_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                     if TRACK_N_FORWARD_START_UTC else None)
# v38 AD1 RETIRE B (owner word 2026-12-18): the two former Track-B DEFAULTS
# families (squeeze_break__p1__mm__long, vol_breakout_lowvol__p0__R3__long) are
# REMOVED from TRACK_C_FAMS. They were only here so the C canary fallback could
# absorb them if the B registry ever deactivated; per the owner word the 14 B
# cells are RETIRED (not canaried) - executor 53 -> 39 scenarios.
TRACK_C_FAMS = ["sr_test_hold__p1__be1r_t__long", "profile_extreme_fade__p1__be1r_t__long",
                "round_number_fade__p0__be1r_t__long"]
TRACK_C_SYMS = ["XAUUSD", "XAGUSD", "CHFJPY"]
# v38 AD1 RETIRE B: frozen B ledger (no new accrual; trades retained verbatim in
# the research pool with track_b attribution; n verified engine-exact vs v37 AC1
# forensic artifact docs/reports/v37/b_pool_forensic_report.md).
TRACK_B_RETIRED_UTC = "2026-12-18T08:30:00Z"  # owner word effective (v38 received 2026-12-18T08:2xZ)
# CORRECTION (v38 AD6, 2026-12-18T08:57Z): frozen count = 35, NOT 34. The v37 AC1
# forensic artifact was an n=34 snapshot (2026-12-17T19:50Z); ONE final B trade
# accrued before the retirement bind (08:30:29Z) and is embedded in the per-cell
# aggregates. Verified: cells_v14 last-row sum over the 14 retired B ids = 35
# (7 with trades: 022206=7, 022208=16, 022223=8, 026133=3, 026179=1; rest 0).
# Per-trade R-series NOT stored for B (trades_file null - disclosed); executor
# pool aggregates: totR -21.84R (pool PF ~0.2962 via exact algebra on rounded
# cell fields, rounding-disclosed; NOT comparable to the forensic battery-engine
# PF 0.4441@n=34 - different cost accounting, both ledgers retained verbatim).
TRACK_B_FROZEN_TRADES_FORWARD = 35


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


# ---- v45.1 GB1 (R52): SHADOW-DEMO signal emission (fail-open, dedup, uncounted)
def _v45_shadow_track(scen: dict, meta: dict) -> str:
    sid = scen["id"]
    if sid in TRACK_A_IDS:
        return "track_a"
    if sid in meta["track_b"]:
        return "track_b"
    if sid in meta["track_e"]:
        return "track_e"
    if sid in TRACK_F_IDS:
        return "track_f"
    if sid in TRACK_G_IDS:
        return "track_g"
    if sid in TRACK_K_IDS:
        return "track_k"
    if sid in TRACK_H34_IDS:
        return "track_h34"
    if sid in TRACK_L2_IDS:
        return "track_l2"
    if sid in TRACK_M_IDS:
        return "track_m"
    if sid in TRACK_N_IDS:
        return "track_n"
    if sid in TRACK_P_IDS:
        return "track_p"
    if sid in TRACK_R_IDS:
        return "track_r"
    if sid in TRACK_Z_IDS:
        return "track_z"
    if sid in _TRACK_W_IDS_SET:
        return "track_w"
    if sid in _TRACK_V_IDS_SET:
        return "track_v"
    if sid in _TRACK_Y_IDS_SET:
        return "track_y"
    if sid in _TRACK_AA_IDS_SET:
        return "track_aa"
    if sid in _TRACK_AC_IDS_SET:
        return "track_ac"
    if sid in _TRACK_AJ_IDS_SET:
        return "track_aj"
    if sid in _TRACK_AD_IDS_SET:
        return "track_ad"
    if sid in _TRACK_AB_IDS_SET:
        return "track_ab"
    if sid in _TRACK_X_IDS_SET:
        return "track_x"
    if sid in _TRACK_AG_IDS_SET:
        return "track_ag"
    if sid in meta.get("track_t", []):
        return "track_t"
    if sid in meta.get("track_t2", []):
        return "track_t2"
    if sid in meta.get("track_u2", []):
        return "track_u2"
    return "track_c"


def _v45_shadow_emit(scen: dict, sym: str, tf: str, trades: list, meta: dict) -> int:
    """Append one signals_inbox line per counted forward trade (dedup, fail-open
    caller). R52: research namespace ONLY — never counted, never blocks the
    counted pipeline, never touches counters; shadow engine simulates fills on
    REAL broker demo quotes; no order path exists."""
    SHADOW_DIR.mkdir(parents=True, exist_ok=True)
    emitted = {}
    if SHADOW_EMITTED.exists():
        try:
            emitted = json.loads(SHADOW_EMITTED.read_text())
        except ValueError:
            emitted = {}
    keys = emitted.setdefault("keys", [])
    kset = set(keys[-200000:])
    new = 0
    track = _v45_shadow_track(scen, meta)
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    with open(SHADOW_DIR / "signals_inbox.jsonl", "a") as fh:
        for t in trades:
            key = "%s|%.0f|%d" % (scen["id"], float(t[0]), 1 if t[1] == 1 else -1)
            if key in kset:
                continue
            fh.write(json.dumps({
                "key": key, "scenario": scen["id"], "track": track,
                "symbol": sym, "tf": tf, "side": 1 if t[1] == 1 else -1,
                "ts_in": float(t[0]), "risk_ret": float(t[6]),
                "exit_family": scen["exit_family"], "label": "FORWARD_SIGNAL",
                "utc": now}) + "\n")
            keys.append(key)
            kset.add(key)
            new += 1
    if new:
        emitted["updated_utc"] = now
        emitted["total"] = len(keys)
        SHADOW_EMITTED.write_text(json.dumps(emitted))
    return new


def load_forward_series(symbol: str, tf: str, fwd_start: int, warmup: int,
                        skip_header: bool = True,
                        allow_derive_m15: bool = False) -> dict | None:
    """Assemble warmup + forward bars from collector stores (same column
    contract as vb.load_series; h4 derived from h1 with the historical
    UTC left-closed 14400s rule; strictly increasing ts).
    v43 EA1 (owner word AUTHORIZE COLLECTOR EXTENSION; prereg
    v43_track_t2_prereg.json sha16 7d31c8d9144bb1ea): h1 may DERIVE from the m1
    store when no h1 store exists (BTCUSDT Track T2 lead) - bucket 3600,
    left-closed, IDENTICAL aggregation rule to the committed h4-from-h1 /
    m30-from-m15 precedents; h1 files take PRECEDENCE when present (regression-
    tested); the returned dict carries derived_from='m1' for disclosure.
    v43 KNOWN-ISSUE K-2 (DISCOVERED, disclosed, NOT silently fixed for bound
    tracks): the forward stores written by v14 append_rows carry NO header line,
    but this loader historically skipped line 1 (next(fh)) — i.e. the FIRST DATA
    BAR of every store file (each day file's 00:00 bar; for ES=F h1 the
    session-open bar) was DROPPED at load for every track since 2I. Bound-track
    behavior is PRESERVED VERBATIM here (skip_header=True default: no counted
    retroactive change, R10/R16/R36); the Track T/T2 FEATURE path passes
    skip_header=False (complete series; T UNBOUND count 0 + T2 new => zero
    counted impact, disclosed pre-result in the EA1 checkpoint). Repair for the
    engine/feature paths of BOUND tracks = owner fork (would change replay
    inputs => needs owner word)."""
    ctx_dir, bars_dir = FWD / "context", FWD / "bars"

    def _glob(sym: str, tfx: str) -> list:
        return (sorted(ctx_dir.glob("*_%s_%s_context.csv.gz" % (sym, tfx))) +
                sorted(bars_dir.glob("*_%s_%s_*.csv.gz" % (sym, tfx))))

    raw: list[list[float]] = []
    derive_from_m1 = False
    _m1_tail_rows: list = []  # v52 ZB: h1 files + m1 tail rows (crypto continuation)
    if tf == "h4":  # derived from h1 stores (historical resample rule)
        src_tf, bucket = "h1", 14400
        files = _glob(symbol, src_tf)
    elif tf == "m30":  # v27.1 Track E: derived from m15 stores (1800s left-closed, same rule)
        src_tf, bucket = "m15", 1800
        files = _glob(symbol, src_tf)
    else:
        files = _glob(symbol, tf)
        src_tf, bucket = tf, None
        if tf == "h1" and not files:  # v43 EA1: m1->h1 fallback (engine-standard rule)
            m1files = _glob(symbol, "m1")
            if m1files:
                src_tf, bucket, files, derive_from_m1 = "m1", 3600, m1files, True
        elif tf == "h1" and files:
            # v52 ZB h1+m1 TAIL continuation: bnv h1 contexts end 2026-12-12 while
            # the collector m1 store continues daily (crypto symbols only). The m1
            # bars NEWER than the last h1 bar are aggregated into the SAME 3600
            # bucket (idempotent for already-hourly rows: single-row buckets
            # reproduce the stored OHLCV verbatim) => continuous series. Only
            # crypto symbols carry m1 => XAU/XAG/JPY h1 paths unchanged; Track T2
            # (UNBOUND) feature series affected, zero counted impact (disclosed).
            m1files = _glob(symbol, "m1")
            if m1files:
                _h1_last = 0.0
                for _p in files:
                    try:
                        with gzip.open(_p, "rt") as _fh2:
                            if skip_header:
                                next(_fh2, None)
                            for _ln in _fh2:
                                _a = _ln.strip().split(",")
                                if len(_a) >= 6:
                                    try:
                                        _h1_last = max(_h1_last, float(_a[0]))
                                    except ValueError:
                                        pass
                    except Exception:
                        pass
                for _p in m1files:
                    try:
                        with gzip.open(_p, "rt") as _fh2:
                            if skip_header:
                                next(_fh2, None)
                            for _ln in _fh2:
                                _a = _ln.strip().split(",")
                                if len(_a) >= 6:
                                    try:
                                        _r2 = [float(x) for x in _a[:6]]
                                    except ValueError:
                                        continue
                                    if (_r2[0] // 3600 * 3600) > _h1_last:
                                        # v52.1 ZB-fix: BUCKET-level filter (sub-bars of the
                                        # last stored hour would pollute the stored OHLCV)
                                        _m1_tail_rows.append(_r2)
                    except Exception:
                        pass
                if _m1_tail_rows:
                    derive_from_m1 = True
        if tf == "m15" and not files and allow_derive_m15:
            # v52 ZB (R133/R143): GATED m15 derivation for the AS/AU/AT base
            # engines ONLY (m1->m15 or m5->m15, 900s UTC left-closed bucket,
            # IDENTICAL aggregation rule to the h4-from-h1 / m30-from-m15 /
            # h1-from-m1 precedents). Gated => zero impact on any existing
            # track series (regression-pinned sandbox-side). Disclosed.
            for _src in ("m1", "m5"):
                _files = _glob(symbol, _src)
                if _files:
                    src_tf, bucket, files, derive_from_m1 = _src, 900, _files, True
                    break
    if not files:
        return None
    for p in files:
        try:
            with gzip.open(p, "rt") as fh:
                if skip_header:
                    # EXACT historical behavior for engine/G/P/R paths: skip line 1
                    # blindly, per-file try/except (byte-identical reads, R10/R16/R36).
                    next(fh)
                    for line in fh:
                        a = line.strip().split(",")
                        if len(a) >= 6:
                            raw.append([float(x) for x in a[:6]])
                else:
                    # v43 EA1 T/T2 FEATURE path: read EVERY line; header lines
                    # ("ts,open,high,low,close,volume" — v26 context-writer
                    # convention; bars files carry none) and malformed lines are
                    # skipped INDIVIDUALLY (verbatim log) — no data row lost.
                    for line in fh:
                        a = line.strip().split(",")
                        if len(a) >= 6:
                            try:
                                raw.append([float(x) for x in a[:6]])
                            except ValueError:
                                log("store %s: header/malformed line skipped (verbatim)" % p.name)
        except Exception as e:  # noqa: BLE001
            log("store read FAIL %s: %s (verbatim)" % (p.name, e))
    if _m1_tail_rows and tf == "h1":
        bucket = 3600  # v52 ZB: aggregate h1 files + m1 tail in one pass
    if bucket:
        agg: dict[int, list] = {}
        for r in raw:
            b = int(r[0]) // bucket * bucket
            e = agg.get(b)
            if e is None:
                agg[b] = [r[1], r[2], r[3], r[4], r[5]]
            else:
                e[1] = max(e[1], r[2]); e[2] = min(e[2], r[3]); e[3] = r[4]; e[4] += r[5]
        raw = [[b] + v for b, v in sorted(agg.items())]
    arr = np.array(raw, dtype=np.float64) if raw else np.zeros((0, 6))
    if arr.size:
        arr = arr[np.argsort(arr[:, 0], kind="stable")]
        keep = np.ones(len(arr), dtype=bool)
        keep[1:] = np.diff(arr[:, 0]) > 0
        arr = arr[keep]
    if len(arr) <= warmup:
        return None
    ctx = arr[arr[:, 0] < fwd_start][-warmup:]
    fwd = arr[arr[:, 0] >= fwd_start]
    if len(fwd) < 2:
        return None
    use = np.vstack([ctx, fwd]) if len(ctx) else fwd
    o, h, l, c, v, ts = use[:, 1], use[:, 2], use[:, 3], use[:, 4], use[:, 5], use[:, 0]
    out = {"ts": ts.astype(np.int64), "o": o, "h": h, "l": l, "c": c,
           "v": np.maximum(v, 0.0), "n": int(len(ts)), "symbol": symbol, "tf": tf,
           "n_forward": int(len(fwd))}
    if derive_from_m1:
        out["derived_from"] = ("files+m1_tail" if _m1_tail_rows else "m1")  # v43 EA1 + v52 ZB disclosure
    return out


def merged_cot_file() -> pathlib.Path:
    """historical cot_history_v10.json + collector forward COT (raw net series,
    engine cot_z recomputes z identically) -> data/forward/cot/cot_merged_v10.json
    (historical side always read from the SCRIPT repo, not --root)"""
    hist = json.loads((_SCRIPT_ROOT / "data" / "universe" / "cot_history_v10.json").read_text())
    series = {k: list(v) for k, v in hist.get("series", {}).items()}
    fpath = FWD / "cot" / "cot_forward.json"
    added = 0
    if fpath.exists():
        fwd = json.loads(fpath.read_text())
        # v37 AC2 INTEGRITY FIX (disclosed, zero counted-data impact — verified:
        # track_n_trades_forward=0 and no other CGATE cells existed while the bug
        # was live): the OLD code inverted PAIR2COT (contract->symbol) and then
        # looked up the FEED SYMBOL (e.g. "XAGUSD") in it -> always None ->
        # "+0 forward weeks" on every merge since v14 -> deployed CGATE saw stale
        # hist-vintage z (XAU/XAG/JPY frozen at the 2025-12-30 release) while the
        # collector's fresh feed (through 2026-12-14) sat unmapped. Fix: look the
        # feed symbol up in PAIR2COT directly (engine PAIR2COT semantics verbatim).
        for sym, rec in fwd.items():
            cur = vb.PAIR2COT.get(sym.upper())
            if not cur or rec.get("status") != "ok":
                continue
            seen = {r["d"] for r in series.get(cur, [])}
            for r in rec.get("series", []):
                d = r.get("date")
                # v39.1 AF2 INTEGRITY FIX (disclosed): the feed emits degenerate
                # zero-fill rows (net==0 AND long==0 AND short==0) for some weeks
                # (6 XAG + 11 XAU 2026 rows observed 2026-12-18) AND repeats dates;
                # the old merge appended both -> duplicate dates -> bisect_right
                # landed on the net=0 twin -> contaminated trailing-52w z for those
                # weeks (CGATE z bias). Historical 2024-25 span verified CLEAN
                # (0 dups, XAG 0 zeros; zero counted trades affected). Fix: skip
                # degenerate zero-fills and keep seen updated per addition.
                if d and d not in seen and r.get("net") is not None \
                        and not (r.get("net") == 0 and not r.get("long") and not r.get("short")):
                    series.setdefault(cur, []).append({"d": d, "net": r["net"]})
                    seen.add(d)
                    added += 1
    for cur in series:
        series[cur] = sorted(series[cur], key=lambda r: r["d"])
    out = FWD / "cot" / "cot_merged_v10.json"
    out.write_text(json.dumps({"series": series}, indent=1) + "\n")
    log("COT merge: +%d forward weeks -> %s" % (added, out.relative_to(ROOT)))
    return out


def _track_g_meta_p(sym: str, s: dict, ind: dict, ts_in: int) -> float | None:
    """v32.1 Track G: meta-model P(profit) at an entry, features EXACTLY as the gate
    harness (docs/preregistration/trackG_metalabel_v32.md):
      f1 = m15-ADX regime bucket (1 trend / 2 range / 0 mixed -> 1.0 / 0.0 / 0.5)
      f2 = session bucket / 3 (Asia<07, London<12, NY<21, late)
      f3 = ATR14/ATR100 at entry bar
      f4 = h1 EMA50 slope sign at entry ts (HTF trend)
      f5 = RSI14 bucket floor((RSI-30)/20) clip [0,3] / 3
    Weights/mu/sd PINNED from the pre-registered training (no on-device fitting)."""
    mdl = TRACK_G_MODEL.get(sym)
    if mdl is None:
        return None
    i = int(np.searchsorted(s["ts"], ts_in))
    i = min(i, s["n"] - 1)
    adx = ind["adx14"][i]
    reg = 1 if (np.isfinite(adx) and adx >= 25) else (2 if (np.isfinite(adx) and adx < 20) else 0)
    f1 = 1.0 if reg == 1 else (0.0 if reg == 2 else 0.5)
    hh = (int(ts_in) % 86400) // 3600
    sess = 0 if hh < 7 else (1 if hh < 12 else (2 if hh < 21 else 3))
    f2 = sess / 3.0
    atr100 = prim.atr(s["h"], s["l"], s["c"], 100)
    a14 = ind["atr"][i]
    f3 = float(a14 / atr100[i]) if (np.isfinite(atr100[i]) and atr100[i] > 0 and np.isfinite(a14)) else 1.0
    global _TRACK_G_H1_CACHE
    if sym not in _TRACK_G_H1_CACHE:
        _TRACK_G_H1_CACHE[sym] = load_forward_series(sym, "h1", 0, 2000)
    h1 = _TRACK_G_H1_CACHE[sym]
    if h1 is not None and h1["n"] > 55:
        eh = prim.ema(h1["c"], 50)
        sl = np.sign(eh[1:] - eh[:-1])
        hts = h1["ts"][1:]
        j = int(np.searchsorted(hts, ts_in))
        f4 = float(sl[j]) if 0 <= j < len(sl) else 0.0
    else:
        f4 = 0.0
    rsi = prim.rsi(s["c"], 14)[i]
    f5 = (float(np.clip((rsi - 30.0) / 20.0, 0, 3)) / 3.0) if np.isfinite(rsi) else 0.5
    x = np.array([f1, f2, f3, f4, f5], dtype=np.float64)
    z = (x - np.array(mdl["mu"])) / np.array(mdl["sd"])
    return float(1.0 / (1.0 + math.exp(-float(np.clip(np.dot(z, np.array(mdl["w"])), -30, 30)))))


def _track_g_scenarios() -> list[dict]:
    """v32.1 H3: build the 2 Track G scenario objects from the registry family defs
    (session=all regime=all intel_gate=none — the UNGATED research base the meta-model
    was trained on, per trackG_metalabel_v32.md; tf=m15)."""
    fams = {f["family_id"]: f for f in json.loads((vb.REG).read_text()).get("families", [])}
    out = []
    for fid, fam_id, sym, tf in TRACK_G_SPEC:
        f = fams.get(fam_id)
        if f is None:
            log("TRACK G family %s MISSING from registry - cell %s skipped (verbatim)" % (fam_id, fid))
            continue
        out.append({"id": fid, "family_id": fam_id, "symbol": sym, "tf": tf,
                    "session": "all", "regime": "all", "intel_gate": "none",
                    "primitive": f["primitive"], "params": f["params"],
                    "exit_family": f["exit_family"], "dir": f["dir"],
                    "bias": f["bias"], "klass": f["klass"], "asset_class": "fx",
                    "parent_cite": f.get("parent_cite", "")})
    return out


def _track_k_meta_p(cell_id: str, s: dict, ind: dict, ts_in: int) -> float | None:
    """v34.1 Z2 Track K: per-cell meta-model P(profit), features EXACTLY as the mining
    harness (scripts/v34_z2_mine.py meta_design): G features with side-mirroring per
    pre-reg (f4 aligned to trade direction; f5 mirrored RSI gap for shorts)."""
    mdl = TRACK_K_MODEL.get(cell_id)
    if mdl is None:
        return None
    side = int(mdl.get("side", 1))
    i = int(np.searchsorted(s["ts"], ts_in))
    i = min(i, s["n"] - 1)
    adx = ind["adx14"][i]
    reg = 1 if (np.isfinite(adx) and adx >= 25) else (2 if (np.isfinite(adx) and adx < 20) else 0)
    f1 = 1.0 if reg == 1 else (0.0 if reg == 2 else 0.5)
    hh = (int(ts_in) % 86400) // 3600
    sess = 0 if hh < 7 else (1 if hh < 12 else (2 if hh < 21 else 3))
    f2 = sess / 3.0
    atr100 = prim.atr(s["h"], s["l"], s["c"], 100)
    a14 = ind["atr"][i]
    f3 = float(a14 / atr100[i]) if (np.isfinite(atr100[i]) and atr100[i] > 0 and np.isfinite(a14)) else 1.0
    global _TRACK_G_H1_CACHE
    if s["symbol"] not in _TRACK_G_H1_CACHE:
        _TRACK_G_H1_CACHE[s["symbol"]] = load_forward_series(s["symbol"], "h1", 0, 2000)
    h1 = _TRACK_G_H1_CACHE[s["symbol"]]
    if h1 is not None and h1["n"] > 55:
        eh = prim.ema(h1["c"], 50)
        sl = np.sign(eh[1:] - eh[:-1])
        hts = h1["ts"][1:]
        j = int(np.searchsorted(hts, ts_in))
        f4 = float(sl[j]) * side if 0 <= j < len(sl) else 0.0
    else:
        f4 = 0.0
    rsi = prim.rsi(s["c"], 14)[i]
    if side > 0:
        f5 = (float(np.clip((rsi - 30.0) / 20.0, 0, 3)) / 3.0) if np.isfinite(rsi) else 0.5
    else:
        f5 = (float(np.clip((70.0 - rsi) / 20.0, 0, 3)) / 3.0) if np.isfinite(rsi) else 0.5
    x = np.array([f1, f2, f3, f4, f5], dtype=np.float64)
    z = (x - np.array(mdl["mu"])) / np.array(mdl["sd"])
    return float(1.0 / (1.0 + math.exp(-float(np.clip(np.dot(z, np.array(mdl["w"])), -30, 30)))))


def _track_k_scenarios() -> list[dict]:
    """v34.1 Z2: build the 2 Track K scenario objects from registry family defs
    (session=all regime=all intel_gate=none - the UNGATED research base the meta-models
    were trained on, per trackK_metalabel_v34.md; tf=m15)."""
    fams = {f["family_id"]: f for f in json.loads((vb.REG).read_text()).get("families", [])}
    out = []
    for fid, fam_id, sym, tf in TRACK_K_SPEC:
        f = fams.get(fam_id)
        if f is None:
            log("TRACK K family %s MISSING from registry - cell %s skipped (verbatim)" % (fam_id, fid))
            continue
        out.append({"id": fid, "family_id": fam_id, "symbol": sym, "tf": tf,
                    "session": "all", "regime": "all", "intel_gate": "none",
                    "primitive": f["primitive"], "params": f["params"],
                    "exit_family": f["exit_family"], "dir": f["dir"],
                    "bias": f["bias"], "klass": f["klass"], "asset_class": "fx",
                    "parent_cite": f.get("parent_cite", "")})
    return out


def _track_h34_scenarios() -> list[dict]:
    """v34.1 Z2: build the Track H34 scenario objects (rule-based klass-regime
    allocation per trackH34_regimealloc_v34.md; no learned model)."""
    fams = {f["family_id"]: f for f in json.loads((vb.REG).read_text()).get("families", [])}
    out = []
    for fid, fam_id, sym, tf in TRACK_H34_SPEC:
        f = fams.get(fam_id)
        if f is None:
            log("TRACK H34 family %s MISSING from registry - cell %s skipped (verbatim)" % (fam_id, fid))
            continue
        out.append({"id": fid, "family_id": fam_id, "symbol": sym, "tf": tf,
                    "session": "all", "regime": "all", "intel_gate": "none",
                    "primitive": f["primitive"], "params": f["params"],
                    "exit_family": f["exit_family"], "dir": f["dir"],
                    "bias": f["bias"], "klass": f["klass"], "asset_class": "fx",
                    "parent_cite": f.get("parent_cite", "")})
    return out


def _track_l2_h1_slope_ok(sym: str, ts_in: int) -> bool:
    """v36 AC1 Track L2 overlay (FROZEN, trackL2_htfalign_v35.md): require
    sign(EMA50 slope of H1 close) == +1 at the entry bar (long side); slope =
    sign(ema50[t]-ema50[t-1]); searchsorted alignment identical to HTF feature f4
    of v32/v34. Missing/short H1 context = NOT confirmed (trade dropped; conservative
    reading of 'require slope==+1'; disclosed in the v36 checkpoint)."""
    global _TRACK_G_H1_CACHE
    if sym not in _TRACK_G_H1_CACHE:
        _TRACK_G_H1_CACHE[sym] = load_forward_series(sym, "h1", 0, 2000)
    h1 = _TRACK_G_H1_CACHE[sym]
    if h1 is None or h1["n"] <= 55:
        return False
    eh = prim.ema(h1["c"], 50)
    sl = np.sign(eh[1:] - eh[:-1])
    hts = h1["ts"][1:]
    j = int(np.searchsorted(hts, ts_in))
    return bool(0 <= j < len(sl) and sl[j] == 1.0)


def _track_l2_scenarios() -> list[dict]:
    """v36 AC1: Track L2 scenario = registry entry of V10-017853 copied VERBATIM with
    ONLY the id changed (trackL2_htfalign_v35.md: base cell masks/params/exit unchanged;
    the overlay is an entry-side filter applied in the cycle loop)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    base = reg.get(TRACK_L2_BASE_ID)
    out = []
    if base is None:
        log("TRACK L2 base %s MISSING from registry - cell skipped (verbatim)" % TRACK_L2_BASE_ID)
        return out
    scen = dict(base)
    scen["id"] = TRACK_L2_IDS[0]
    out.append(scen)
    return out


def _track_m_scenarios() -> list[dict]:
    """v36 AC2: Track M scenario = registry entry of V10-002209 copied VERBATIM with
    ONLY the id changed (trackM_range_xau_v36.md; the ADX<20 entry filter is applied
    in the cycle loop below; registry regime mask unchanged)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    base = reg.get(TRACK_M_BASE_ID)
    out = []
    if base is None:
        log("TRACK M base %s MISSING from registry - cell skipped (verbatim)" % TRACK_M_BASE_ID)
        return out
    scen = dict(base)
    scen["id"] = TRACK_M_IDS[0]
    out.append(scen)
    return out



def _track_pr_feature_ret(feature_sym: str, ts_in: int) -> float | None:
    """v39.1 AE4 Track P/R feature: h1 return over the pre-registered k=24 bars at/before
    the entry bar ts, computed EXACTLY like the mining harness (bisect_right-1 = the h1
    bar whose ts <= entry bar ts; same bar-close convention as the engine's Track G f4).
    Missing/insufficient h1 -> None (entry dropped, structural, disclosed).

    v41.1 CA1 SELF-CAUGHT CORRECTION #5 (disclosed verbatim in
    docs/bridge/v41_checkpoints/CA1_track_t_enqueue.md): this function previously used
    np.searchsorted(h1["ts"], ts_in) with default side='left' and NO -1, which for an
    entry ts NOT exactly on an h1 boundary selects the NEXT h1 bar (one-bar lookahead —
    the code contradicted its own docstring/ prereg semantics). Corrected to
    side='right'-1 == bisect_right(ts)-1 (prereg-exact) BEFORE any counted P/R trade
    existed (P n=0, R n=0 forward as of the last device pull 2026-12-18T10:29:30Z) —
    ZERO counted-data impact; bind ts UNCHANGED (no retroactive recount)."""
    global _TRACK_PR_H1_CACHE
    if feature_sym not in _TRACK_PR_H1_CACHE:
        _TRACK_PR_H1_CACHE[feature_sym] = load_forward_series(feature_sym, "h1", 0, 2000)
    h1 = _TRACK_PR_H1_CACHE[feature_sym]
    if h1 is None or h1["n"] < TRACK_PR_LL_K_BARS + 2:
        return None
    j = int(np.searchsorted(h1["ts"], ts_in, side="right")) - 1  # v41.1 correction #5: was side='left' (lookahead)
    if j < 0:
        return None
    i = j - TRACK_PR_LL_K_BARS
    if i < 0:
        return None
    c0, c1 = float(h1["c"][i]), float(h1["c"][j])
    if c0 == 0:
        return None
    return float(c1 / c0 - 1.0)


def _load_h1_feature_series(symbol: str) -> dict | None:
    """v43 EA1 closed/aligned trim for the Track T/T2 LEAD-FEATURE path (prereg
    v43_track_t2_prereg.json sha16 7d31c8d9144bb1ea Sdata_integrity_guard, declared
    BEFORE eval): drops rows whose ts is not hour-aligned (feed tail artifacts;
    observed verbatim 2026-12-15 yah_XAUUSD_h1: one row ts 23:53:54) and trailing
    rows whose hour is still FORMING (ts + 3600 > now -> close not final; the
    empirical frozen-partial close diff 2.5 measured on the 2026-12-15 23:00 bar).
    Applies to the T/T2 FEATURE path ONLY: engine bars and Track G/P/R feature
    loads are UNTOUCHED (zero behavior change for any bound/research track).
    Track T is UNBOUND (count 0) and Track T2 is new => zero counted-data impact,
    disclosed pre-result. Values that survive are IDENTICAL to the bisect_right-1
    prereg semantics over final closed bars.
    v43 CORRECTION (pre-result, zero counted impact): warmup gate 2000 -> 100 for
    the FEATURE path. With fwd_start=0 the ctx/warmup split is inert (every bar
    passes to fwd; returned content IDENTICAL for any warmup that passes the gate),
    but the engine 2000-bar gate falsely rejected DERIVED h1 series (BTCUSDT
    m1->h1 ~150 buckets at deploy; the 2000 gate is an engine indicator-warmup
    floor, not a feature requirement - lead features need only k+2 bars, enforced
    separately below). Track T is UNBOUND (count 0) => zero counted impact.
    v43 KNOWN-ISSUE K-2 fix for the feature path: skip_header=False — the
    forward stores carry NO header (append_rows writes data rows only), so the
    historical next(fh) dropped the FIRST DATA BAR of every file (each day's
    00:00 bar). Feature features must see the COMPLETE series (bisect positions
    shift otherwise); T UNBOUND + T2 new => zero counted impact, pre-result."""
    s = load_forward_series(symbol, "h1", 0, 100, skip_header=False)
    if s is None:
        return None
    now = int(time.time())
    keep = (s["ts"] % 3600 == 0) & (s["ts"] + 3600 <= now)
    if not bool(keep.all()):
        s = dict(s)
        s["ts"], s["o"], s["h"], s["l"], s["c"], s["v"] = (s[k][keep] for k in ("ts", "o", "h", "l", "c", "v"))
        s["n"] = int(keep.sum())
        if s["n"] < 2:
            return None
    return s


def _track_t_feature_ret(feature_sym: str, k: int, ts_in: int) -> float | None:
    """v41.1 CA1 Track T feature: h1 close return over the cell's pre-registered k bars
    at/before the entry bar ts — EXACT v40 BA1 mining semantics (ret_over:
    bisect.bisect_right(series_ts, ts) - 1). Missing/insufficient h1 -> None (entry
    dropped, structural, disclosed).
    v43 EA1: series loaded via _load_h1_feature_series (closed/aligned trim, T/T2
    feature path only — zero counted impact disclosed pre-result)."""
    global _TRACK_T_H1_CACHE
    if feature_sym not in _TRACK_T_H1_CACHE:
        _TRACK_T_H1_CACHE[feature_sym] = _load_h1_feature_series(feature_sym)
    h1 = _TRACK_T_H1_CACHE[feature_sym]
    if h1 is None or h1["n"] < k + 2:
        return None
    j = int(np.searchsorted(h1["ts"], ts_in, side="right")) - 1
    if j < 0:
        return None
    i = j - k
    if i < 0:
        return None
    c0, c1 = float(h1["c"][i]), float(h1["c"][j])
    if c0 == 0:
        return None
    return float(c1 / c0 - 1.0)


def _track_t_scenarios() -> list[dict]:
    """v41.1 CA1: registry base copied VERBATIM with ONLY the id changed (R15;
    Track P/R precedent). Cells = the 5 R45-feature-computable survivors of the
    committed v40 Track T queue (see TRACK_T_CELLS above)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cell in TRACK_T_CELLS:
        base = reg.get(cell["base"])
        if base is None:
            log("TRACK T base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["base"], cell["cell"]))
            continue
        scen = dict(base)
        scen["id"] = cell["cell"]
        out.append(scen)
    return out


def _track_t2_scenarios() -> list[dict]:
    """v43 EA1: registry base copied VERBATIM with ONLY the id changed (R15;
    Track T precedent). Cells = the 7 collector-unlocked R45-blocked survivors of
    the committed v40 Track T queue (TRACK_T2_CELLS above; prereg
    v43_track_t2_prereg.json sha16 7d31c8d9144bb1ea committed BEFORE eval)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cell in TRACK_T2_CELLS:
        base = reg.get(cell["base"])
        if base is None:
            log("TRACK T2 base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["base"], cell["cell"]))
            continue
        scen = dict(base)
        scen["id"] = cell["cell"]
        out.append(scen)
    return out


def _track_u2_vol_thr(ratio: np.ndarray) -> np.ndarray:
    """Track U2 entry gate: trailing percentile of ATR14/price, window
    TRACK_U2_VOL_WINDOW, current bar INCLUDED (past data only — no lookahead,
    R48); minimum TRACK_U2_VOL_MIN_OBS else thr=0.0. MINING-VERBATIM
    (v383j_mine_ib1.vol_pctile_threshold; prereg 4415f38). No re-fit (R15)."""
    n = len(ratio)
    thr = np.empty(n, dtype=np.float64)
    for i in range(n):
        lo = i - TRACK_U2_VOL_WINDOW + 1
        w = ratio[max(0, lo):i + 1]
        w = w[np.isfinite(w)]
        thr[i] = (np.percentile(w, TRACK_U2_VOL_PCTILE)
                  if len(w) >= TRACK_U2_VOL_MIN_OBS else 0.0)
    return thr


def _track_u2_scenarios() -> list[dict]:
    """v38 3J IB3: build the 4 Track U2 scenario objects from the registry family
    defs EXACTLY as v383j_mine_ib1.reg_of built them (session=all regime=any
    intel_gate=none; params + tf=d1; config B pins horizon_cap=126 — the ONLY
    override). Missing family id in the registry = cell SKIPPED and logged
    verbatim (no fabrication, no substitution)."""
    fams = {f["family_id"]: f for f in json.loads((vb.REG).read_text()).get("families", [])}
    out = []
    for fid, fam_id, sym, ov in TRACK_U2_SPEC:
        f = fams.get(fam_id)
        if f is None:
            log("TRACK U2 family %s MISSING from registry - cell %s skipped (verbatim)" % (fam_id, fid))
            continue
        params = dict(f["params"])
        params.update(ov or {})
        out.append({"id": fid, "family_id": fam_id, "symbol": sym, "tf": "d1",
                    "session": "all", "regime": "any", "intel_gate": "none",
                    "primitive": f["primitive"], "params": params,
                    "exit_family": f["exit_family"], "dir": f["dir"],
                    "bias": f["bias"], "klass": f["klass"], "asset_class": "fx",
                    "parent_cite": f.get("parent_cite", "")})
    return out


def _track_p_r_scenarios() -> list[dict]:
    """v39.1 AE4: registry base copied VERBATIM with ONLY the id changed (R15)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for ids, base_id in ((TRACK_P_IDS, TRACK_P_BASE_ID), (TRACK_R_IDS, TRACK_R_BASE_ID)):
        base = reg.get(base_id)
        if base is None:
            log("TRACK P/R base %s MISSING from registry - cell skipped (verbatim)" % base_id)
            continue
        scen = dict(base)
        scen["id"] = ids[0]
        out.append(scen)
    return out


def _track_n_scenarios() -> list[dict]:
    """v36 AC2: Track N scenario = registry entry of V10-024378 copied VERBATIM with
    ONLY the id changed AND intel_gate none -> CGATE (trackN_cot_xag_v36.md; the CGATE
    is the ENGINE's registered gate applied by vb.gate_filter — no custom code)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    base = reg.get(TRACK_N_BASE_ID)
    out = []
    if base is None:
        log("TRACK N base %s MISSING from registry - cell skipped (verbatim)" % TRACK_N_BASE_ID)
        return out
    scen = dict(base)
    scen["id"] = TRACK_N_IDS[0]
    scen["intel_gate"] = "CGATE"  # the ONLY semantic change (pre-registered)
    out.append(scen)
    return out


def _track_f_scenarios() -> list[dict]:
    """v31 F4: build the 5 Track F scenario objects from the registry family defs
    EXACTLY as v28_d2_mining.py built base_scen (session=all regime=all intel_gate=none,
    params + tf=m5). Missing family id in the registry = cell SKIPPED and logged verbatim
    by the caller (no fabrication, no substitution)."""
    fams = {f["family_id"]: f for f in json.loads((vb.REG).read_text()).get("families", [])}
    out = []
    for fid, fam_id, sym in TRACK_F_SPEC:
        f = fams.get(fam_id)
        if f is None:
            log("TRACK F family %s MISSING from registry - cell %s skipped (verbatim)" % (fam_id, fid))
            continue
        out.append({"id": fid, "family_id": fam_id, "symbol": sym, "tf": "m5",
                    "session": "all", "regime": "all", "intel_gate": "none",
                    "primitive": f["primitive"], "params": f["params"],
                    "exit_family": f["exit_family"], "dir": f["dir"],
                    "bias": f["bias"], "klass": f["klass"], "asset_class": "fx",
                    "parent_cite": f.get("parent_cite", "")})
    return out


def _track_z_ref_state_at(ts_in: int) -> int:
    """v313l IE1 Track Z entry gate: XAUUSD_d1 reference GMM state at-or-before ts_in
    (pinned params, NO refit, no lookahead: state at bar j uses features up to bar j
    close; searchsorted right-1 = the reference bar whose ts <= entry ts). Missing
    reference series or ts before the first bar -> -1 (entry dropped, conservative,
    disclosed)."""
    if "ref" not in _TRACK_Z_STATE_CACHE:
        ref = None
        try:
            P = json.loads(_TRACK_Z_PARAMS_PATH.read_text())
            s = load_forward_series("XAUUSD", "d1", 0, 2000)
            if s is not None and s.get("n", 0) >= 30:
                ind = vb.indicators(s)
                n = s["n"]
                vol = np.nan_to_num(ind["atr"] / s["c"], nan=np.nan, posinf=np.nan)
                adx = np.nan_to_num(ind["adx14"], nan=np.nan)
                ret24 = np.full(n, np.nan)
                ret24[24:] = np.abs(s["c"][24:] / s["c"][:-24] - 1.0)
                F = np.vstack([vol, adx, ret24]).T
                mu = np.asarray(P["normalization"]["mu"], dtype=np.float64)
                sd = np.asarray(P["normalization"]["sd"], dtype=np.float64)
                sd = np.where(sd < 1e-12, 1.0, sd)
                okm = np.isfinite(F).all(axis=1)
                Z = (F - mu) / sd
                w = np.asarray(P["gmm"]["weights"], dtype=np.float64)
                gmu = np.asarray(P["gmm"]["means_zspace"], dtype=np.float64)
                gvar = np.asarray(P["gmm"]["vars_zspace"], dtype=np.float64)
                remap = {int(k): int(v) for k, v in
                         P["state_remap_orig_component_to_state"].items()}
                st = np.full(n, -1, dtype=np.int64)
                Zo = Z[okm]
                # argmax log-responsibility IDENTICAL to DiagGMM.predict: the
                # per-component log-det term -0.5*sum(log(2*pi*var)) is component-
                # dependent and MUST be included (v313l in-cycle self-catch: dropping
                # it mismatches predict on 48/601 finite bars; caught by parity test
                # BEFORE any counted trade existed — Z cells UNBOUND, disclosed)
                logdet = 0.5 * np.log(2 * np.pi * gvar[None]).sum(-1)
                comp = np.argmin(0.5 * ((Zo[:, None, :] - gmu[None]) ** 2 /
                                        gvar[None]).sum(-1) + logdet
                                 - np.log(w)[None], axis=1)
                st[okm] = [remap.get(int(c), -1) for c in comp]
                ref = {"ts": s["ts"], "st": st}
        except Exception as exc:  # fail-closed: gate returns -1 (drop), disclosed
            log("TRACK Z reference state unavailable this cycle (%s) - entries "
                "dropped (conservative, verbatim)" % type(exc).__name__)
            ref = None
        _TRACK_Z_STATE_CACHE["ref"] = ref
    ref = _TRACK_Z_STATE_CACHE["ref"]
    if ref is None:
        return -1
    # 3M IA0 C3 (prereg 1a448c0): the reference state used at entry ts is the
    # state of the last d1 day whose CLOSE time <= ts_in (C1 completed-bar index;
    # the entry day's own state is NOT yet computable at entry — 3M_00 disclosure
    # of the v313l executor gate leak). Matches the 3L atlas semantics exactly
    # (atlas gates signal bar day-D by day-D state; entry at D+1 00:00) and is
    # computable identically on device from the live completed-bar store.
    j = int(np.searchsorted(ref["ts"], ts_in - cc.DUR["d1"] + 1, side="right")) - 1
    if j < 0:
        return -1
    return int(ref["st"][j])


def _track_z_scenarios() -> list[dict]:
    """v313l IE1: Track Z cells from the registry FAMILY def VERBATIM (Track F
    builder pattern - the mined pooled variants were family-based, NOT registry-cell
    copies; the registry tsmom d1 long cells carry regime masks that would change
    semantics). Missing family = cells SKIPPED and logged verbatim (no fabrication,
    no substitution)."""
    fams = {f["family_id"]: f for f in json.loads((vb.REG).read_text()).get("families", [])}
    f = fams.get(TRACK_Z_FAM)
    out = []
    if f is None:
        log("TRACK Z family %s MISSING from registry - cells skipped (verbatim)" % TRACK_Z_FAM)
        return out
    for fid, sym in zip(TRACK_Z_IDS, TRACK_Z_SYMS):
        out.append({"id": fid, "family_id": TRACK_Z_FAM, "symbol": sym, "tf": "d1",
                    "session": "all", "regime": "all", "intel_gate": "none",
                    "primitive": f["primitive"], "params": dict(f["params"]),
                    "exit_family": f["exit_family"], "dir": f["dir"],
                    "bias": f["bias"], "klass": f["klass"], "asset_class": "metals",
                    "parent_cite": "v313l_regime_prereg_ie1.json (13f14a6+c21b26b) "
                                   "survivors RG3-GMM-*-POOLEDMETALS-long-s2"})
    return out


def _track_w_feature(sym: str, tf: str):
    """v313l IE3: cached feature series for Track W filters (forward store on device,
    histdata-equivalent dict shape; indicators computed once per cycle)."""
    key = "%s_%s" % (sym, tf)
    if key not in _TRACK_W_SERIES_CACHE:
        s = load_forward_series(sym, tf, 0, 2000)
        if s is not None and s.get("n", 0) >= 30:
            s["_ind"] = vb.indicators(s)
        _TRACK_W_SERIES_CACHE[key] = s
    return _TRACK_W_SERIES_CACHE[key]

def _track_v_feature(sym: str, tf: str):
    """v33 IA1: cached feature series for Track V filters (forward store on device,
    histdata-equivalent dict shape; indicators + IA1 _x superset computed once)."""
    key = "%s_%s" % (sym, tf)
    if key not in _TRACK_V_SERIES_CACHE:
        s = load_forward_series(sym, tf, 0, 2000)
        if s is not None and s.get("n", 0) >= 30:
            s["_ind"] = vb.indicators(s)
            cc.ensure_x(s)
        _TRACK_V_SERIES_CACHE[key] = s
    return _TRACK_V_SERIES_CACHE[key]


def _track_v_keep(cell: dict, sym: str, ts: int, side: int):
    """v33 IA1 FROZEN entry-side filter: delegates to v33_conventions.fam_cond - the
    IDENTICAL implementation the miner ran (single source of truth, parity by
    construction; per-cell parity ALSO asserted by tests vs the committed run).
    None = feature unavailable -> entry DROPPED (conservative, disclosed)."""
    tag, k = cell["tag"], cell["k"]
    h1 = _track_v_feature(sym, "h1")
    h4 = _track_v_feature(sym, "h4")
    d1 = _track_v_feature(sym, "d1")
    xau = _track_v_feature("XAUUSD", "h1")
    xag = _track_v_feature("XAGUSD", "h1")
    xau_d1 = _track_v_feature("XAUUSD", "d1")
    xag_d1 = _track_v_feature("XAGUSD", "d1")
    return cc.fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1)


def _track_y_feature(sym: str, tf: str):
    """3L IB1: cached feature series for Track Y filters (forward store on device,
    histdata-equivalent dict shape; indicators + _x superset computed once)."""
    key = "%s_%s" % (sym, tf)
    if key not in _TRACK_Y_SERIES_CACHE:
        s = load_forward_series(sym, tf, 0, 2000)
        if s is not None and s.get("n", 0) >= 30:
            s["_ind"] = vb.indicators(s)
            cc.ensure_x(s)
        _TRACK_Y_SERIES_CACHE[key] = s
    return _TRACK_Y_SERIES_CACHE[key]


def _track_y_keep(cell: dict, sym: str, ts: int, side: int):
    """3L IB1 FROZEN entry-side filter: delegates to v46_families.fam_cond - the
    IDENTICAL implementation the miner ran (single source of truth, parity by
    construction; per-cell parity ALSO asserted by tests vs the committed run).
    None = feature unavailable -> entry DROPPED (conservative, disclosed)."""
    tag, k = cell["tag"], cell["k"]
    h1 = _track_y_feature(sym, "h1")
    h4 = _track_y_feature(sym, "h4")
    d1 = _track_y_feature(sym, "d1")
    xau = _track_y_feature("XAUUSD", "h1")
    xag = _track_y_feature("XAGUSD", "h1")
    xau_d1 = _track_y_feature("XAUUSD", "d1")
    xag_d1 = _track_y_feature("XAGUSD", "d1")
    return ff46.fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1)


def _track_aa_feature(sym: str, tf: str):
    """3M v38 MB1: cached feature series for Track AA filters (forward store on
    device, histdata-equivalent dict shape; indicators + _x superset computed
    once)."""
    key = "%s_%s" % (sym, tf)
    if key not in _TRACK_AA_SERIES_CACHE:
        s = load_forward_series(sym, tf, 0, 2000)
        if s is not None and s.get("n", 0) >= 30:
            s["_ind"] = vb.indicators(s)
            cc.ensure_x(s)
        _TRACK_AA_SERIES_CACHE[key] = s
    return _TRACK_AA_SERIES_CACHE[key]


def _track_aa_keep(cell: dict, sym: str, ts: int, side: int):
    """3M v38 MB1 FROZEN entry-side filter: delegates to v48_families.fam_cond -
    the IDENTICAL implementation the miner ran (single source of truth, parity
    by construction; per-cell parity ALSO asserted by tests vs the committed
    run). None = feature unavailable -> entry DROPPED (conservative,
    disclosed)."""
    tag, k = cell["tag"], cell["k"]
    h1 = _track_aa_feature(sym, "h1")
    h4 = _track_aa_feature(sym, "h4")
    d1 = _track_aa_feature(sym, "d1")
    xau = _track_aa_feature("XAUUSD", "h1")
    xag = _track_aa_feature("XAGUSD", "h1")
    xau_d1 = _track_aa_feature("XAUUSD", "d1")
    xag_d1 = _track_aa_feature("XAGUSD", "d1")
    return ff48.fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1)


def _track_ab_feature(sym: str, tf: str):
    """3M v38 MC: cached feature series for Track AB regime states (forward store
    on device, histdata-equivalent dict shape; indicators + _x superset computed
    once)."""
    key = "%s_%s" % (sym, tf)
    if key not in _TRACK_AB_SERIES_CACHE:
        s = load_forward_series(sym, tf, 0, 2000)
        if s is not None and s.get("n", 0) >= 30:
            s["_ind"] = vb.indicators(s)
            cc.ensure_x(s)
        _TRACK_AB_SERIES_CACHE[key] = s
    return _TRACK_AB_SERIES_CACHE[key]


def _track_ab_keep(cell: dict, sym: str, ts: int, side: int):
    """3M v38 MC FROZEN regime gate: deterministic rolling-ATR-pctile state +
    dwell-age transition-timing, via v48_regime_mc.state_age_cache + keep — the
    IDENTICAL implementation the runner used (single source of truth, parity by
    construction; per-cell parity ALSO asserted by tests vs the committed run).
    None = feature unavailable -> entry DROPPED (conservative, disclosed).
    NOTE: side is carried for signature parity with _track_aa_keep; the regime
    gate is side-agnostic by prereg definition."""
    s = _track_ab_feature(sym, "h1")
    if s is None or s.get("n", 0) < 300:
        return None
    state, age = rmc.state_age_cache(s)
    j = cc.fidx_bisect(s["ts"], ts, cc.DUR["h1"])
    if j < 299:
        return None  # pctile unavailable (fail-closed, disclosed)
    v = rmc.keep(state, age, j, cell["state"], cell["mode"], cell["F"])
    if v is None:
        return None  # unknown state/mode fail-closed propagated (NOT bool()-flattened)
    return bool(v)


def _track_ac_feature(sym: str, tf: str):
    """3N v39 IB1: cached feature series for Track AC filters (forward store on
    device, histdata-equivalent dict shape; indicators + _x superset computed
    once)."""
    key = "%s_%s" % (sym, tf)
    if key not in _TRACK_AC_SERIES_CACHE:
        s = load_forward_series(sym, tf, 0, 2000)
        if s is not None and s.get("n", 0) >= 30:
            s["_ind"] = vb.indicators(s)
            cc.ensure_x(s)
        _TRACK_AC_SERIES_CACHE[key] = s
    return _TRACK_AC_SERIES_CACHE[key]


def _track_ac_keep(cell: dict, sym: str, ts: int, side: int):
    """3N v39 IB1 FROZEN entry-side filter: delegates to v49_families.fam_cond -
    the IDENTICAL implementation the miner ran (single source of truth, parity
    by construction; per-cell parity ALSO asserted by tests vs the committed
    run). None = feature unavailable -> entry DROPPED (conservative,
    disclosed)."""
    tag, k = cell["tag"], cell["k"]
    h1 = _track_ac_feature(sym, "h1")
    h4 = _track_ac_feature(sym, "h4")
    d1 = _track_ac_feature(sym, "d1")
    xau = _track_ac_feature("XAUUSD", "h1")
    xag = _track_ac_feature("XAGUSD", "h1")
    xau_d1 = _track_ac_feature("XAUUSD", "d1")
    xag_d1 = _track_ac_feature("XAGUSD", "d1")
    return ff49.fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1)


def _track_aj_feature(sym: str, tf: str):
    """v47.1 UG1: cached feature series for Track AJ filters (forward store on
    device, histdata-equivalent dict shape; indicators + _x superset computed
    once). Shares the same cache discipline as Track AC (separate cache key
    namespace)."""
    key = "aj_%s_%s" % (sym, tf)
    if key not in _TRACK_AJ_SERIES_CACHE:
        s = load_forward_series(sym, tf, 0, 2000)
        if s is not None and s.get("n", 0) >= 30:
            s["_ind"] = vb.indicators(s)
            cc.ensure_x(s)
        _TRACK_AJ_SERIES_CACHE[key] = s
    return _TRACK_AJ_SERIES_CACHE[key]


def _track_aj_keep(cell: dict, sym: str, ts: int, side: int):
    """v47.1 UG1 FROZEN entry-side filter: delegates to v471_families.fam_cond -
    the IDENTICAL implementation the miner ran (single source of truth, parity
    by construction; per-cell parity ALSO asserted by tests vs the committed
    run). None = feature unavailable -> entry DROPPED (conservative, disclosed)."""
    tag, k = cell["tag"], cell["k"]
    h1 = _track_aj_feature(sym, "h1")
    h4 = _track_aj_feature(sym, "h4")
    d1 = _track_aj_feature(sym, "d1")
    xau = _track_aj_feature("XAUUSD", "h1")
    xag = _track_aj_feature("XAGUSD", "h1")
    xau_d1 = _track_aj_feature("XAUUSD", "d1")
    xag_d1 = _track_aj_feature("XAGUSD", "d1")
    return ff471.fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1)


def _track_ak_feature(sym: str, tf: str):
    """v49.1 WA0: cached feature series for Track AK filters (forward store on
    device, histdata-equivalent dict shape; indicators + _x superset computed
    once). Shares the same cache discipline as Track AJ (separate namespace)."""
    key = "ak_%s_%s" % (sym, tf)
    if key not in _TRACK_AK_SERIES_CACHE:
        s = load_forward_series(sym, tf, 0, 2000)
        if s is not None and s.get("n", 0) >= 30:
            s["_ind"] = vb.indicators(s)
            cc.ensure_x(s)
        _TRACK_AK_SERIES_CACHE[key] = s
    return _TRACK_AK_SERIES_CACHE[key]


def _track_ak_keep(cell: dict, sym: str, ts: int, side: int):
    """v49.1 WA0 FROZEN entry-side filter: delegates to v48_families_k.fam_cond -
    the IDENTICAL implementation the miner ran (single source of truth, parity
    by construction; per-cell parity ALSO asserted by tests vs the committed
    run). None = feature unavailable -> entry DROPPED (conservative, disclosed)."""
    tag, k = cell["tag"], cell["k"]
    h1 = _track_ak_feature(sym, "h1")
    h4 = _track_ak_feature(sym, "h4")
    d1 = _track_ak_feature(sym, "d1")
    xau = _track_ak_feature("XAUUSD", "h1")
    xag = _track_ak_feature("XAGUSD", "h1")
    xau_d1 = _track_ak_feature("XAUUSD", "d1")
    xag_d1 = _track_ak_feature("XAGUSD", "d1")
    return ffk48.fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1)

def _track_ao_feature(sym: str, tf: str):
    """v50.1 XA0: cached feature series for Track AO filters (forward store on
    device, histdata-equivalent dict shape; indicators + _x superset computed
    once). Shares the same cache discipline as Track AK (separate namespace)."""
    key = "ao_%s_%s" % (sym, tf)
    if key not in _TRACK_AO_SERIES_CACHE:
        s = load_forward_series(sym, tf, 0, 2000)
        if s is not None and s.get("n", 0) >= 30:
            s["_ind"] = vb.indicators(s)
            cc.ensure_x(s)
        _TRACK_AO_SERIES_CACHE[key] = s
    return _TRACK_AO_SERIES_CACHE[key]


def _track_ao_keep(cell: dict, sym: str, ts: int, side: int):
    """v50.1 XA0 FROZEN entry-side filter: delegates to v49_families_m.fam_cond -
    the IDENTICAL implementation the miner ran (single source of truth, parity
    by construction; per-cell parity ALSO asserted by tests vs the committed
    run). None = feature unavailable -> entry DROPPED (conservative, disclosed)."""
    tag, k = cell["tag"], cell["k"]
    h1 = _track_ao_feature(sym, "h1")
    h4 = _track_ao_feature(sym, "h4")
    d1 = _track_ao_feature(sym, "d1")
    xau = _track_ao_feature("XAUUSD", "h1")
    xag = _track_ao_feature("XAGUSD", "h1")
    xau_d1 = _track_ao_feature("XAUUSD", "d1")
    xag_d1 = _track_ao_feature("XAGUSD", "d1")
    return ffm49.fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1)




def _track_ak_scenarios() -> list[dict]:
    """v49.1 WA0 AK BIND (owner word BIND AK, 2026-12-23): Track AK cells =
    registry base scenario copied VERBATIM with ONLY the id changed (Track
    AJ/AD/AC/V/Y/AA/AB pattern); the FROZEN entry-side filter is applied in the
    cycle loop via _track_ak_keep (predicates SHARED with the miner via
    v48_families_k.fam_cond, parity by construction). Missing base = cell
    SKIPPED and logged verbatim (no fabrication). 29 BH-FDR survivors of the
    v48 VE1 N=1024 K-grid mining (prereg 23f43a0aa70454d3 commit 98da4f5 BEFORE
    run R13; target >=10 => 29 MET; spec
    data/preregistration/trackak_cells_v48.json sha16 b44ee00f9d619f2e,
    asserted fail-closed at load). staging+bind != promotion (R25);
    kill-switch/halt-guard stay armed; never summed with historical 8,125,655."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_AK_IDS:
        cell = TRACK_AK_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK AK base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


# v49.1 WH5 STAGING -> v50.1 XA1 BIND AQ (owner word BIND AQ, 2026-12-24; prereg
# docs/preregistration/v49_wh5_seasonality_prereg.json commit 8ecb870 BEFORE run
# R13; N=98 = 7 AK bases x 7 hour-bands x 2 dow-classes; frozen gate set
# VERBATIM + shuffle 1234 + t-test + BH-FDR alpha 0.05 => 1 survivor
# SEAS-11_15-weekday-V10-024378 n=86 PF 5.80 exp_R 1.42 dd 1.21 p_t 0.0000;
# single-survivor class = exploratory-grade flag carried, R113 discipline;
# WH8-style confirmatory carry: seasonality hypothesis = theory-driven
# deterministic entry-time filter, no learned weights). Cells loaded from the
# frozen spec file (fail-closed; spec sha16 asserted at load). Spec defect
# disclosed: base_sid was authored truncated "V10", corrected to "V10-024378"
# BEFORE bind (trace: source_results wh5 survivors[0]; stats untouched; old
# sha16 c0c05035a5248197 -> new a196cc8b38f78f2a). Predicate = pure ts-derived
# (deterministic, no features, no learned weights; computability field
# "device-computable (ts-derived only)"). UNBOUND (lesson-26):
# TRACK_AQ_FORWARD_START_UTC=None until the bind commit after device-deploy
# verification. Never retroactive; never summed with the historical 8,125,655
# replays; per-cell n>=30 verdict gate + FULL B6 + C3 PBO-aware + R14 rider
# UNCHANGED at live cross; staging+bind != promotion (R25); kill-switch/
# halt-guard stay armed; rc=7 LOCKED.
_TRACK_AQ_SPEC_PATH = pathlib.Path(__file__).resolve().parents[1] / "data" / "preregistration" / "trackaq_cells_v49.json"
assert _hashlib.sha256(_TRACK_AQ_SPEC_PATH.read_bytes()).hexdigest()[:16] == "a196cc8b38f78f2a", "Track AQ spec sha16 drift (fail-closed)"
_TRACK_AQ_SPEC = json.loads(_TRACK_AQ_SPEC_PATH.read_text())
TRACK_AQ_IDS = [c["id"] for c in _TRACK_AQ_SPEC["cells"]]
TRACK_AQ_CELL_BY_ID = {c["id"]: {"sid": c["base_sid"], "hour_band_utc": c["hour_band_utc"],
                                 "dow_class": c["dow_class"]}
                       for c in _TRACK_AQ_SPEC["cells"]}
TRACK_AQ_FORWARD_START_UTC = "2026-12-23T22:15:06Z"  # v50.1 XA1 bind: first post-patch cycle observed verbatim in device executor.log at 2026-12-23T22:15:06Z ("299 scenarios (... AK 29 / AO 19 / AQ 1 / T 5 ...) ... aq_bound=UNBOUND"; lesson-26 mechanical bind, Track E/F/G/K/H34/L2/M/N/P/R/AC/AD/AJ/AK/AO precedent); trades counted ONLY from this instant (R114); counters monotonic; never retroactive
TRACK_AQ_FWD_START = (calendar.timegm(time.strptime(TRACK_AQ_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
                      if TRACK_AQ_FORWARD_START_UTC else None)
_TRACK_AQ_IDS_SET = set(TRACK_AQ_IDS)


def _track_aq_keep(cell: dict, sym: str, ts: int, side: int):
    """v50.1 XA1 FROZEN entry-time filter (v49.1 WH5 seasonality survivor,
    R15): UTC hour-band x dow-class membership at entry ts - the IDENTICAL
    implementation the miner ran (v49_wh_runs.py wh5 loop: hr=(ts//3600)%24,
    dow=gmtime(ts).tm_wday<5 => weekday; inb=(hr>=lo and hr<hi) if hi>lo else
    (hr>=lo or hr<hi); parity by construction). Pure ts-derived: deterministic,
    no features, no learned weights. Malformed band/ts => None -> entry DROPPED
    (conservative, disclosed; band format guaranteed by spec sha16 assert)."""
    try:
        ts = int(ts)
        lo, hi = (int(x) for x in cell["hour_band_utc"].split("-"))
    except Exception:
        return None
    hr = (ts // 3600) % 24
    dow = time.gmtime(ts).tm_wday
    cls = "weekday" if dow < 5 else "weekend"
    inb = (hr >= lo and hr < hi) if hi > lo else (hr >= lo or hr < hi)
    return bool(inb and cls == cell["dow_class"])


def _track_aq_scenarios() -> list[dict]:
    """v50.1 XA1 AQ BIND (owner word BIND AQ, 2026-12-24): Track AQ cells =
    registry base scenario copied VERBATIM with ONLY the id changed (Track
    AJ/AK/AO/AD/AC pattern); the FROZEN entry-time filter is applied in the
    cycle loop via _track_aq_keep (ts-derived; identical to the WH5 miner
    loop, parity by construction). Missing base = cell SKIPPED and logged
    verbatim (no fabrication). 1 BH-FDR survivor of the v49.1 WH5 N=98
    seasonality grid (prereg commit 8ecb870 BEFORE run R13; spec
    data/preregistration/trackaq_cells_v49.json sha16 a196cc8b38f78f2a,
    asserted fail-closed at load). staging+bind != promotion (R25);
    kill-switch/halt-guard stay armed; never summed with historical 8,125,655."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_AQ_IDS:
        cell = TRACK_AQ_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK AQ base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_ao_scenarios() -> list[dict]:
    """v50.1 XA0 AO BIND (owner word BIND AO, 2026-12-24): Track AO cells =
    registry base scenario copied VERBATIM with ONLY the id changed (Track
    AJ/AK/AD/AC/V/Y/AA/AB pattern); the FROZEN entry-side filter is applied in
    the cycle loop via _track_ao_keep (predicates SHARED with the miner via
    v49_families_m.fam_cond, parity by construction). Missing base = cell
    SKIPPED and logged verbatim (no fabrication). 19 BH-FDR survivors of the
    v49.1 WH2 N=1024 O-grid mining (prereg sha16 cb66f2894ea04ad8 commit 7313d2c
    BEFORE run R13; target >=10 => 19 MET; spec
    data/preregistration/trackao_cells_v49.json sha16 9a2171488842fd5b,
    asserted fail-closed at load). staging+bind != promotion (R25);
    kill-switch/halt-guard stay armed; never summed with historical 8,125,655."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_AO_IDS:
        cell = TRACK_AO_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK AO base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_ad_feature(sym: str, tf: str):
    """3N v39 IC: cached feature series for Track AD regime states (forward store
    on device, histdata-equivalent dict shape; indicators + _x superset computed
    once)."""
    key = "%s_%s" % (sym, tf)
    if key not in _TRACK_AD_SERIES_CACHE:
        s = load_forward_series(sym, tf, 0, 2000)
        if s is not None and s.get("n", 0) >= 30:
            s["_ind"] = vb.indicators(s)
            cc.ensure_x(s)
        _TRACK_AD_SERIES_CACHE[key] = s
    return _TRACK_AD_SERIES_CACHE[key]


def _track_ad_keep(cell: dict, sym: str, ts: int, side: int):
    """3N v39 IC FROZEN regime gate: deterministic rolling-ADX-pctile state +
    dwell-age transition-timing, via v49_regime_nc.state_age_cache + keep — the
    IDENTICAL implementation the runner used (single source of truth, parity by
    construction; per-cell parity ALSO asserted by tests vs the committed run).
    None = feature unavailable -> entry DROPPED (conservative, disclosed).
    NOTE: side is carried for signature parity with _track_ac_keep; the regime
    gate is side-agnostic by prereg definition."""
    s = _track_ad_feature(sym, "h1")
    if s is None or s.get("n", 0) < 300:
        return None
    state, age = rnc.state_age_cache(s)
    j = cc.fidx_bisect(s["ts"], ts, cc.DUR["h1"])
    if j < 299:
        return None  # pctile unavailable (fail-closed, disclosed)
    v = rnc.keep(state, age, j, cell["state"], cell["mode"], cell["F"])
    if v is None:
        return None  # unknown state/mode fail-closed propagated (NOT bool()-flattened)
    return bool(v)


def _track_x_keep(cell: dict, sym: str, ts: int, side: int, ce: "vb.CostEngine"):
    """v33 IB1 FROZEN entry filter (funding-state microstructure, R15):
    MC/bot = the last 8h funding observation at/before entry ts (predetermined at
    period start - no lookahead) is in the BOTTOM tercile of its trailing-90-obs
    window. Funding source = data/universe/funding_history_v10.json (ships in-repo;
    the cost engine already loads it - device-computable, R45). Returns
    True/False/None; None = funding unavailable -> entry DROPPED (conservative).
    Parity-tested vs the mining run."""
    if cell["tag"] != "MC" or cell["k"] != "bot":
        return None  # unknown filter -> drop (fail-closed, disclosed)
    f = ce.funding.get(sym)
    if not f:
        return None
    fts, rs = f
    j = int(np.searchsorted(fts, ts, side="right")) - 1
    if j < 0:
        return None
    lo = max(0, j - 89)
    win = np.asarray(rs[lo: j + 1], dtype=np.float64)
    if len(win) < 30:
        return None
    rate = float(rs[j])
    pct = float((win < rate).mean())
    return bool(pct <= 1.0 / 3.0)


def _w_ret_cond(series, ts, k, side, dur=3600):
    """C1-corrected (3M IA0): ret over bars fully CLOSED at ts (open-stamped series)."""
    if series is None:
        return None
    j = cc.fidx_bisect(series["ts"], ts, dur)
    i = j - int(k)
    if j < 0 or i < 0:
        return None
    c0, c1 = series["c"][i], series["c"][j]
    if c0 == 0:
        return None
    return side * (float(c1 / c0) - 1.0) > 0


def _w_slope_sign(series, ts, ema_n, span, dur=3600):
    """C1-corrected (3M IA0): EMA slope over bars fully CLOSED at ts."""
    if series is None:
        return None
    ss = cc.slope_sign_c1(series["ts"], series["c"], ts, ema_n, span, dur)
    return ss


def _track_w_keep(cell: dict, sym: str, ts: int, side: int):
    """v313l IE3 FROZEN entry-side filter — 3M IA0 CORRECTED (prereg 1a448c0):
    predicates math-IDENTICAL to the miner but every index uses the C1
    completed-bar convention (the bar containing ts is INCOMPLETE at entry on
    open-stamped series — 3M_00 disclosure). Parity-tested vs
    data/battery/v33_ia0_remediation_mine.json. GP/SE/DW verbatim-safe
    (unchanged). Returns True/False/None; None = feature unavailable -> entry
    DROPPED (conservative, disclosed)."""
    tag, k = cell["tag"], cell["k"]
    h1 = _track_w_feature(sym, "h1")
    h4 = _track_w_feature(sym, "h4")
    d1 = _track_w_feature(sym, "d1")
    xau = _track_w_feature("XAUUSD", "h1")
    xag = _track_w_feature("XAGUSD", "h1")
    if tag == "LLX":
        return _w_ret_cond(xau, ts, k, side, cc.DUR["h1"])
    if tag == "LLA":
        return _w_ret_cond(xag, ts, k, side, cc.DUR["h1"])
    if tag == "O1":
        return _w_ret_cond(h1, ts, k, side, cc.DUR["h1"])
    if tag == "H4":
        return _w_ret_cond(h4, ts, k, side, cc.DUR["h4"])
    if tag == "R6":
        return _w_ret_cond(h4, ts, k, side, cc.DUR["h4"])
    if tag == "SE":
        h = (ts % 86400) // 3600
        return {"asia": 0 <= h < 7, "london": 7 <= h < 13, "ny": 13 <= h < 21}.get(k, None)
    if tag == "DW":
        d = time.gmtime(ts).tm_wday  # 0=Mon
        return {"mon": d == 0, "fri": d == 4}.get(k, None)
    if tag == "AD":
        if h1 is None:
            return None
        j = cc.fidx_bisect(h1["ts"], ts, cc.DUR["h1"])
        if j < 0:
            return None
        a = h1["_ind"]["adx14"][j]
        if not np.isfinite(a):
            return None
        return (a >= 25) if k == "trend" else (a < 20)
    if tag == "E5":
        ss = _w_slope_sign(h1, ts, 50, 6, cc.DUR["h1"])
        return None if ss is None else (side * ss > 0)
    if tag == "E4":
        ss = _w_slope_sign(h4, ts, 20, 6, cc.DUR["h4"])
        if ss is None:
            return None
        return ss > 0 if k == "aligned" else ss < 0
    if tag == "M2":
        if d1 is None:
            return None
        j = cc.fidx_bisect(d1["ts"], ts, cc.DUR["d1"])
        if j < 20:
            return None
        ret = d1["c"][j] / d1["c"][j - 20] - 1.0
        return (side * ret > 0) if k == "aligned" else (side * ret < 0)
    if tag == "VP":
        if h1 is None:
            return None
        j = cc.fidx_bisect(h1["ts"], ts, cc.DUR["h1"])  # 3M IA0 C1
        if j < 300:
            return None
        ind = h1["_ind"]
        vol = ind["atr"][j - 300: j + 1] / h1["c"][j - 300: j + 1]
        v = ind["atr"][j] / h1["c"][j]
        if not np.isfinite(v):
            return None
        pct = float((vol[~np.isnan(vol)] < v).mean())
        return {"p<33": pct < 0.33, "p33-66": 0.33 <= pct <= 0.66,
                "p>66": pct > 0.66}.get(k, None)
    if tag == "DC":
        if h1 is None:
            return None
        j = cc.fidx_bisect(h1["ts"], ts, cc.DUR["h1"])  # 3M IA0 C1
        if j < 20:
            return None
        w = h1["c"][j - 20: j + 1]
        pos = (h1["c"][j] - w.min()) / (w.max() - w.min()) if w.max() > w.min() else 0.5
        return pos < 0.3 if k == "low" else pos > 0.7
    if tag == "GP":
        if d1 is None:
            return None
        j = int(np.searchsorted(d1["ts"], ts, side="right")) - 2
        if j < 1 or j + 1 >= d1["n"]:
            return None
        gap = d1["o"][j + 1] - d1["c"][j]
        if not np.isfinite(gap):
            return None
        return gap > 0 if k == "up" else gap < 0
    if tag == "VS":
        if h1 is None:
            return None
        j = cc.fidx_bisect(h1["ts"], ts, cc.DUR["h1"])  # 3M IA0 C1
        if j < 20:
            return None
        v = h1["v"][j]
        ma = h1["v"][j - 20: j].mean()
        if ma <= 0 or not np.isfinite(v):
            return None
        return (v / ma > 1.5) if k == "surge" else (v / ma < 0.7)
    if tag == "AT":
        if h1 is None:
            return None
        j = cc.fidx_bisect(h1["ts"], ts, cc.DUR["h1"])  # 3M IA0 C1
        if j < 50:
            return None
        ind = h1["_ind"]
        vol = ind["atr"][j - 50: j + 1] / h1["c"][j - 50: j + 1]
        v = ind["atr"][j] / h1["c"][j]
        if not np.isfinite(v):
            return None
        ma = np.nanmean(vol)
        if not np.isfinite(ma):
            return None
        return (v > ma) if k == "above" else (v < ma)
    return None  # unknown tag -> drop (fail-closed, disclosed)


def _track_w_scenarios() -> list[dict]:
    """v313l IE3: Track W cells = registry base scenario copied VERBATIM with ONLY
    the id changed (P/R pattern); the FROZEN entry filter is applied in the cycle loop.
    3M IA0: cells loaded from spec v2 (37 corrected-convention survivors).
    Missing base = cell SKIPPED and logged verbatim (no fabrication, no substitution)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_W_IDS:
        cell = TRACK_W_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK W base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_v_scenarios() -> list[dict]:
    """v33 IA1: Track V cells = registry base scenario copied VERBATIM with ONLY the
    id changed (Track W pattern); the FROZEN entry filter is applied in the cycle
    loop. Missing base = cell SKIPPED and logged verbatim (no fabrication)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_V_IDS:
        cell = TRACK_V_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK V base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_y_scenarios() -> list[dict]:
    """3L IB1: Track Y cells = registry base scenario copied VERBATIM with ONLY the
    id changed (Track V pattern); the FROZEN entry filter is applied in the cycle
    loop. Missing base = cell SKIPPED and logged verbatim (no fabrication)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_Y_IDS:
        cell = TRACK_Y_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK Y base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_aa_scenarios() -> list[dict]:
    """3M v38 MB1: Track AA cells = registry base scenario copied VERBATIM with
    ONLY the id changed (Track V/Y pattern); the FROZEN entry filter is applied
    in the cycle loop. Missing base = cell SKIPPED and logged verbatim (no
    fabrication)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_AA_IDS:
        cell = TRACK_AA_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK AA base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_ab_scenarios() -> list[dict]:
    """3M v38 MC: Track AB cells = registry base scenario copied VERBATIM with
    ONLY the id changed (Track V/Y/AA pattern); the FROZEN regime gate is applied
    in the cycle loop. Missing base = cell SKIPPED and logged verbatim (no
    fabrication)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_AB_IDS:
        cell = TRACK_AB_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK AB base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_ac_scenarios() -> list[dict]:
    """3N v39 IB1: Track AC cells = registry base scenario copied VERBATIM with
    ONLY the id changed (Track V/Y/AA pattern); the FROZEN entry filter is applied
    in the cycle loop. Missing base = cell SKIPPED and logged verbatim (no
    fabrication)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_AC_IDS:
        cell = TRACK_AC_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK AC base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _v52_derive_d1_from_h1(h1):
    """v52 ZB feature-path d1 derivation (86400s UTC left-closed bucket,
    IDENTICAL aggregation rule to the loader h4-from-h1 precedent; the
    prereg-declared h1->d1 resample semantics). None in => None out."""
    if h1 is None or h1.get("n", 0) == 0:
        return None
    agg = {}
    for i in range(h1["n"]):
        b = int(h1["ts"][i]) // 86400 * 86400
        e = agg.get(b)
        o_, h_, l_, c_, v_ = (float(h1["o"][i]), float(h1["h"][i]),
                              float(h1["l"][i]), float(h1["c"][i]), float(h1["v"][i]))
        if e is None:
            agg[b] = [o_, h_, l_, c_, v_]
        else:
            e[1] = max(e[1], h_); e[2] = min(e[2], l_); e[3] = c_; e[4] += v_
    items = sorted(agg.items())
    ts = np.array([b for b, _ in items], dtype=np.int64)
    arr = np.array([v for _, v in items], dtype=np.float64)
    return {"ts": ts, "o": arr[:, 0], "h": arr[:, 1], "l": arr[:, 2], "c": arr[:, 3],
            "v": np.maximum(arr[:, 4], 0.0), "n": int(len(ts)),
            "symbol": h1.get("symbol"), "tf": "d1", "derived_from": "h1_resample"}


def _v52_gap_ok(s, lookback, dur):
    """v52 ZB fail-closed continuity guard: the newest <lookback> bars must
    contain no inter-bar gap > 3*dur. FX/metals stores end 2025-12-31
    device-side; windows spanning the 2026 gap would be semantically invalid.
    False => feature series treated as unavailable (entry dropped, disclosed).
    v53 AA1 weekend-aware calibration (R159 hotfix; owner word AUTHORIZE DATA
    BACKFILL): ~24/5 FX/metals/indices feeds have structural Fri->Sun close +
    COMEX maintenance (~51h worst case) that must not fail the guard, else
    every 320h h1 window (2 weekends) would fail PERMANENTLY and the
    authorized backfill could never resume FX/metals accrual. Intraday
    (dur < 86400): max_gap = max(3*dur, 53*3600); d1: max(3*dur, 4*86400)
    — unified 96h allowance (hotfix#4) covers weekend + one holiday for any
    session structure). The guard's real target — the 11.5-month
    2026 store gap — stays blocked (>> 53h / >> 4d). No promotion gate
    touched; no strategy semantics changed."""
    if s is None or s.get("n", 0) < 2:
        return False
    ts = s["ts"][-min(lookback, s["n"]):]
    if len(ts) < 2:
        return False
    # v53 AA1 hotfix#4: unified 96h allowance — weekend + single-holiday
    # adjacency for ANY session structure (FX ~51h, COMEX ~50h, Nikkei ~66h
    # weekend / ~90h Fri->Tue holiday); blocks real outages >= 5d and the
    # 11.5-month 2026 store gap.
    # v53 AA1 hotfix#5: intraday 96h (hotfix#4); d1 7d — measured
    # structural maximum for the Nikkei calendar (Silver Week 6.00d
    # 2026-09-18->2026-09-24 verbatim); blocks >=8d d1 holes and the
    # 11.5-month 2026 store gap.
    max_gap = max(3 * dur, 4 * 86400) if dur < 86400 else max(3 * dur, 7 * 86400)
    return bool((np.diff(ts) <= max_gap).all())


def _track_as_feature(sym):
    """v52 ZB0: cached feature series for Track AS filters (h1/h4/d1 of the
    base + XAU/XAG context), each fail-closed gap-guarded; d1 falls back to
    the h1-resample derivation when no d1 store exists (crypto)."""
    key = "as_%s" % sym
    if key not in _TRACK_AS_SERIES_CACHE:
        h1 = load_forward_series(sym, "h1", 0, 2000, skip_header=False)
        if not _v52_gap_ok(h1, 320, 3600):
            h1 = None
        h4 = load_forward_series(sym, "h4", 0, 520, skip_header=False)  # v53 AA1 hotfix#2: h4 derived-from-h1 can never reach 2000 h4 bars (8000 h1 needed); 520 covers the 300-bar rsi window (BJ) + margin
        if not _v52_gap_ok(h4, 140, 14400):
            h4 = None
        d1 = load_forward_series(sym, "d1", 0, 260, skip_header=False)  # v53 AA1 hotfix#2: d1 stores hold ~250-700 rows; 260 covers the 200-bar BL window + 70-bar gap window + margin (also AU benign)
        if d1 is None:
            d1 = _v52_derive_d1_from_h1(h1)
        if not _v52_gap_ok(d1, 70, 86400):
            d1 = None
        xau = load_forward_series("XAUUSD", "h1", 0, 2000, skip_header=False)
        if not _v52_gap_ok(xau, 320, 3600):
            xau = None
        xag = load_forward_series("XAGUSD", "h1", 0, 2000, skip_header=False)
        if not _v52_gap_ok(xag, 320, 3600):
            xag = None
        xau_d1 = load_forward_series("XAUUSD", "d1", 0, 260, skip_header=False)  # v53 AA1 hotfix#2 (see sym d1 note)
        if xau_d1 is None:
            xau_d1 = _v52_derive_d1_from_h1(xau)
        if not _v52_gap_ok(xau_d1, 70, 86400):
            xau_d1 = None
        xag_d1 = load_forward_series("XAGUSD", "d1", 0, 260, skip_header=False)  # v53 AA1 hotfix#2 (see sym d1 note)
        if xag_d1 is None:
            xag_d1 = _v52_derive_d1_from_h1(xag)
        if not _v52_gap_ok(xag_d1, 70, 86400):
            xag_d1 = None
        for _s in (h1, h4, d1, xau, xag, xau_d1, xag_d1):
            if _s is not None and _s.get("n", 0) >= 30:
                _s["_ind"] = vb.indicators(_s)
                cc.ensure_x(_s)
        _TRACK_AS_SERIES_CACHE[key] = (h1, h4, d1, xau, xag, xau_d1, xag_d1)
    return _TRACK_AS_SERIES_CACHE[key]


def _track_as_keep(cell: dict, sym: str, ts: int, side: int):
    """v52 ZB0 FROZEN entry-side filter: v51_families_q.fam_cond — the
    IDENTICAL implementation the miner ran (parity by construction).
    None = feature unavailable -> entry DROPPED (fail-closed, disclosed)."""
    h1, h4, d1, xau, xag, xau_d1, xag_d1 = _track_as_feature(sym)
    return ffq.fam_cond(cell["tag"], cell["k"], ts, side, h1, h4, d1,
                        xau, xag, xau_d1, xag_d1)


def _track_at_feature(sym):
    """v52 ZB1: cached h1 series for Track AT vol_state (XAGUSD)."""
    key = "at_%s" % sym
    if key not in _TRACK_AT_SERIES_CACHE:
        s = load_forward_series(sym, "h1", 0, 2000)
        if not _v52_gap_ok(s, 320, 3600):
            s = None
        if s is not None and s.get("n", 0) >= 30:
            s["_ind"] = vb.indicators(s)
            cc.ensure_x(s)
        _TRACK_AT_SERIES_CACHE[key] = s
    return _TRACK_AT_SERIES_CACHE[key]


def _track_at_keep(cell: dict, sym: str, ts: int, side: int):
    """v52 ZB1 FROZEN entry-side filter: v51_regime_rvol.vol_state — WH1
    semantics verbatim (vol tercile x 2h freshness); keep iff state AND
    freshness match the frozen cell. None pair = unavailable -> dropped."""
    s = _track_at_feature(sym)
    st, fr = rvol.vol_state(s, ts)
    if st is None:
        return None
    return bool(st == cell["state"] and fr == cell["fresh"])


def _track_au_feature(sym: str, ts: int):
    """v52 ZB2: meta-label feature vector (runner order VERBATIM:
    [vol_pct_rank, adx14, rsi14, sin, cos, d1_close>=ema20_mean20])."""
    key = "au_%s" % sym
    if key not in _TRACK_AU_SERIES_CACHE:
        h1 = load_forward_series(sym, "h1", 0, 2000)
        if not _v52_gap_ok(h1, 320, 3600):
            h1 = None
        if h1 is not None and h1.get("n", 0) >= 30:
            h1["_ind"] = vb.indicators(h1)
            cc.ensure_x(h1)
        d1 = load_forward_series(sym, "d1", 0, 260)  # v53 AA1 hotfix#2: d1 stores hold ~250-700 rows; 260 covers the 200-bar BL window + 70-bar gap window + margin (also AU benign)
        if d1 is None:
            d1 = _v52_derive_d1_from_h1(h1)
        if not _v52_gap_ok(d1, 70, 86400):
            d1 = None
        _TRACK_AU_SERIES_CACHE[key] = (h1, d1)
    h1, d1 = _TRACK_AU_SERIES_CACHE[key]
    if h1 is None or d1 is None:
        return None
    j = cc.fidx_bisect(h1["ts"], ts, cc.DUR["h1"])
    if j < 30:
        return None
    jd = int(np.searchsorted(d1["ts"], ts, side="right")) - 1
    if jd < 20:
        return None
    hr = (int(ts) // 3600) % 24
    f1 = float(h1["_ind"]["vol_pct_rank"][j])
    f2 = float(h1["_ind"]["adx14"][j])
    f3 = float(h1["_ind"]["rsi14"][j])
    if not (np.isfinite(f1) and np.isfinite(f2) and np.isfinite(f3)):
        return None
    f6 = 1.0 if float(d1["c"][jd]) >= float(np.mean(d1["c"][max(0, jd - 19): jd + 1])) else 0.0
    return [f1, f2, f3, float(np.sin(2 * np.pi * hr / 24)),
            float(np.cos(2 * np.pi * hr / 24)), f6]


def _track_au_keep(cell: dict, sym: str, ts: int, side: int):
    """v52 ZB2 FROZEN meta-label gate: z = bias + w.f (runner layout, bias
    LAST), prob = sigmoid(z) (clip +-30), keep iff prob >= pinned threshold.
    None features -> entry DROPPED (fail-closed, disclosed)."""
    feats = _track_au_feature(sym, ts)
    if feats is None:
        return None
    z = _TRACK_AU_W[-1] + sum(w * f for w, f in zip(_TRACK_AU_W[:-1], feats))
    p = 1.0 / (1.0 + np.exp(-min(max(z, -30.0), 30.0)))
    return bool(p >= float(cell["threshold"]))


def _track_as_scenarios() -> list[dict]:
    """v52 ZB0 BIND AS: registry base scenario copied VERBATIM with ONLY the
    id changed (AD/AJ/AK/AO/AQ pattern). Missing base = cell SKIPPED and
    logged verbatim (no fabrication)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_AS_IDS:
        cell = TRACK_AS_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK AS base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_at_scenarios() -> list[dict]:
    """v52 ZB1 BIND AT: registry base copy pattern (2 XAGUSD m30 cells)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_AT_IDS:
        cell = TRACK_AT_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK AT base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_au_scenarios() -> list[dict]:
    """v52 ZB2 BIND AU: registry base copy pattern (1 DOGEUSDT m15 cell)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_AU_IDS:
        cell = TRACK_AU_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK AU base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_cs_keep(cell: dict, sym: str, ts: int, side: int):
    """v53 AA0 FROZEN entry-side filter: v51_families_q.fam_cond — the
    IDENTICAL implementation the ZG1 miner ran (parity by construction;
    shared module sha16 7063dcdb844f4644). Reuses the Track AS feature
    cache (identical series needs). None = feature unavailable -> entry
    DROPPED (fail-closed, disclosed)."""
    h1, h4, d1, xau, xag, xau_d1, xag_d1 = _track_as_feature(sym)
    return ffq.fam_cond(cell["tag"], cell["k"], ts, side, h1, h4, d1,
                        xau, xag, xau_d1, xag_d1)


def _track_cs_scenarios() -> list[dict]:
    """v53 AA0 BIND CS: registry base scenario copied VERBATIM with ONLY the
    id changed (AS/AT/AU precedent). Missing base = cell SKIPPED and logged
    verbatim (no fabrication)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_CS_IDS:
        cell = TRACK_CS_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK CS base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_be1_keep(cell: dict, sym: str, ts: int, side: int):
    """v54.1 ZC2 FROZEN entry-side filter: v51_families_q.fam_cond — the
    IDENTICAL implementation the BE1 round-3 miner ran (parity by
    construction; shared module). Reuses the Track AS feature cache
    (identical series needs). None = feature unavailable -> entry DROPPED
    (fail-closed, disclosed)."""
    h1, h4, d1, xau, xag, xau_d1, xag_d1 = _track_as_feature(sym)
    return ffq.fam_cond(cell["tag"], cell["k"], ts, side, h1, h4, d1,
                        xau, xag, xau_d1, xag_d1)


def _track_be1_scenarios() -> list[dict]:
    """v54.1 ZC2 BIND BE1: registry base scenario copied VERBATIM with ONLY
    the id changed (CS precedent). Missing base = cell SKIPPED and logged
    verbatim (no fabrication)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_BE1_IDS:
        cell = TRACK_BE1_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK BE1 base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_da_keep(cell: dict, sym: str, ts: int, side: int):
    """v54.1 ZC2 FROZEN entry-side filter: v54_families_e.fam_cond (E-series
    EA..EP) — the IDENTICAL implementation the round-4 MASSIVE MINING miner
    ran (parity by construction; module sha16 3b4d889ea0322884 asserted at
    spec load). Reuses the Track AS feature cache (identical series needs).
    None = feature unavailable -> entry DROPPED (fail-closed, disclosed)."""
    h1, h4, d1, xau, xag, xau_d1, xag_d1 = _track_as_feature(sym)
    # v56.1 RB4 PARITY (R221): the 9 REQUALIFIED DA cells are bound with the
    # SAME completed-bar semantics that re-qualified them (fe54 forming-bar
    # replay semantics differ from the re-qualification basis; miner==executor
    # requires the corrected module). fe54 itself stays frozen/unused.
    return fec.fam_cond(cell["tag"], cell["k"], ts, side, h1, h4, d1,
                        xau, xag, xau_d1, xag_d1)


def _track_tz_keep(cell: dict, sym: str, ts: int, side: int):
    """v56.1 RB3 FROZEN entry-side filter: v543_families_z.fam_cond
    (Z-series ZA..ZP) — the IDENTICAL implementation the TE1 v2 miner ran
    (parity by construction; module sha16 eabb3db61a62c224 asserted at spec
    load; completed-bar d1 semantics). Reuses the Track AS feature cache
    (identical series needs). None = feature unavailable -> entry DROPPED
    (fail-closed, disclosed)."""
    h1, h4, d1, xau, xag, xau_d1, xag_d1 = _track_as_feature(sym)
    return fz543.fam_cond(cell["tag"], cell["k"], ts, side, h1, h4, d1,
                          xau, xag, xau_d1, xag_d1)


def _track_tz_scenarios() -> list[dict]:
    """v56.1 RB3 BIND TZ: registry base scenario copied VERBATIM with ONLY
    the id changed (CS/DA/DB precedent). Missing base = cell SKIPPED and
    logged verbatim (no fabrication)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_TZ_IDS:
        cell = TRACK_TZ_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK TZ base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_ty_keep(cell: dict, sym: str, ts: int, side: int):
    """v55 AB1 FROZEN entry-side filter: v561_families_y.fam_cond
    (Y-series YA..YP) — the IDENTICAL implementation the RE1 miner ran
    (parity by construction; module sha16 9aecea2d0d1b6309 asserted at spec
    load; completed-bar d1 semantics). Reuses the Track AS feature cache
    (identical series needs). None = feature unavailable -> entry DROPPED
    (fail-closed, disclosed)."""
    h1, h4, d1, xau, xag, xau_d1, xag_d1 = _track_as_feature(sym)
    return fy561.fam_cond(cell["tag"], cell["k"], ts, side, h1, h4, d1,
                          xau, xag, xau_d1, xag_d1)


def _track_ty_scenarios() -> list[dict]:
    """v55 AB1 BIND TY: registry base scenario copied VERBATIM with ONLY
    the id changed (CS/DA/DB/TZ precedent). Missing base = cell SKIPPED and
    logged verbatim (no fabrication)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_TY_IDS:
        cell = TRACK_TY_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK TY base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_da_scenarios() -> list[dict]:
    """v54.1 ZC2 BIND DA: registry base scenario copied VERBATIM with ONLY
    the id changed (CS precedent). Missing base = cell SKIPPED and logged
    verbatim (no fabrication)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_DA_IDS:
        if cid in TRACKDA_VOID_IDS:  # v56.1 RB1: VOID (I-54.6; R221) — retire/freeze
            log("TRACK DA cell %s VOIDED by v56.1 RB1 re-qualification (I-54.6 forming-d1 lookahead; corrected legs failed frozen gates; R221) - skipped from composition (verbatim)"
                % cid)
            continue
        cell = TRACK_DA_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK DA base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_db_keep(cell: dict, sym: str, ts: int, side: int):
    """v54.1 ZD2 FROZEN entry-side filter: v54_families_l.fam_cond (L-series
    LA..LP) — the IDENTICAL implementation the round-5 MASSIVE MINING miner
    ran (parity by construction; module sha16 66b3dce6d02102e6 asserted at
    spec load). Reuses the Track AS feature cache (identical series needs).
    None = feature unavailable -> entry DROPPED (fail-closed, disclosed)."""
    h1, h4, d1, xau, xag, xau_d1, xag_d1 = _track_as_feature(sym)
    return fl54.fam_cond(cell["tag"], cell["k"], ts, side, h1, h4, d1,
                         xau, xag, xau_d1, xag_d1)


def _track_db_scenarios() -> list[dict]:
    """v54.1 ZD2 BIND DB: registry base scenario copied VERBATIM with ONLY
    the id changed (CS/DA precedent). Missing base = cell SKIPPED and logged
    verbatim (no fabrication)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_DB_IDS:
        cell = TRACK_DB_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK DB base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_gc_scenarios() -> list[dict]:
    """v47c R166(4) BIND GC: STANDALONE book-strategy scenario (NOT a registry
    copy) — the mined->bound construction IS the primitive p_book_bke_div5 run
    through the SAME replay engine (parity by construction with the amendment_5
    re-verification). Missing primitive = cell SKIPPED and logged verbatim."""
    out = []
    for cell in _TRACK_GC_SPEC["cells"]:
        if cell["primitive"] not in prim.PRIMITIVES:
            log("TRACK GC primitive %s MISSING - cell %s skipped (verbatim)"
                % (cell["primitive"], cell["id"]))
            continue
        scen = {"id": cell["id"], "symbol": cell["symbol"], "tf": cell["tf"],
                "family_id": cell["family_id"], "primitive": cell["primitive"],
                "params": dict(cell["params"]), "exit_family": cell["exit_family"],
                "dir": cell["dir"], "bias": cell["bias"], "klass": cell["klass"],
                "session": cell["session"], "regime": cell["regime"],
                "intel_gate": cell["intel_gate"]}
        out.append(scen)
    return out


def _track_ad_scenarios() -> list[dict]:
    """3N v39 IC: Track AD cells = registry base scenario copied VERBATIM with
    ONLY the id changed (Track V/Y/AA/AB/AC pattern); the FROZEN regime gate is
    applied in the cycle loop. Missing base = cell SKIPPED and logged verbatim (no
    fabrication)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_AD_IDS:
        cell = TRACK_AD_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK AD base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_aj_scenarios() -> list[dict]:
    """v48 VA0 AJ BIND (owner word AJ BIND, 2026-12-23): Track AJ cells =
    registry base scenario copied VERBATIM with ONLY the id changed (Track
    AD/AC/V/Y/AA/AB pattern); the FROZEN entry-side filter is applied in the
    cycle loop via _track_aj_keep (predicates SHARED with the miner via
    v471_families.fam_cond, parity by construction). Missing base = cell
    SKIPPED and logged verbatim (no fabrication). 9 BH-FDR survivors of the
    v47.1 UG1 N=1024 J-grid mining (prereg ca2a6bff4eb5a59b commit e70649a
    BEFORE run R13; target >=10 => 9 BELOW target disclosed verbatim R55;
    spec data/preregistration/trackaj_cells_v471.json sha16 25876d975839b407,
    asserted fail-closed at load). staging+bind != promotion (R25);
    kill-switch/halt-guard stay armed; never summed with historical 8,125,655."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_AJ_IDS:
        cell = TRACK_AJ_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK AJ base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_ag_feature(sym: str, tf: str):
    """2W LB1: cached feature series for Track AG (forward store on device,
    histdata-equivalent dict shape; indicators computed once per cycle)."""
    key = "%s_%s" % (sym, tf)
    if key not in _TRACK_AG_SERIES_CACHE:
        s = load_forward_series(sym, tf, 0, 2000)
        if s is not None and s.get("n", 0) >= 30:
            s["_ind"] = vb.indicators(s)
        _TRACK_AG_SERIES_CACHE[key] = s
    return _TRACK_AG_SERIES_CACHE[key]


def _track_ag_feats(cell: dict, sym: str, ts: int, side: int):
    """2W LB1 FROZEN features f1-f5 (identical math to the miner
    v321_lb1_metalabel.features, C1/C2 corrected): f1 side; f2 atr14/atr100 at
    the signal bar C1 EXACT-stamp index (open-stamped series: the signal bar is
    the last COMPLETED bar at entry - engine convention); f3 side-aware rsi14;
    f4 d1 ema20 bias at the ENTRY instant (C2: last completed d1 day);
    f5 d1 5-day slope x side. Returns np.array or None (any unavailable input ->
    None -> entry DROPPED, conservative fail-closed)."""
    own = _track_ag_feature(sym, cell["tf"])
    d1 = _track_ag_feature(sym, "d1")
    if own is None or own.get("n", 0) < 110 or d1 is None or d1.get("n", 0) < 25:
        return None
    i = int(np.searchsorted(own["ts"], ts))
    if i >= own["n"] or int(own["ts"][i]) != int(ts):
        return None  # exact signal-bar stamp required (the miner asserted the same)
    atr14 = float(own["_ind"]["atr"][i])
    if not np.isfinite(atr14) or atr14 <= 0:
        return None
    a100 = prim.atr(own["h"], own["l"], own["c"], 100)
    atr100 = float(a100[i]) if a100 is not None and np.isfinite(a100[i]) and a100[i] > 0 else atr14
    f2 = atr14 / atr100
    rs = prim.rsi(own["c"], 14)
    rv = float(rs[i]) if np.isfinite(rs[i]) else 50.0
    if side > 0:
        f3 = float(np.clip((rv - 30.0) / 20.0, 0, 3)) / 3.0
    else:
        f3 = float(np.clip((70.0 - rv) / 20.0, 0, 3)) / 3.0
    entry_ts = int(own["ts"][i + 1]) if i + 1 < own["n"] else int(ts) + int(cc.DUR[cell["tf"]])
    j = cc.fidx(d1["ts"], entry_ts, cc.DUR["d1"])
    if j < 0:
        return None
    e20 = cc.ema(d1["c"], 20)
    if not np.isfinite(e20[j]):
        return None
    f4 = 1.0 if float(d1["c"][j]) > float(e20[j]) else -1.0
    f5 = float(np.sign(float(d1["c"][j]) - float(d1["c"][j - 5])) * side) if j >= 5 else 0.0
    return np.array([float(side), f2, f3, f4, f5], dtype=np.float64)


def _track_ag_keep(cell: dict, sym: str, ts: int, side: int):
    """2W LB1 FROZEN meta-label keep rule: p = sigmoid(((X-mu)/sd) @ w) >= theta
    (params from trackag_cells_v321.json, NO device refit). TB labels are
    TRAIN-ONLY (never forward). Returns True/False/None; None = feature
    unavailable -> entry DROPPED (conservative, disclosed)."""
    X = _track_ag_feats(cell, sym, ts, side)
    if X is None:
        return None
    z = float(((X - np.array(cell["mu"], dtype=np.float64)) /
               np.array(cell["sd"], dtype=np.float64)) @ np.array(cell["w"], dtype=np.float64))
    p = 1.0 / (1.0 + math.exp(-max(-30.0, min(30.0, z))))
    return bool(p >= cell["theta"])


def _track_ag_scenarios() -> list[dict]:
    """2W LB1: Track AG cells = registry base scenario copied VERBATIM with ONLY the
    id changed (Track V/W/X pattern); the FROZEN meta-label keep rule is applied
    in the cycle loop. Missing base = cell SKIPPED and logged verbatim."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_AG_IDS:
        cell = TRACK_AG_CELL_BY_ID[cid]
        base = reg.get(cell["base_sid"])
        if base is None:
            log("TRACK AG base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["base_sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out


def _track_x_scenarios() -> list[dict]:
    """v33 IB1: Track X cells = registry base scenario copied VERBATIM with ONLY the
    id changed (Track V/W pattern); the FROZEN funding-state entry filter is applied
    in the cycle loop. Missing base = cell SKIPPED and logged verbatim."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_X_IDS:
        cell = TRACK_X_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK X base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        out.append(scen)
    return out



def _track_vwa_scenarios() -> list[dict]:
    """v57.3 WA5 BIND VWA: registry base scenario copied VERBATIM with ONLY id
    AND symbol changed (retarget pair per cell). Missing base = cell SKIPPED
    and logged verbatim (no fabrication)."""
    reg = {s["id"]: s for s in vb.load_registry()}
    out = []
    for cid in TRACK_VWA_IDS:
        cell = TRACK_VWA_CELL_BY_ID[cid]
        base = reg.get(cell["sid"])
        if base is None:
            log("TRACK VWA base %s MISSING from registry - cell %s skipped (verbatim)"
                % (cell["sid"], cid))
            continue
        scen = dict(base)
        scen["id"] = cid
        scen["symbol"] = cell["symbol"]
        out.append(scen)
    return out


def select_scenarios(trackb: dict) -> tuple[list[dict], dict]:
    """One attribution per scenario, precedence A > C (no double-count).
    v38 AD1 RETIRE B (owner word 2026-12-18): Track B selection REMOVED from
    this function - the 14 former B cells (squeeze_break__p1__mm__long /
    vol_breakout_lowvol__p0__R3__long on XAUUSD/XAGUSD/CHFJPY) are retired and
    are NOT re-admitted via the C canary fallback either (families removed from
    TRACK_C_FAMS). `trackb` kept in the signature for counters compat."""
    scens, meta = [], {"track_a": [], "track_b": [], "track_e": [], "track_f": [],
                       "track_g": [], "track_k": [], "track_h34": [], "track_l2": [],
                       "track_m": [], "track_n": [], "track_p": [], "track_r": [],
                       "track_z": [], "track_w": [], "track_v": [], "track_x": [], "track_ag": [], "track_y": [], "track_t": [], "track_t2": [],
                       "track_u2": [], "track_c": [], "track_aa": [], "track_ab": [], "track_ac": [], "track_ad": [], "track_aj": [], "track_ak": [], "track_ao": [], "track_aq": [], "track_as": [], "track_at": [], "track_au": [], "track_vwa": [], "track_cs": [], "track_be1": [], "track_da": [], "track_db": [], "track_tz": [], "track_ty": []}
    reg = {s["id"]: s for s in vb.load_registry()}
    seen: set[str] = set()
    # v44 FA3 PRE-STAGED A-REJECT (owner words PRE-STAGE GATE EVENTS 2026-12-19,
    # R50: only FIRE when the live gate actually crosses; never pre-apply).
    # The ONLY switch is the state-side file <FWD>/retirements.json, created
    # exclusively by scripts/v44_gate_actions.py ACTION A_REJECT when the live
    # pre-declared predicate crosses (v39.1: first n>=30 checkpoint with
    # DD@rung > 15%). No file = A cells accrue unchanged. Retired cells are
    # excluded from selection; their counters are FROZEN, never rewritten.
    retired_a: list = []
    retired_all: set = set()  # v44 R99: union of every list-valued track key
    try:
        ret_path = FWD / "retirements.json"
        if ret_path.exists():
            _ret_cfg = json.loads(ret_path.read_text())
            retired_a = list(_ret_cfg.get("track_a", []))
            # v44 R99 (owner words PHASE 3R 2026-12-22, verbatim: "KILL-SWITCH
            # CLEAR PER RUNBOOK (apply DD-breach rejections verbatim; KEEP BAR)"):
            # owner-worded DD-breach rejections may freeze cells of any track;
            # each list-valued key in retirements.json excludes those cells
            # from selection (counters frozen, never rewritten; never_summed
            # intact; no bar movement; no other cell touched).
            for _k, _v in _ret_cfg.items():
                if isinstance(_v, list):
                    retired_all.update(_v)
    except Exception as exc:
        retired_a = []  # fail-open disclosed: unreadable switch must NOT retire
        retired_all = set()
        log("v44 FA3: retirements.json unreadable (%r) - NO retirement applied "
            "(fail-open, disclosed)" % (exc,))
    for sid in retired_a:
        log("v44 FA3: A cell %s RETIRED per pre-declared gate action "
            "(retirements.json; counters frozen, not rewritten) - NOT selected"
            % sid)
    for sid in TRACK_A_IDS:
        if sid in retired_a:
            continue
        if sid in reg:
            scens.append(reg[sid]); meta["track_a"].append(sid); seen.add(sid)
    if trackb.get("status") == "ACTIVE" and trackb.get("candidates"):
        log("v38 AD1 RETIRE B: trackb_registry status=%r still says ACTIVE but Track B "
            "selection is REMOVED from code (owner word RETIRE B 2026-12-18) - CONFIG "
            "DRIFT, B cells are NOT selected" % (trackb.get("status"),))
    for sid in TRACK_E_IDS:  # v27.1 Track E (own forward_start; own counters namespace)
        if sid in reg and sid not in seen:
            scens.append(reg[sid]); meta["track_e"].append(sid); seen.add(sid)
    for scen_f in _track_f_scenarios():  # v31 F4 (own forward_start; own counters namespace)
        if scen_f["id"] not in seen:
            scens.append(scen_f); meta["track_f"].append(scen_f["id"]); seen.add(scen_f["id"])
    for scen_g in _track_g_scenarios():  # v32.1 H3 (own forward_start; own counters namespace)
        if scen_g["id"] not in seen:
            scens.append(scen_g); meta["track_g"].append(scen_g["id"]); seen.add(scen_g["id"])
    for scen_k in _track_k_scenarios():  # v34.1 Z2 (own forward_start; own counters namespace)
        if scen_k["id"] not in seen:
            scens.append(scen_k); meta["track_k"].append(scen_k["id"]); seen.add(scen_k["id"])
    for scen_h in _track_h34_scenarios():  # v34.1 Z2 (own forward_start; own counters namespace)
        if scen_h["id"] not in seen:
            scens.append(scen_h); meta["track_h34"].append(scen_h["id"]); seen.add(scen_h["id"])
    for scen_l2 in _track_l2_scenarios():  # v36 AC1 (own forward_start; own counters namespace)
        if scen_l2["id"] not in seen:
            scens.append(scen_l2); meta["track_l2"].append(scen_l2["id"]); seen.add(scen_l2["id"])
    for scen_m in _track_m_scenarios():  # v36 AC2 (own forward_start; own counters namespace)
        if scen_m["id"] not in seen:
            scens.append(scen_m); meta["track_m"].append(scen_m["id"]); seen.add(scen_m["id"])
    for scen_n in _track_n_scenarios():  # v36 AC2 (own forward_start; own counters namespace)
        if scen_n["id"] not in seen:
            scens.append(scen_n); meta["track_n"].append(scen_n["id"]); seen.add(scen_n["id"])
    for scen_p in _track_p_r_scenarios():  # v39.1 AE4 (own forward_start; own counters)
        if scen_p["id"] not in seen:
            scens.append(scen_p)
            meta["track_p" if scen_p["id"] in TRACK_P_IDS else "track_r"].append(scen_p["id"])
            seen.add(scen_p["id"])
    for scen_z in _track_z_scenarios():  # v313l IE1 (own forward_start; own counters)
        if scen_z["id"] not in seen:
            scens.append(scen_z); meta["track_z"].append(scen_z["id"]); seen.add(scen_z["id"])
    for scen_x in _track_x_scenarios():  # v33 IB1 (own forward_start; own counters)
        if scen_x["id"] not in seen:
            scens.append(scen_x); meta["track_x"].append(scen_x["id"]); seen.add(scen_x["id"])
    for scen_ag in _track_ag_scenarios():  # 2W LB1 (own forward_start; own counters)
        if scen_ag["id"] not in seen:
            scens.append(scen_ag); meta["track_ag"].append(scen_ag["id"]); seen.add(scen_ag["id"])
    for scen_v in _track_v_scenarios():  # v33 IA1 (own forward_start; own counters)
        if scen_v["id"] not in seen:
            scens.append(scen_v); meta["track_v"].append(scen_v["id"]); seen.add(scen_v["id"])
    for scen_y in _track_y_scenarios():  # 3L IB1 (own forward_start; own counters)
        if scen_y["id"] not in seen:
            scens.append(scen_y); meta["track_y"].append(scen_y["id"]); seen.add(scen_y["id"])
    for scen_aa in _track_aa_scenarios():  # 3M v38 MB1 (own forward_start; own counters)
        if scen_aa["id"] not in seen:
            scens.append(scen_aa); meta["track_aa"].append(scen_aa["id"]); seen.add(scen_aa["id"])
    for scen_ab in _track_ab_scenarios():  # 3M v38 MC (own forward_start; own counters)
        if scen_ab["id"] not in seen:
            scens.append(scen_ab); meta["track_ab"].append(scen_ab["id"]); seen.add(scen_ab["id"])
    for scen_ac in _track_ac_scenarios():  # 3N v39 IB1 (own forward_start; own counters)
        if scen_ac["id"] not in seen:
            scens.append(scen_ac); meta["track_ac"].append(scen_ac["id"]); seen.add(scen_ac["id"])
    for scen_ad in _track_ad_scenarios():  # 3N v39 IC (own forward_start; own counters)
        if scen_ad["id"] not in seen:
            scens.append(scen_ad); meta["track_ad"].append(scen_ad["id"]); seen.add(scen_ad["id"])
    for scen_aj in _track_aj_scenarios():  # v48 VA0 AJ BIND (own forward_start; own counters)
        if scen_aj["id"] not in seen:
            scens.append(scen_aj); meta["track_aj"].append(scen_aj["id"]); seen.add(scen_aj["id"])
    for scen_ak in _track_ak_scenarios():  # v49.1 WA0 AK BIND (own forward_start; own counters)
        if scen_ak["id"] not in seen:
            scens.append(scen_ak); meta["track_ak"].append(scen_ak["id"]); seen.add(scen_ak["id"])
    for scen_ao in _track_ao_scenarios():  # v50.1 XA0 AO BIND (own forward_start; own counters)
        if scen_ao["id"] not in seen:
            scens.append(scen_ao); meta["track_ao"].append(scen_ao["id"]); seen.add(scen_ao["id"])
    for scen_aq in _track_aq_scenarios():  # v50.1 XA1 AQ BIND (own forward_start; own counters)
        if scen_aq["id"] not in seen:
            scens.append(scen_aq); meta["track_aq"].append(scen_aq["id"]); seen.add(scen_aq["id"])
    for scen_as in _track_as_scenarios():  # v52 ZB0 BIND AS (own forward_start; own counters)
        if scen_as["id"] not in seen:
            scens.append(scen_as); meta["track_as"].append(scen_as["id"]); seen.add(scen_as["id"])
    for scen_vwa in _track_vwa_scenarios():  # v57.3 WA5 BIND VWA (own forward_start; own counters)
        if scen_vwa["id"] not in seen:
            scens.append(scen_vwa); meta["track_vwa"].append(scen_vwa["id"]); seen.add(scen_vwa["id"])
    for scen_at in _track_at_scenarios():  # v52 ZB1 BIND AT (own forward_start; own counters)
        if scen_at["id"] not in seen:
            scens.append(scen_at); meta["track_at"].append(scen_at["id"]); seen.add(scen_at["id"])
    for scen_au in _track_au_scenarios():  # v52 ZB2 BIND AU (own forward_start; own counters)
        if scen_au["id"] not in seen:
            scens.append(scen_au); meta["track_au"].append(scen_au["id"]); seen.add(scen_au["id"])
    for scen_cs in _track_cs_scenarios():  # v53 AA0 BIND CS (own forward_start; own counters)
        if scen_cs["id"] not in seen:
            scens.append(scen_cs); meta["track_cs"].append(scen_cs["id"]); seen.add(scen_cs["id"])
    for scen_be1 in _track_be1_scenarios():  # v54.1 ZC2 BIND BE1 (own forward_start; own counters)
        if scen_be1["id"] not in seen:
            scens.append(scen_be1); meta["track_be1"].append(scen_be1["id"]); seen.add(scen_be1["id"])
    for scen_da in _track_da_scenarios():  # v54.1 ZC2 BIND DA (own forward_start; own counters)
        if scen_da["id"] not in seen:
            scens.append(scen_da); meta["track_da"].append(scen_da["id"]); seen.add(scen_da["id"])
    for scen_db in _track_db_scenarios():  # v54.1 ZD2 BIND DB (own forward_start; own counters)
        if scen_db["id"] not in seen:
            scens.append(scen_db); meta["track_db"].append(scen_db["id"]); seen.add(scen_db["id"])
    for scen_tz in _track_tz_scenarios():  # v56.1 RB3 BIND TZ (own forward_start; own counters)
        if scen_tz["id"] not in seen:
            scens.append(scen_tz); meta["track_tz"].append(scen_tz["id"]); seen.add(scen_tz["id"])
    for scen_ty in _track_ty_scenarios():  # v55 AB1 BIND TY (own forward_start; own counters)
        if scen_ty["id"] not in seen:
            scens.append(scen_ty); meta["track_ty"].append(scen_ty["id"]); seen.add(scen_ty["id"])
    for scen_gc in _track_gc_scenarios():  # v47c R166(4) BIND GC (own forward_start; own counters)
        if scen_gc["id"] not in seen:
            scens.append(scen_gc); meta["track_gc"] = meta.get("track_gc", []) + [scen_gc["id"]]
            seen.add(scen_gc["id"])
    for scen_w in _track_w_scenarios():  # v313l IE3 (own forward_start; own counters)
        if scen_w["id"] not in seen:
            scens.append(scen_w); meta["track_w"].append(scen_w["id"]); seen.add(scen_w["id"])
    for scen_t in _track_t_scenarios():  # v41.1 CA1 ENQUEUE TRACK T (own forward_start; own counters)
        if scen_t["id"] not in seen:
            scens.append(scen_t)
            meta["track_t"].append(scen_t["id"])
            seen.add(scen_t["id"])
    for scen_t2 in _track_t2_scenarios():  # v43 EA1 TRACK T2 (own forward_start; own counters)
        if scen_t2["id"] not in seen:
            scens.append(scen_t2)
            meta["track_t2"].append(scen_t2["id"])
            seen.add(scen_t2["id"])
    for scen_u2 in _track_u2_scenarios():  # v38 3J IB3 TRACK U2 (own forward_start; own counters)
        if scen_u2["id"] not in seen:
            scens.append(scen_u2)
            meta["track_u2"].append(scen_u2["id"])
            seen.add(scen_u2["id"])
    for fam in TRACK_C_FAMS:
        for s in reg.values():
            if s["id"] in seen:
                continue
            if s.get("family_id") == fam and s.get("symbol") in TRACK_C_SYMS:
                if s["id"] in retired_all:
                    # v44 R99: owner-worded DD-breach rejection (counters frozen,
                    # never rewritten; never_summed intact; no bar movement).
                    log("v44 R99: C cell %s RETIRED per owner-worded DD-breach "
                        "rejection (retirements.json; counters frozen, not "
                        "rewritten) - NOT selected" % s["id"])
                    continue
                scens.append(s); meta["track_c"].append(s["id"]); seen.add(s["id"])
    # v46 R107 (owner words PHASE 3T 2026-12-23, verbatim: "KILL-SWITCH CLEAR
    # PER RUNBOOK (apply DD-breach rejections verbatim; KEEP BAR)"):
    # retirements.json applies to EVERY track - any list-valued key excludes
    # those cells from selection (counters frozen, never rewritten;
    # never_summed intact; no bar movement; no other cell touched). C cells
    # are skipped inline above (v44 R99); A cells via retired_a; this
    # post-filter covers every other track loop so the clear STICKS across
    # restarts (R107). Order-preserving; meta lists kept in sync.
    if retired_all:
        _retired_selected = sorted({s["id"] for s in scens
                                    if s["id"] in retired_all})
        if _retired_selected:
            scens = [s for s in scens if s["id"] not in retired_all]
            for _tk in meta:
                if isinstance(meta.get(_tk), list):
                    meta[_tk] = [x for x in meta[_tk]
                                 if x not in retired_all]
            for _sid in _retired_selected:
                log("v46 R107: cell %s RETIRED per owner-worded DD-breach "
                    "rejection (retirements.json; counters frozen, not "
                    "rewritten) - NOT selected" % _sid)
    return scens, meta


def pool_metrics(A: np.ndarray, rung: float) -> dict:
    pnl = A[:, 7]
    n = len(pnl)
    wr = float((pnl > 0).mean()) if n else 0.0
    gw = pnl[pnl > 0].sum()
    gl = abs(pnl[pnl <= 0].sum())
    pf = float(gw / gl) if gl > 0 else (999.0 if gw > 0 else 0.0)
    eq = np.empty(n + 1); eq[0] = DEMO_EQUITY
    for i in range(n):
        eq[i + 1] = eq[i] * (1 + rung * pnl[i])
    peak = np.maximum.accumulate(eq)
    dd = float(((peak - eq) / peak).max()) * 100 if n else 0.0
    return {"n": n, "wr": round(wr, 4), "pf": round(min(pf, 999), 4),
            "exp_R": round(float(pnl.mean()), 4) if n else 0.0,
            "dd_pct_at_rung_3k": round(dd, 2),
            "final_equity_3k": round(float(eq[-1]), 2)}


def portfolio_sim(A: np.ndarray, symbols_by_sid: dict, sids: list, rung: float) -> dict:
    """V5 execution constraints on the pooled forward trade set (paper sim).
    Input rows: metrics_and_save schema (ts_in c0, net_r c7, ts_out c10)."""
    order = np.argsort(A[:, 0], kind="stable")
    acc, rej, losses_streak, pause_until = [], [], 0, -1
    open_pos: dict[str, int] = {}
    day_counts: dict[int, int] = {}
    eq, kill, kill_ts = DEMO_EQUITY, False, None
    peak = DEMO_EQUITY
    for i in order:
        ts_in = int(A[i, 0]); ts_out = int(A[i, 10]); net_r = float(A[i, 7])
        sid = sids[i]
        sym = symbols_by_sid.get(sid, sid)
        day = ts_in // DAY
        if kill:
            rej.append({"ts_in": ts_in, "sid": sid, "reason": "kill_switch"}); continue
        if ts_in < pause_until:
            rej.append({"ts_in": ts_in, "sid": sid, "reason": "pause_3loss"}); continue
        if len(open_pos) >= LIMITS["max_concurrent_symbols"]:
            rej.append({"ts_in": ts_in, "sid": sid, "reason": "concurrent_cap"}); continue
        if day_counts.get(day, 0) >= LIMITS["max_entries_per_utc_day"]:
            rej.append({"ts_in": ts_in, "sid": sid, "reason": "daily_cap"}); continue
        acc.append(i)
        day_counts[day] = day_counts.get(day, 0) + 1
        open_pos = {s: t for s, t in open_pos.items() if t > ts_in}
        open_pos[sym] = max(open_pos.get(sym, 0), ts_out)
        eq *= (1 + rung * net_r)
        peak = max(peak, eq)
        dd = (peak - eq) / peak * 100
        if net_r <= 0:
            losses_streak += 1
            if losses_streak >= LIMITS["pause_after_consecutive_losses"]:
                pause_until = (day + 1) * DAY
                losses_streak = 0
        else:
            losses_streak = 0
        if dd > LIMITS["kill_switch_dd_pct_at_rung"]:
            kill, kill_ts = True, ts_in
    idx = np.array(sorted(acc), dtype=int)
    Aacc = A[idx] if len(idx) else A[:0]
    pm = pool_metrics(Aacc, rung)
    pm.update({"rejected": len(rej), "kill_switch": kill, "kill_switch_ts": kill_ts,
               "limits": LIMITS,
               "rejection_reasons": {r: sum(1 for x in rej if x["reason"] == r)
                                     for r in {x["reason"] for x in rej}}})
    postmortems = [{"ts_in": int(A[i, 0]), "ts_out": int(A[i, 10]), "sid": sids[i],
                    "net_r": round(float(A[i, 7]), 4), "hold": int(A[i, 8]),
                    "cost_frac": round(float(A[i, 5]), 8)}
                   for i in idx if A[i, 7] <= 0]
    return {"portfolio": pm, "accepted_idx": idx.tolist(), "postmortems": postmortems}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--root", default=None)
    a = ap.parse_args()
    if a.root:
        global ROOT, FWD
        ROOT = pathlib.Path(a.root); FWD = ROOT / "data" / "forward"
    # v39.1 AF4: per-trade ledgers live on the STATE side (R36) — the battery module's
    # TRADES default points at the code repo; retarget to the state tree at startup.
    vb.TRADES = ROOT / "data" / "forward" / "trades"
    prereg = json.loads((ROOT / "data" / "preregistration" / "prereg_v14.json").read_text())
    fwd_start = int(prereg["forward_start_epoch_s"])
    rung = float(prereg["track_a"]["rung_frac"])
    warmup = int(json.loads((ROOT / "data" / "forward" / "v14_universe.json")
                            .read_text())["warmup_context"]["bars"])
    uni = json.loads((ROOT / "data" / "forward" / "v14_universe.json").read_text())
    warmup_d1 = int(uni["warmup_context"]["d1_warmup_days"])
    trackb = json.loads((ROOT / "data" / "preregistration" / "trackb_registry.json").read_text())

    # v45.1 GB2 (R53, BUILD-ONLY): kill-switch trigger-file consumption — when
    # data/forward/kill_switch_state.json says active=true, the cycle HALTS
    # BEFORE any trade computation (no new entries; counted state untouched;
    # recompute-only semantics preserved). Trigger file is written by
    # scripts/v45_kill_switch.py (owner manual word or pre-declared auto
    # trigger). Missing/corrupt file = normal run (fail-safe continuity).
    ks_path = FWD / "kill_switch_state.json"
    if ks_path.exists():
        try:
            ks = json.loads(ks_path.read_text())
        except ValueError:
            ks = {}
        if ks.get("active") is True:
            log("v45.1 GB2 KILL-SWITCH ACTIVE: %s (utc %s) — cycle halted BEFORE "
                "trade computation; no new entries; counted state untouched; "
                "owner clears per live_readiness runbook"
                % (ks.get("reason") or "unspecified", ks.get("utc") or "?"))
            return 0

    # forward COT merged BEFORE CostEngine construction (same cot_z code)
    vb.COT = merged_cot_file()
    vb.TRADES = FWD / "trades"
    vb.TRADES.mkdir(parents=True, exist_ok=True)
    ce = vb.CostEngine()
    vb.FUND_P90.clear()
    for sym, d in ce.funding.items():
        rates = d[1]
        vb.FUND_P90[sym] = float(np.percentile(np.abs(rates), 90)) if rates else 0.0
    f = json.loads(vb.FUND.read_text())
    ce.funding = {}
    for sym, d in f.get("symbols", {}).items():
        ce.funding[sym] = ([r["t"] for r in d["series"]], [r["r"] for r in d["series"]])

    scens, meta = select_scenarios(trackb)
    log("v14 executor: %d scenarios (A %d / B %d / E %d / F %d / G %d / K %d / H34 %d / L2 %d / M %d / N %d / P %d / R %d / Z %d / W %d / V %d / X %d / AG %d / Y %d / AA %d / AB %d / AC %d / AD %d / AJ %d / AK %d / AO %d / AQ %d / AS %d / AT %d / AU %d / CS %d / BE1 %d / DA %d / DB %d / GC %d / TZ %d / TY %d / T %d / T2 %d / U2 %d / C %d), "
        "forward_start=%s, warmup=%d, f_bound=%s, g_bound=%s, k_bound=%s, h34_bound=%s, l2_bound=%s, m_bound=%s, n_bound=%s, p_bound=%s, r_bound=%s, z_bound=%s, w_bound=%s, v_bound=%s, x_bound=%s, ag_bound=%s, y_bound=%s, aa_bound=%s, ab_bound=%s, ac_bound=%s, ad_bound=%s, aj_bound=%s, ak_bound=%s, ao_bound=%s, aq_bound=%s, as_bound=%s, at_bound=%s, au_bound=%s, cs_bound=%s, be1_bound=%s, da_bound=%s, db_bound=%s, gc_bound=%s, tz_bound=%s, ty_bound=%s, t_bound=%s, t2_bound=%s, u2_bound=%s"
        % (len(scens), len(meta["track_a"]), len(meta["track_b"]), len(meta["track_e"]),
           len(meta["track_f"]), len(meta["track_g"]), len(meta["track_k"]),
           len(meta["track_h34"]), len(meta["track_l2"]), len(meta["track_m"]),
           len(meta["track_n"]), len(meta.get("track_p", [])), len(meta.get("track_r", [])),
           len(meta.get("track_z", [])), len(meta.get("track_w", [])), len(meta.get("track_v", [])), len(meta.get("track_x", [])),
           len(meta.get("track_ag", [])), len(meta.get("track_y", [])),
           len(meta.get("track_aa", [])), len(meta.get("track_ab", [])), len(meta.get("track_ac", [])), len(meta.get("track_ad", [])),
           len(meta.get("track_aj", [])),
           len(meta.get("track_ak", [])),
           len(meta.get("track_ao", [])),
           len(meta.get("track_aq", [])),
           len(meta.get("track_as", [])), len(meta.get("track_at", [])), len(meta.get("track_au", [])),
           len(meta.get("track_cs", [])),
           len(meta.get("track_be1", [])), len(meta.get("track_da", [])),
           len(meta.get("track_db", [])), len(meta.get("track_gc", [])),
           len(meta.get("track_tz", [])), len(meta.get("track_ty", [])),
           len(meta.get("track_t", [])), len(meta.get("track_t2", [])), len(meta.get("track_u2", [])), len(meta["track_c"]),
           prereg["forward_start_utc"], warmup,
           TRACK_F_FORWARD_START_UTC or "UNBOUND", TRACK_G_FORWARD_START_UTC or "UNBOUND",
           TRACK_K_FORWARD_START_UTC or "UNBOUND", TRACK_H34_FORWARD_START_UTC or "UNBOUND",
           TRACK_L2_FORWARD_START_UTC or "UNBOUND", TRACK_M_FORWARD_START_UTC or "UNBOUND",
           TRACK_N_FORWARD_START_UTC or "UNBOUND",
           TRACK_P_FORWARD_START_UTC or "UNBOUND", TRACK_R_FORWARD_START_UTC or "UNBOUND",
           TRACK_Z_FORWARD_START_UTC or "UNBOUND",
           TRACK_W_FORWARD_START_UTC or "UNBOUND",
           TRACK_V_FORWARD_START_UTC or "UNBOUND", TRACK_X_FORWARD_START_UTC or "UNBOUND",
           TRACK_AG_FORWARD_START_UTC or "UNBOUND", TRACK_Y_FORWARD_START_UTC or "UNBOUND",
           TRACK_AA_FORWARD_START_UTC or "UNBOUND", TRACK_AB_FORWARD_START_UTC or "UNBOUND",
           TRACK_AC_FORWARD_START_UTC or "UNBOUND",
           TRACK_AD_FORWARD_START_UTC or "UNBOUND",
           TRACK_AJ_FORWARD_START_UTC or "UNBOUND",
           TRACK_AK_FORWARD_START_UTC or "UNBOUND",
           TRACK_AO_FORWARD_START_UTC or "UNBOUND",
           TRACK_AQ_FORWARD_START_UTC or "UNBOUND",
           TRACK_AS_FORWARD_START_UTC or "UNBOUND",
           TRACK_AT_FORWARD_START_UTC or "UNBOUND",
           TRACK_AU_FORWARD_START_UTC or "UNBOUND",
           TRACK_CS_FORWARD_START_UTC or "UNBOUND",
           TRACK_BE1_FORWARD_START_UTC or "UNBOUND",
           TRACK_DA_FORWARD_START_UTC or "UNBOUND",
           TRACK_DB_FORWARD_START_UTC or "UNBOUND",
           TRACK_GC_FORWARD_START_UTC or "UNBOUND",
           TRACK_TZ_FORWARD_START_UTC or "UNBOUND",
           TRACK_TY_FORWARD_START_UTC or "UNBOUND",
           TRACK_T_FORWARD_START_UTC or "UNBOUND", TRACK_T2_FORWARD_START_UTC or "UNBOUND",
           TRACK_U2_FORWARD_START_UTC or "UNBOUND"))
    def _v52_rotate_cells() -> None:
        """v52 ZA1 (R135/R156): cells_v14.jsonl grows ~3.6MB/h (rows appended
        per cycle); the git mirror hit GitHub's 100MB hard file limit
        2026-12-24 (GH001 pre-receive declined). Policy: archive the FULL
        ledger device-side (state volume = source of truth per V1, gzip) and
        keep the LAST 10MB tail as the live file; last-row-per-scenario
        semantics preserved for every consumer (reconcile/dashboard/gate
        checkers). Runs at cycle START (previous cycle's cells_fh is closed:
        no write race). Fail-open, disclosed."""
        import gzip
        import shutil
        _c = FWD / "cells_v14.jsonl"
        _MAX, _TAIL = 60 * 1024 * 1024, 10 * 1024 * 1024
        try:
            if not _c.exists() or _c.stat().st_size <= _MAX:
                return
            _arc = FWD / "archive"
            _arc.mkdir(parents=True, exist_ok=True)
            _gz = _arc / ("cells_v14_full_%s.jsonl.gz" % time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()))
            with open(_c, "rb") as fi, gzip.open(_gz, "wb", compresslevel=6) as fo:
                shutil.copyfileobj(fi, fo, length=1024 * 1024)
            with open(_c, "rb") as fi:
                fi.seek(0, 2)
                _sz = fi.tell()
                fi.seek(max(0, _sz - _TAIL))
                _tail = fi.read().splitlines(True)
            if _tail and not _tail[0].endswith(b"\n"):
                _tail = _tail[1:]
            _tmp = _c.with_suffix(".jsonl.rotating")
            with open(_tmp, "wb") as fo:
                fo.writelines(_tail)
            _tmp.replace(_c)
            log("v52 R135 cells rotation: %d bytes archived -> %s; live tail=%d bytes (last-row-per-scenario preserved)"
                % (_sz, _gz.name, sum(len(x) for x in _tail)))
        except Exception as exc:  # noqa: BLE001
            log("v52 R135 cells rotation FAILED (fail-open, disclosed): %r" % (exc,))
    _v52_rotate_cells()
    cells_fh = open(FWD / "cells_v14.jsonl", "a")
    # v52 ZA1 (R157): FULL track coverage — the previous dict omitted 12 tracks
    # whose trades then fell through the attribution chain's `else` into the
    # track_c pool, inflating research_trades (observed 2026-12-24: research
    # counter 119 vs track_c cells sum 116 = AJ's 3 trades misattributed).
    pools = {"track_a": [], "track_b": [], "track_e": [], "track_f": [],
             "track_g": [], "track_k": [], "track_h34": [], "track_l2": [],
             "track_m": [], "track_n": [], "track_p": [], "track_r": [],
             "track_z": [], "track_w": [], "track_v": [], "track_x": [],
             "track_ag": [], "track_y": [], "track_aa": [], "track_ab": [],
             "track_ac": [], "track_ad": [], "track_aj": [], "track_ak": [],
             "track_ao": [], "track_aq": [], "track_as": [], "track_at": [],
             "track_au": [], "track_vwa": [], "track_cs": [], "track_be1": [], "track_da": [], "track_db": [], "track_tz": [], "track_ty": [], "track_t": [], "track_t2": [],
             "track_u2": [], "track_c": []}  # track -> (sid, sym, A)
    pool_row = []  # (track, sid, sym, row)
    track_e_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track E ledger)
    track_f_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track F ledger)
    track_g_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track G ledger, v32.1)
    track_k_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track K ledger, v34.1)
    track_h34_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track H34 ledger, v34.1)
    track_l2_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track L2 ledger, v36 AC1)
    track_m_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track M ledger, v36 AC2)
    track_n_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track N ledger, v36 AC2)
    track_a_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track A ledger, v39 AF6)
    track_p_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track P ledger, v39 AE4)
    track_r_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track R ledger, v39 AE4)
    track_z_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track Z ledger, v313l IE1)
    track_w_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track W ledger, v313l IE3)
    track_v_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track V ledger, v33 IA1)
    track_x_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track X ledger, v33 IB1)
    track_ag_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AG ledger, 2W LB1)
    track_y_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track Y ledger, 3L IB1)
    track_aa_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AA ledger, 3M v38 MB1)
    track_ab_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AB ledger, 3M v38 MC)
    track_ac_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AC ledger, 3N v39 IB1)
    track_aj_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AJ ledger, v47.1 UG1)
    track_ak_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AK ledger, v49.1 WA0)
    track_vwa_fwd: dict[str, int] = {}  # cid -> forward trades this cycle (Track VWA ledger, v57.3 WA5)
    track_ao_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AO ledger, v50.1 XA0)
    track_aq_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AQ ledger, v50.1 XA1)
    track_cs_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track CS ledger, v53 AA0)
    track_be1_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track BE1 ledger, v54.1 ZC2)
    track_da_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track DA ledger, v54.1 ZC2)
    track_db_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track DB ledger, v54.1 ZD2)
    track_tz_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track TZ ledger, v56.1 RB3)
    track_ty_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track TY ledger, v55 AB1)
    track_gc_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track GC ledger, v47c R166(4))
    track_as_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AS ledger, v52 ZB0)
    track_at_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AT ledger, v52 ZB1)
    track_au_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AU ledger, v52 ZB2)
    track_ad_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track AD ledger, 3N v39 IC)
    track_t_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track T ledger, v41.1 CA1)
    track_t2_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track T2 ledger, v43 EA1)
    track_u2_fwd: dict[str, int] = {}  # sid -> forward trades this cycle (Track U2 ledger, v38 3J IB3)
    series_cache: dict = {}
    done_sigs = set()
    for scen in scens:
        sym, tf = scen["symbol"], scen["tf"]
        # v38 3J IB3: Track U2 D1 cells need >= 500 gate window + 273 momentum
        # lookback of warmup (prereg trackU2_tsmom_v383j.md: warmup=1200 D1 bars);
        # the global 600-bar warmup_context is m5-centric. Warmup-entry trades are
        # NEVER counted (AD-017 FORWARD FILTER below, engine verbatim).
        w_scen = max(warmup, TRACK_U2_WARMUP_MIN) if scen["id"] in TRACK_U2_IDS else warmup
        s = load_forward_series(sym, tf, fwd_start, w_scen,
                                allow_derive_m15=scen["id"] in _V52_DERIVE_M15_IDS)
        row = {"scenario": scen["id"], "symbol": sym, "tf": tf,
               "family_id": scen["family_id"], "forward_bars": (s or {}).get("n_forward", 0)}
        if s is None:
            row.update({"n": 0, "note": "insufficient forward/context bars yet"})
            cells_fh.write(json.dumps(row) + "\n"); continue
        ind = vb.indicators(s)
        d1 = None
        if scen.get("bias") == "d1":
            d1 = load_forward_series(sym, "d1", fwd_start, min(warmup_d1, 2000))
        if scen["id"] in _TRACK_W_IDS_SET and scen.get("bias") == "d1":
            # 3M IA0 C2 (prereg 1a448c0): staged corrected-convention cells replay
            # with bias-at-entry rows - EXACTLY the remediation miner evidence
            # (spec v2). Bound tracks keep engine semantics UNCHANGED (R10/R50):
            # only Track W staging is corrected, nothing bound is touched.
            bias = cc.bias_map_at_entry(s, d1, cc.DUR.get(scen.get("tf", "h1"), 3600))
        else:
            bias = vb.d1_bias_map(s, d1)
        P = dict(scen["params"]); P["_tf"] = tf
        fn = prim.PRIMITIVES.get(scen["primitive"])
        if fn is None:
            row.update({"n": 0, "error": "unknown_primitive"})
            cells_fh.write(json.dumps(row) + "\n"); continue
        try:
            sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
        except Exception as exc:  # noqa: BLE001
            row.update({"n": 0, "error": "%s: %s" % (type(exc).__name__, exc)})
            cells_fh.write(json.dumps(row) + "\n"); continue
        sig.setdefault("flags", {})["primitive"] = scen["primitive"]
        dirr = vb.apply_masks(s, scen, sig, ind, ce, bias)
        if scen["id"] in TRACK_U2_IDS:  # v38 3J IB3: entry-side vol-percentile gate (pinned prereg 4415f38; entry-only R15)
            ratio_u2 = np.nan_to_num(ind["atr"] / s["c"], nan=0.0)
            dirr = np.where(ratio_u2 >= _track_u2_vol_thr(ratio_u2), dirr, 0)
        mm = vb.measured_move_target(s) if scen["exit_family"] == "mm" else None
        trades = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])),
                                sig.get("flags", {}), scen["exit_family"], ind, mm)
        trades = vb.gate_filter(ce, scen, trades)
        # FORWARD FILTER (AD-017): warmup-entry trades are NEVER counted
        n_raw = len(trades)
        trades = [t for t in trades if t[0] >= fwd_start]
        if scen["id"] in meta["track_e"]:  # v28.1: bound Track E to OWN registered forward_start
            trades = [t for t in trades if t[0] >= TRACK_E_FWD_START]
            e_fwd_trades = len(trades)
        f_bound_row = None
        if scen["id"] in TRACK_F_IDS:  # v31 F4: bound Track F to OWN registered forward_start
            if TRACK_F_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (trackF_v28.md; no pre-bind accrual)
                f_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_F_FWD_START]
                f_bound_row = True
            f_fwd_trades = len(trades)
        gc_bound_row = None
        if scen["id"] in _TRACK_GC_IDS_SET:  # v47c R166(4): bound Track GC to OWN forward_start
            if TRACK_GC_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                gc_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_GC_FWD_START]
                gc_bound_row = True
            gc_fwd_trades = len(trades)
            track_gc_fwd[scen["id"]] = gc_fwd_trades
        g_bound_row = None
        if scen["id"] in TRACK_G_IDS:  # v32.1 H3: bound Track G to OWN forward_start
            if TRACK_G_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bound)
                g_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_G_FWD_START]
                g_bound_row = True
            # meta-label filter (pre-registered, weights pinned): entry-side only, R15
            kept = []
            for t in trades:
                p = _track_g_meta_p(sym, s, ind, t[0])
                if p is not None and p >= TRACK_G_MODEL[sym]["theta"]:
                    kept.append(t)
            g_raw_fwd = len(trades)
            trades = kept
            g_fwd_trades = len(trades)
        k_bound_row = None
        if scen["id"] in TRACK_K_IDS:  # v34.1 Z2: bound Track K to OWN forward_start
            if TRACK_K_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                k_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_K_FWD_START]
                k_bound_row = True
            # meta-label filter (per-cell pinned weights): entry-side only, R15;
            # SHORT cells use mirrored features (f4/f5) per trackK_metalabel_v34.md
            kept = []
            for t in trades:
                p = _track_k_meta_p(scen["id"], s, ind, t[0])
                if p is not None and p >= TRACK_K_MODEL[scen["id"]]["theta"]:
                    kept.append(t)
            k_raw_fwd = len(trades)
            trades = kept
            k_fwd_trades = len(trades)
        h34_bound_row = None
        if scen["id"] in TRACK_H34_IDS:  # v34.1 Z2: bound Track H34 to OWN forward_start
            if TRACK_H34_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                h34_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_H34_FWD_START]
                h34_bound_row = True
            # klass-regime RULE filter: meanrev kept ONLY outside trend regime (ADX>=25
            # dropped), entry-side only (R15), constants pinned in TRACK_H34_KEEP_REGS
            kept = []
            for t in trades:
                i = int(np.searchsorted(s["ts"], t[0]))
                i = min(i, s["n"] - 1)
                adx = ind["adx14"][i]
                reg = 1 if (np.isfinite(adx) and adx >= 25) else (2 if (np.isfinite(adx) and adx < 20) else 0)
                if reg in TRACK_H34_KEEP_REGS:
                    kept.append(t)
            h34_raw_fwd = len(trades)
            trades = kept
            h34_fwd_trades = len(trades)
        l2_bound_row = None
        if scen["id"] in TRACK_L2_IDS:  # v36 AC1: bound Track L2 to OWN forward_start
            if TRACK_L2_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                l2_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_L2_FWD_START]
                l2_bound_row = True
            # HTF h1 EMA50 slope overlay (FROZEN pre-reg): keep LONG trades ONLY when
            # sign(ema50 slope of h1 close at entry ts) == +1; entry-side only (R15);
            # missing H1 context = not confirmed (dropped, disclosed)
            kept = []
            for t in trades:
                if _track_l2_h1_slope_ok(sym, t[0]):
                    kept.append(t)
            l2_raw_fwd = len(trades)
            trades = kept
            l2_fwd_trades = len(trades)
        m_bound_row = None
        if scen["id"] in TRACK_M_IDS:  # v36 AC2: bound Track M to OWN forward_start
            if TRACK_M_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                m_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_M_FWD_START]
                m_bound_row = True
            # range-ADX RULE filter (FROZEN pre-reg): keep ONLY entry bars with the frozen
            # ADX class reg==2 (ADX14<20, same classification as Tracks G/H34/AB4);
            # ADX NaN = dropped (conservative, disclosed); entry-side only (R15)
            kept = []
            for t in trades:
                i = int(np.searchsorted(s["ts"], t[0]))
                i = min(i, s["n"] - 1)
                adx = ind["adx14"][i]
                if np.isfinite(adx) and adx < 20.0:
                    kept.append(t)
            m_raw_fwd = len(trades)
            trades = kept
            m_fwd_trades = len(trades)
        # Track N (v36 AC2): CGATE is applied by vb.gate_filter via the scenario's
        # intel_gate=CGATE (engine semantics verbatim) — only the OWN bind applies here.
        n_bound_row = None
        if scen["id"] in TRACK_N_IDS:  # v36 AC2: bound Track N to OWN forward_start
            if TRACK_N_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                n_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_N_FWD_START]
                n_bound_row = True
            n_fwd_trades = len(trades)
        p_bound_row = None
        if scen["id"] in TRACK_P_IDS:  # v39.1 AE4: bound Track P to OWN forward_start
            if TRACK_P_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                p_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_P_FWD_START]
                p_bound_row = True
            p_raw_fwd = len(trades)
            kept = []
            for t in trades:
                v = _track_pr_feature_ret("XAGUSD", t[0])
                if v is not None and (1 if t[1] == 1 else -1) * v > 0:
                    kept.append(t)
            trades = kept
            p_fwd_trades = len(trades)
        r_bound_row = None
        if scen["id"] in TRACK_R_IDS:  # v39.1 AE4: bound Track R to OWN forward_start
            if TRACK_R_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                r_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_R_FWD_START]
                r_bound_row = True
            r_raw_fwd = len(trades)
            kept = []
            for t in trades:
                v = _track_pr_feature_ret("XAUUSD", t[0])
                if v is not None and (1 if t[1] == 1 else -1) * v > 0:
                    kept.append(t)
            trades = kept
            r_fwd_trades = len(trades)
        z_bound_row = None
        if scen["id"] in TRACK_Z_IDS:  # v313l IE1: bound Track Z to OWN forward_start
            if TRACK_Z_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                z_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_Z_FWD_START]
                z_bound_row = True
            z_raw_fwd = len(trades)
            # GMM reference-state gate (FROZEN pre-reg, pinned params): keep ONLY
            # entries whose XAUUSD_d1 reference GMM state == 2 (entry-side only R15;
            # state -1/unknown = dropped, conservative+disclosed; fail-closed on
            # missing reference series). Pinned params = NO on-device refit.
            kept = []
            for t in trades:
                if _track_z_ref_state_at(t[0]) == 2:
                    kept.append(t)
            trades = kept
            z_fwd_trades = len(trades)
        w_bound_row = None
        if scen["id"] in _TRACK_W_IDS_SET:  # v313l IE3: bound Track W to OWN forward_start
            if TRACK_W_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                w_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_W_FWD_START]
                w_bound_row = True
            w_raw_fwd = len(trades)
            # FROZEN entry-side filter (v313l IE3 mining survivor, R15): predicate per
            # cell (TRACK_W_CELL_BY_ID); None = feature unavailable -> dropped
            # (conservative, disclosed); predicates parity-tested vs the miner.
            cell_w = TRACK_W_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_w_keep(cell_w, scen["symbol"], t[0],
                                  1 if t[1] == 1 else -1)
                # truthiness (NOT `is True`): numpy comparisons return np.bool_, and
                # identity-checking against the Python singleton would silently drop
                # EVERY filtered entry (in-cycle self-catch via the parity test,
                # caught BEFORE deploy BEFORE any counted trade existed - disclosed)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            w_fwd_trades = len(trades)
        v_bound_row = None
        if scen["id"] in _TRACK_V_IDS_SET:  # v33 IA1: bound Track V to OWN forward_start
            if TRACK_V_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                v_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_V_FWD_START]
                v_bound_row = True
            v_raw_fwd = len(trades)
            # FROZEN entry-side filter (v33 IA1 mining survivor, R15): predicate per
            # cell via the SHARED fam_cond implementation (parity by construction).
            # truthiness (NOT `is True`): numpy comparisons return np.bool_ - the
            # 3L np.bool_ identity trap lesson carried verbatim.
            cell_v = TRACK_V_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_v_keep(cell_v, scen["symbol"], t[0],
                                  1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            v_fwd_trades = len(trades)
            track_v_fwd[scen["id"]] = v_fwd_trades
        y_bound_row = None
        if scen["id"] in _TRACK_Y_IDS_SET:  # 3L IB1: bound Track Y to OWN forward_start
            if TRACK_Y_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                y_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_Y_FWD_START]
                y_bound_row = True
            y_raw_fwd = len(trades)
            # FROZEN entry-side filter (3L IB1 mining survivor, R15): predicate per
            # cell via the SHARED v46_families.fam_cond implementation (parity by
            # construction). truthiness (NOT `is True`): numpy comparisons return
            # np.bool_ - the 3L np.bool_ identity trap lesson carried verbatim.
            cell_y = TRACK_Y_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_y_keep(cell_y, scen["symbol"], t[0],
                                  1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            y_fwd_trades = len(trades)
            track_y_fwd[scen["id"]] = y_fwd_trades
        aa_bound_row = None
        if scen["id"] in _TRACK_AA_IDS_SET:  # 3M v38 MB1: bound Track AA to OWN forward_start
            if TRACK_AA_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                aa_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_AA_FWD_START]
                aa_bound_row = True
            aa_raw_fwd = len(trades)
            # FROZEN entry-side filter (3M v38 MB1 mining survivor, R15): predicate
            # per cell via the SHARED v48_families.fam_cond implementation (parity
            # by construction). truthiness (NOT `is True`): numpy comparisons
            # return np.bool_ - the 3L np.bool_ identity trap lesson carried
            # verbatim.
            cell_aa = TRACK_AA_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_aa_keep(cell_aa, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            aa_fwd_trades = len(trades)
            track_aa_fwd[scen["id"]] = aa_fwd_trades
        ab_bound_row = None
        if scen["id"] in _TRACK_AB_IDS_SET:  # 3M v38 MC: bound Track AB to OWN forward_start
            if TRACK_AB_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                ab_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_AB_FWD_START]
                ab_bound_row = True
            ab_raw_fwd = len(trades)
            # FROZEN regime gate (3M v38 MC survivor, R15): deterministic state+age
            # via the SHARED v48_regime_mc implementation (parity by construction).
            # truthiness (np.bool_ identity trap lesson carried verbatim).
            cell_ab = TRACK_AB_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_ab_keep(cell_ab, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            ab_fwd_trades = len(trades)
            track_ab_fwd[scen["id"]] = ab_fwd_trades
        ac_bound_row = None
        if scen["id"] in _TRACK_AC_IDS_SET:  # 3N v39 IB1: bound Track AC to OWN forward_start
            if TRACK_AC_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                ac_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_AC_FWD_START]
                ac_bound_row = True
            ac_raw_fwd = len(trades)
            # FROZEN entry-side filter (3N v39 IB1 mining survivor, R15): predicate
            # per cell via the SHARED v49_families.fam_cond implementation (parity
            # by construction). truthiness (NOT `is True`): numpy comparisons
            # return np.bool_ - the 3L np.bool_ identity trap lesson carried
            # verbatim.
            cell_ac = TRACK_AC_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_ac_keep(cell_ac, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            ac_fwd_trades = len(trades)
            track_ac_fwd[scen["id"]] = ac_fwd_trades
        aj_bound_row = None
        if scen["id"] in _TRACK_AJ_IDS_SET:  # v47.1 UG1: bound Track AJ to OWN forward_start
            if TRACK_AJ_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                aj_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_AJ_FWD_START]
                aj_bound_row = True
            aj_raw_fwd = len(trades)
            # FROZEN entry-side filter (v47.1 UG1 mining survivor, R15): predicate
            # per cell via the SHARED v471_families.fam_cond implementation (parity
            # by construction). truthiness (NOT `is True`): numpy comparisons
            # return np.bool_ - the 3L np.bool_ identity trap lesson carried
            # verbatim.
            cell_aj = TRACK_AJ_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_aj_keep(cell_aj, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            aj_fwd_trades = len(trades)
            track_aj_fwd[scen["id"]] = aj_fwd_trades
        ak_bound_row = None
        if scen["id"] in _TRACK_AK_IDS_SET:  # v49.1 WA0: bound Track AK to OWN forward_start
            if TRACK_AK_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                ak_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_AK_FWD_START]
                ak_bound_row = True
            ak_raw_fwd = len(trades)
            # FROZEN entry-side filter (v48 VE1 mining survivor, R15): predicate
            # per cell via the SHARED v48_families_k.fam_cond implementation (parity
            # by construction). truthiness (NOT `is True`): numpy comparisons
            # return np.bool_ - the 3L np.bool_ identity trap lesson carried
            # verbatim.
            cell_ak = TRACK_AK_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_ak_keep(cell_ak, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            ak_fwd_trades = len(trades)
            track_ak_fwd[scen["id"]] = ak_fwd_trades
        vwa_bound_row = None
        if scen["id"] in _TRACK_VWA_IDS_SET:  # v57.3 WA5: bound Track VWA to OWN forward_start
            if TRACK_VWA_FORWARD_START_UTC is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                vwa_bound_row = False
            else:
                import datetime as _dt
                _fs = _dt.datetime.strptime(TRACK_VWA_FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=_dt.timezone.utc)
                trades = [t for t in trades if _dt.datetime.fromtimestamp(int(t[0]), _dt.timezone.utc) >= _fs]
                vwa_bound_row = True
            vwa_raw_fwd = len(trades)
            cell_vwa = TRACK_VWA_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                if cell_vwa["src_track"] == "AS":
                    v = _track_as_keep({"tag": cell_vwa["tag"], "k": cell_vwa["k"]},
                                       scen["symbol"], t[0], 1 if t[1] == 1 else -1)
                else:
                    v = _track_ak_keep({"tag": cell_vwa["tag"], "k": cell_vwa["k"]},
                                       scen["symbol"], t[0], 1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            vwa_fwd_trades = len(trades)
            track_vwa_fwd[scen["id"]] = vwa_fwd_trades
        ao_bound_row = None
        if scen["id"] in _TRACK_AO_IDS_SET:  # v50.1 XA0: bound Track AO to OWN forward_start
            if TRACK_AO_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                ao_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_AO_FWD_START]
                ao_bound_row = True
            ao_raw_fwd = len(trades)
            # FROZEN entry-side filter (v49.1 WH2 mining survivor, R15): predicate
            # per cell via the SHARED v49_families_m.fam_cond implementation (parity
            # by construction). truthiness (NOT `is True`): numpy comparisons
            # return np.bool_ - the 3L np.bool_ identity trap lesson carried
            # verbatim.
            cell_ao = TRACK_AO_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_ao_keep(cell_ao, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            ao_fwd_trades = len(trades)
            track_ao_fwd[scen["id"]] = ao_fwd_trades
        aq_bound_row = None
        if scen["id"] in _TRACK_AQ_IDS_SET:  # v50.1 XA1: bound Track AQ to OWN forward_start
            if TRACK_AQ_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                aq_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_AQ_FWD_START]
                aq_bound_row = True
            aq_raw_fwd = len(trades)
            # FROZEN entry-time filter (v49.1 WH5 seasonality survivor, R15):
            # ts-derived predicate (hour-band x dow-class), IDENTICAL to the
            # miner loop (parity by construction). truthiness (NOT `is True`):
            # the np.bool_ identity trap lesson carried verbatim (kept for
            # uniformity even though this predicate returns plain bool).
            cell_aq = TRACK_AQ_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_aq_keep(cell_aq, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            aq_fwd_trades = len(trades)
            track_aq_fwd[scen["id"]] = aq_fwd_trades
        be1_bound_row = None
        if scen["id"] in _TRACK_BE1_IDS_SET:  # v54.1 ZC2: bound Track BE1 to OWN forward_start
            if TRACK_BE1_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                be1_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_BE1_FWD_START]
                be1_bound_row = True
            be1_raw_fwd = len(trades)
            cell_be1 = TRACK_BE1_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_be1_keep(cell_be1, scen["symbol"], t[0],
                                    1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            be1_fwd_trades = len(trades)
            track_be1_fwd[scen["id"]] = be1_fwd_trades
        db_bound_row = None
        if scen["id"] in _TRACK_DB_IDS_SET:  # v54.1 ZD2: bound Track DB to OWN forward_start
            if TRACK_DB_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                db_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_DB_FWD_START]
                db_bound_row = True
            db_raw_fwd = len(trades)
            cell_db = TRACK_DB_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_db_keep(cell_db, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            db_fwd_trades = len(trades)
            track_db_fwd[scen["id"]] = db_fwd_trades
        da_bound_row = None
        if scen["id"] in _TRACK_DA_IDS_SET:  # v54.1 ZC2: bound Track DA to OWN forward_start
            if TRACK_DA_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                da_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_DA_FWD_START]
                da_bound_row = True
            da_raw_fwd = len(trades)
            cell_da = TRACK_DA_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_da_keep(cell_da, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            da_fwd_trades = len(trades)
            track_da_fwd[scen["id"]] = da_fwd_trades
        tz_bound_row = None
        if scen["id"] in _TRACK_TZ_IDS_SET:  # v56.1 RB3: bound Track TZ to OWN forward_start
            if TRACK_TZ_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                tz_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_TZ_FWD_START]
                tz_bound_row = True
            tz_raw_fwd = len(trades)
            cell_tz = TRACK_TZ_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_tz_keep(cell_tz, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            tz_fwd_trades = len(trades)
            track_tz_fwd[scen["id"]] = tz_fwd_trades
        ty_bound_row = None
        if scen["id"] in _TRACK_TY_IDS_SET:  # v55 AB1: bound Track TY to OWN forward_start
            if TRACK_TY_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                ty_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_TY_FWD_START]
                ty_bound_row = True
            ty_raw_fwd = len(trades)
            cell_ty = TRACK_TY_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_ty_keep(cell_ty, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            ty_fwd_trades = len(trades)
            track_ty_fwd[scen["id"]] = ty_fwd_trades
        cs_bound_row = None
        if scen["id"] in _TRACK_CS_IDS_SET:  # v53 AA0: bound Track CS to OWN forward_start
            if TRACK_CS_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                cs_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_CS_FWD_START]
                cs_bound_row = True
            cs_raw_fwd = len(trades)
            cell_cs = TRACK_CS_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_cs_keep(cell_cs, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            cs_fwd_trades = len(trades)
            track_cs_fwd[scen["id"]] = cs_fwd_trades
        as_bound_row = None
        if scen["id"] in _TRACK_AS_IDS_SET:  # v52 ZB0: bound Track AS to OWN forward_start
            if TRACK_AS_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                as_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_AS_FWD_START]
                as_bound_row = True
            as_raw_fwd = len(trades)
            cell_as = TRACK_AS_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_as_keep(cell_as, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            as_fwd_trades = len(trades)
            track_as_fwd[scen["id"]] = as_fwd_trades
        at_bound_row = None
        if scen["id"] in _TRACK_AT_IDS_SET:  # v52 ZB1: bound Track AT to OWN forward_start
            if TRACK_AT_FWD_START is None:
                trades = []  # UNBOUND
                at_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_AT_FWD_START]
                at_bound_row = True
            at_raw_fwd = len(trades)
            cell_at = TRACK_AT_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_at_keep(cell_at, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            at_fwd_trades = len(trades)
            track_at_fwd[scen["id"]] = at_fwd_trades
        au_bound_row = None
        if scen["id"] in _TRACK_AU_IDS_SET:  # v52 ZB2: bound Track AU to OWN forward_start
            if TRACK_AU_FWD_START is None:
                trades = []  # UNBOUND
                au_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_AU_FWD_START]
                au_bound_row = True
            au_raw_fwd = len(trades)
            cell_au = TRACK_AU_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_au_keep(cell_au, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            au_fwd_trades = len(trades)
            track_au_fwd[scen["id"]] = au_fwd_trades
        ad_bound_row = None
        if scen["id"] in _TRACK_AD_IDS_SET:  # 3N v39 IC: bound Track AD to OWN forward_start
            if TRACK_AD_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                ad_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_AD_FWD_START]
                ad_bound_row = True
            ad_raw_fwd = len(trades)
            # FROZEN regime gate (3N v39 IC survivor, R15): deterministic state+age
            # via the SHARED v49_regime_nc implementation (parity by construction).
            # truthiness (np.bool_ identity trap lesson carried verbatim).
            cell_ad = TRACK_AD_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_ad_keep(cell_ad, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            ad_fwd_trades = len(trades)
            track_ad_fwd[scen["id"]] = ad_fwd_trades
        x_bound_row = None
        if scen["id"] in _TRACK_X_IDS_SET:  # v33 IB1: bound Track X to OWN forward_start
            if TRACK_X_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                x_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_X_FWD_START]
                x_bound_row = True
            x_raw_fwd = len(trades)
            # FROZEN funding-state entry filter (v33 IB1 microstructure survivor, R15):
            # truthiness pattern (np.bool_ lesson carried); None = unavailable -> dropped
            cell_x = TRACK_X_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_x_keep(cell_x, scen["symbol"], t[0],
                                  1 if t[1] == 1 else -1, ce)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            x_fwd_trades = len(trades)
            track_x_fwd[scen["id"]] = x_fwd_trades
        ag_bound_row = None
        if scen["id"] in _TRACK_AG_IDS_SET:  # 2W LB1: bound Track AG to OWN forward_start
            if TRACK_AG_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 mechanical bind)
                ag_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_AG_FWD_START]
                ag_bound_row = True
            ag_raw_fwd = len(trades)
            # FROZEN meta-label keep rule (2W LB1 survivor, R15): truthiness pattern
            # (np.bool_ lesson carried); None = unavailable -> dropped
            cell_ag = TRACK_AG_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_ag_keep(cell_ag, scen["symbol"], t[0],
                                   1 if t[1] == 1 else -1)
                if bool(v) is True:
                    kept.append(t)
            trades = kept
            ag_fwd_trades = len(trades)
            track_ag_fwd[scen["id"]] = ag_fwd_trades
        t_bound_row = None
        if scen["id"] in TRACK_T_IDS:  # v41.1 CA1: bound Track T to OWN forward_start
            if TRACK_T_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 two-deploy mechanical bind)
                t_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_T_FWD_START]
                t_bound_row = True
            t_raw_fwd = len(trades)
            cell_t = TRACK_T_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_t_feature_ret(cell_t["lead"], cell_t["k"], t[0])
                if v is not None and (1 if t[1] == 1 else -1) * v > 0:
                    kept.append(t)
            trades = kept
            t_fwd_trades = len(trades)
        t2_bound_row = None
        if scen["id"] in TRACK_T2_IDS:  # v43 EA1: bound Track T2 to OWN forward_start (prereg 7d31c8d9144bb1ea)
            if TRACK_T2_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet (lesson-26 two-deploy mechanical bind)
                t2_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_T2_FWD_START]
                t2_bound_row = True
            t2_raw_fwd = len(trades)
            cell_t2 = TRACK_T2_CELL_BY_ID[scen["id"]]
            kept = []
            for t in trades:
                v = _track_t_feature_ret(cell_t2["lead"], cell_t2["k"], t[0])
                if v is not None and (1 if t[1] == 1 else -1) * v > 0:
                    kept.append(t)
            trades = kept
            t2_fwd_trades = len(trades)
        u2_bound_row = None
        if scen["id"] in TRACK_U2_IDS:  # v38 3J IB3: bound Track U2 to OWN forward_start (lesson-26 mechanical bind)
            if TRACK_U2_FWD_START is None:
                trades = []  # UNBOUND: nothing counts yet
                u2_bound_row = False
            else:
                trades = [t for t in trades if t[0] >= TRACK_U2_FWD_START]
                u2_bound_row = True
            track_u2_fwd[scen["id"]] = len(trades)
        m = vb.metrics_and_save(trades, s, ind, ce, sym, scen, save_trades=True, min_n_save=1)  # v39.1 AF4: per-trade ledger for EVERY counted cell (R36)
        m["trades_raw_window"] = n_raw
        m["trades_forward"] = len(trades)
        m["forward_start_utc"] = prereg["forward_start_utc"]
        if scen["id"] in meta["track_e"]:
            m["track_e_forward_start_utc"] = TRACK_E_FORWARD_START_UTC
            m["trades_forward_since_refresh"] = e_fwd_trades
        if scen["id"] in TRACK_F_IDS:
            m["track_f_bound"] = f_bound_row
            if TRACK_F_FWD_START is not None:
                m["track_f_forward_start_utc"] = TRACK_F_FORWARD_START_UTC
                m["trades_forward_since_refresh"] = f_fwd_trades
        if scen["id"] in TRACK_G_IDS:
            m["track_g_bound"] = g_bound_row
            m["track_g_forward_start_utc"] = TRACK_G_FORWARD_START_UTC or None
            m["track_g_model"] = "v32.1 theta=0.55 pinned (trackG_metalabel_v32.md)"
            m["trades_forward_since_bind"] = g_fwd_trades
            m["trades_forward_raw_pre_filter"] = g_raw_fwd
        if scen["id"] in TRACK_K_IDS:
            m["track_k_bound"] = k_bound_row
            m["track_k_forward_start_utc"] = TRACK_K_FORWARD_START_UTC or None
            m["track_k_model"] = "v34.1 per-cell theta pinned (trackK_metalabel_v34.md)"
            m["trades_forward_since_bind"] = k_fwd_trades
            m["trades_forward_raw_pre_filter"] = k_raw_fwd
        if scen["id"] in TRACK_H34_IDS:
            m["track_h34_bound"] = h34_bound_row
            m["track_h34_forward_start_utc"] = TRACK_H34_FORWARD_START_UTC or None
            m["track_h34_model"] = "v34.1 klass-regime rule keep r0+r2 (trackH34_regimealloc_v34.md)"
            m["trades_forward_since_bind"] = h34_fwd_trades
            m["trades_forward_raw_pre_filter"] = h34_raw_fwd
        if scen["id"] in TRACK_L2_IDS:
            m["track_l2_bound"] = l2_bound_row
            m["track_l2_forward_start_utc"] = TRACK_L2_FORWARD_START_UTC or None
            m["track_l2_overlay"] = "v36 h1 ema50 slope sign==+1 at entry (trackL2_htfalign_v35.md, frozen)"
            m["trades_forward_since_bind"] = l2_fwd_trades
            m["trades_forward_raw_pre_overlay"] = l2_raw_fwd
        if scen["id"] in TRACK_M_IDS:
            m["track_m_bound"] = m_bound_row
            m["track_m_forward_start_utc"] = TRACK_M_FORWARD_START_UTC or None
            m["track_m_filter"] = "v36 entry ADX class reg==2 (ADX14<20) frozen (trackM_range_xau_v36.md)"
            m["trades_forward_since_bind"] = m_fwd_trades
            m["trades_forward_raw_pre_filter"] = m_raw_fwd
        if scen["id"] in TRACK_N_IDS:
            m["track_n_bound"] = n_bound_row
            m["track_n_forward_start_utc"] = TRACK_N_FORWARD_START_UTC or None
            m["track_n_gate"] = "v36 intel_gate CGATE (engine semantics, trackN_cot_xag_v36.md)"
            m["trades_forward_since_bind"] = n_fwd_trades
        if scen["id"] in TRACK_P_IDS:
            m["track_p_bound"] = p_bound_row
            m["track_p_forward_start_utc"] = TRACK_P_FORWARD_START_UTC or None
            m["track_p_filter"] = ("v39 AE4 XAG h1 24h-ret>0 side-aligned at entry "
                                   "(trackP_leadlag_xau_v39.md, frozen)")
            m["trades_forward_since_bind"] = p_fwd_trades
            m["trades_forward_raw_pre_filter"] = p_raw_fwd
        if scen["id"] in TRACK_R_IDS:
            m["track_r_bound"] = r_bound_row
            m["track_r_forward_start_utc"] = TRACK_R_FORWARD_START_UTC or None
            m["track_r_filter"] = ("v39 AE4 XAU h1 24h-ret>0 side-aligned at entry "
                                   "(trackR_leadlag_xag_v39.md, frozen)")
            m["trades_forward_since_bind"] = r_fwd_trades
            m["trades_forward_raw_pre_filter"] = r_raw_fwd
        if scen["id"] in TRACK_Z_IDS:
            m["track_z_bound"] = z_bound_row
            m["track_z_forward_start_utc"] = TRACK_Z_FORWARD_START_UTC or None
            m["track_z_filter"] = ("v313l IE1 GMM reference-state gate: XAUUSD_d1 "
                                   "pinned-params GMM state at entry == 2 "
                                   "(trackZ_refstate_v313l.md + trackz_gmm_ref_v313l.json "
                                   "sha16 a7b30f6e7a85f0df, frozen, no on-device refit)")
            m["trades_forward_since_bind"] = z_fwd_trades
            m["trades_forward_raw_pre_filter"] = z_raw_fwd
        if scen["id"] in _TRACK_W_IDS_SET:
            m["track_w_bound"] = w_bound_row
            m["track_w_forward_start_utc"] = TRACK_W_FORWARD_START_UTC or None
            m["track_w_filter"] = ("v313l IE3 mining-survivor entry filter %s/%s frozen "
                                   "(trackw_cells_v313l.json sha16 87a87c234cafba77; "
                                   "predicates parity-tested vs miner)"
                                   % (cell_w["tag"], cell_w["k"] or "x"))
            m["trades_forward_since_bind"] = w_fwd_trades
            m["trades_forward_raw_pre_filter"] = w_raw_fwd
        if scen["id"] in _TRACK_V_IDS_SET:
            m["track_v_bound"] = v_bound_row
            m["track_v_forward_start_utc"] = TRACK_V_FORWARD_START_UTC or None
            m["track_v_filter"] = ("v33 IA1 mining-survivor entry filter %s/%s frozen "
                                   "(trackv_cells_v33.json sha16 1ba773dd64bcfc01; "
                                   "predicates = v33_conventions.fam_cond SHARED with "
                                   "miner, parity by construction + per-cell tests)"
                                   % (cell_v["tag"], cell_v["k"] or "x"))
            m["trades_forward_since_bind"] = v_fwd_trades
            m["trades_forward_raw_pre_filter"] = v_raw_fwd
        if scen["id"] in _TRACK_Y_IDS_SET:
            m["track_y_bound"] = y_bound_row
            m["track_y_forward_start_utc"] = TRACK_Y_FORWARD_START_UTC or None
            m["track_y_filter"] = ("3L IB1 mining-survivor entry filter %s/%s frozen "
                                   "(tracky_cells_v46.json sha16 05f4f1fb60e88936; "
                                   "predicates = v46_families.fam_cond SHARED with "
                                   "miner, parity by construction + per-cell tests)"
                                   % (cell_y["tag"], cell_y["k"] or "x"))
            m["trades_forward_since_bind"] = y_fwd_trades
            m["trades_forward_raw_pre_filter"] = y_raw_fwd
        if scen["id"] in _TRACK_AA_IDS_SET:
            m["track_aa_bound"] = aa_bound_row
            m["track_aa_forward_start_utc"] = TRACK_AA_FORWARD_START_UTC or None
            m["track_aa_filter"] = ("3M v38 MB1 mining-survivor entry filter %s/%s "
                                    "frozen (trackaa_cells_v48.json sha16 "
                                    "e6c7c4643a7d9e12; predicates = "
                                    "v48_families.fam_cond SHARED with miner, "
                                    "parity by construction + per-cell tests)"
                                    % (cell_aa["tag"], cell_aa["k"] or "x"))
            m["trades_forward_since_bind"] = aa_fwd_trades
            m["trades_forward_raw_pre_filter"] = aa_raw_fwd
        if scen["id"] in _TRACK_AB_IDS_SET:
            m["track_ab_bound"] = ab_bound_row
            m["track_ab_forward_start_utc"] = TRACK_AB_FORWARD_START_UTC or None
            m["track_ab_filter"] = ("3M v38 MC regime gate state=%s mode=%s F=%d "
                                    "frozen (trackab_cells_v48.json sha16 "
                                    "c3b5d24f9694cada; deterministic rolling "
                                    "ATR14 pctile(300) states, predicates = "
                                    "v48_regime_mc SHARED with runner, parity by "
                                    "construction + per-cell tests)"
                                    % (cell_ab["state"], cell_ab["mode"], cell_ab["F"]))
            m["trades_forward_since_bind"] = ab_fwd_trades
            m["trades_forward_raw_pre_filter"] = ab_raw_fwd
        if scen["id"] in _TRACK_AC_IDS_SET:
            m["track_ac_bound"] = ac_bound_row
            m["track_ac_forward_start_utc"] = TRACK_AC_FORWARD_START_UTC or None
            m["track_ac_filter"] = ("3N v39 IB1 mining-survivor entry filter %s/%s "
                                    "frozen (trackac_cells_v49.json sha16 "
                                    "6147c0e319f0ff99; predicates = "
                                    "v49_families.fam_cond SHARED with miner, "
                                    "parity by construction + per-cell tests)"
                                    % (cell_ac["tag"], cell_ac["k"] or "x"))
            m["trades_forward_since_bind"] = ac_fwd_trades
            m["trades_forward_raw_pre_filter"] = ac_raw_fwd
        if scen["id"] in _TRACK_AD_IDS_SET:
            m["track_ad_bound"] = ad_bound_row
            m["track_ad_forward_start_utc"] = TRACK_AD_FORWARD_START_UTC or None
            m["track_ad_filter"] = ("3N v39 IC regime gate state=%s mode=%s F=%d "
                                    "frozen (trackad_cells_v49.json sha16 "
                                    "df66400fd5c96e27; deterministic rolling "
                                    "ADX14 pctile(300) states, predicates = "
                                    "v49_regime_nc SHARED with runner, parity by "
                                    "construction + per-cell tests)"
                                    % (cell_ad["state"], cell_ad["mode"], cell_ad["F"]))
            m["trades_forward_since_bind"] = ad_fwd_trades
            m["trades_forward_raw_pre_filter"] = ad_raw_fwd
        if scen["id"] in TRACK_AS_IDS:
            m["track_as_bound"] = as_bound_row
            if TRACK_AS_FWD_START is not None:
                m["track_as_forward_start_utc"] = TRACK_AS_FORWARD_START_UTC
                m["trades_forward_since_bind"] = as_fwd_trades
                m["trades_forward_raw_pre_filter"] = as_raw_fwd
        if scen["id"] in TRACK_AT_IDS:
            m["track_at_bound"] = at_bound_row
            if TRACK_AT_FWD_START is not None:
                m["track_at_forward_start_utc"] = TRACK_AT_FORWARD_START_UTC
                m["trades_forward_since_bind"] = at_fwd_trades
                m["trades_forward_raw_pre_filter"] = at_raw_fwd
        if scen["id"] in TRACK_AU_IDS:
            m["track_au_bound"] = au_bound_row
            if TRACK_AU_FWD_START is not None:
                m["track_au_forward_start_utc"] = TRACK_AU_FORWARD_START_UTC
                m["trades_forward_since_bind"] = au_fwd_trades
                m["trades_forward_raw_pre_filter"] = au_raw_fwd
        if scen["id"] in TRACK_CS_IDS:
            m["track_cs_bound"] = cs_bound_row
            if TRACK_CS_FWD_START is not None:
                m["track_cs_forward_start_utc"] = TRACK_CS_FORWARD_START_UTC
                m["trades_forward_since_bind"] = cs_fwd_trades
                m["trades_forward_raw_pre_filter"] = cs_raw_fwd
        if scen["id"] in TRACK_BE1_IDS:
            m["track_be1_bound"] = be1_bound_row
            if TRACK_BE1_FWD_START is not None:
                m["track_be1_forward_start_utc"] = TRACK_BE1_FORWARD_START_UTC
                m["trades_forward_since_bind"] = be1_fwd_trades
                m["trades_forward_raw_pre_filter"] = be1_raw_fwd
        if scen["id"] in TRACK_DA_IDS:
            m["track_da_bound"] = da_bound_row
            if TRACK_DA_FWD_START is not None:
                m["track_da_forward_start_utc"] = TRACK_DA_FORWARD_START_UTC
                m["trades_forward_since_bind"] = da_fwd_trades
                m["trades_forward_raw_pre_filter"] = da_raw_fwd
        if scen["id"] in TRACK_DB_IDS:
            m["track_db_bound"] = db_bound_row
            if TRACK_DB_FWD_START is not None:
                m["track_db_forward_start_utc"] = TRACK_DB_FORWARD_START_UTC
                m["trades_forward_since_bind"] = db_fwd_trades
                m["trades_forward_raw_pre_filter"] = db_raw_fwd
        if scen["id"] in TRACK_TZ_IDS:
            m["track_tz_bound"] = tz_bound_row
            if TRACK_TZ_FWD_START is not None:
                m["track_tz_forward_start_utc"] = TRACK_TZ_FORWARD_START_UTC
                m["trades_forward_since_bind"] = tz_fwd_trades
                m["trades_forward_raw_pre_filter"] = tz_raw_fwd
        if scen["id"] in TRACK_TY_IDS:
            m["track_ty_bound"] = ty_bound_row
            if TRACK_TY_FWD_START is not None:
                m["track_ty_forward_start_utc"] = TRACK_TY_FORWARD_START_UTC
                m["trades_forward_since_bind"] = ty_fwd_trades
                m["trades_forward_raw_pre_filter"] = ty_raw_fwd
        if scen["id"] in _TRACK_GC_IDS_SET:
            m["track_gc_bound"] = gc_bound_row
            if TRACK_GC_FWD_START is not None:
                m["track_gc_forward_start_utc"] = TRACK_GC_FORWARD_START_UTC
                m["trades_forward_since_bind"] = gc_fwd_trades
            m["track_gc_filter"] = ("v47c R166(4) STANDALONE book strategy BKE-div5 "
                                    "(RSI Divergence, Wilder 1978; spec sha16 %s; module "
                                    "sha16 %s; device-parity primitive p_book_bke_div5 via "
                                    "amendment_5 re-verification PASS p_t 5e-06 BEFORE bind); "
                                    "no registry-base overlay — mined->bound parity by "
                                    "construction; promotion still forward-gated R142/R145"
                                    % ("197827f47e00c040", "084f632db207ff8f"))
        if scen["id"] in _TRACK_X_IDS_SET:
            m["track_x_bound"] = x_bound_row
            m["track_x_forward_start_utc"] = TRACK_X_FORWARD_START_UTC or None
            m["track_x_filter"] = ("v33 IB1 microstructure funding-state filter %s/%s "
                                   "frozen (trackx_cells_v33.json sha16 eb83f02dc71769c5; "
                                   "last 8h funding obs at/before entry in bottom tercile "
                                   "of trailing-90 window; funding file ships in-repo)"
                                   % (cell_x["tag"], cell_x["k"]))
            m["trades_forward_since_bind"] = x_fwd_trades
            m["trades_forward_raw_pre_filter"] = x_raw_fwd
        if scen["id"] in _TRACK_AG_IDS_SET:
            m["track_ag_bound"] = ag_bound_row
            m["track_ag_forward_start_utc"] = TRACK_AG_FORWARD_START_UTC or None
            m["track_ag_filter"] = ("2W LB1 meta-label (triple-barrier TRAIN-ONLY) keep "
                                    "rule %s frozen (trackag_cells_v321.json sha16 "
                                    "9b38e6680cbc206b; features f1-f5 C1/C2 corrected; "
                                    "p>=theta %.2f; params NO device refit)"
                                    % (cell_ag["tag"], cell_ag["theta"]))
            m["trades_forward_since_bind"] = ag_fwd_trades
            m["trades_forward_raw_pre_filter"] = ag_raw_fwd
        if scen["id"] in TRACK_T_IDS:
            cell_t = TRACK_T_CELL_BY_ID[scen["id"]]
            m["track_t_bound"] = t_bound_row
            m["track_t_forward_start_utc"] = TRACK_T_FORWARD_START_UTC or None
            m["track_t_filter"] = ("v40 BA1 lead-lag co-movement conditioning: %s h1 %d-bar "
                                   "return side-aligned >0 at entry (v40_ba1_prereg sha16 "
                                   "6f1a1100fe92c601 + v40_track_st_queue.json, frozen)"
                                   % (cell_t["lead"], cell_t["k"]))
            m["trades_forward_since_bind"] = t_fwd_trades
            m["trades_forward_raw_pre_filter"] = t_raw_fwd
        if scen["id"] in TRACK_T2_IDS:
            cell_t2 = TRACK_T2_CELL_BY_ID[scen["id"]]
            m["track_t2_bound"] = t2_bound_row
            m["track_t2_forward_start_utc"] = TRACK_T2_FORWARD_START_UTC or None
            m["track_t2_filter"] = ("v43 EA1 collector-unlocked v40 BA1 survivor: %s h1 %d-bar "
                                    "return side-aligned >0 at entry (v40_ba1_prereg sha16 "
                                    "6f1a1100fe92c601 + v43_track_t2_prereg sha16 %s, frozen)"
                                    % (cell_t2["lead"], cell_t2["k"], TRACK_T2_PREREG_SHA16))
            m["track_t2_feature_source"] = TRACK_T2_FEATURE_SOURCES[cell_t2["lead"]]
            m["trades_forward_since_bind"] = t2_fwd_trades
            m["trades_forward_raw_pre_filter"] = t2_raw_fwd
        if scen["id"] in TRACK_U2_IDS:
            m["track_u2_bound"] = u2_bound_row
            m["track_u2_forward_start_utc"] = TRACK_U2_FORWARD_START_UTC or None
            m["track_u2_gate"] = ("v38 3J IB3 entry vol-percentile-40 trailing 500-bar on D1 "
                                  "(mining-verbatim, prereg 4415f38 + trackU2_tsmom_v383j.md, frozen)")
            m["trades_forward_since_bind"] = track_u2_fwd.get(scen["id"], 0)
        row.update({k: m.get(k) for k in ("n", "win_rate", "profit_factor",
                                          "expectancy_R", "max_dd_pct", "trades_file")})
        row["trades_forward"] = len(trades)
        if scen["id"] in meta["track_e"]:
            track_e_fwd[scen["id"]] = len(trades)
        if scen["id"] in TRACK_F_IDS:
            track_f_fwd[scen["id"]] = len(trades)
        if scen["id"] in TRACK_G_IDS:
            track_g_fwd[scen["id"]] = len(trades)
        if scen["id"] in TRACK_K_IDS:
            track_k_fwd[scen["id"]] = len(trades)
        if scen["id"] in TRACK_H34_IDS:
            track_h34_fwd[scen["id"]] = len(trades)
        if scen["id"] in TRACK_L2_IDS:
            track_l2_fwd[scen["id"]] = len(trades)
        if scen["id"] in TRACK_M_IDS:
            track_m_fwd[scen["id"]] = len(trades)
        if scen["id"] in TRACK_N_IDS:
            track_n_fwd[scen["id"]] = len(trades)
        if scen["id"] in TRACK_A_IDS:
            track_a_fwd[scen["id"]] = len(trades)
        if scen["id"] in TRACK_P_IDS:
            track_p_fwd[scen["id"]] = len(trades)
        if scen["id"] in TRACK_R_IDS:
            track_r_fwd[scen["id"]] = len(trades)
        if scen["id"] in TRACK_Z_IDS:
            track_z_fwd[scen["id"]] = len(trades)
        if scen["id"] in _TRACK_W_IDS_SET:
            track_w_fwd[scen["id"]] = len(trades)
        if scen["id"] in TRACK_T_IDS:
            track_t_fwd[scen["id"]] = len(trades)
        if scen["id"] in TRACK_T2_IDS:
            track_t2_fwd[scen["id"]] = len(trades)
        cells_fh.write(json.dumps(row) + "\n")
        # v45.1 GB1 (R52): fail-open SHADOW-DEMO emission — one inbox line per
        # counted forward trade; shadow engine simulates fills on REAL broker
        # demo quotes; NEVER counted, NEVER blocks, counters untouched.
        if len(trades):
            try:
                _n_new = _v45_shadow_emit(scen, sym, tf, trades, meta)
                if _n_new:
                    log("v45 shadow emit: +%d signals (uncounted, R52)" % _n_new)
            except Exception as exc:  # noqa: BLE001
                log("v45 shadow emit FAIL (fail-open): %s: %s"
                    % (type(exc).__name__, exc))
        if m.get("n") and m.get("trades_file") and len(trades):
            A = np.load(vb.TRADES / m["trades_file"])["trades"]
            track = ("track_a" if scen["id"] in TRACK_A_IDS else
                     "track_b" if scen["id"] in meta["track_b"] else
                     "track_e" if scen["id"] in meta["track_e"] else
                     "track_f" if scen["id"] in TRACK_F_IDS else
                     "track_g" if scen["id"] in TRACK_G_IDS else
                     "track_k" if scen["id"] in TRACK_K_IDS else
                     "track_h34" if scen["id"] in TRACK_H34_IDS else
                     "track_l2" if scen["id"] in TRACK_L2_IDS else
                     "track_m" if scen["id"] in TRACK_M_IDS else
                     "track_n" if scen["id"] in TRACK_N_IDS else
                     "track_p" if scen["id"] in TRACK_P_IDS else
                     "track_r" if scen["id"] in TRACK_R_IDS else
                     "track_t" if scen["id"] in TRACK_T_IDS else
                     "track_t2" if scen["id"] in TRACK_T2_IDS else
                     "track_z" if scen["id"] in TRACK_Z_IDS else
                     "track_w" if scen["id"] in _TRACK_W_IDS_SET else
                     "track_u2" if scen["id"] in TRACK_U2_IDS else
                     "track_v" if scen["id"] in TRACK_V_IDS else
                     "track_x" if scen["id"] in TRACK_X_IDS else
                     "track_ag" if scen["id"] in TRACK_AG_IDS else
                     "track_y" if scen["id"] in TRACK_Y_IDS else
                     "track_aa" if scen["id"] in TRACK_AA_IDS else
                     "track_ab" if scen["id"] in TRACK_AB_IDS else
                     "track_ac" if scen["id"] in TRACK_AC_IDS else
                     "track_ad" if scen["id"] in TRACK_AD_IDS else
                     "track_aj" if scen["id"] in TRACK_AJ_IDS else
                     "track_ak" if scen["id"] in TRACK_AK_IDS else
                     "track_ao" if scen["id"] in TRACK_AO_IDS else
                     "track_aq" if scen["id"] in TRACK_AQ_IDS else
                     "track_as" if scen["id"] in TRACK_AS_IDS else
                     "track_at" if scen["id"] in TRACK_AT_IDS else
                     "track_au" if scen["id"] in TRACK_AU_IDS else
                     "track_cs" if scen["id"] in TRACK_CS_IDS else
                     "track_be1" if scen["id"] in TRACK_BE1_IDS else
                     "track_da" if scen["id"] in TRACK_DA_IDS else
                     "track_db" if scen["id"] in TRACK_DB_IDS else
                     "track_tz" if scen["id"] in TRACK_TZ_IDS else
                     "track_ty" if scen["id"] in TRACK_TY_IDS else
                     "track_vwa" if scen["id"] in TRACK_VWA_IDS else "track_c")
            pools[track].append((scen["id"], sym, A))
    cells_fh.close()

    counters_path = FWD / "counters.json"
    prev = json.loads(counters_path.read_text()) if counters_path.exists() else {}
    out = {"version": "2I-v14", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "forward_start_utc": prereg["forward_start_utc"],
           "forward_demo_trades": 0,
           "historical_replays_total_all_phases": 8125655,
           "forward_and_historical_never_summed": True,
           "track_b_status": trackb.get("status"),
           "track_b_retired_utc": TRACK_B_RETIRED_UTC,
           "track_b_frozen_trades_forward": TRACK_B_FROZEN_TRADES_FORWARD,
           "track_b_frozen_note": ("B pool RETIRED (owner word v38 2026-12-18): 14 cells removed "
                                   "from executor (53->39); forward counters FROZEN at n=35 "
                                   "(cells_v14 aggregate sum, verified 2026-12-18T08:57Z; v37 AC1 "
                                   "forensic snapshot was n=34 WR 23.53% PF 0.4441 - one final "
                                   "pre-bind trade included; per-trade R-series not stored for B, "
                                   "disclosed); NO new accrual"),
           "scenarios_meta": meta,
           "postmortems_path": "data/forward/postmortems_v14.jsonl"}
    # Track A+B pooled portfolio sim (execution constraints, paper)
    exec_rows = pools["track_a"] + pools["track_b"]
    A_exec = np.vstack([A for _, _, A in exec_rows]) if exec_rows else np.zeros((0, 14))
    sids_exec = [sid for _, sid, A in exec_rows for _ in A]
    pool_sym = {sid: sym for sid, sym, _ in exec_rows}
    sim = portfolio_sim(A_exec, pool_sym, sids_exec, rung) if len(A_exec) else {
        "portfolio": {"n": 0}, "accepted_idx": [], "postmortems": []}
    out["forward_paper_trades"] = int(sim["portfolio"].get("n", 0))
    out["forward_execution"] = {"mode": "PAPER (research, V8)",
                                "rung_frac": rung, "trade_selection_basis": "RISK 0.01 (Amendment A)",
                                **sim["portfolio"]}
    # Track E per-cell ledger total (cells rows above carry per-scenario stats;
    # E cells are NOT part of the A+B fwd_paper portfolio sim — own bar + N_confirm=1)
    out["track_e_trades_forward"] = int(sum(track_e_fwd.values()))
    out["track_e_cells_forward"] = dict(track_e_fwd)
    out["track_e_note"] = ("Track E cells: own forward_start (first cycle after device refresh "
                           "with these ids); n>=30/cell gate before any per-cell verdict; "
                           "FULL B6 bar unchanged; N_confirm=1 PSR on forward returns (AD-017)")
    out["track_f_trades_forward"] = int(sum(track_f_fwd.values()))
    out["track_f_cells_forward"] = dict(track_f_fwd)
    out["track_f_bound_utc"] = TRACK_F_FORWARD_START_UTC or None
    out["track_f_note"] = ("Track F cells (v31 F4 ENQUEUE, owner word): 5 m5 mining survivors "
                           "per trackF_v28.md; own forward_start = first executor cycle after "
                           "the v31 refresh (UNBOUND until observed, nothing before counts); "
                           "n>=30/cell verdict gate + FULL B6 bar + C3 PBO-aware gate UNCHANGED; "
                           "never summed with historical 8,125,655")
    out["track_g_trades_forward"] = int(sum(track_g_fwd.values()))
    out["track_g_cells_forward"] = dict(track_g_fwd)
    out["track_g_bound_utc"] = TRACK_G_FORWARD_START_UTC or None
    out["track_g_status"] = TRACK_G_STATUS
    out["track_g_note"] = ("Track G cells (v32.1 H3 ENQUEUE, owner word): meta-label filtered "
                           "pullback_ma m15 XAUUSD/XAGUSD per trackG_metalabel_v32.md; weights "
                           "pinned (no on-device fit); own forward_start UNBOUND until first "
                           "post-patch cycle observed verbatim (lesson-26 mechanical bound); "
                           "v41.1 CA7 owner word RECLASSIFY G RESEARCH (R47): G is NOT COUNTED — "
                           "excluded from counted verdict accounting (n>=30 gates, CONFIRM/REJECT, "
                           "auto-fire) and from any promotion book; trades/ledgers continue to "
                           "accrue for research (R36); re-classification requires an explicit "
                           "owner word; never summed with historical 8,125,655")
    out["track_k_trades_forward"] = int(sum(track_k_fwd.values()))
    out["track_k_cells_forward"] = dict(track_k_fwd)
    out["track_k_bound_utc"] = TRACK_K_FORWARD_START_UTC or None
    out["track_k_note"] = ("Track K cells (v34.1 Z2 ENQUEUE, owner word MULTI-CANDIDATE MINING): "
                           "meta-label variants on pre-registered bases (K1 pullback_ma p1 SHORT "
                           "XAUUSD theta .55; K3 pullback_ma p0 LONG XAUUSD theta .50) per "
                           "trackK_metalabel_v34.md; per-cell weights PINNED (no on-device fit); "
                           "SHORT features mirrored (f4/f5); own forward_start UNBOUND until first "
                           "post-patch cycle observed verbatim (lesson-26); n>=30/cell verdict gate "
                           "+ FULL B6 bar + C3 PBO-aware gate + R14 UNCHANGED; never summed with "
                           "historical 8,125,655")
    out["track_h34_trades_forward"] = int(sum(track_h34_fwd.values()))
    out["track_h34_cells_forward"] = dict(track_h34_fwd)
    out["track_h34_bound_utc"] = TRACK_H34_FORWARD_START_UTC or None
    out["track_l2_trades_forward"] = int(sum(track_l2_fwd.values()))
    out["track_l2_cells_forward"] = dict(track_l2_fwd)
    out["track_l2_bound_utc"] = TRACK_L2_FORWARD_START_UTC or None
    out["track_m_trades_forward"] = int(sum(track_m_fwd.values()))
    out["track_m_cells_forward"] = dict(track_m_fwd)
    out["track_m_bound_utc"] = TRACK_M_FORWARD_START_UTC or None
    out["track_m_note"] = ("Track M cell (v36 AC2 ENQUEUE, owner conditional 'enqueue if gate "
                            "pass'): range-ADX variant on registry cell V10-002209 (XAUUSD m30 "
                            "breakout_pullback) per trackM_range_xau_v36.md; entry filter FROZEN "
                            "(ADX14<20, NaN dropped), no learned weights, entry-side only (R15); "
                            "own forward_start UNBOUND until first post-patch cycle observed "
                            "verbatim (lesson-26); n>=30/cell verdict gate + FULL B6 bar + C3 "
                            "PBO-aware gate + R14 rider UNCHANGED; never summed with historical "
                            "8,125,655")
    out["track_n_trades_forward"] = int(sum(track_n_fwd.values()))
    out["track_n_cells_forward"] = dict(track_n_fwd)
    out["track_n_bound_utc"] = TRACK_N_FORWARD_START_UTC or None
    out["track_n_note"] = ("Track N cell (v36 AC2 ENQUEUE, owner conditional 'enqueue if gate "
                            "pass'): COT z-alignment gate on registry cell V10-024378 (XAGUSD m30 "
                            "trend_3rules) per trackN_cot_xag_v36.md; intel_gate none->CGATE (ENGINE "
                            "semantics verbatim: keep iff side*z>0 at entry, missing COT dropped); "
                            "entry-side only (R15); own forward_start UNBOUND until first post-patch "
                            "cycle observed verbatim (lesson-26); n>=30/cell verdict gate + FULL B6 "
                            "bar + C3 PBO-aware gate + R14 rider UNCHANGED; never summed with "
                            "historical 8,125,655")
    out["track_l2_note"] = ("Track L2 cell (v36 AC1 ENQUEUE, owner word ENQUEUE TRACK L2): HTF h1 "
                            "EMA50-slope-confirmation variant on registry cell V10-017853 (XAUUSD "
                            "m15) per trackL2_htfalign_v35.md; overlay FROZEN (slope sign==+1 at "
                            "entry, long side), no learned weights, entry-side only (R15); own "
                            "forward_start UNBOUND until first post-patch cycle observed verbatim "
                            "(lesson-26); n>=30/cell verdict gate + FULL B6 bar + C3 PBO-aware gate "
                            "UNCHANGED; never summed with historical 8,125,655")
    # v39.1 AF6: Track A per-cell counters were previously absent from counters.json
    # (accounting split debt); now emitted under the SAME namespace convention as every
    # counted track. Values reconcile with cells_v14.jsonl (verified in the AF6 doc).
    out["track_a_cells_forward"] = dict(track_a_fwd)
    out["track_a_trades_forward"] = int(sum(track_a_fwd.values()))
    out["track_a_note"] = ("Track A cells (registry pullback_ma p1 be1r_t long, v14 original "
                           "3 cells): counted under the campaign forward_start (2026-12-12); "
                           "A-017853 auto-REJECT at first n>=30 checkpoint pre-declared v39.1 "
                           "(DD-breach, checkpoint 03); never summed with historical 8,125,655")
    out["track_p_trades_forward"] = int(sum(track_p_fwd.values()))
    out["track_p_cells_forward"] = dict(track_p_fwd)
    out["track_p_bound_utc"] = TRACK_P_FORWARD_START_UTC or None
    out["track_p_note"] = ("Track P cell (v39.1 AE4 ENQUEUE, owner word NEW-FEATURE MINING): "
                           "XAG h1 24h-return trend-alignment filter on registry cell V10-017853 "
                           "(XAUUSD m15 pullback long) per trackP_leadlag_xau_v39.md; survivor "
                           "F2-V10-017853-k24 (filt n=131 PF 1.9357 vs base 1.454) from FROZEN "
                           "prereg v39_mining_prereg.json (sha16 ab061ba...); deterministic "
                           "filter, no learned weights, entry-side only (R15), missing feature "
                           "dropped (structural, disclosed); own forward_start UNBOUND until "
                           "first post-patch cycle observed verbatim (lesson-26); n>=30/cell "
                           "verdict gate + FULL B6 bar + C3 PBO-aware gate + R14 rider "
                           "UNCHANGED; never summed with historical 8,125,655")
    out["track_r_trades_forward"] = int(sum(track_r_fwd.values()))
    out["track_r_cells_forward"] = dict(track_r_fwd)
    out["track_r_bound_utc"] = TRACK_R_FORWARD_START_UTC or None
    out["track_z_trades_forward"] = int(sum(track_z_fwd.values()))
    out["track_z_cells_forward"] = dict(track_z_fwd)
    out["track_z_bound_utc"] = TRACK_Z_FORWARD_START_UTC or None
    out["track_z_note"] = ("Track Z cells (v313l IE1 ENQUEUE, owner word DEEP RESEARCH, "
                           "prereg 13f14a6+c21b26b): tsmom_daily__p0__R4__long d1 metals "
                           "with FROZEN XAUUSD_d1 GMM reference-state==2 entry gate (pinned "
                           "params data/scenarios/trackz_gmm_ref_v313l.json sha16 "
                           "a7b30f6e7a85f0df; refit reproduces frozen 3K artifact 625/625; "
                           "no on-device refit). Survivors of N=12 pooled market-wide grid: "
                           "pooled n=228 WR .7807 PF 15.0630, OOS n=127 PF 8.5452, perm "
                           "p=0.000999, BH q=0.10 reject over ALL 12; BOTH survivors are "
                           "ONE strategy family (two exit variants) - no inflation. "
                           "Entry-side only (R15); per-cell n>=30 verdict gate + FULL B6 + "
                           "C3 PBO-aware + R14 rider UNCHANGED; own forward_start UNBOUND "
                           "until first post-patch cycle observed verbatim (lesson-26); "
                           "never summed with historical 8,125,655")
    out["track_w_trades_forward"] = int(sum(track_w_fwd.values()))
    out["track_w_cells_forward"] = dict(track_w_fwd)
    out["track_w_bound_utc"] = TRACK_W_FORWARD_START_UTC or None
    out["track_w_note"] = ("Track W cells (v313l IE3 ENQUEUE, owner word DEEP RESEARCH, "
                           "prereg 9076012+amendments, N=228 disclosed): the 47 BH-FDR "
                           "survivors (alpha 0.05 across ALL 228) of the mining grid, "
                           "mechanical order NO selection; each cell = registry base "
                           "VERBATIM + FROZEN entry-side filter (trackw_cells_v313l.json "
                           "sha16 87a87c234cafba77; predicates parity-tested vs miner); "
                           "CAVEATS disclosed (2024-25 metals-bull regime concentration, "
                           "base-edge inheritance); entry-side only (R15); per-cell n>=30 "
                           "verdict gate + FULL B6 + C3 PBO-aware + R14 rider UNCHANGED; "
                           "own forward_start UNBOUND until first post-patch cycle "
                           "observed verbatim (lesson-26); never summed with historical "
                           "8,125,655")
    out["track_v_trades_forward"] = int(sum(track_v_fwd.values()))
    out["track_v_cells_forward"] = dict(track_v_fwd)
    out["track_v_bound_utc"] = TRACK_V_FORWARD_START_UTC or None
    out["track_v_note"] = ("Track V cells (v33 IA1 ENQUEUE, owner word AUTHORIZE MINING "
                           "N=500+, prereg 0dfb34f+2c0e080, N=606 disclosed): the 46 "
                           "BH-FDR survivors (alpha 0.05 across ALL 606) of the 38 NEW "
                           "families PA..QL, mechanical order NO selection; each cell = "
                           "registry base VERBATIM + FROZEN entry-side filter "
                           "(trackv_cells_v33.json sha16 1ba773dd64bcfc01; predicates "
                           "SHARED with miner via v33_conventions.fam_cond); CORRECTED "
                           "completed-bar conventions (C1/C2) from the first line; "
                           "CAVEATS disclosed (regime concentration, base-edge "
                           "inheritance); entry-side only (R15); per-cell n>=30 verdict "
                           "gate + FULL B6 + C3 PBO-aware + R14 rider UNCHANGED; own "
                           "forward_start UNBOUND until first post-patch cycle observed "
                           "verbatim (lesson-26); never summed with historical 8,125,655")
    out["track_y_trades_forward"] = int(sum(track_y_fwd.values()))
    out["track_y_cells_forward"] = dict(track_y_fwd)
    out["track_y_bound_utc"] = TRACK_Y_FORWARD_START_UTC or None
    out["track_y_note"] = ("Track Y cells (3L IB1/IB3 ENQUEUE, owner word MASSIVE "
                           "MINING (500+ candidates), prereg 5b2115b33df399f1 commit "
                           "a77aa9b BEFORE run R13, run d7bbafa; N=612 disclosed = 51 "
                           "NEW families RA..SZ-minus-SE x 2 ks x 6 SAME registry "
                           "metals bases + BH alpha 0.05 across ALL 612 + shuffle seed "
                           "1234): 59 BH-FDR survivors, mechanical order NO selection; "
                           "each cell = registry base VERBATIM + FROZEN entry-side "
                           "filter (tracky_cells_v46.json sha16 05f4f1fb60e88936; "
                           "predicates SHARED with miner via v46_families.fam_cond); "
                           "C1/C2 corrected conventions from the first line; metals "
                           "volume ABSENT => no volume predicate in the grid "
                           "(disclosed); CAVEATS disclosed (regime concentration, "
                           "base-edge inheritance); entry-side only (R15); per-cell "
                           "n>=30 verdict gate + FULL B6 + C3 PBO-aware + R14 rider "
                           "UNCHANGED; own forward_start UNBOUND until first "
                           "post-patch cycle observed verbatim (lesson-26); never "
                           "summed with historical 8,125,655")
    out["track_ab_trades_forward"] = int(sum(track_ab_fwd.values()))
    out["track_ab_cells_forward"] = dict(track_ab_fwd)
    out["track_ab_bound_utc"] = TRACK_AB_FORWARD_START_UTC or None
    out["track_ab_note"] = ("Track AB cells (3M v38 MC2 ENQUEUE, owner word DEEP "
                           "REGIME RESEARCH, prereg e9110f2f757aeff3 commit bcc63dd "
                           "BEFORE run R13; N=48 disclosed = 6 SAME registry metals "
                           "bases x 2 states x 2 modes x 2 windows + BH alpha 0.05 "
                           "across ALL 48 + shuffle seed 1234; DETERMINISTIC rolling "
                           "ATR14 pctile(300) states - NO model params, device-"
                           "computable R45, unlike 3M IA2/3L IC2 frozen GMM/HMM "
                           "classes): 1 BH-FDR survivor (MC2 target 2-3 => 1 = honest "
                           "shortfall disclosed), mechanical order NO selection; "
                           "cell = registry base VERBATIM + FROZEN regime gate "
                           "(trackab_cells_v48.json sha16 c3b5d24f9694cada; "
                           "predicates SHARED with runner via v48_regime_mc); "
                           "C1 corrected conventions from the first line; CAVEATS "
                           "disclosed (regime concentration, base-edge inheritance, "
                           "shuffle-gap); entry-side only (R15); per-cell n>=30 "
                           "verdict gate + FULL B6 + C3 PBO-aware + R14 rider "
                           "UNCHANGED; own forward_start UNBOUND until first "
                           "post-patch cycle observed verbatim (lesson-26); never "
                           "summed with historical 8,125,655")
    out["track_aa_trades_forward"] = int(sum(track_aa_fwd.values()))
    out["track_aa_cells_forward"] = dict(track_aa_fwd)
    out["track_aa_bound_utc"] = TRACK_AA_FORWARD_START_UTC or None
    out["track_aa_note"] = ("Track AA cells (3M v38 MB1/MB3 ENQUEUE, owner word "
                           "MASSIVE MINING 500+ candidates, prereg "
                           "f4b8f31b0045d7ec commit ed155ff BEFORE run R13; N=576 "
                           "disclosed = 24 NEW families TA..TZ-minus-TF/TG x 4 ks "
                           "x 6 SAME registry metals bases + BH alpha 0.05 across "
                           "ALL 576 + shuffle seed 1234): 10 BH-FDR survivors, "
                           "mechanical order NO selection; each cell = registry "
                           "base VERBATIM + FROZEN entry-side filter "
                           "(trackaa_cells_v48.json sha16 e6c7c4643a7d9e12; "
                           "predicates SHARED with miner via v48_families.fam_cond); "
                           "C1/C2 corrected conventions from the first line; metals "
                           "volume ABSENT => no volume predicate in the grid "
                           "(disclosed); CAVEATS disclosed (regime concentration, "
                           "base-edge inheritance, high keep rates); entry-side "
                           "only (R15); per-cell n>=30 verdict gate + FULL B6 + C3 "
                           "PBO-aware + R14 rider UNCHANGED; own forward_start "
                           "UNBOUND until first post-patch cycle observed verbatim "
                           "(lesson-26); never summed with historical 8,125,655")
    out["track_ac_trades_forward"] = int(sum(track_ac_fwd.values()))
    out["track_ac_cells_forward"] = dict(track_ac_fwd)
    out["track_ac_bound_utc"] = TRACK_AC_FORWARD_START_UTC or None
    out["track_ac_note"] = ("Track AC cells (3N v39 IB1/IB3 ENQUEUE, owner word "
                           "MASSIVE MINING 500+ candidates, prereg "
                           "b577f4119161ea8e commit e596c71 BEFORE run R13; N=576 "
                           "disclosed = 24 NEW families UA..UX x 4 ks x 6 SAME "
                           "registry metals bases + BH alpha 0.05 across ALL 576 "
                           "+ shuffle seed 1234): 25 BH-FDR survivors, mechanical "
                           "order NO selection; each cell = registry base VERBATIM "
                           "+ FROZEN entry-side filter (trackac_cells_v49.json "
                           "sha16 6147c0e319f0ff99; predicates SHARED with miner "
                           "via v49_families.fam_cond); C1/C2 corrected conventions "
                           "from the first line; metals volume ABSENT => no volume "
                           "predicate in the grid (disclosed); CAVEATS disclosed "
                           "(regime concentration, base-edge inheritance 017850 9/25 "
                           "mirrors base PF 5.0, persistence/level keep rates); "
                           "entry-side only (R15); per-cell n>=30 verdict gate + "
                           "FULL B6 + C3 PBO-aware + R14 rider UNCHANGED; own "
                           "forward_start UNBOUND until first post-patch cycle "
                           "observed verbatim (lesson-26); never summed with "
                           "historical 8,125,655")
    out["track_aj_trades_forward"] = int(sum(track_aj_fwd.values()))
    out["track_aj_cells_forward"] = dict(track_aj_fwd)
    out["track_aj_bound_utc"] = TRACK_AJ_FORWARD_START_UTC or None
    out["track_ak_trades_forward"] = int(sum(track_ak_fwd.values()))
    out["track_ak_cells_forward"] = dict(track_ak_fwd)
    out["track_ak_bound_utc"] = TRACK_AK_FORWARD_START_UTC or None
    out["track_ao_trades_forward"] = int(sum(track_ao_fwd.values()))
    out["track_ao_cells_forward"] = dict(track_ao_fwd)
    out["track_ao_bound_utc"] = TRACK_AO_FORWARD_START_UTC or None
    out["track_aq_trades_forward"] = int(sum(track_aq_fwd.values()))
    out["track_aq_cells_forward"] = dict(track_aq_fwd)
    out["track_as_trades_forward"] = int(sum(track_as_fwd.values()))
    out["track_as_cells_forward"] = dict(track_as_fwd)
    out["track_vwa_trades_forward"] = int(sum(track_vwa_fwd.values()))
    out["track_vwa_cells_forward"] = dict(track_vwa_fwd)
    out["track_vwa_bound_utc"] = TRACK_VWA_FORWARD_START_UTC
    out["track_vwa_note"] = ("Track VWA cells (v57.3 WA5 BIND PASSERS, owner word, R224+R162 accrual-only): "
                             "4 BH-FDR walk-forward survivors of the v57.3 MASSIVE WALK-FORWARD (prereg sha16 "
                             "b7f1691b70023fe0 commit BEFORE run R13; run data/battery/v573_wa_run.json = 5460/5460 "
                             "combos, bar_tests 14,380,660, gate-passers 6, BH survivors 4; gates R224 VERBATIM "
                             "exp>0/PF>1.5/DD<15/wr>0.5/Sharpe>1.0 + BH-FDR alpha 0.05 across the full grid; "
                             "anchored purged+embargo WF train40/test20/step20/max8; NO-LOOKAHEAD regression "
                             "R1/R2/R3 PASS; retarget = registry base VERBATIM symbol-swap ONLY; filters SHARED "
                             "v51_families_q/v48_families_k parity by construction); cells: TRACKVWA-001 = "
                             "TRACKAS-013 x USDJPY (n_test 58 PF 7.54 exp_R 1.86 dd 0.62 sharpe 1.03), "
                             "TRACKVWA-002 = TRACKAK-015 x XAUUSD (n_test 56 PF 15.40 exp_R 1.49 dd 0.27 "
                             "sharpe 1.05), TRACKVWA-003 = TRACKAS-007 x XAGUSD (n_test 59 PF 16.35 exp_R 2.28 "
                             "dd 0.50 sharpe 1.74), TRACKVWA-004 = TRACKAK-005 x XAUUSD (n_test 15 THIN PF "
                             "367.58 exp_R 3.84 dd 0.02 sharpe 1.01 — thin-n flagged disclosed); promotion "
                             "still forward-gated R142/R145 (live n>=30 verdict UNCHANGED); FX/metals symbols "
                             "fail-closed zero-accrual until the 2026 store gap is repaired (owner fork); "
                             "own forward_start UNBOUND until first post-patch cycle observed verbatim "
                             "(lesson-26); never summed with historical 8,125,655")
    out["track_at_trades_forward"] = int(sum(track_at_fwd.values()))
    out["track_at_cells_forward"] = dict(track_at_fwd)
    out["track_au_trades_forward"] = int(sum(track_au_fwd.values()))
    out["track_au_cells_forward"] = dict(track_au_fwd)
    out["track_cs_trades_forward"] = int(sum(track_cs_fwd.values()))
    out["track_cs_cells_forward"] = dict(track_cs_fwd)
    out["track_cs_note"] = ("Track CS cells (v53 AA0 BIND CS, owner word, R158 accrual-only): 18 BH-FDR "
                            "survivors of the v52.1 ZG1 C-series mining N=1024 (prereg sha16 7d849fcaaf04ba03 "
                            "AMENDMENT-1 committed 49d077b BEFORE run; spec sha16 8f0bb143e9fe5843; shared "
                            "v51_families_q.fam_cond parity by construction); promotion still forward-gated "
                            "R142/R145; FX/metals/indices cells fail-closed zero-accrual until the 2026 store "
                            "gap is repaired (owner word AUTHORIZE DATA BACKFILL v53, R161); never summed "
                            "with historical 8,125,655")
    out["track_be1_trades_forward"] = int(sum(track_be1_fwd.values()))
    out["track_be1_cells_forward"] = dict(track_be1_fwd)
    out["track_be1_note"] = ("Track BE1 cells (v54.1 ZC2 BIND ALL SURVIVORS, owner word, R158 accrual-only): "
                             "3 v53.2 BE1 staged BH-FDR survivors of round-3 N=1024 (prereg sha16 "
                             "7299a1db3f1afdb8; spec sha16 a29a8c8393da89fa; shared v51_families_q.fam_cond "
                             "parity by construction); promotion still forward-gated R142/R145; never "
                             "summed with historical 8,125,655")
    out["track_da_trades_forward"] = int(sum(track_da_fwd.values()))
    out["track_da_cells_forward"] = dict(track_da_fwd)
    out["track_da_note"] = ("Track DA cells (v54.1 ZC2 BIND ALL SURVIVORS, owner word, R158 accrual-only): "
                            "17 BH-FDR survivors of round-4 MASSIVE MINING N=5120 (prereg sha16 "
                            "c8a0dd78d4b602b2 commit 5abf5bc BEFORE run R13; spec sha16 916126ff5dba4900; "
                            "v54_families_e.fam_cond E-series parity by construction; R167 target >=50 "
                            "survivors NOT MET: 17 honest); promotion still forward-gated R142/R145; "
                            "cells on symbols without live stores fail-closed zero-accrual; never summed "
                            "with historical 8,125,655")
    out["track_gc_trades_forward"] = int(sum(track_gc_fwd.values()))
    out["track_gc_cells_forward"] = dict(track_gc_fwd)
    out["track_gc_note"] = ("Track GC cell (v47c R166(4) BIND, owner instruction 'bind immediately' in the "
                            "PHASE 4C message; R158 accrual-ONLY): 1 SG1 book-mining BH-FDR survivor "
                            "BKE-div5-AVAXUSDT (RSI Divergence, Wilder 1978; prereg amendments 1-5 BEFORE "
                            "runs; spec sha16 %s; module sha16 %s; device-parity re-verification PASS "
                            "p_t 5e-06 BEFORE bind); UNBOUND lesson-26 until first post-patch cycle "
                            "observed verbatim; promotion still forward-gated R142/R145; never summed "
                            "with historical 8,125,655" % ("197827f47e00c040", "084f632db207ff8f"))
    out["track_db_trades_forward"] = int(sum(track_db_fwd.values()))
    out["track_db_cells_forward"] = dict(track_db_fwd)
    out["track_tz_trades_forward"] = int(sum(track_tz_fwd.values()))
    out["track_tz_cells_forward"] = dict(track_tz_fwd)
    out["track_tz_note"] = ("Track TZ cells (v56.1 RB3 BIND 10 honest forward-only, owner word; R221/R142/R158): "
                            "the 10 v54.3 TE1 Z-series BH-FDR survivors (N=5120, prereg v2 sha16 f2e6a11951cc48cb "
                            "frozen BEFORE run; spec sha16 77a25d0aa0a1e7a5; predicates v543_families_z sha16 "
                            "eabb3db61a62c224 with CORRECTED completed-bar d1 semantics; RB2 deterministic re-run "
                            "2026-12-28 reproduced the identical 10). FORWARD-ACCRUAL-ONLY shadow (rc=7, no "
                            "orders; demo/live owner-gated); promotion forward-gated R142/R145; UNBOUND until "
                            "first post-patch cycle verbatim (lesson-26); never summed with historical 8,125,655")
    out["track_ty_trades_forward"] = int(sum(track_ty_fwd.values()))
    out["track_ty_cells_forward"] = dict(track_ty_fwd)
    out["track_ty_note"] = ("Track TY cells (v55 AB1 BIND 13 honest forward-only, owner word ALL BINDS; R221/R142/R158): "
                            "the 13 v56.1 RE1 Y-series BH-FDR survivors (N=5100, prereg sha16 83072f599e4db882 "
                            "frozen BEFORE run; staging spec tracky_cells_v561.json sha16 27a1f82b7db491b0; "
                            "predicates v561_families_y sha16 9aecea2d0d1b6309 with canonical completed-bar d1 "
                            "semantics; mined POST-I-54.6-fix so R221 re-qualification not required per staging "
                            "artifact verbatim; gate passers 54 -> 13 BH survivors). FORWARD-ACCRUAL-ONLY shadow "
                            "(rc=7, no orders; demo/live owner-gated); promotion forward-gated R142/R145; UNBOUND "
                            "until first post-patch cycle verbatim (lesson-26); never summed with historical 8,125,655")
    out["track_da_requal_note"] = ("v56.1 RB1 E-series re-qualification (R221): 9/17 Track DA cells REQUALIFIED "
                                   "under canonical completed-bar d1 semantics (v561_families_e_completed sha16 "
                                   "7b48f1d579f9c877; canonical v561_completed_bar); 8/17 VOID "
                                   "(TRACKDA-001/003/004/005/007/010/011/016) — I-54.6 forming-d1 lookahead; "
                                   "corrected legs failed the VERBATIM frozen gates; retire/freeze verbatim; "
                                   "artifact data/battery/v561_rb01_eseries_requal.json; forward counters "
                                   "unaffected (track_da_trades_forward=0 at void time)")
    out["track_db_note"] = ("Track DB cells (v54.1 ZD2 BIND, R167 bind immediately + standing owner word "
                            "BIND ALL SURVIVORS, R158 accrual-only): 20 BH-FDR survivors of round-5 MASSIVE "
                            "MINING N=5504 (prereg sha16 86d46332f4ee452c w/ amendments 1+2 BEFORE run; spec "
                            "sha16 74a6778cf436ab8f; v54_families_l.fam_cond L-series parity by construction; "
                            "R167 target >=50 NOT MET: 37 cumulative honest); promotion still forward-gated "
                            "R142/R145; cells on symbols without live stores fail-closed zero-accrual; never "
                            "summed with historical 8,125,655")
    out["track_as_note"] = ("Track AS cells (v52 ZB0 BIND AS, owner word, R158 accrual-only): 18 BH-FDR "
                            "survivors of the v51.1 YF2 B-series mining (spec sha16 c8939121535e2e80; shared "
                            "v51_families_q.fam_cond parity by construction); promotion still forward-gated "
                            "R142/R145; crypto h1 = bnv context + m1 tail, h4/d1 h1-resample derived; FX/metals "
                            "cells fail-closed zero-accrual until the 2026 store gap is repaired (owner fork); "
                            "never summed with historical 8,125,655")
    out["track_at_note"] = ("Track AT cells (v52 ZB1 BIND AT, owner word, R158 accrual-only): 2 BH survivors of "
                            "the VE2 closure re-run (spec sha16 e9ce7255136a4c21; WH1 computability-zero amendment "
                            "disclosed in the spec); v51_regime_rvol.vol_state parity by construction; promotion "
                            "still forward-gated R142/R145; never summed with historical 8,125,655")
    out["track_au_note"] = ("Track AU cell (v52 ZB2 BIND AU, owner word, R158 accrual-only): meta_label_lr_v51 "
                            "pinned weights (spec sha16 2ecb5b40d776eafe; purged-CV AUC 0.6470 gate PASS; IN-SAMPLE "
                            "fit disclosed in spec); runner feature order VERBATIM; promotion still forward-gated "
                            "R142/R145; never summed with historical 8,125,655")
    out["track_aq_bound_utc"] = TRACK_AQ_FORWARD_START_UTC or None
    out["track_aq_note"] = ("Track AQ cell (v49.1 WH5 STAGING + v50.1 XA1 BIND, owner word "
                           "BIND AQ; prereg docs/preregistration/v49_wh5_seasonality_prereg.json "
                           "commit 8ecb870 BEFORE run R13; N=98 = 7 AK bases x 7 hour-bands x 2 "
                           "dow-classes; frozen gates + shuffle + t-test + BH-FDR alpha 0.05 => "
                           "1 survivor SEAS-11_15-weekday-V10-024378 (base V10-024378) n=86 PF "
                           "5.80 exp_R 1.42 dd 1.21 p_t 0.0000; single-survivor class "
                           "exploratory-grade flag carried R113; spec sha16 a196cc8b38f78f2a "
                           "= CORRECTED spec (base_sid truncation defect fixed BEFORE bind, "
                           "disclosure inside spec; old sha16 c0c05035a5248197); predicate "
                           "pure ts-derived (identical to miner loop, parity by construction); "
                           "FULL B6 + C3 PBO-aware + R14 rider UNCHANGED; own forward_start "
                           "UNBOUND until first post-patch cycle observed verbatim (lesson-26); "
                           "never summed with historical 8,125,655")
    out["track_ao_note"] = ("Track AO cells (v49.1 WH2 STAGING + v50.1 XA0 BIND, owner word "
                           "BIND AO; prereg docs/preregistration/v49_wh2_mining_prereg_m1.json "
                           "sha16 cb66f2894ea04ad8 commit 7313d2c BEFORE run R13; N=1024 = 16 "
                           "bases x 16 NEW O-series tags OA..OP x 4 ks; frozen gates + shuffle "
                           "+ t-test + BH-FDR alpha 0.05 => 19 survivors >= target 10 MET; "
                           "spec data/preregistration/trackao_cells_v49.json sha16 "
                           "9a2171488842fd5b asserted fail-closed at executor load; "
                           "predicates v49_families_m.fam_cond SHARED with miner "
                           "(parity by construction); FULL B6 + C3 PBO-aware + R14 rider "
                           "UNCHANGED; own forward_start UNBOUND until first post-patch "
                           "cycle observed verbatim (lesson-26); never summed with "
                           "historical 8,125,655")
    out["track_ak_note"] = ("Track AK cells (v48 VE1 STAGING + v49.1 WA0 BIND, owner words "
                           "RESEARCH EXPANSION + BIND AK; prereg "
                           "docs/preregistration/v48_mining_prereg_k1.json sha16 "
                           "23f43a0aa70454d3 commit 98da4f5 BEFORE run R13; N=1024 = 7 bases "
                           "x 16 NEW K-series tags KA..KP x 4 ks; frozen gates + shuffle + "
                           "t-test + BH-FDR alpha 0.05 => 29 survivors >= target 10 MET; "
                           "spec data/preregistration/trackak_cells_v48.json sha16 "
                           "b44ee00f9d619f2e asserted fail-closed at executor load; "
                           "predicates v48_families_k.fam_cond SHARED with miner "
                           "(parity by construction); all 16 families device-computable "
                           "from bridge M1 aggregates (own h1/d1 OHLC + atr/adx/rsi + "
                           "inline ema(8/21/100)/macd(12,26); no volume/funding/OBI/taker "
                           "- R45); CAVEATS disclosed (2024-25 historical regime "
                           "concentration; base rows are OOS rows of the base cells "
                           "(is_oos flag), NOT fresh out-of-sample; KC side-conditioned "
                           "BY DESIGN; composition order = prereg bases x fixed families "
                           "x ks, BH-FDR survivors - fully mechanical, no selection "
                           "either direction); entry-side only (R15); per-cell n>=30 "
                           "verdict gate + FULL B6 + C3 PBO-aware + R14 rider UNCHANGED; "
                           "own forward_start UNBOUND until first post-patch cycle "
                           "observed verbatim (lesson-26); never summed with "
                           "historical 8,125,655")
    out["track_aj_note"] = ("Track AJ cells (v47.1 UG1 ENQUEUE + v48 VA0 BIND, owner words "
                           "RESEARCH EXPANSION + AJ BIND; prereg "
                           "docs/preregistration/v471_mining_prereg_j1.json sha16 "
                           "ca2a6bff4eb5a59b commit e70649a BEFORE run R13; N=1024 = 16 bases "
                           "x 16 NEW J-series tags x 4 ks; frozen gate set VERBATIM + shuffle "
                           "+ t-test + BH-FDR alpha 0.05 across ALL 1024 => 9 survivors; "
                           "target >=10 => 9 BELOW target disclosed verbatim R55): 9 BH-FDR "
                           "survivors, mechanical order NO selection; each cell = registry "
                           "base VERBATIM + FROZEN entry-side filter "
                           "(data/preregistration/trackaj_cells_v471.json sha16 "
                           "25876d975839b407; predicates SHARED with miner via "
                           "v471_families.fam_cond, parity by construction); C1/C2 corrected "
                           "conventions; bases XAUUSD m30/h1 + XAGUSD m30; metals volume "
                           "ABSENT => no volume predicate in the grid (disclosed); CAVEATS "
                           "disclosed (2024-25 regime concentration, base OOS rows not fresh "
                           "OOS); entry-side only (R15); per-cell n>=30 verdict gate + FULL "
                           "B6 + C3 PBO-aware + R14 rider UNCHANGED at live cross; "
                           "enqueue+bind != promotion (R25); kill-switch/halt-guard armed; "
                           "never summed with historical 8,125,655")
    out["track_ad_trades_forward"] = int(sum(track_ad_fwd.values()))
    out["track_ad_cells_forward"] = dict(track_ad_fwd)
    out["track_ad_bound_utc"] = TRACK_AD_FORWARD_START_UTC or None
    out["track_ad_note"] = ("Track AD cells (3N v39 IC2 ENQUEUE, owner word DEEP "
                           "REGIME RESEARCH, prereg 8baf3e2a0a1ce901 commit 6567a11 "
                           "BEFORE run R13; N=48 disclosed = 6 SAME registry metals "
                           "bases x 2 states x 2 modes x 2 windows + BH alpha 0.05 "
                           "across ALL 48 + shuffle seed 1234; DETERMINISTIC rolling "
                           "ADX14 pctile(300) TREND-STRENGTH states - NO model "
                           "params, device-computable R45, unlike 3M IA2/3L IC2 "
                           "frozen GMM/HMM classes; different state variable vs 3M "
                           "MC ATR-pctile, disclosed): 2 BH-FDR survivors (IC2 "
                           "target 2-3 => 2 = TARGET MET), mechanical order NO "
                           "selection; cell = registry base VERBATIM + FROZEN "
                           "regime gate (trackad_cells_v49.json sha16 "
                           "df66400fd5c96e27; predicates SHARED with runner via "
                           "v49_regime_nc); C1 corrected conventions from the first "
                           "line; CAVEATS disclosed (regime concentration, base-edge "
                           "inheritance); entry-side only (R15); per-cell n>=30 "
                           "verdict gate + FULL B6 + C3 PBO-aware + R14 rider "
                           "UNCHANGED; own forward_start UNBOUND until first "
                           "post-patch cycle observed verbatim (lesson-26); never "
                           "summed with historical 8,125,655")
    out["track_x_trades_forward"] = int(sum(track_x_fwd.values()))
    out["track_x_cells_forward"] = dict(track_x_fwd)
    out["track_x_bound_utc"] = TRACK_X_FORWARD_START_UTC or None
    out["track_x_note"] = ("Track X cells (v33 IB1 ENQUEUE, owner word AUTHORIZE "
                           "MICROSTRUCTURE V4, prereg 49fc4fb, N=240 eligible + BH "
                           "alpha 0.05): 2 survivors = ONE strategy lineage (BTCUSDT h1 "
                           "atr_trail_trend__p1__R3__short; base is a LOSING short "
                           "PF 0.95 -> filtered PF 1.84 = conditioning value, not base "
                           "edge; ids 000611/000612 differ ONLY in intel_gate - "
                           "disclosed, no inflation); taker/OBI families RESEARCH-ONLY "
                           "(device stores carry no taker columns); entry-side only "
                           "(R15); per-cell n>=30 verdict gate + FULL B6 + C3 PBO-aware "
                           "+ R14 rider UNCHANGED; own forward_start UNBOUND until "
                           "first post-patch cycle observed verbatim (lesson-26); never "
                           "summed with historical 8,125,655")
    out["track_ag_trades_forward"] = int(sum(track_ag_fwd.values()))
    out["track_ag_cells_forward"] = dict(track_ag_fwd)
    out["track_ag_bound_utc"] = TRACK_AG_FORWARD_START_UTC or None
    out["track_ag_note"] = ("Track AG cells (2W LB1 ENQUEUE, owner word DEEP RESEARCH "
                           "meta-label+regime+microstructure, prereg 472a965 + amendment "
                           "1 a0236d2 BEFORE run R13, run a35163e; N=18 mechanical 6 "
                           "registry bases x TL1/TL2/TL3 triple-barrier configs + BH "
                           "alpha 0.05): 3 survivors = meta-label logistic filter "
                           "P(triple-barrier win) with purged walk-forward CV (embargo 64 "
                           "base bars); TB labels TRAIN-ONLY - forward keep-rule uses "
                           "features+model only (R45 forward-computable); G/T/H34 "
                           "base-substitution disclosure in prereg verbatim (G honored via "
                           "ARCHITECTURE; T/H34 device-side rows not in-repo); params "
                           "FROZEN NO device refit; entry-side only (R15); per-cell n>=30 "
                           "verdict gate + FULL B6 + C3 PBO-aware + R14 rider UNCHANGED; "
                           "own forward_start UNBOUND until first post-patch cycle observed "
                           "verbatim (lesson-26); never summed with historical 8,125,655")
    out["track_t_trades_forward"] = int(sum(track_t_fwd.values()))
    out["track_t_cells_forward"] = dict(track_t_fwd)
    out["track_t_bound_utc"] = TRACK_T_FORWARD_START_UTC or None
    out["track_t_blocked_feature"] = TRACK_T_BLOCKED_FEATURE
    out["track_t2_trades_forward"] = int(sum(track_t2_fwd.values()))
    out["track_t2_cells_forward"] = dict(track_t2_fwd)
    out["track_t2_bound_utc"] = TRACK_T2_FORWARD_START_UTC or None
    out["track_t2_feature_sources"] = TRACK_T2_FEATURE_SOURCES
    out["track_t2_note"] = ("Track T2 cells (v43 EA1 ENQUEUE, owner word AUTHORIZE COLLECTOR "
                           "EXTENSION): the 7 R45-BLOCKED-FEATURE survivors of the committed "
                           "v40 BA1 queue (v40_track_st_queue.json; v40_ba1_prereg sha16 "
                           "6f1a1100fe92c601), unlocked by collector extension + NEW prereg "
                           "AMENDMENT data/preregistration/v43_track_t2_prereg.json sha16 "
                           "7d31c8d9144bb1ea committed BEFORE eval (R13/R10). Leads: SPXUSD -> "
                           "yahoo ES=F h1 (CME E-mini proxy, GC=F/SI=F precedent), EURUSD -> "
                           "yahoo EURUSD=X h1, USDJPY -> yahoo USDJPY=X 1h (5m unchanged), "
                           "BTCUSDT -> binance m1 store + executor m1->h1 derivation "
                           "(left-closed 3600s, engine-standard h4/m30 rule, h1-files "
                           "precedence, verified vs native binance 1h klines pre-enqueue). "
                           "Cells copied VERBATIM from the committed queue (NOT re-mined). "
                           "Lead features load through _load_h1_feature_series "
                           "(closed/aligned trim - v43 EA0 empirical frozen-partial finding "
                           "disclosed pre-result; T/T2 feature path ONLY; T UNBOUND + T2 new "
                           "=> zero counted impact). Deterministic entry-side filter, no "
                           "learned weights, R15; own forward_start UNBOUND (count 0) until "
                           "the first post-patch cycle is observed verbatim in executor.log "
                           "and committed (lesson-26 TWO-DEPLOY bind); n>=30/cell verdict "
                           "gate + FULL B6 bar + C3 PBO-aware gate + R14 rider UNCHANGED; "
                           "never summed with historical 8,125,655")
    out["track_u2_trades_forward"] = int(sum(track_u2_fwd.values()))
    out["track_u2_cells_forward"] = dict(track_u2_fwd)
    out["track_u2_bound_utc"] = TRACK_U2_FORWARD_START_UTC or None
    out["track_u2_note"] = ("Track U2 cells (v38 3J IB3 ENQUEUE per the committed v383j prereg "
                           "enqueue_rule): the 2 BH-FDR survivors of the v383j N=294 mining "
                           "run x their G1 base-pass symbols = 4 D1 tsmom_daily long cells "
                           "(2 configs x XAUUSD/XAGUSD; p=0.000999 each, BH q=0.10 ranks 1-2 "
                           "reject). Entry gate = trailing 500-bar percentile-40 ATR14/price "
                           "(mining vol_pctile_threshold VERBATIM, no lookahead R48); exits "
                           "UNCHANGED (R4); warmup 1200 D1 bars for U2 cells; own "
                           "forward_start UNBOUND (count 0) until the first post-patch cycle "
                           "is observed verbatim in executor.log and committed (lesson-26 "
                           "TWO-DEPLOY bind); n>=30/cell verdict gate + FULL B6 bar + SPRT "
                           "p0=0.5/p1=0.55 UNCHANGED; enqueue != promotion (R25); no REAL "
                           "orders (R1); never summed with historical 8,125,655")
    out["track_t_note"] = ("Track T cells (v41.1 CA1 ENQUEUE, owner word ENQUEUE TRACK T): 5 of the "
                           "12 committed v40 BA1 queue survivors (v40_ba1_prereg sha16 "
                           "6f1a1100fe92c601 + v40_track_st_queue.json) whose leads are "
                           "FORWARD-FEATURE-COMPUTABLE (XAUUSD h1, XAGUSD h1 collector stores) — the "
                           "other 7 are BLOCKED-FEATURE and NOT enqueued (R45, Track Q precedent; "
                           "list emitted verbatim in track_t_blocked_feature). Deterministic "
                           "entry-side lead-lag co-movement conditioning filters "
                           "side*ret(lead h1,k)>0 (bisect_right-1 semantics), no learned weights, "
                           "entry-side only (R15); own forward_start UNBOUND (count 0) until the "
                           "first post-patch cycle is observed verbatim in executor.log and "
                           "committed (lesson-26 TWO-DEPLOY bind, P/R precedent); n>=30/cell "
                           "verdict gate + FULL B6 bar + C3 PBO-aware gate + R14 rider UNCHANGED; "
                           "never summed with historical 8,125,655")
    out["track_pr_semantics_correction_v41"] = ("v41.1 CA1 SELF-CAUGHT CORRECTION #5: "
                           "_track_pr_feature_ret used np.searchsorted side='left' (no -1) — for "
                           "entry ts not exactly on an h1 boundary this selected the NEXT h1 bar "
                           "(one-bar lookahead; code contradicted its own docstring and the v39 "
                           "prereg bisect_right-1 semantics). Corrected to side='right'-1 "
                           "(prereg-exact) BEFORE any counted P/R trade existed (P n=0, R n=0 as "
                           "of last device pull 2026-12-18T10:29:30Z) — zero counted-data impact; "
                           "P/R bind ts 2026-12-18T09:55:01Z UNCHANGED")
    out["track_r_note"] = ("Track R cell (v39.1 AE4 ENQUEUE, owner word NEW-FEATURE MINING): "
                           "XAU h1 24h-return trend-alignment filter on registry cell V10-017850 "
                           "(XAGUSD h4 pullback long) per trackR_leadlag_xag_v39.md; survivor "
                           "F1-V10-017850-k24 (filt n=76 PF 16.3527 vs base 4.999) from FROZEN "
                           "prereg v39_mining_prereg.json (sha16 ab061ba...); deterministic "
                           "filter, no learned weights, entry-side only (R15), missing feature "
                           "dropped (structural, disclosed); own forward_start UNBOUND until "
                           "first post-patch cycle observed verbatim (lesson-26); n>=30/cell "
                           "verdict gate + FULL B6 bar + C3 PBO-aware gate + R14 rider "
                           "UNCHANGED; never summed with historical 8,125,655")
    out["track_q_note"] = ("Track Q family (v39.1 AE4, research-only): UPX-inverse filter "
                           "survivor F3-V10-017853-k24 (filt n=103 PF 3.6768) NOT enqueued - "
                           "forward feature UNAVAILABLE: UPX needs EURUSD/GBPUSD/USDCAD/USDCHF "
                           "h1 forward stores which the collector does not fetch (disclosed; "
                           "fellow survivors F1-k12/F3-k4/F3-k12/F6-DOW recorded research-only "
                           "by the one-cell-per-family dedup policy stated in the AE4 checkpoint)")
    out["track_h34_note"] = ("Track H34 cell (v34.1 Z2 ENQUEUE, owner word): klass-regime rule "
                             "(divergence meanrev long XAGUSD kept ONLY when entry-bar ADX<25) per "
                             "trackH34_regimealloc_v34.md; constants pinned, no learned model; own "
                             "forward_start UNBOUND until first post-patch cycle observed verbatim "
                             "(lesson-26); n>=30/cell verdict gate + FULL B6 bar + C3 PBO-aware gate "
                             "+ R14 UNCHANGED; never summed with historical 8,125,655")
    A_c = (np.vstack([A for _, _, A in pools["track_c"]])
           if pools["track_c"] else np.zeros((0, 14)))
    cmet = pool_metrics(A_c, rung) if len(A_c) else {"n": 0}
    out["research_trades"] = int(cmet.get("n", 0))
    out["track_c_metrics"] = cmet
    out["target_research_trades"] = 10000
    with open(FWD / "postmortems_v14.jsonl", "a") as fh:
        for p in sim.get("postmortems", []):
            fh.write(json.dumps(p, sort_keys=True) + "\n")
    counters_path.write_text(json.dumps(out, indent=1) + "\n")
    log("counters: forward_paper_trades=%d research_trades=%d (demo 0; historical 8,125,655 never summed)"
        % (out["forward_paper_trades"], out["research_trades"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())

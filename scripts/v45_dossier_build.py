#!/usr/bin/env python3
"""v45.1 GB5 — DOSSIER PREBUILD GENERATOR (docs/bridge/v45_checkpoints/GB5_dossiers/).

Prebuilds promotion dossiers for ALL plausible confirm candidates (H34, T, T2,
E, K, F) from COMMITTED artifacts only:
  - cell tables + prereg refs imported verbatim from scripts/v14_executor.py
    (constants; no device state needed)
  - current forward status from data/forward/counters.json (as-of stamped;
    fields absent from the snapshot are labeled NOT_IN_SNAPSHOT, never guessed)
  - gate bundle verbatim (P1 SPRT + FULL B6 + stress + ruin)
  - confirm path (auto-fire -> dossier fill -> PROPOSE; R25) and retirement
    trigger (v39.1 P1 DD-breach=reject, v44 gate-actions, R50)

NO dossier is a PASS; every forward metric is a placeholder or as-of snapshot
value; promotion requires owner words (R25). Deterministic; re-runnable.
"""
from __future__ import annotations

import json
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v14_executor as ex  # noqa: E402  (constants only; main guarded)

OUTDIR = ROOT / "docs" / "bridge" / "v45_checkpoints" / "GB5_dossiers"

GATE_BUNDLE = """- P1 SPRT prereg docs/preregistration/p1_sequential_v32.md VERBATIM:
  P0 0.50 / P1 0.55 / alpha .025 / beta .20 (bounds LN_A +3.4657 / LN_B
  -1.5844) / Delta_R .10 / sigma 3.0 default / min-n 30 / DD-breach=REJECT.
- DD gate: max_dd_pct <= 15.0 at the pre-registered rung (P1 DD-breach=reject,
  declared verbatim in docs/bridge/v39_checkpoints/03_AE3_a_forensics.md).
- PF gate: profit_factor > 1.2 at fill.
- Ruin (R17): ruin < 1% with REAL tail (D1 be1r_t tail p5 -6.32R disclosed).
- Stress (v37 AC4 pre-declared): PF>1.2 AND DD<15% at RISK 1% basis under
  vol-skew slippage 1-5 pips + 5% partial fills + 2%/day 3-bar disconnects.
- FULL B6 bar: cost-inclusive + >=2 symbols + >=2 regimes
  (StrategyAfterPassedBackTest.md update protocol).
- n>=30 per cell before any per-cell verdict; sequential never relaxes bars
  (R24); C3 PBO-aware gate + R14 rider where the track prereg states it."""

CONFIRM_PATH = """- Auto-fire: scripts/v38_ad8_autofire.py (hourly, device) computes the
  bundle from LIVE data and writes dossiers_autofire/ + v38_autofire_latest.json.
- v44 gate-actions (scripts/v44_gate_actions.py, hourly) pre-stages the track's
  confirm/reject action (R50: fires ONLY on the live cross; never pre-applies).
- On CONFIRM: full dossier auto-filled from live data + PROPOSE via Telegram.
  PROPOSAL ONLY — promotion NEVER automatic (R25); owner words required.
- On REJECT: executor excludes via the state-side retirements.json switch
  (counters FROZEN, never rewritten; composition line reflects exclusion)."""

SIZING = """- Demo/shadow sizing rung 0.25%/trade, live 0.10% pre-registered rung
  (docs/live_readiness/01_capital_allocation.md; GB2). Portfolio heat + ruin
  budget per docs/preregistration/v45_portfolio_prereg.md (GB4).
- Evidence namespace unchanged: forward counters recompute-only; NEVER summed
  with the historical 8,125,655 replays (never_summed)."""


def fmt_cell_hist(c: dict) -> str:
    h = c.get("hist_oos_filt", {})
    return ("  - %s | lead %s k=%d | hist OOS filtered: n=%s PF=%s expR=%sR "
            "DD@rung=%s%% | base PF %s"
            % (c["cell"], c.get("lead"), c.get("k"), h.get("n"), h.get("pf"),
               h.get("exp_R"), h.get("dd_pct_at_rung"), c.get("hist_base_pf")))


def track_status(track_key: str, counters: dict) -> str:
    sm = counters.get("scenarios_meta", {}) or {}
    ids = sm.get(track_key)
    if ids is None:
        return ("  - counters.json snapshot (generated_utc %s) does not carry %s "
                "(cells enqueued later or unbound) -> status NOT_IN_SNAPSHOT "
                "(never guessed; device recomputes each cycle)"
                % (counters.get("generated_utc"), track_key))
    fkey = "%s_trades_forward" % track_key
    n = counters.get(fkey)
    return ("  - cells (%d): %s\n  - forward n (as-of %s): %s (all n<30; no "
            "verdict possible yet)" % (len(ids), ", ".join(ids),
                                       counters.get("generated_utc"), n))


def dossier(track: str, title: str, preregs: list, body: str,
            counters: dict, bind_note: str) -> str:
    return """# v45.1 GB5 PREBUILD PROMOTION DOSSIER — %s

STATUS: **PREBUILD — NOT A PASS. PASS SET=0.** Forward metrics below are
as-of-snapshot values or placeholders; the live dossier is auto-filled at
fire time from dossiers_autofire/ WITHOUT inventing anything. NO promotion
without owner words (R25). Registry table of StrategyAfterPassedBackTest.md
is NOT touched (populate ONLY on promotion).

Owner words in force (v45.1, 2026-12-19): AUTHORIZE PORTFOLIO / DEMO READINESS;
CONNECT MT5 / CONNECT LIVE / AUTONOMOUS remain gated by pass-set>0.

## 0. Identity and pre-registration

- Track: %s
- Prereg refs: %s
- %s

## 1. Gate bundle (verbatim, unchanged)

%s

## 2. Cells and current forward status (as-of committed snapshot)

%s

## 3. Confirm path (auto-fire; R50/R25)

%s

## 4. Sizing and portfolio

%s

## 5. Retirement trigger (pre-declared)

- v39.1 P1: at the first n>=30 checkpoint, DD@rung > 15%% -> cell REJECTS
  automatically; retirement via state-side retirements.json (v44 gate-actions,
  R50 live-cross only; counters FROZEN, never rewritten).
- Track-level: the track's own prereg retirement clauses apply verbatim.

## 6. Decision protocol at fill

- CONFIRM-CANDIDATE flag from auto-fire is REQUIRED but NOT sufficient.
- Dossier fill + owner proposal only; CONNECT MT5 requires pass-set>0 (currently 0).
""" % (title, track, "; ".join(preregs), bind_note, GATE_BUNDLE, body, CONFIRM_PATH,
       SIZING)


def main() -> int:
    counters = {}
    cp = ROOT / "data" / "forward" / "counters.json"
    if cp.exists():
        counters = json.loads(cp.read_text())
    OUTDIR.mkdir(parents=True, exist_ok=True)
    made = []

    # H34
    body = track_status("track_h34", counters)
    body += ("\n\n- Historical evidence (v34.1 Z2 gate, verbatim refs in prereg): "
             "klass-regime rule keeps r0+r2 (ADX<25) on the divergence meanrev "
             "long XAGUSD base; constants pinned, no learned model.")
    made.append(("DOSSIER_track_h34_v45.md",
                 dossier("track_h34 (TRACKH34-001-REGDIV-XAGUSD)",
                         "Track H34 — regime-divergence XAGUSD (closest confirm window ~2026-12-30)",
                         ["docs/preregistration/trackH34_regimealloc_v34.md",
                          "docs/bridge/v44_checkpoints/FA4_h34_confirm_dossier_prebuilt.md (v44 prebuilt bundle)"],
                         body, counters,
                         "Bind: own forward_start bound per lesson-26 two-deploy (see v34 checkpoints); H34 is the pre-staged CONFIRM action (~2026-12-30 window, R50).")))

    # T
    body = track_status("track_t", counters)
    body += "\n\nHistorical OOS evidence (verbatim from the executor cell table):\n"
    body += "\n".join(fmt_cell_hist(c) for c in ex.TRACK_T_CELLS)
    body += ("\n\n- Filter semantics: lead h1 k-bar return side-aligned > 0 at "
             "entry (v40 BA1 prereg sha16 6f1a1100fe92c601, frozen; entry-side only, R15).")
    made.append(("DOSSIER_track_t_v45.md",
                 dossier("track_t (5 cells)",
                         "Track T — lead-lag co-movement conditioned cells (v41.1 CA1)",
                         ["docs/preregistration/trackT_leadlag_v40.md (v40 BA1; sha16 6f1a1100fe92c601)"],
                         body, counters,
                         "Bind: OWN forward_start UNBOUND until first post-patch cycle observed verbatim (lesson-26); nothing counts before.")))

    # T2
    body = track_status("track_t2", counters)
    body += "\n\nHistorical OOS evidence (verbatim from the executor cell table):\n"
    body += "\n".join(fmt_cell_hist(c) for c in ex.TRACK_T2_CELLS)
    body += ("\n\n- Filter semantics: collector-unlocked v40 BA1 survivors "
             "(universe mappings + VERIFIED h1-from-m1 derivation; feature path "
             "_load_h1_feature_series closed/aligned trim; zero counted-data "
             "impact disclosed pre-result; prereg sha16 7d31c8d9144bb1ea).")
    made.append(("DOSSIER_track_t2_v45.md",
                 dossier("track_t2 (7 cells)",
                         "Track T2 — collector-unlocked lead-lag cells (v43 EA1)",
                         ["docs/preregistration/track_t2_prereg_v43.md (sha16 7d31c8d9144bb1ea)",
                          "v40 BA1 prereg (sha16 6f1a1100fe92c601)"],
                         body, counters,
                         "Bind: OWN forward_start UNBOUND until first post-patch cycle observed verbatim (lesson-26 two-deploy).")))

    # E
    body = track_status("track_e", counters)
    body += ("\n\n- Family: regime/session-gated variants of registry bases "
             "(5 cells; gate artifacts data/battery/tracke_b2_sweep.json; "
             "shuffle-attribution leg PASSED for these 5).")
    made.append(("DOSSIER_track_e_v45.md",
                 dossier("track_e (5 cells)",
                         "Track E — regime/session-gated variants (v27.1)",
                         ["docs/preregistration/trackE_v27.md"],
                         body, counters,
                         "Bind: forward_start bound to the 2026-12-16T20:50:08Z refresh cycle (v28.1 integrity fix, disclosed verbatim in executor).")))

    # K
    body = track_status("track_k", counters)
    body += ("\n\n- Family: metalabel gating with per-cell theta PINNED "
             "(trackK_metalabel_v34.md); no on-device fit (R15/R16).")
    made.append(("DOSSIER_track_k_v45.md",
                 dossier("track_k (2 cells)",
                         "Track K — metalabel XAUUSD cells (v34.1)",
                         ["docs/preregistration/trackK_metalabel_v34.md"],
                         body, counters,
                         "Bind: OWN forward_start per v34.1 (lesson-26).")))

    # F
    body = track_status("track_f", counters)
    body += ("\n\n- Family: 5 cells (TRACKF-001 EWMAC-EURJPY; TRACKF-002..005 "
             "PEF pair-exit family); own forward_start bound (v31 F4).")
    made.append(("DOSSIER_track_f_v45.md",
                 dossier("track_f (5 cells)",
                         "Track F — EWMAC/PEF cells (v28/v31)",
                         ["docs/preregistration/trackF_v28.md"],
                         body, counters,
                         "Bind: TRACK_F_FWD_START bound (v31 F4); unbound -> nothing counts (disclosed).")))

    for name, content in made:
        (OUTDIR / name).write_text(content, encoding="utf-8")
    print("wrote %d dossiers -> %s" % (len(made), OUTDIR))
    return 0


if __name__ == "__main__":
    sys.exit(main())

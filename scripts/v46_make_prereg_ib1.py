#!/usr/bin/env python3
"""PHASE 3L (v33) 3L_IB1 — deterministic prereg builder for the N=612 mining run.

Writes docs/preregistration/v46_mining_prereg_ib1.json. Commit BEFORE run (R13).
Tags RA..RZ + SA..SZ minus SE (SE collides with v313l_mining_prereg_ie3) — 51 tags,
2 ks each, 6 metals registry bases => N = 51*2*6 = 612. Gates VERBATIM frozen set.
"""
from __future__ import annotations
import hashlib, json, pathlib, time

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "preregistration" / "v46_mining_prereg_ib1.json"

F = [
 ("RA", "h1 close vs rolling-24 median close", ["above", "below"]),
 ("RB", "h1 bar range vs median(20) range (tight/wide)", ["tight", "wide"]),
 ("RC", "h1 same-sign close streak >=3", ["up3", "dn3"]),
 ("RD", "d1 ATR14 percentile(120)", ["top", "bot"]),
 ("RE", "h4 EMA21 5-bar slope with side", ["with", "against"]),
 ("RF", "d1 close vs d1 EMA8", ["above", "below"]),
 ("RG", "h1 RSI14 neutral band 40-60", ["neutral", "edge"]),
 ("RH", "h1 body dominance |c-o|/(h-l)", ["body", "doji"]),
 ("RI", "h1 wick asymmetry upper/lower >=2x", ["uprej", "dnrej"]),
 ("RJ", "h1 EMA8-EMA21 stack", ["bull", "bear"]),
 ("RK", "d1 Donchian(20) position quintile", ["hi", "lo"]),
 ("RL", "h4 ADX14 10-bar slope", ["up", "dn"]),
 ("RM", "XAU/XAG h1 ratio 5-bar momentum with side", ["with", "against"]),
 ("RN", "XAU d1 3-bar momentum with side", ["with", "against"]),
 ("RO", "XAG d1 3-bar momentum with side", ["with", "against"]),
 ("RP", "h1 distance-to-EMA50 in ATR units", ["ext", "near"]),
 ("RQ", "h1 20-bar return percentile(300)", ["top", "bot"]),
 ("RR", "h4+d1 dual EMA20 confluence with side", ["both", "else"]),
 ("RS", "h1 hour 12-15 UTC (EU overlap)", ["eu", "else"]),
 ("RT", "day Tue/Wed (mid-week)", ["mid", "else"]),
 ("RU", "h1 ADX14 transitional band 20-30", ["in", "out"]),
 ("RV", "h1 close location in own bar range", ["near_hi", "near_lo"]),
 ("RW", "d1 same-sign day streak >=2", ["up2", "dn2"]),
 ("RX", "h4 close vs h4 EMA200", ["above", "below"]),
 ("RY", "h1 MACD hist 3-bar slope", ["up", "dn"]),
 ("RZ", "h1 true range vs ATR14 (shock/calm)", ["shock", "calm"]),
 ("SA", "d1 EMA20 5-bar slope with side", ["with", "against"]),
 ("SB", "h1 close vs h1 EMA200", ["above", "below"]),
 ("SC", "h1 open vs prior h1 close gap |.|>0.3 ATR with side", ["with", "against"]),
 ("SD", "h4 RSI14 os/ob (30/70)", ["os", "ob"]),
 ("SF", "XAG vs XAU h1 12-bar ret sign confirm/diverge", ["confirm", "diverge"]),
 ("SG", "d1 HH+HL 2-day sequence", ["hhll", "llll"]),
 ("SH", "h1 close vs h4 EMA50", ["above", "below"]),
 ("SI", "h1 close vs d1 EMA20 at h1 entry instant", ["above", "below"]),
 ("SJ", "h4 close vs d1 EMA20 at h4 instant", ["above", "below"]),
 ("SK", "d1 close position in day range tercile", ["hi", "lo"]),
 ("SL", "dual-TF momentum align h1 ret3 & h4 ret6 with side", ["both", "else"]),
 ("SM", "XAU/XAG d1 ratio percentile(60)", ["hi", "lo"]),
 ("SN", "h1 fresh EMA21 cross this bar", ["up", "dn"]),
 ("SO", "h4 Donchian(40) position tercile", ["hi", "lo"]),
 ("SP", "h1 ret(2) vs ret(6) sign flip", ["flip", "same"]),
 ("SQ", "h1 24-bar return sign", ["up", "dn"]),
 ("SR", "h1 10-bar median slope with side", ["with", "against"]),
 ("SS", "h1 within 0.25 ATR of rolling 48-bar high/low", ["near_hi", "near_lo"]),
 ("ST", "d1 EMA8-EMA21 stack", ["up", "dn"]),
 ("SU", "h1 close vs h4 EMA8", ["above", "below"]),
 ("SV", "h1 vs h4 ATR percentile alignment", ["align", "split"]),
 ("SW", "d1 BB-width percentile(120) squeeze/expansion", ["squeeze", "expand"]),
 ("SX", "h1 displacement from UTC day-open vs 0.5 ATR with side", ["with", "against"]),
 ("SY", "h1 hour 18-21 UTC (late NY)", ["lateny", "else"]),
 ("SZ", "d1 EMA20-EMA50 cross state", ["bull", "bear"]),
]
TAGS = [t for t in ("RA RB RC RD RE RF RG RH RI RJ RK RL RM RN RO RP RQ RR RS RT RU RV RW "
                    "RX RY RZ SA SB SC SD SF SG SH SI SJ SK SL SM SN SO SP SQ SR SS ST SU "
                    "SV SW SX SY SZ").split()]
assert [f[0] for f in F] == TAGS, "tag/order drift"
assert len(TAGS) == 51 and "SE" not in TAGS

BASES = ["V10-017853", "V10-017850", "V10-024378", "V10-002209", "V10-005713", "V10-016567"]

prereg = {
 "schema": "v46-3L-IB1-mining-prereg",
 "phase": "PHASE 3L (v33) cycle-1 — owner words: MASSIVE MINING (500+ candidates); KEEP BAR; R10/R13/R45/R54 carried",
 "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
 "author": "Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>",
 "commit_before_run": True,
 "owner_words_verbatim": ["MASSIVE MINING (500+ candidates)", "KEEP BAR",
                          "DEEP REGIME RESEARCH", "FIRST-CONFIRM DELIVERY"],
 "bases_registry": BASES,
 "bases_note": "SAME 6 registry bases as 3M IA1 (XAUUSD m15 / XAGUSD h4 / XAGUSD m30 / XAUUSD m30 / XAUUSD h4 / XAUUSD m15); rows from engine-exact registry replay under C2-corrected bias (v33_conventions.corrected_bias_rows, self-parity asserted).",
 "n_declared": 612,
 "n_per_base": 102,
 "grid_arithmetic": "51 families x 2 ks x 6 bases = 612 (asserted in run)",
 "tag_allocation_note": "Tags RA..RZ + SA..SZ minus SE. SE collides with v313l_mining_prereg_ie3.json (zero-overlap proof would fail) => SE skipped. Zero-collision asserted at run time against ALL prior preregs (walk families_fixed_order/families).",
 "families_fixed_order": [{"tag": t, "name": n, "ks": ks} for (t, n, ks) in F],
 "gates": {
   "note": "VERBATIM frozen gate set (v36/v39 + 3L IE3 + 3M IA1 identity asserted at run time, R10)",
   "filt_n_min": 50, "filt_pf_min": 1.5, "filt_pf_vs_base": 1.2, "filt_dd_max": 15,
   "cost2x_pf_min": 1.5, "cost2x_expR_gt": 0, "shuffle_lt_filt": True,
   "p_t_max": 0.05, "bh_alpha": 0.05, "shuffle_seed": 1234, "is_frac": 0.75
 },
 "conventions": "C1 completed-bar feature windows (windows end at the last COMPLETED bar containing the filter timestamp; searchsorted-right-1 on stamps, v33_conventions.fidx/fidx_bisect). C2 bias-at-entry rows for the bias-d1 base (self-parity asserted). No lookahead: every predicate uses data with close-time <= filter ts only; R15 leak class structurally excluded.",
 "computability": {
   "metals_volume_note": "Metals series carry NO volume (histdata; v=0 verified XAUUSD h1/d1, XAGUSD h4) => ALL volume-dependent families are EXCLUDED FROM THE GRID by design (disclosed, not run as guaranteed-fail padding). Funding/taker/OBI/term-structure are NOT metals-computable; those run separately in 3L_ID on crypto bases.",
   "forward_computable": "Every predicate uses own-tf h1/h4/d1 OHLC + XAU/XAG h1/d1 OHLC + indicator subsets (atr/rsi14/adx14/ema/bollinger/macd) ALL computable on device from bridge M1 aggregates (R45). Executor parity by construction: predicates live in v46_families.fam_cond (single source of truth) — the SAME implementation the executor Track Y staging calls.",
 },
 "enqueue_rule": "Survivors => Track Y staging SEPARATE commit ONLY (mechanical prereg order, NO selection either direction), cells UNBOUND (lesson-26: FWD_START None => trades=[]); R45 forward-computability verified per survivor before staging; registry/base/pins synced; counters monotonic; NO promotion (R25/R50).",
 "owner_words": ["MASSIVE MINING (500+ candidates)", "KEEP BAR"],
 "honesty": {"no_selection_in_grid": True, "gates_frozen": True,
             "honest_zero_allowed": True, "no_orders": True, "counters_untouched": True},
 "r13_note": "This prereg is committed BEFORE the run; the run script asserts prereg sha16 and N==612 before any evaluation.",
}

OUT.write_text(json.dumps(prereg, indent=1) + "\n")
print("wrote", OUT, "sha16", hashlib.sha256(OUT.read_bytes()).hexdigest()[:16])
print("families:", len(F), "N:", prereg["n_declared"])

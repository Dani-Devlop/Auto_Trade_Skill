# v41.1 CA2 — REGIME-CONDITIONAL TRACK U: HONEST NEGATIVE (checkpoint)

- Owner word: **AUTHORIZE REGIME-CONDITIONAL U** (v41.1). Path executed exactly as authorized: NEW pre-reg → gate+BH-FDR+shuffle → **enqueue if pass**. Result: **NO threshold passes → NO Track U enqueue (honest zero, recorded verbatim).**
- Pre-reg `data/preregistration/v41_ca2_track_u_prereg.json` sha16 `575b83c3b7f8213e`, committed BEFORE eval (`c0d55c7`), R13/R10 clean. Eval script `scripts/v41_ca2_track_u.py` (asserts the sha16); artifact `data/battery/v41_ca2_track_u.json`.

## Declared design (frozen)

- Base: registry V10-017853 (XAUUSD m15 pullback long) VERBATIM + entry gate `ind["adx14"] >= THRESH` (engine-native Wilder ADX14 on the base m15 series; NaN dropped; Track M classification machinery; forward-computable — R45 satisfied by construction).
- Family N=3 (declared): THRESH ∈ {25, 30, 35} with frozen rationale from the committed v40 BA2 atlas (h1 regime ADX means: quiet 19.0 / trend 29.8 / strong 46.1). Nested gates. The GMM atlas state itself was NOT used forward (would be a new unverified pipeline; disclosed in the prereg).
- Gate legs verbatim v36/BA1 (OOS rows only): n>=50; PF>=1.5; PF>=1.2×base; DD<=15% at 0.001 rung; cost-2x PF>=1.5 AND expR>0; shuffle (seed 1234) PF < filt PF; p_t<=0.05. BH-FDR within the 3 trials. Pre-declared enqueue rule: smallest passing threshold only (nested dedup, max cadence).

## Results (OOS engine-exact rows; base OOS n=187 PF 1.4540 expR 0.4696 DD 6.75% — recomputed and matches the committed v36 L2 checkpoint value 1.4540)

| THRESH | filt OOS n | PF | expR | DD@rung | p_t | failing legs (verbatim) |
|---|---|---|---|---|---|---|
| ADX>=25 | 53 | 1.8105 | +0.8086 | 2.60% | 0.052199 | shuffle>=filt; p_t>0.05 |
| ADX>=30 | 32 | 1.7332 | +0.5778 | 0.90% | 0.145775 | n<50; pf<1.2x_base; shuffle>=filt; p_t>0.05 |
| ADX>=35 | 19 | 0.6593 | -0.3228 | 0.96% | 0.261833 | n<50; pf<1.5; pf<1.2x_base; cost2x.pf<1.5 |

- **BH: 3 valid, rank k=0. Gate+BH passing: NONE. ENQUEUE: None (pre-declared rule).**
- IS rows recomputed for transparency only (never gating): the atlas surface stands as a RESEARCH artifact; it does not convert into a bar-clearing entry filter under the declared ADX proxy.

## Reading (honest; no bar lowering, no prereg retrofit)

1. ADX>=25 shows the EXPECTED DIRECTION (PF 1.81 vs base 1.45, expR 0.81 vs 0.47, DD 2.6%) but **p_t 0.0522 misses the bar by 0.0022 and the shuffle leg fails** (with base OOS PF 1.454 on n=187, a random same-count subset reaches comparable PF — the OOS window is too small to separate the gate from sampling noise). This is exactly what the pre-registration existed to adjudicate: **not evidence of edge, not enqueued.**
2. ADX>=35 is NEGATIVE OOS (PF 0.66): the atlas "strong-trend" bucket does not survive as an ADX>=35 subset on engine-exact rows — bucket definitions (GMM multivariate) and single-feature thresholds are not interchangeable; disclosed.
3. The A-cell failure diagnosis (BA2/BA9: quiet-regime structural) is UNCHANGED. The FIX does not clear the bar. A keeps accruing toward its pre-declared auto-REJECT checkpoint (n>=30, ~2026-12-28 at observed cadence) — see CA7.
4. Track U counters: none created (no scenario added; executor unchanged in this CA; scenario count stays **46**).

## Delivery status vs mission

- Mission CA2 expected "Deliver Track U (enqueue if pass)". Honest outcome: **pre-reg + eval + NO enqueue**. The delivery artifact is the clean negative itself (R44 satisfied: committed prereg + committed eval + committed checkpoint; nothing analysis-only).
- Future fork (owner): AUTHORIZE NEW HYPOTHESIS would allow a DIFFERENT regime-gate construction (e.g., multivariate causal scoring with a verified forward pipeline). Not offered as a default; no self-authorization (R13/R25).

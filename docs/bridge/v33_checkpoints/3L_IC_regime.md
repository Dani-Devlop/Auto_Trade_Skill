# PHASE 3L (v33) — 3L_IC1..IC4 — DEEP REGIME RESEARCH

Generated: 2026-12-20T09:37:00Z. Owner word: `DEEP REGIME RESEARCH`.
Artifact: `data/battery/v46_ic_regime.json`; prereg
`docs/preregistration/v46_regime_prereg_ic2.json` sha16 **44f86729380d9ba4**
committed BEFORE run (R13); states source `data/battery/v313k_ia1_states.npz`
(FROZEN 3K IA1 GMM+HMM — read-only, NO refit).

## IC1 — REGIME PERSISTENCE (dwell-time study)

Metals regimes are TRANSIENT at h1 and moderately persistent at h4/d1:
- XAUUSD h1 GMM: median dwell **4 bars** (p90 23), **0 states** long-lived
  (median >= 24 bars); HMM mirrors this.
- Practical reading (descriptive): h1-level regime conditioning has weak
  persistence on metals in 2024-25; any regime-conditional rule must re-verify
  at the decision timeframe (h4/d1), not assume h1 regimes persist.

## IC3 — TRANSITION ANALYSIS (vol-break lead-lag, descriptive)

Vol-break is a strong transition PRECURSOR (lift = P(vol-break within 6 bars
after a transition) / unconditional vol-break rate):
XAUUSD h4 GMM **6.02x**, XAUUSD h1 GMM 3.36x, XAUUSD h1 HMM 3.21x,
XAGUSD h1 GMM 3.24x, XAUUSD h4 HMM 2.60x, XAGUSD h1 HMM 3.13x.
Consistent 2.6-6.0x lift across metals/models — committed as the transition
model feeding future variant design (NOT a staged gate; descriptive research).

## IC2 — REGIME-AWARE VARIANTS (NEW class, prereg'd; honest outcome)

36 variants = cross-TF vol-semantics confluence (h1 state x d1 state;
semantics = per-state median ATR-percentile(300) >= 0.5, unsupervised, no
outcome labels) x {hi_hi, hi_lo, lo_lo} x {GMM RV1, HMM RV2} on the SAME 6
metals bases; gates VERBATIM frozen + BH-FDR alpha 0.05 across ALL 36 + seed 1234.
- Novelty disclosure: 3M IA2 tested dwell-AGE gating (honest zero). THIS class
  has NO age term — different predicate family, no gate re-shop (R10).
- Result: **1 BH-FDR survivor** `RRV2hi_hi-V10-V10-024378` (HMM hi-vol
  confluence on XAGUSD m30).
- **R45 verdict: RESEARCH-ONLY — NOT staged.** The GMM/HMM fitted model
  parameters are NOT committed in-repo; the device cannot assign states to new
  bars without them. Staging would violate R45. Disclosed up front in the
  prereg before the run. Path to future staging: owner word
  `AUTHORIZE NEW HYPOTHESIS` + model-param commit + executor parity.
- Honest target note: message target "2-3 regime-aware enqueued" => **0
  enqueued** (1 survivor exists but is not device-computable => honest zero
  on enqueue; survivor documented verbatim).

## IC4 — PERSISTENCE => ALLOCATION IMPLICATION (descriptive)

Long-lived regimes are absent at h1 (median dwell 4) => regime-conditional
allocation (IC4 inform) should key on h4/d1 states and transition timing
(IC3 lifts), not h1 states. No allocation numbers are produced this cycle
(portfolio refuse stands; see 3L_IE).

No orders; counters EXACT 8,125,655 / fwd_demo=0 untouched; pass-set=0.

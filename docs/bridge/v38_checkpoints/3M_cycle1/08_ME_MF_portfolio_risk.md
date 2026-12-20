# PHASE 3M (v38) cycle-1 — ME1-ME6 PORTFOLIO + MF1-MF5 RISK (canonical re-runs, refuse carried)

- generated_utc: 2026-12-20T12:40:00Z
- owner words: DEEP PORTFOLIO RESEARCH ; DEEP RISK RESEARCH — R10: no gate re-shop

## ME PORTFOLIO (canonical v321_lc_portfolio.py deterministic re-run at HEAD)

- LC1: 15 device-published npz ledgers, **152 trades** (n=1..51) — inventory UNCHANGED (Track AA/AB are UNBOUND n=0, no ledgers exist; nothing new enters the counted universe). FULL device ledgers remain UNAVAILABLE (device dark 48.19h; owner ROTATE/REBUILD pending).
- LC2 correlation: rho all 0.0 (zero 20-overlap-day coverage — carried).
- LC3 clusters: **6** = 5 singleton track clusters + **1 shadow singleton** (see disclosure below).
- LC4 weights: DESCRIPTIVE-ONLY (R53 build-only): Kelly refuses all pools (no positive-mu daily-R pool, HB4 precedent); inverse-vol + max-Sharpe fall back equal-weight on degenerate covariance (cond > 1e10) — disclosed verbatim, carried.
- LC5 10k MC (seed 20261220): **p_ruin 0.9212 at heat cap 0.03**; ladder {0.03: 0.9212, 0.015: 0.8709, 0.0075: 0.8873}; heat_acceptable None.
- **LC6 HONEST REFUSE STANDS** (frozen rule p_ruin < 0.01 at heat >= floor NOT met at any ladder rung; unlock conditions carried verbatim: FULL device ledgers + 20-overlap-day accrual + pass-set>0 universe).
- **INPUT DELTA DISCLOSED VERBATIM**: 3L IE re-run (09:47Z today) reported p_ruin 0.9096 with NO root-level shadow journal (soaks lived in validation subdirs). This cycle's MA3 SANDBOX soak created `data/forward/shadow/shadow_journal.jsonl` at ROOT — the v45 correlation loader DESIGNED to consume it as an "uncounted namespace, sizing-only input" (line-level: `shadow journal (uncounted namespace, sizing-only input)`), so the daily-R universe now includes the shadow track (currently SANDBOX MOCK fills, sum_r -4.93, negative expectancy by design). p_ruin moved 0.9096 -> 0.9212; v45 1000-rep reference 0.802 -> 0.888. The REFUSE verdict is INSENSITIVE to this delta (both far above 0.01). The MOCK label is carried in the journal records; the device soak post-rebuild will write REAL demo-quote records to the same designed path. Script honest_note made dynamic (cluster count + trade count instead of stale hardcodes).
- A pass here WOULD be fabrication — the gate correctly rejects sizing on 152 thin trades with zero correlation coverage.

## MF RISK (canonical v33_risk_ib2.py re-run — artifact byte-identical to committed except utc)

- Re-run verified **identical to the committed artifact (utc-only diff asserted programmatically)**: universe exp_R -0.0334 (NET-NEGATIVE, interpretation guard carried), VaR99 4.0349R, CVaR99 6.7551R, S_corr_break worst-31-day block DD 818.61% (theoretical bound; single-pos 695.00%), S_black_swan pooled -863.79 -> -1727.58 / single-pos -1.6298 -> -3.2596, 15 forward ledgers, VaR95/CVaR95 + Sharpe/Sortino/Calmar IE4-verbatim + S_tail_k/S_drop_best carried.
- MF2/MF3/MF4 stress families (black-swan / regime-shift / correlation-break) are all IN the canonical artifact (frozen semantics — carried, not re-derived).
- MF5 risk budget: IF5 allocation (v46_if5_risk_budget.json) carried verbatim — 15 ledgers => 7 usable (>=5 obs), 8 thin (<=4) honestly excluded; equal-risk/inverse-vol/risk-parity-approx DESCRIPTIVE-ONLY under heat cap 0.03; live allocation REFUSED (ruin gate), R53 build-only.
- CAGR-clamp overflow warning re-observed (disclosed case: negative equity tail power) — pre-existing, disclosed in 3M IB2; not a regression.

## Honesty

- counters EXACT 8,125,655 fwd_demo=0 never_summed untouched; no orders; no gate re-shop (R10); refuse carried verbatim with unlock conditions.

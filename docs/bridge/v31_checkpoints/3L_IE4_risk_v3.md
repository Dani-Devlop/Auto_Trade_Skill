# PHASE 3L (v31) — 3L_IE4 ADVANCED RISK v3 (prereg 956daef BEFORE run, R13)

Generated: 2026-12-19 (UTC). Owner word DEEP RESEARCH (risk leg). DESCRIPTIVE-ONLY — no gates,
no BH-FDR, no candidates, no enqueue (same discipline as 3K IA3). Deliverable:
data/battery/v313l_ie4_risk.json via scripts/v313l_risk_ie4.py.

## WHAT WAS CARRIED vs NEW (no double counting)
- CARRIED VERBATIM (not re-run): 3K IA3 VaR95/99 + CVaR95/99 point + moving-block bootstrap CIs
  for the 530 frozen pools (v313k_ia3_risk_cis.json sha16 a0913dbfe5f9a6fa); S1-S6 stress from
  v36m IB4 / 3J IC4; counted-track metrics.
- NEW (pre-declared): annualized Sharpe/Sortino/Calmar + deterministic stress ladder
  (S_tail_k k∈{1.5,2,3}: net_r<=VaR99 rescored ×k; S_drop_best) for (a) the 530 frozen pools
  (same loader/rows, EXACT universe assert — zero drift, 590,267 rows) and (b) ALL 15 forward
  per-trade ledgers data/forward/trades/*.npz (manifest crc32 57583c0b; CI only n>=10).

## RESULTS — HISTORICAL 530 POOLS (2024-25 frozen)
- ann_sharpe n=530: 236/530 positive (45%), median -0.229 (mean strategy at trade-time
  annualization is NOT edge-positive — consistent with honest zero; no selection implied).
- ann_sortino median -1.073; calmar 213/530 positive, median -0.0022.
- Ruin check: 0/530 pools ruin the 1% equity curve (equity min > 0 everywhere) — consistent with
  the committed RISK 0.01 sizing.
- Stress ladder (deterministic): median expectancy degrades 3K-IA3-baseline -> -0.0932R at
  tail×3.0; drop-best median -0.0503R — the frozen pool family has NO robust positive core under
  pre-declared shocks (supports n>=30 gates + SPRT forward discipline; nothing promoted).

## RESULTS — FORWARD PER-TRADE LEDGERS (paper V8 research mode; fwd_demo=0 invariant untouched)
| Ledger | n | attr | var99 (R) | stress tail×3 exp_R |
|---|---|---|---|---|
| V10-017853 (A, counted) | 11 | counted | -7.9381 | -3.4197 (maxDD 40.8% at 1%) |
| V10-024378 (E, counted) | 5 | counted | -0.8181 | SMALL-N |
| TRACKF-003 (F, counted) | 2 | counted | -1.9778 | SMALL-N |
| TRACKF-005 (F, counted) | 2 | counted | -0.8244 | SMALL-N |
| TRACKH34-001 (counted) | 2 | counted | -3.5123 | SMALL-N |
| TRACKK-001 (counted) | 1 | counted | +4.8801 | n/a (n=1) |
| research C cells (9 files) | 1-51 | research | — | — |
- n>=10 ledgers got block-bootstrap CI (sharpe/sortino per-trade); n<10 point + small_n_flag
  (noise-dominated, completeness only — pre-declared).
- A-017853 stress ladder REINFORCES the pre-staged auto-REJECT (v39.1 DD-breach): tail×3 maxDD
  40.8% >> 15% kill-switch line at the 1% sizing. Reportable; verdict itself fires ONLY on the
  live n>=30 checkpoint (R50 — monitor does not apply).

## IN-CYCLE INTERPRETATION GUARD (disclosed verbatim, values NOT altered)
The pre-declared annualization uses realized trade-time span. Forward ledgers span 0.5-6 days, so
their ann_sharpe/ann_sortino/calmar (e.g. -893.5, +1.97e9) are span-extrapolations and MUST NOT
be quoted as track-quality evidence; the risk reference for counted tracks remains per-trade
Sharpe/Sortino + VaR/CVaR (3K IA3 carried) + the stress ladder here. Historical pools (2024-25
spans) are the only ann_* values fit for cross-pool comparison. No post-hoc metric edits were
made; guard recorded here first, disclosed in TG, applied in dashboard copy.

## HONESTY
Counters EXACT 8,125,655 / fwd_demo=0 / never_summed untouched; no orders (R1); descriptive-only;
R54 no inflation; prereg committed 956daef BEFORE run (R13).

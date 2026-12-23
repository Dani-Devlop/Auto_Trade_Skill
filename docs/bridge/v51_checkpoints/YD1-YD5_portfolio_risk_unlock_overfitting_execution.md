# YD1-YD5 PORTFOLIO/RISK + UNLOCK DIAGNOSE + OVERFITTING + EXECUTION REALISM — v51.1 cycle-1

Owner words: PORTFOLIO/RISK ; UNLOCK DIAGNOSE ; OVERFITTING ; EXECUTION REALISM.
Sandbox-side compute (R101/R143). NO post-hoc rule edits (R112); NO gate
re-shop (R10); frozen rules applied verbatim.

## YD1 LEDGERS + CORR + CLUSTER (incl. confirmatory context) — REFUSE STANDS
- Canonical LC portfolio RE-RUN fresh (2026-12-23T23:48:27Z,
  data/forward/reports/v321_lc_portfolio.json): **29 ledgers / 327 total
  trades / 12 clusters** (input delta vs v50 disclosed verbatim: ledgers 16 ->
  29, trades 139 -> 327 — the device npz provenance store grew with the bound
  confirmatory tracks' ledger files and continued accrual; delta disclosed,
  NOT hidden; REFUSE INSENSITIVE to delta: p_ruin 0.9045 -> 0.9092, both
  >> 0.01).
- Correlation (LC2): rho all 0.0 — ZERO 20-overlap-day coverage (structural
  evidence gap carried verbatim; no fabricated rho).
- Clusters (LC3): 12.
- Weights (LC4): frozen v45 equal-risk at heat cap — DESCRIPTIVE ONLY (R53:
  allocation build-only, live allocation REFUSED).
- HRP/BL/robust/regime/turnover-cost/capacity: carried design legs (WG2
  CVaR-greedy MODEL note; capacity model v48 VE batch) — none unlocks without
  the R112 evidence legs below. UNLOCK legs VERDICT: **REFUSE** (WG4 carried +
  fresh LC6).
- Confirmatory binds INCLUSION: AD/AQ ledger files are in the store (their
  live n=0 contributes no trade rows yet — accrual begins at bind instants
  22:15:06Z / 23:32:26Z; disclosed).

## YD2 RUIN FAT-TAIL 10k MC + ES/CVaR + STRESS + CAPITAL PLAN (locked)
- LC5 ruin bootstrap 10k reps (frozen iid-daily-resample semantics):
  p_ruin at heat cap 0.03 = **0.9092** (>> 0.01 frozen rule) — REFUSE;
  ladder: heat 0.015 -> 0.7021, 0.0075 -> 0.6211 (no acceptable heat per
  frozen rule: heat_acceptable = null).
- ES/CVaR + tails: carried v49 IF re-verified byte-identical (VaR99 4.0349R,
  CVaR99 6.7551R; corr-break block DD 818.61% bound / 695 single;
  black-swan pooled -863.79 -> -1727.58; TUW 0.85%; WG3 fat-tail 10k carried
  p_ruin 0.0000 tier-3 basis — the tier-3 number is the WG MODEL tier, NOT the
  live-ledger LC verdict; both disclosed, never conflated).
- Stress legs carried (WG5): black swan 10 consecutive losses vs HEAT_R 25R;
  regime-shift wins x0.3; corr-break common factor 0.9.
- DD-control (WG6/LC6) + CAPITAL PLAN: docs/capital_risk_plan_v32.md LOCKED
  (carried); tail-hedging design-only; equity-path monitoring live (shadow
  equity 2966.80, dd 1.31% vs kill 15% armed).

## YD3 UNLOCK DIAGNOSE (R155) — WHY REFUSE + EXACT EVIDENCE NEEDED (no post-hoc)
- WHY: p_ruin 0.9092 at cap driven by (a) NET-NEGATIVE pooled universe
  expectancy on the current live ledgers (exp_R -0.0334 carried; research
  ledger C dominates with 116 trades at PF 0.3501 exp_R -1.371 — disclosed
  since v45; the C ledger is RESEARCH-namespace and never gates promotion,
  but it IS the dominant input of the live pooled ruin estimate, which is
  exactly why the estimate refuses), and (b) rho coverage structurally zero
  (no 20-overlap-day window yet), and (c) pass-set=0 universe.
- EXACT EVIDENCE NEEDED to unlock (lc6_verdict.conditions_to_unlock VERBATIM):
  1. FULL device per-trade ledgers (owner ROTATE/REBUILD + sync);
  2. sustained accrual through the 20-overlap-day rule (real correlation
     coverage -> rho > 0 computable);
  3. pass-set > 0 universe (owner CONNECT MT5 word) — structurally empty
     today.
- No rule edits, no re-weighting, no heat lowering: the frozen rule
  (p_ruin < 0.01 at heat >= floor) stands; unlock happens by EVIDENCE, not by
  moving numbers (R112/R10).

## YD4 PBO/DEFLATED/SPA RE-RUN ON CONFIRMATORY BINDS — HONEST FAILS
- AO + AQ defense RE-RUN (deterministic, fresh 2026-12-23T23:46:49Z,
  data/battery/v50_xe1_defense_ao_aq.json): AO wc6 FAIL (PBO 0.0397 PASS leg;
  DSR_med -0.3086; SPA_c 1.0); AQ wc6 FAIL (SPA_c 0.446; DSR nan degenerate
  N=1; PBO NOT-COMPUTABLE disclosed) — IDENTICAL to carried (machinery
  deterministic; no drift).
- **AD (new bind, this cycle)**: full 48-variant AD mining universe replayed
  (replay parity vs committed run: ZERO mismatches, all 48 n identical);
  identical wc machinery => **wc6 FAIL**: PBO 0.1044 (PASS leg < 0.5),
  DSR_med -347.0365 (FAIL — degenerate small-n survivor variance vs universe,
  disclosed verbatim, not fudged), SPA u/c/l 0.0220/1.0000/0.0000 =>
  SPA_consistent_p 1.0 FAIL. Artifact: data/battery/v51_yd4_ad_defense.json.
- DISPOSITION (R145/R151, binds pinned): AD joins the SPA-fail register as
  **SERIES-PENDING forward-only** (XB5 pattern). The BIND STANDS (owner word
  BIND CONFIRMATORY; bind = FORWARD-ACCRUAL-ONLY; counters monotonic; nothing
  unbound). The confirmatory S3 perm_p pass (XB2) remains the hypothesis-level
  evidence; the multiplicity-defense FAIL means NO backtest-only promotion and
  the forward gates (R142) are the ONLY path — exactly the R145 discipline.
  Register artifact: this section + the three defense JSONs.

## YD5 COST CALIBRATION REFRESH + TCA + LATENCY BUDGET
- Fresh device broker snapshot pull: 519 snapshots (was 363; +156 live this
  cycle); canonical XE2 TCA re-run on the full file
  (data/battery/v50_xe2_cost_tca.json):
  - latency: n=458, rtt_p50 50.0ms, **rtt_p99 95.9ms**, rtt_max 192.5ms,
    bound 500ms => WITHIN BUDGET.
  - XAUUSD: n_valid 37/64 (27 invalid disclosed), spread p50 **23.0 pts**,
    p95 80.8 pts, latency p50 51.3ms p99 82.3ms (refresh consistent with the
    +53%-vs-WD6 disclosure carried).
- Shadow re-run context: live shadow engine equity 2966.80 / dd 1.31% /
  halted=False / journal chain verified (quote_poller 300s cadence; WINDOW
  P&L +3.9215 USD disclosed NOT alpha).
- Realized fills: 0 (no REAL orders; pass-set=0) => realized TCA remains
  UNDEFINED (disclosed every cycle, not fudged); model-cost calibration stays
  the WD6/XE2 basis with live spread inputs.

## INVARIANTS
counters fwd=21 res=116 demo=0; 8,125,655 never_summed; pass-set=0; rc=7
LOCKED; no orders; portfolio REFUSE stands (fresh evidence, same verdict).

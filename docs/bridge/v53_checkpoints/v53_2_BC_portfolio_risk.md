# v53.2 BC1-BC5 — PORTFOLIO/RISK/UNLOCK + OVERFITTING + EXECUTION REALISM

## BC1 LEDGERS + CORR + CLUSTER (incl CS)

- Ledgers: 33 trade npz (A/E/F/G/H34/K/AJ/AK/AO + research); CS/AS/AT/AU n=0 → CS adds NO ledger rows yet
  (bound 14:01:14Z today). Counters fwd=22 res=116; never summed with historical 8,125,655.
- 10k-ruin portfolio machinery RE-RUN this cycle in sandbox on the current build (v36m_portfolio_ib3.py,
  artifact data/battery/v36m_ib3_portfolio.json generated 2026-12-24T16:44:00Z): universe 141 series,
  rho pairs + clusters computed, ruin bootstrap n=10,000 (chunked 10x1000, one RNG), CVaR95-optimal,
  quarter-Kelly, risk-parity, mean-variance, equal-risk schemes.
- HRP/BL/robust/regime/turnover-cost/capacity: remain gated on FULL ledgers (carried REFUSE).
- **UNLOCK: REFUSE** (unchanged; blockers verbatim below).

## BC2 RUIN / STRESS / CAPITAL

- Fresh 10k MC re-run completed (above): DEMONSTRATION-ONLY pools; scheme acceptances 11/65;
  investable_clusters=0 — the portfolio rule stays **LOCKED BUILD-ONLY (R53/R58)**: "applies only after
  owner word CONNECT MT5 AND pass-set>0; today pass-set=0, investable universe EMPTY" (verbatim from
  artifact honesty block). Carried LIVE-set reference: v48 10k-path MC p_ruin 0.9092 (16 ledgers/139
  trades basis) — unchanged, still REFUSE. ES/CVaR/TUW/equity-path artifacts carried (worst-day R
  -9.61 / CVaR95 -4.61 / CVaR99 -7.02 on the demo build; LIVE-set tail artifacts unchanged).
- CAPITAL: locked. STRESS + DD-CONTROL: kill-switch 15% armed (inactive; last clear 2026-12-23 owner
  runbook word); tail-hedge recommendations carried; NO sizing without owner words.

## BC3 UNLOCK DIAGNOSE (R155)

Blockers verbatim (unchanged in substance, refreshed with measured rates):
1. pass-set=0 (0 active@30 on LIVE counters; nearest A-017853 dist 8 ≈2026-12-29 but PRESTAGED-REJECT
   executes at that checkpoint; nearest non-rejected K-002 dist 14 ≈2026-12-30);
2. FULL ledgers absent (CS/AS/AT/AU n=0; A prestaged-reject pending; demo trades 0);
3. overlap-days < 20 (concurrent active tracks F/G/K/H34 accrue daily; instrumented from bind; carried
   count unchanged). **UNLOCK: REFUSE.**

## BC4 PBO/deflated/SPA on bound tracks (honest)

- CS: ZG1 BH-FDR survivors (alpha 0.05 across ALL 1024; 41 gate-passers → 18 survivors). SPA/deflated on
  CS: NOT RUN on forward data (n=0) — registered **SERIES-PENDING** per R158 (SPA-fail expected ⇒
  forward-gated at promotion; same treatment as AJ/AK/AO/AQ/AD/AS/AT/AU). No backtest promotion path
  exists or may be constructed (KEEP BAR).
- BE1 round-3 survivors (3, INERT, unbound): same SERIES-PENDING treatment at any future bind.

## BC5 COST CALIBRATION refresh + TCA

- Collector now holds REAL 2026 FX/metals/indices stores (AA1) + live broker spread snapshots (95 rows,
  EA endpoint 15557, SYMBOLINFO digits/point per symbol — e.g. XAUUSD digits 2 point 0.01) + broker cost
  model formula artifact (cost_model_broker.json: rt-only limits, swap/commission NOT in ratio, disclosed
  bands; linear cost algebra; NO engine rerun this cycle — verbatim disclosure).
- Shadow re-run/TCA on the new symbols: ENQUEUED — will run when CS/AS/AT/AU cells accrue entries
  (honest: n=0 → nothing to cost yet). Latency evidence: spread snapshot latency_ms ≈ 46.5 (bridge round
  trip); latency budget unchanged (live checklist doc 04).

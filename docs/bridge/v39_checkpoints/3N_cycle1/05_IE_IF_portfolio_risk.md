# 3N_IE1-IE7 + IF1-IF6 — PORTFOLIO REFUSE CARRIED + RISK RE-VERIFIED (cycle-1)

- Owner words: DEEP PORTFOLIO RESEARCH / DEEP RISK RESEARCH. NO gate re-shop (R10).

## IE — portfolio (canonical v321_lc_portfolio.py re-run)

- Result: **16 ledgers / 139 trades / 7 clusters / p_ruin(10k, seed-fixed) 0.9045
  at heat cap 0.03 — HONEST REFUSE STANDS** (gate requires p_ruin < 0.01; 0.9045
  >> 0.01; verdict bit `refuse_stands: true`).
- rho all 0.0 — ZERO 20-overlap-day coverage across ledgers (structural, carried);
  clusters = singletons + shadow singleton (uncounted sizing-only input per v45
  design, currently SANDBOX-MOCK fills).
- **INPUT DELTA DISCLOSED verbatim**: 3M ran 15 ledgers / 152 trades; 3N re-run
  reads the sandbox-local (git-untracked) device-npz provenance store which now
  contains **16 ledgers / 139 trades — the delta is the addition of
  TRACKG-002-ML-XAGUSD (n=1, thin)**. The trade-count difference (152 -> 139)
  reflects the local store provenance at each sandbox moment (3M ran against the
  then-local store; same loader, same frozen rule). REFUSE INSENSITIVE to the
  delta (0.9212 -> 0.9045, both >> 0.01) — a pass would be fabrication either way.
- Unlock conditions carried verbatim: FULL device per-trade ledgers (owner
  ROTATE/REBUILD + sync) + sustained accrual through the 20-overlap-day rule +
  pass-set > 0 universe (owner CONNECT MT5) — structurally empty today.
- IE4 weights: descriptive-only (R53 build-only; live allocation REFUSED).
- IE5: 10k MC ruin bootstrap re-run (deterministic seed), CVaR-optimal allocation
  refused under the same gate.
- **IE6 portfolio pre-reg: HONEST REFUSE (not pre-registered)** — same as 3L/3M.
- IE7 dynamic rebalancing: design-only logic carried (monthly/threshold
  rebalancing described in v45 artifacts; build-only, R53) — unchanged.

## IF — risk (canonical v33_risk_ib2.py re-run + delta assert)

- Universe metrics **byte-identical to the committed 3M artifact (asserted
  programmatically, except generated_utc)**: exp_R -0.0334 (NET-NEGATIVE guard
  carried), VaR99 4.0349 / CVaR99 6.7551, S_corr_break worst-31-day block DD
  818.61% (bound) / single-pos 695.00%, S_black_swan pooled -863.79 -> -1727.58
  (single-pos -1.6298 -> -3.2596). Sharpe/Sortino/Calmar IE4-verbatim carried.
- Forward section: the ONLY delta is the SAME disclosed TRACKG-002 addition
  (thin n=1 ledger; all 15 pre-existing ledger entries byte-identical).
- IF5 risk-budget allocation carried (7 usable / 8 thin excluded; DESCRIPTIVE-ONLY
  under heat cap 0.03; live allocation REFUSED R53).
- IF6 tail-risk hedging: design-only logic carried (vol-targeting overlay
  description; build-only, R53 — never staged as a track).
- CAGR-clamp overflow warning pre-existing, disclosed, not a regression.

Counters EXACT 8,125,655 fwd_demo=0 never_summed untouched; no orders.

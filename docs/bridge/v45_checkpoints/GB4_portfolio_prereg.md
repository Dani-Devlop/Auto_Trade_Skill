# v45.1 GB4 — PORTFOLIO PRE-REGISTRATION — checkpoint

Owner word (verbatim, message 2026-12-19): "AUTHORIZE PORTFOLIO".
Status: PRE-REGISTERED + COMPUTED-BUILD-ONLY (R53). Nothing applied; pass-set=0.

## Delivered

1. **Prereg** `docs/preregistration/v45_portfolio_prereg.md` — portfolio
   universe (CONFIRMED cells / owner-authorized demo cells / shadow tracks
   ONLY; research and retired excluded; historical replays never an input),
   equal-risk allocation within cluster structure, heat caps (demo 3.0%,
   live 1.0%), correlation clusters at |rho| >= 0.50 on daily-aggregated net-R
   (>= 20 overlapping days required, else rho := 0 disclosed), ruin budget
   (P(portfolio DD >= 15%) < 1% at chosen heat via 1000-sample bootstrap,
   halving path to the 0.5% floor; floor violation = portfolio NOT liveable,
   owner escalation), concentration caps unchanged (3 symbols / 7 entries /
   loss-pause / kill DD 15%).
2. **Computation artifact** `scripts/v45_portfolio_correlation.py` —
   deterministic, recompute-only: loads per-trade ledgers (v39.1 AF4 npz
   format: ts_in col 0, net_r col 7) + the shadow journal EXIT pnl_r, builds
   daily R per track, rho matrix, union-find clusters, weights, ruin
   bootstrap; writes data/forward/portfolio_v45.json with state_root stamped;
   BUILD-ONLY note + rc=7 guards + no-order-code (test-scanned).
3. **Sandbox compute (honest demonstration of the gate working)**: with the
   only-committed 5 thin ledgers (15 npz, n=1-11 trades each; full ledgers are
   device-side), the computed portfolio is **not_liveable=True** — the ruin
   gate correctly REJECTS sizing a portfolio on insufficient evidence
   (p_ruin 0.813 at the 3% heat; halving to the floor still violates). This is
   the prereg doing its job; no weights are claimed.
4. **Tests** `tests/test_v45_portfolio.py` — 11/11 PASS (rho perfect/inverse/
   low-overlap, transitive + no clustering, weight math sums to heat, ruin
   bootstrap pass/fail paths, not_liveable floor path on synthetic extreme
   variance ledger, rc=7 env, no-order-code).

## Honest limitation (disclosed in the prereg itself)

The committed repo holds only 15 per-trade npz ledgers (n=1-11 trades; full
ledgers are device-side per v39.1 AF4). Therefore NO correlation table or
weights are claimed in this prereg — the matrix is computed at activation from
the full ledgers. Nothing inflated (R54).

## Honesty boundaries

- Sizing-only; the forward evidence pipeline's pre-registered rung and counters
  are untouched (R10/R16/never_summed).
- Enables nothing (R53): demo/live activation requires owner words beyond this
  component; promotion requires the FULL B6 bar (R25).
- No orders anywhere (R1).

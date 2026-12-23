# v46 TB/TC/TD/TE/TF — RESEARCH CYCLE RESULTS (all preregs committed BEFORE runs)

## TB MASSIVE MINING (owner: N>=500) — N=989 variant-symbol runs / 113 configs — HONEST ZERO
- Tracks AH (vol-floor 36) / AI (h1-lead 6) / AJ (session 12) / AK (meta-proxy 9) / AL (vol-expand 18) / AM (cross-asset lead 32); FX/metals histdata 2024-2025 + crypto (data/historical, CAPPED at forward_start — no lookahead)
- Gates UNCHANGED from v45.1 GB3: P1 per-symbol (WR>=0.55, PF>=1.5, DD<=15%, n>=50 EVERY symbol) / P2 pooled (n>=200, >=2 sym, >=2 regimes) / P3 OOS purged+embargoed 70/30 / P4 sign-flip permutation + BH-FDR q=0.10 scope=ALL / P5 computability
- Result: P1 pass 0 | P2 pass 1 (AL_bp_p0_l_h1_1.3) | P3 pass 0 | BH survivors 0 | ENQUEUE 0 (R45; v45 GB3 precedent 80/80 -> 0)
- TB4 diversity: 16 clusters, max share 14.2% (no over-concentration); TB5 stability ranking (purged+embargoed OOS/IS PF) committed; near-miss verbatim: AM_pb_p1_l_XAGUSD_XAUUSD_k12 pooled PF 1.378 vs bar 1.5 (gap 0.122)
- TB2: device battery re-run NOT POSSIBLE (351MB bar store local-only — disclosed); engine parity EXACT (v45 V-m15-XAUUSD-long-0.0010 replicated: n=5537 WR=0.533682 PF=1.201959 identical)
- Prereg arithmetic disclosed: said 104/608, implemented 113/989 (gates unchanged)

## TC DEEP REGIME RESEARCH — atlas 13/13 (GMM k=3 + GaussianHMM n=3 both converged)
- TC2: 319 (config,regime) pairs -> 0 eligible; near-misses verbatim (AVAXUSDT high-vol PF 3.06/DD 4.4% fails OOS n 20<30; P1'+P3' pair fails perm 0.501)
- TC3: high-vol (>p90) HALVES transition rate (0.066 vs 0.132 uncond @k1, converges k24); TC4: dwell medians 8/6/1 h1 bars (high-vol transient); TC5: mean abs pair corr RISES in high-vol (r2 0.367-0.387 vs r0 0.355-0.376) — method fix disclosed (majority-presence buckets + pairwise valid-mask)

## TD DEEP MICROSTRUCTURE — 32 variants -> 0 BH-FDR rejects
- STRUCTURAL ASYMMETRY: funding-short carry PF 1.575 (24h) / 1.655 (72h) vs long 0.684-0.841 (receipts clamped, conservative)
- TD1_carry_short_24h: P1 PASS + P3 OOS PASS (n=1845 WR 0.603 PF 1.534 DD 6.95%) — FAILS P4 (perm_p 0.494 vs q=0.10) -> NO enqueue (R45)
- TD2: imbalance half-life ~2-3 m5 bars (lag1 0.165 -> lag6 0.055); 1-bar edge eaten by costs (net PF 0.06-0.11); TD3 Amihud premia fail costs; TD4: regime split honest-fail all 3 regimes; TD5: m5 scope (tick/queue unavailable — disclosed)
- TD1 OOS harness gap FIXED mid-cycle (carry variants lacked row timestamps — disclosed)

## TE DEEP PORTFOLIO — HONEST REFUSE STANDS (TE6)
- TE1: 29 usable ledgers (23 forward TRACK npz via GitHub + 12 book ledgers; V10 registry cells lack stored per-trade series — disclosed)
- TE2 rolling 90d correlation + TE3 hierarchical clusters + TE4 weights (risk-parity / 0.25-Kelly / mean-var cap 20%) + TE5 10k MC stationary block bootstrap (5d blocks) + CVaR-optimal blend committed
- TE6: carried refuse stands — portfolio_v45.json p_ruin 0.802 at heat cap 0.03 (1000-bootstrap); my daily-aggregated harness p_ruin 0.0 = zero-fill dilution, METHOD DIVERGENCE DISCLOSED, weaker method NOT accepted (R10)
- TE7 rebalancing design: threshold bands + regime-conditional overlay (halve exposure in BTC/XAU high-vol regime)

## TF DEEP RISK — stress suite committed
- TF1 per-ledger VaR95/99 + CVaR + Sharpe/Sortino/Calmar (29 ledgers); TF2 black-swan DD 72.2% / TF3 regime-shift 81.6% / TF4 corr-break 99.3% at risk-parity heat; TF5 cluster risk-budget; TF6 tail-hedging design (vol-targeting cap 1x + paper options budget 0.5%/qtr + corr-break guard at 30d mean |corr|>0.8)

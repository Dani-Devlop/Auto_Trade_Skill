# Synthesis: Currency Momentum Strategies (Menkhoff, Sarno, Schmeling & Schrimpf)

Source: committed distillation (chunk 1, pdf p.1-89 = 100% accounting, 81 actionable, 208 entries). Native frame: empirical asset pricing — cross-sectional FX momentum over 1976:01-2010:01; cites are pdf pages (printed = pdf − 3). This is the doctrine's FX-MOMENTUM-EVIDENCE source: parameterized portfolio sorts with return, cost, and limits-to-arbitrage numbers.

## Book thesis (own words)
Currency momentum is real, short-horizon and spot-driven: a monthly sextile sort on 1-month lagged excess returns earns 9.46% p.a. (t 5.31, Sharpe 0.95) gross, decaying to 5.75% by a 12-month holding period and driven almost entirely by spot changes, not interest differentials (p.16-18). It is orthogonal to carry — H-L correlation ≈ 0, and in the 2007-09 crisis momentum made +0.80%/month while carry lost, with none of carry's −0.69 skew (p.24-26). No macro factor, equity factor (FF3+UMD alphas 8.73/8.02/5.16%), or technical-rule control explains it (p.33); returns trace an equity-like under/overreaction hump peaking 8-12 months after formation (p.27-28). But the profit pool has structure: costs absorb ~50% at full quoted spreads (9.46% → 3.92% net, >70%/month turnover), developed-only universes net ≈ 0.79%, and returns concentrate in high-IVOL (8.09% vs 3.97%) and high-country-risk (8.72%) halves — the limits-to-arbitrage that let the anomaly persist (p.30-37).

## Doctrine mapping (S5)
### Momentum (factor design)
- [14-16] rx identity, net-return convention (fwd leg always crossed), MOM(f,h) sextile grid (formula)
- [16-18] Baselines: MOM(1,1) 9.46% [5.31] SR 0.95; (6,1) 8.54% [4.78]; (12,1) 6.16% [3.40] (table)
- [18] h-decay: only h=1 survives full spreads (condition)
- [20-21] Momentum2 strategy-of-strategies: 7.67% [4.31] at L=1 (rule)
- [26] Fama-MacBeth: coefficients 0.16/0.30/0.28, t ≥ 4 (analysis)

### Portfolio (combination)
- [26] FD × momentum double sort: H-L 5.06% vs 5.36% — independent of carry; combo quadrant 10.52% (rule)
- [24] Skew +0.06 vs carry −0.69; crisis window +0.80%/mo vs −0.05% (table)

### Cost
- [30] Full quoted spreads: MOM(1,1) 3.92% net [2.20]; f=3 4.41% (table)
- [31] Effective spreads at 75%/50%: 5.28%/6.64% [2.98/3.76]; turnover >70%/mo; 2.5-7bp corner markup (table)
- [32] Post-Jan-1992 net 7.27% [2.85] — low-spread era keeps momentum exploitable (table)

### Risk / limits to arbitrage
- [35-36] IVOL halves: 8.09% vs 3.97%; CRISK halves: 8.72% vs insignificant (table)
- [19] Universe plateau N ≈ 36; developed-15 net ≈ 0.79% (analysis)
- [43, 11] Pegs distort; ex-EMS lifts cumulative ≈ 40% → ≈ 140% (analysis)
- [39-40] Tradability filters (Chinn-Ito, broker restrictions, ex-NDF 8.10%) keep H-L 6.36-10.52% (table)

### Validation
- [32 + appendix] Subperiod/crisis/rolling robustness; no calendar-seasonality test in the committed slice (audit canary recorded) (analysis)
- [27-28] Under/overreaction hump peaks 8-12 months post-formation (Jegadeesh-Titman framework) (analysis)
- [33] Macro regressions R² ≈ 0; FF3+UMD alphas 8.73/8.02/5.16%; MA-rule controls alphas 6.9-7.8%, max R² 26% (table)

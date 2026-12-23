# VD PORTFOLIO UNLOCK RESEARCH + RISK — v48 cycle-1 (sandbox-side, R101)
Data: 28 counted forward ledgers (trades npz col7=pnl_R verified), 17 with n>=5,
15 UNIQUE series after twin-cell dedup (VERBATIM twins: V10-019282==V10-019283,
V10-019305==V10-019306 — registry copies bound to different tracks, disclosed).
AJ EXCLUDED (bound 15:05:37Z, counted n=0 — R114). Frozen ledgers included and
flagged: TRACKK-001-ML-SHORT-XAUUSD (n=68, RETIRED DD-breach), V10-019296 (n=35,
RETIRED DD-breach).

## VD1 correlation + clusters
- max |rho| (unique series): 0.9761; mean |rho| 0.4547 (272 pairs raw / deduped set).
- Clusters (|rho|>=0.3, single-link): 3 — C0 12 members (metals-legacy cluster),
  C1 {TRACKK-001, V10-022771}, C2 {V10-019311}. Independence remains LOW.

## VD2 weights + ruin MC (MODEL-BOUND, disclosed)
- Ruin model: peak-to-trough DD of cumulative weighted R-units > 25R over 200
  slots; correlated variant = common-factor blend 0.6; differs from v47.1
  UF parameterization (model difference, NOT numerically comparable — disclosed).
- equal: p_ruin corr 0.9972 / iid 0.9926; mean +0.119 R/slot; seq DD 1.65R
- risk_parity: p_ruin 1.0/1.0; mean -0.106 R/slot (concentrates on small-n
  losers: F-001 0.649 weight) — small-n vol-inverse pathology DISCLOSED
- mean_var (shrunk cov): UNSTABLE small-n (disclosed); p_ruin 1.0; mean -0.159
- CVaR-optimal over simplex grid: EQUAL-WEIGHT mix (cvar95 -0.4168 R/slot)

## VD3 UNLOCK LEGS (R112 pre-reg v45.1 GB4; no post-hoc edits)
- leg1 p_ruin<0.01 at heat cap: FAIL (worst measured 1.0)
- leg2 unique ledgers>=8 AND clusters>=4: FAIL (15 unique, 3 clusters)
- leg3 max pairwise rho<0.60: FAIL (0.9761)
- VERDICT: **REFUSE** (carried from v47.1; all three legs still fail)

## VD4 risk science
- Per-ledger VaR95/CVaR95 (R-units) in data/forward/reports/v48_vd_portfolio_risk.json.
- Stresses (deterministic replays): black-swan worst-trade x2 => -12.575R cum
  (6 slots, RP weights); corr-break common-factor => -1.225R; regime-shift
  -20% mean => monotonic worsening (directional disclosure).
- DD-control: cap 15% unchanged (R10); mechanisms: kill-switch v45.1
  (halt-before-compute) + per-cell freeze at DD-breach (3 precedents frozen).
- Tail-hedge: NO tradeable hedge (no REAL orders R1); conceptual note:
  inverse-beta sizing reduces common-factor exposure.
- Honest bottom line: portfolio composition remains UNFUNDED (REFUSE) — the
  counted forward ledgers are machinery-test accretions (R52), not alpha.

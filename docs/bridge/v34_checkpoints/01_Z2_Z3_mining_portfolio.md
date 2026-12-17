# v34.1 Z2+Z3 — Multi-candidate mining + portfolio rule (checkpoint 01)

Artifacts: `data/battery/v34_z2_mining.json`, `data/battery/v34_z3_portfolio.json`,
`data/altdata/taker/` (48 bounded fetches + sha manifest).
Pre-regs (committed BEFORE evaluation, 5571568): trackK/trackL/trackH34/trackI34/trackJ34
v34 docs + z3_portfolio_v34. Total disclosed N=66 trials + portfolio gate.

## Track results (per-track BH alpha .05; gates verbatim from pre-regs)

| track | N | valid | survivors | verdict |
|---|---|---|---|---|
| K (meta-label variants) | 8 | 6 | **K1, K3** | PASS — 2 new candidates |
| L (HTF rule filter) | 16 | 14 | 0 | honest negative (rule lift < 1.2x bars) |
| H34 (klass-regime) | 8 | 8 | **H34-1** | PASS — 1 new candidate |
| I34 (funding extremes + taker) | 10 | 10 | 0 | honest negative (see below) |
| J34 (m15 high-cadence) | 24 | 0 (none reached PF>=1.3 leg) | 0 | honest negative — m15 crypto cost-dominated (PF 0.55-0.91) |

## Survivors (enqueued with own forward_start, UNBOUND until observed)

- **K1 TRACKK-001-ML-SHORT-XAUUSD** (pullback_ma p1 SHORT + meta theta .55): base LOSING
  (PF 0.8275 expR -0.2766 n=1612) -> filtered PF 1.6198 expR +0.7368 n=544 DD 10.55%;
  cost2x 1.5754/+0.6953; shuffle collapse 0.6742/-0.3874; p 5.3e-05; BH rank 3/6.
- **K3 TRACKK-002-ML-XAUUSD** (pullback_ma p0 LONG + meta theta .50): base PF 1.4426 ->
  filt 1.9166 n=1071 DD 9.84%; cost2x 1.8514; shuffle 1.3324 clean; p 0.0; BH rank<=3/6.
- **H34 TRACKH34-001-REGDIV-XAGUSD** (divergence meanrev long, kept ONLY ADX<25): cond
  PF 2.2489 n=75 (vs uncond 1.7724), DD 1.02%; cost2x 1.8711; shuffle clean; p 0.0119; BH 5/8.

Executor patch: `scripts/v14_executor.py` — TRACK_K_MODEL per-cell pinned (SHORT features
mirrored f4/f5 per pre-reg), TRACK_H34_KEEP_REGS rule; own counters namespaces; binds UNBOUND.

## Honest negatives (verbatim)

- **v32-I UNIT BUG DISCOVERED**: ce.funding ts are MILLISECONDS vs series SECONDS — the
  v32-I funding filter compared ms-scale funding ts against s-scale bar ts, so funding_mean
  was always 0 and "fixed 1e-4 constant never binds" was a unit artifact, not economics.
  v32-I verdict stands as recorded (no retroactive edit); I34 re-tested with corrected units.
- **I34a funding extremes**: with correct units the train-p90 threshold (BTC 1e-4, ETH
  1.21e-4) binds in TRAIN (blocks 3502/444/1547 BTC, 3544/434/1910 ETH) but **0 of 52,632
  OOS bars** exceed it (2025-H2 funding regime never reached train-side extremes) -> filter
  cannot act OOS -> honest negative for this span.
- **I34b taker cooldown**: binds (5-12% entries blocked, coverage 100%) but lift tiny
  (BTC 0.4751->0.4849, ETH 0.7029->0.6954) -> fails 1.3x bar -> honest negative.
- **L rule filter**: 9/14 valid BH-rejected p-values but NO trial passed the full bar
  (1.2x lift + PF>=1.5 + n>=100 + cost2x) -> the learned meta-filter (K/G) beats the
  frozen rule; consistent with Z1 (nonlinear combination matters).
- **J34**: all 24 m15 crypto trials PF<1.0 (0.55-0.91) — per-trade costs still dominate;
  squeeze SOL closest 0.9132. High-cadence crypto remains cost-dominated at m5 AND m15.

## Z3 portfolio rule (pre-reg z3_portfolio_v34): **PASS**

- Candidates: G_pooled_XAU (PF 2.2754), G_pooled_XAG (2.2048), K1_short (1.6198),
  K3_long (1.9166), H34 (2.2489) — N=4 declared (G cells pooled as one candidate).
- **rho drop rule fired**: G_XAU|K3 rho 0.911 > 0.9 -> K3 dropped (lower PF 1.9166 <
  2.2754) from PORTFOLIO allocation only (K3 stays enqueued standalone; disclosed).
- Kept 4: agg PF **1.9778** (n=1595), agg DD **10.87%**, corr-adj DSR **0.99999**
  (Bailey-LdP daily approx, SR0 from 4 trial SRs, disclosed), max kept rho **0.147**.
- Ruin ladder (joint day-block bootstrap 20k paths, REAL tails): 0.10% -> P(DD>=15%)
  0.00%/P(eq<=90%) 0.00%; 0.16% -> 0.00%; 0.25% equal-risk 0.01% / inverse-DD 0.00%.
- Equal-risk 1/4 baseline + inverse-DD alternative both pass; chosen default = equal-risk
  at 0.10% rung. **Unlocks NOTHING** (R25/R26): demo/live strictly gated by owner words;
  per-candidate promotion gates (FULL B6 + C3 PBO + R14 n>=300+deflated) UNCHANGED.

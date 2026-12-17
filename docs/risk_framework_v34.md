# v34.1 Z5 — CONCRETE RISK FRAMEWORK (owner-readable; operational once DEMO unlocks via owner words)

Status: BUILD-ONLY (R26). This framework governs sizing ONLY; it unlocks nothing by itself
(R25: CONNECT MT5 / CONNECT LIVE are separate owner words gated by pass-set>0). All numbers
trace to committed artifacts (Z3 portfolio gate, H2 ruin MC, P8 capital plan, D6 stress).

## 1. Per-trade risk (rung ladder) — VERIFIED at portfolio level (Z3)

| rung | per-trade risk | portfolio P(DD>=15%) | portfolio P(eq<=90%) | verdict |
|---|---|---|---|---|
| **0.10% (DEFAULT)** | 0.10% equity | 0.00% | 0.00% | APPROVED for demo rehearsal sizing |
| 0.16% | 0.16% equity | 0.00% | 0.00% | approved (2nd rung) |
| 0.25% | 0.25% equity | 0.01% (equal-risk) / 0.00% (inverse-DD) | 0.00% | approved (top rung) |

- Method: joint day-block bootstrap, 20,000 paths, REAL per-candidate R distributions
  including tails (Z3 artifact `data/battery/v34_z3_portfolio.json`); per-cell H2 MC rows
  confirm the same ladder per candidate once n>=30 (Z7 pack).
- Portfolio allocation: equal-risk (w=1/4 per kept candidate) default; inverse-DD variant
  reported. K3 excluded from PORTFOLIO by the rho drop rule (0.911 vs G_XAU) but may run
  standalone at cell level (disclosed).

## 2. Daily loss limit — 1.0% of starting-day equity (HARD HALT)

- Trigger: daily realized+open loss >= 1.0% -> kill-switch HALT (no new entries) +
  optional flatten (owner choice at CONNECT MT5 time; default = halt only, positions
  managed by stops).
- Verified in rehearsal E6 (kill-switch trigger, mock).

## 3. Weekly loss limit — 3.0% of week-start equity (HARD HALT for the week)

- Rolling UTC-week (Mon 00:00) accounting; breach -> no new entries until next UTC week.
- Rationale: 3x the daily halt; consistent with P8 ruin budget (below).

## 4. Max drawdown — 15% from high-water mark (CAMPAIGN-LEVEL, never relaxed)

- DD <= 15% is the standing effect-size bar (R10/R24; P1 SPRT treats a DD breach at n>=30
  as REJECT). At campaign level: DD > 10% => alert (A1, deployed), DD > 15% => hard stop
  of ALL candidate accrual + owner decision required (Z13 options).

## 5. Ruin budget — < 1% probability of ruin (R17)

- Ruin definition (operational): equity <= 90% of campaign start OR DD >= 15% within the
  rung ladder MC (repo structural balance<=0 definition is unreachable at these rungs and
  is disclosed as such in H2).
- Verified: portfolio 0.00% at 0.10%/0.16%, 0.01% worst-case at 0.25% (Z3); per-cell packs
  re-verified by Z7 automation as cells cross n>=30.

## 6. Kill-switch & ops

- Kill-switch ARMED at all times (R11); one command HALT (block new orders) + FLATTEN
  (close positions); tamper-evident journal (sha chain) verified in rehearsal E5.
- Order gate: rc=7 unless pass_set>0 AND owner word CONNECT MT5 AND ladder stage>=1.
- Spread caps by class (XAU 2.6bps-cap check), stale-quote guard, session guards — all
  rehearsed (v34_z4_demo_rehearsal.py 7/7 PASS, mock; UNTESTED on real demo — labeled).

## 7. Integration with the sizing ladder (P8) and promotion gates

- Sizing ladder stage>=1 only AFTER pass-set>0 + CONNECT MT5; stage progression per P8.
- Promotion per candidate STILL requires FULL B6 (WR>=55/PF>=1.5/DD<=15) + C3 PBO +
  R14 (n>=300 + deflated, B4 PBO 0.705) + H2 ruin pass. This framework adds NO relaxation.

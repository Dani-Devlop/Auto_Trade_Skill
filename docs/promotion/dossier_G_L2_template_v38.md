# PROMOTION DOSSIER TEMPLATE v38 — Tracks G / L2 (closest to confirm)

STATUS: **TEMPLATE — DRAFT, UNTESTED, NOT A PASS.** PASS SET=0. This file pre-builds
the promotion dossier per AD5 so that the moment ANY counted cell crosses n=30
(auto-fire: `scripts/v38_ad8_autofire.py`, deployed on device), the dossier can be
filled from live counters WITHOUT inventing anything. Every forward metric is a
placeholder until the fire-time fill. NO promotion happens without owner words
(R25). Registry table of StrategyAfterPassedBackTest.md is NOT touched (populate
ONLY on promotion).

## 0. Governing rules (unchanged, verbatim references)

- FULL B6 bar cost-inclusive + >=2 symbols + >=2 regimes (StrategyAfterPassedBackTest.md update protocol).
- n>=30 per cell before any per-cell verdict (counters note, E/F/G/K/H34/L2/M/N).
- P1 SPRT prereg `docs/preregistration/p1_sequential_v32.md`: P0 .50 / P1 .55 /
  alpha .025 beta .20 (bounds LN_A +3.4657 / LN_B -1.5844) / Delta_R .10 /
  sigma 3.0 default / min-n 30 / DD-breach=REJECT.
- C3 PBO-aware gate (R14): family PBO 0.705 (B4) applies to G => n>=300 +
  DEFLATED metrics required for any G promotion reading.
- Stress gates (v37 AC4 pre-declared): PF>1.2 AND DD<15% at RISK 1% basis under
  vol-skew slippage 1-5 pips + 5% partial fills + 2%/day 3-bar disconnects.
- Ruin (R17): ruin<1% with REAL tail. Tail disclosure: D1 be1r_t tail p5 -6.32R.
- R15 no exit change; R24 sequential never relaxes bars; R26 build-only.

## 1. Track G dossier skeleton (cells TRACKG-001-ML-XAUUSD, TRACKG-002-ML-XAGUSD)

- Pre-reg: docs/preregistration/trackG_metalabel_v32.md (weights pinned, no on-device fit).
- Bind: 2026-12-17T13:13:52Z (first post-patch cycle observed).
- Historical evidence (engine-exact, v32 gate + v38 AD2/AD4):
  - filtered OOS pooled n=976 WR 63.52% PF 2.2372 expR 1.0941R DD 8.88% (base PF 1.4089).
  - v38 AD2 verdict ROBUST (5/5 pre-declared criteria): terciles 3.083/1.847/2.170;
    6/6 folds PF>=1.0; block-20 PF CI95 [1.64, 3.08]; top-5 share 4.27%;
    theta band 0.50-0.60 PF 1.90-2.68. Attribution: rsi_gap dominant (share .60/.72).
  - Weaknesses verbatim: max 13 consecutive losses; R-trough -10.7R; family PBO .705.
- Forward at dossier fill (PLACEHOLDERS — from v38_autofire_latest.json at fire):
  - TRACKG-001: n=<n> WR=<wr> PF=<pf> expR=<expR> DD%=<dd> | SPRT_WR=<llr/state> SPRT_expR=<llr/state>
  - TRACKG-002: n=<n> WR=<wr> PF=<pf> expR=<expR> DD%=<dd> | SPRT_WR=<llr/state> SPRT_expR=<llr/state>
  - ruin proxy (1% basis): median DD=<->% P(DD>=15%)=<->% | stress injections: <PENDING/RUN>
- R14 rider at fill: n>=300 family-wide? <YES/NO> deflated PSR/DSR: <values>
- Gate checklist at fill: [ ] P1 not REJECT (both legs, both cells) [ ] DD<=15
  [ ] PF>1.2 [ ] ruin<1% [ ] n>=30/cell [ ] R14 n>=300+deflated (G) [ ] stress PASS
  [ ] portfolio rule intact [ ] integrity PASS that day
- Decision: CONFIRM-CANDIDATE flag from auto-fire is REQUIRED but NOT sufficient;
  dossier + owner proposal only.

## 2. Track L2 dossier skeleton (cell TRACKL2-001-HTF-XAUUSD)

- Pre-reg: docs/preregistration/trackL2_htfalign_v35.md (frozen overlay: h1 EMA50
  slope == +1 at entry; base V10-017853 verbatim otherwise).
- Bind: 2026-12-17T21:35:08Z.
- Historical evidence: v35 AB2 gate PASS (n=147 PF 1.9390 DD 3.63% cost2x 1.8674
  shuffle 1.6464 p_t 0.001486 BH-reject); v38 AD2 FIRST attribution: reproduction
  EXACT (187/187, 147/147); verdict PARTIAL — overlay economics VALIDATED (dropped
  n=40: WR 40.0% PF 0.2747 expR -1.0222R) BUT kept expR CI95 [-0.134, 1.940]
  crosses 0 AND folds 4/6 — stability NOT proven at n=147 (verbatim in dossier).
- COT context disclosure: all kept historical L2 trades in COT z [-1, 0).
- Forward at dossier fill (PLACEHOLDERS): TRACKL2-001: n=<n> WR=<wr> PF=<pf>
  expR=<expR> DD%=<dd> | SPRT legs <llr/state> | ruin proxy <values> | stress <PENDING/RUN>
- Gate checklist at fill: [ ] P1 not REJECT [ ] DD<=15 [ ] PF>1.2 [ ] ruin<1%
  [ ] n>=30 [ ] stress PASS [ ] COT-z regime note (if forward span differs)
  [ ] integrity PASS that day
- Decision: same as G — flag required, not sufficient.

## 3. Auto-fire mechanics (deployed)

- `scripts/v38_ad8_autofire.py` (device /root/ats/scripts/) — read-only; writes
  `<root>/v38_autofire_latest.json`; exit 4 iff any counted cell n>=30.
- CONFIRM-CANDIDATE = computable legs only (SPRT not rejected + DD<=15 + PF>1.2 +
  ruin proxy pass). Stress legs PENDING at n=30 (disclosed).
- Status at template creation (2026-12-18T08:54Z): 21 counted cells, 0 at/above
  n=30. Closest: V10-017853 (track_a) n=11 ETA ~9.8d — note its forward PF 0.3298
  DD 28.25%: if DD persists >15% at n>=30, DD-breach REJECT fires (honest).
  TRACKH34-001 ETA ~7.4d; TRACKK-001 ~15.3d; F cells ~13.6d.
- Disclosure: counters carry *_bound_utc for F/G/K/H34/L2/M/N but NOT for track_e
  (E bind 2026-12-16T21:29:11Z lives in the v27/v32 record + p1 BINDS) -> E-cell
  ETA is null in auto-fire output until a future counters patch adds
  track_e_bound_utc (no data impact; disclosed, no retroactive edit).

## 4. Ready-to-paste StrategyAfterPassedBackTest artifacts (FILL ON PROMOTION ONLY)

Registry row (columns per the ledger; fill every cell from forward evidence):

| id | version | run_ids | symbols | TFs | session | direction | entry trigger | exit / SL / TP | layer plan | sizing rule | gates required | source cite | evidence cells | WR | PF | DD% | n | verdict date |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TRACKG-<001/002> | v1 | <fwd trades sha12> | XAUUSD/XAGUSD | m15 | all | long | pullback_ma + pinned meta-label theta 0.55 | be1r_t (UNCHANGE) | <plan> | <rung> | B6+n30+P1+R14 | trackG_metalabel_v32.md | cells_v14 + autofire json | <wr> | <pf> | <dd> | <n> | <date> |
| TRACKL2-001 | v1 | <fwd trades sha12> | XAUUSD | m15+h1 | all | long | V10-017853 + h1 EMA50 slope==+1 | be1r_t (UNCHANGED) | <plan> | <rung> | B6+n30+P1 | trackL2_htfalign_v35.md | cells_v14 + autofire json | <wr> | <pf> | <dd> | <n> | <date> |

Per-strategy block (structure per the ledger template, keep verbatim on promotion):

```
### TRACKG-001 v1   (or TRACKL2-001)
- run_ids: <forward trades sha12 list + cell json sha12>
- symbols/TFs/session/direction: ...
- entry trigger (exact): ...
- invalidation / SL (exact): ...
- TP / exit rules (exact): ...
- layer plan: ...
- sizing rule: ...
- gates required (self >= 8/11, external >= 9/11 + G12): ...
- source cite: docs/preregistration/trackG_metalabel_v32.md (or trackL2_htfalign_v35.md)
- evidence cells: data/forward/cells_v14.jsonl (last-row per cell) + v38_autofire_latest.json
- metrics (cost-incl): WR / PF / DD% / n / quarters / symbols / regimes
- DSR / MinBTL / PBO / shock / AR1: ...
- retirement conditions (pre-registered): ...
```

NEVER paste these into the ledger before: full bar pass + owner words (R25/R10).

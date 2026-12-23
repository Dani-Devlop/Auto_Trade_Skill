# XB CONFIRMATORY PROGRAM + SPA-FAIL REGISTER + FORWARD-VALIDATION PROTOCOL — v50.1 cycle-1

Owner words: CONFIRMATORY PROGRAM ; CONFIRMATORY ENSEMBLE ; FORWARD-VALIDATION
PROTOCOL ; SPA-FAIL=>FORWARD-ONLY carried (R145). Prereg committed+pushed BEFORE
run (R13): ae67bb3, sha16 619015974964c280. Sandbox-side compute (R101). No
counters touched; staging unchanged; AP stays HELD.

## XB1 PRE-REG CONFIRMATORY SET (R141) — theory-driven SINGLE hypotheses
- S1 seasonality: TRACKAQ-001 (UTC 11-15 weekday band, V10-024378) — intraday
  liquidity/turnover session-structure theory; deterministic entry-time filter,
  no learned weights. COMPUTABLE.
- S2 carry: funding/term-structure feeds ABSENT (R45) — DECLARED
  NOT-COMPUTABLE, disclosed; NO test run, NO surrogate.
- S3 regime: TRACKAD-001+TRACKAD-002 pooled (ADX-state transition-timing,
  dwell-gated; deterministic state machine) — single pooled hypothesis declared
  in the prereg. COMPUTABLE.
- S4 microstructure: OBI/taker/depth/term feeds ABSENT (R45, WH4 carried) —
  DECLARED NOT-COMPUTABLE, disclosed.
- ONE test per hypothesis: sign-flip permutation 10k, seed 20261224, two-sided
  alpha 0.025 (WH8 precedent). NO re-shopping (R113).

## XB2 CONFIRMATORY RESULTS (honest, final)
- S1: n=86, mean_R 1.4190, perm_p 0.0000 -> REJECT H0 (edge confirmed at
  alpha 0.025 on OOS rows). Consistent with the WH5 survivor metrics (n=86
  PF 5.80 — filter reproduces exactly).
- S3: n=111 pooled, mean_R 2.6954, perm_p 0.0000 -> REJECT H0.
- S2/S4: NOT-COMPUTABLE disclosed (R45) — honest zeros of the program.
- Artifact: data/battery/v50_xb_confirmatory_runs.json (per-cell S3 metrics
  inside; deterministic seeds; verbatim verdicts).

## XB3 CONFIRMATORY-ONLY ENSEMBLE (R148) — RESEARCH ARTIFACT, AP HELD
- Members = passing confirmatory cells only: TRACKAQ-001 + TRACKAD-001 +
  TRACKAD-002 (rows deduped by (ts,side) — AD-002 base == AQ base, disclosed).
- Ensemble n=180; frozen gates VERBATIM (n>=50 pf>=1.5 pf>=1.2x-base dd<=15
  cost2x pf>=1.5 expR>0 p_t<=0.05): ALL PASS; BH-FDR (1 candidate, alpha 0.05):
  survivor ENS-CONF-v50.1.
- DISPOSITION VERBATIM: RESEARCH ARTIFACT ONLY — Track AP stays HELD (owner
  word HOLD AP); staging/binding requires owner word (lesson-26). R148 rule
  satisfied (members are confirmatory-validated edges; SAME gates + BH-FDR +
  OOS). No new information beyond the members (R118 caveat carried).

## XB4 FORWARD-VALIDATION PROTOCOL (R142) — pre-registered forward-confirm criteria
- A bound track cell is FORWARD-CONFIRMED iff ALL of (mechanically evaluated on
  LIVE counters only, never backtest rows):
  1. n >= 30 forward trades since the cell bind instant (R114 monotonic);
  2. FULL frozen B6 bar on the forward rows: WR>=55%, PF>=1.5, DD<=15%,
     costs included at the calibrated cost model (2x drag variant reported
     alongside), expectancy_R > 0;
  3. BH-FDR across the bound-cell family at the evaluation instant
     (p_t from forward rows, alpha 0.05);
  4. first-confirm dossier generated + PROPOSE to owner (TG + chat) + owner
     brief (R124) — NO autonomous action; demo/live remain gated (pass-set>0 +
     first confirm + rung + trust-dossier v2).
- SPA-fail exploratory cells (AJ/AK/AO/AQ) are SERIES-PENDING: the above is
  the ONLY path to any promotion; backtest-only promotion stays REFUSED (R145).
- Decay-retirement rider (XF3 carried): 2x30-trade decay prereg armed; live
  cross only (R50).

## XB5 SPA-FAIL REGISTER (R145) — no resurrection without new prereg
- AJ (v47.1 UG1 J-series, 9 cells): WC6 SPA-consistent FAIL (v49.1 WC)
  => SERIES-PENDING forward-only.
- AK (v48 VE1 K-series, 29 cells): WC6 SPA-consistent FAIL (v49.1 WC)
  => SERIES-PENDING forward-only.
- AO (v49.1 WH2 O-series, 19 cells): XE1 re-run wc6 FAIL (PBO 0.0397 PASS leg
  but SPA_consistent_p 1.0 FAIL + DSR median edge -0.3086 FAIL)
  => SERIES-PENDING forward-only. Bind AO was owner-authorized BEFORE the
  re-run (XA0 22:11:25Z); the bind activates FORWARD ACCRUAL ONLY — the FAIL
  changes nothing about promotion refusal (R25/R145).
- AQ (v49.1 WH5 seasonality, 1 cell): XE1 re-run wc6 FAIL (SPA_consistent_p
  0.446 FAIL; DSR median edge nan disclosed — single-cell DSR degenerate;
  PBO NOT-COMPUTABLE N=1 disclosed) => SERIES-PENDING forward-only. Bind AQ
  owner-authorized BEFORE the re-run (XA1 22:15:06Z) — same disposition.
- KJ (WE3-KJ-POISON-PASS): FIXED this cycle (XD1) — poison-pass gap closed
  fail-closed with clean-data parity preserved; register entry updated with
  the fix record (data/forward/reports/v49_we_redteam_findings.json).
- Register artifact: this section + data/battery/v50_xe1_defense_ao_aq.json +
  data/battery/v49_wc_overfitting_defense.json (carried). Resurrection of any
  registered failure requires a NEW prereg commit BEFORE any re-run (R140).

## XB6 CONFIRMATORY EDGE DOSSIER (per passer)
- S1 TRACKAQ-001: theory (session-structure seasonality), prereg sha16
  619015974964c280 commit ae67bb3 BEFORE run, perm_p 0.0000 (10k, seed
  20261224), OOS rows n=86 (v49.1 WH5 mining OOS basis), forward plan: bound
  cell accruing since 2026-12-23T22:15:06Z; verdict authority = forward B6 at
  n>=30 (XB4). Exploratory-grade multiplicity context carried: 98 tested,
  1 survivor (R113).
- S3 TRACKAD-001/002 pooled: theory (ADX-transition dwell-gated regime
  entries), same prereg discipline, perm_p 0.0000, OOS n=111 pooled; forward
  plan: AD cells UNBOUND (staging requires owner word — NOT requested this
  cycle; S3 confirmatory status alone does not bind, lesson-26).

# TRACK C LOG — RESEARCH-ONLY UNIVERSE (never enters pass-set)

> **DOCUMENT STATUS (2026-12-12): RENDERED FROM COMMITTED ARTIFACTS.**
> data/preregistration/prereg_v13.json (track_c.log_file, commit b96eca3)
> references this file; the prior session ended before committing it. The
> metrics below are copied from the committed 2H.F batch-1 report
> data/battery/v13_replay_paper_report.json (commit b02bb3a). No new run was
> performed and no number is newly computed.

## Contract (fixed at pre-registration, AD-017)

- Track C is **research-only**: `never_enters_pass_set = true`
  (data/preregistration/prereg_v13.json; enforced by
  tests/test_preregistration.py::test_track_c_never_enters_pass_set).
- Track C results can NEVER vote in G9, enter StrategyAfterPassedBackTest.md,
  or reach any execution path — live or demo. Only owner words can move a
  family into Track B (PROMOTE RELAXED after the Track B forward bar), and
  only from owner-named candidates.
- All metrics below are **REPLAY-PAPER** on published histdata 2024–2025
  (selection-overlap DISCLOSED in the batch-1 report): they are historical
  evidence, never forward confirmations; `forward_demo_trades = 0` throughout.

## Universe (selection rule committed at pre-registration)

Top-5 proposal families by PF among n>=200 from the v11 2F owner-menu table
(docs/reports/phase2f_sizing.md), in the committed order:

1. squeeze_break__p1__mm__long
2. vol_breakout_lowvol__p0__R3__long
3. sr_test_hold__p1__be1r_t__long
4. profile_extreme_fade__p1__be1r_t__long
5. round_number_fade__p0__be1r_t__long

## Research metrics (2H.F batch 1, REPLAY-PAPER, rung 0.10% on $3,000)

| family | n | WR | PF | exp_R | DD% @ rung (exact walk) | syms | regimes | final equity $3k |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| squeeze_break__p1__mm__long | 1,626 | 0.3487 | 0.9904 | -0.0069 | 13.59 | 3 | 3 | 2,960.71 |
| vol_breakout_lowvol__p0__R3__long | 466 | 0.5000 | 2.4858 | 0.7513 | 3.36 | 2 | 3 | 4,253.73 |
| sr_test_hold__p1__be1r_t__long | 5,015 | 0.5292 | 1.1188 | 0.2052 | 35.89 | 3 | 3 | 7,806.82 |
| profile_extreme_fade__p1__be1r_t__long | 586 | 0.5717 | 1.7278 | 0.3948 | 2.06 | 2 | 3 | 3,776.42 |
| round_number_fade__p0__be1r_t__long | 9,443 | 0.5306 | 1.2338 | 0.2731 | 44.48 | 2 | 3 | 37,124.20 |

Every value above is read directly from data/battery/v13_replay_paper_report.json
under `track_c.*`. No bar claims are made from this
table: every family above fails at least one leg of the FULL B6 bar (e.g.
squeeze_break PF<1, sr_test_hold DD 35.89%>15, round_number_fade DD
44.48%>15, profile_extreme_fade pools only 2 symbols), which is exactly why
the v11 owner menu proposed them only as high-R research/owner-decision
candidates — and why Track C exists as a research-only lane.

## Batch totals (committed)

- Track C replay-paper trades are included in the 18,626 total reported by
  data/battery/v13_replay_paper_report.json; Track A pre-registered pool = 1,361
  trades reproducing the v11 artifact exactly (semantics_match=true).
- `forward_demo_trades = 0` — never touched by this log.

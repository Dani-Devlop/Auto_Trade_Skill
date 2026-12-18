# v39.1 Checkpoint 06 — AE6 PROMOTION PIPELINE DRY-RUN (MOCK end-to-end, rc=7 wiring proof)

Generated: 2026-12-18. Script `/root/v39_ae6_promotion_dryrun.py` (repo copy
`scripts/v39_ae6_promotion_dryrun.py`); artifacts: mock root `/tmp/v39_dryrun_root` (kept for
audit), `/root/forward_state/data/forward/reports/v39_ae6_promotion_dryrun.json`.
EVERYTHING SYNTHETIC (MOCK). PASS SET=0. No orders. No real promotion.

## MOCK cell (absurd-by-design, disclosed)

TRACKMOCK-001-DRYRUN: n=100 synthetic trades (75 wins +4.6R / 25 losses -0.8R, seed 20261218),
WR 0.75, PF 17.25, meanR +3.25R, DD 1.59%. Chosen so every computable leg exercises its CONFIRM
branch — the point is wiring, not realism.

## End-to-end results

| Step | Result |
| --- | --- |
| 1. MOCK root + cell | built on isolated /tmp root (real state untouched) |
| 2. auto-fire (v38_ad8_autofire.py --root MOCK) | **rc=4 fire condition met**; bundle: sprt_wr LLR 4.514 CONFIRM, sprt_expR LLR 3.556 CONFIRM, DD gate 1.59<=15 PASS, PF gate 17.25>1.2 PASS, ruin proxy median DD 1.594% / P(DD>=15%)=0.0% PASS; stress injections PENDING (pre-declared at dossier stage); **confirm_candidate_flag=True** |
| 3. dossier | generated from docs/promotion/dossier_G_L2_template_v38.md skeleton with MOCK header (DO-NOT-MERGE) |
| 4. proposal | MOCK StrategyAfterPassedBackTest row block written (MOCK-DO-NOT-MERGE) |
| 5. CONNECT MT5 gate | forward_execution.py --once on MOCK root with ATS_ALLOW_ORDERS=1 → **rc=7 V8 REFUSAL detected** (PAPER-ONLY guard wiring proven; nothing started, nothing faked) |
| 6. demo rehearsal | portfolio_sim on the MOCK cell at rung 0.01: **35 accepted / 65 rejected by paper constraints** (daily-cap binding observed — the V5 constraints materially bind), kill_switch=false, PF 14.375 on accepted set |

## Wiring verdict

wiring_proven=True (auto-fire artifact + dossier template + rc=7 refusal all detected). The
promotion path is: n>=30 fire → computable bundle → dossier → proposal → **owner word CONNECT
MT5 (absent by design; refuses rc=7)** → demo rehearsal → (still) FULL B6 bar + R14 riders +
R25 no-auto-promotion. No step is wired to bypass the owner gate.

## Honesty

- The MOCK numbers prove PIPELINE WIRING only and grant NOTHING.
- Real cells: ALL HOLD at n<30 (P1 monitor); no real cell reached n>=30 this cycle (checkpoint 07).
- The rc=7 rehearsal ran on the MOCK root in an isolated process; the live pipeline was untouched
  (executor_rc stayed 0 across the rehearsal window).

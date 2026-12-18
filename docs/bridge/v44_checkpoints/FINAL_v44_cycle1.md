# v44 CYCLE-1 FINAL (STOP; await owner words)

## Mission compliance (FA0-FA8, all delivered)

| item | deliverable | state |
| --- | --- | --- |
| FA0 | `FA0_t2_apply_ssh_rootcause.md` + `scripts/v44_fa0_ssh_hardening.sh` + `scripts/v44_fa0_verify.py` (device-side, SSH-independent verify loop) | STAGED — runs at owner boot_restore / rebuild; SSH sandbox-blocked (bounded probes only, evidence verbatim) |
| FA1 | `deploy/Dockerfile` + `deploy/supervisord.conf` + `deploy/firstboot.sh` + `deploy/REBUILD_RUNBOOK_v44.md` + addendum §4 (switch EXECUTED) | ACTIVE package committed; Railway source switch = owner 6-step runbook; rollback < 10 min; OFFLINE soak still required before cutover |
| FA2 | `FA2_accrual_max.md` | posture delivered; no invented device numbers (mirror 2026-12-18T10:37Z is the freshest data) |
| FA3 | `scripts/v44_gate_actions.py` ACTION A_REJECT + executor retirement patch + `FA3_a_reject_staged.md` + 12 tests | PRE-STAGED, R50-proven (live rehearsal = honest no-op); fires only at live n>=30 DD-breach (~2026-12-29 window) |
| FA4 | ACTION H34_CONFIRM + `FA4_h34_confirm_dossier_prebuilt.md` + `FA4_h34_confirm_staged.md` | PRE-STAGED, PROPOSAL-only (R25); prefix-match bug caught in rehearsal, fixed + tested; fires only at live full-bundle pass (~2026-12-30 window) |
| FA5 | `FA5_sequential_autofire_daily.md` + refreshed `data/forward/v38_autofire_latest.json` + dashboard | 23 counted / 0 at n>=30 / honest zero; A ~12-29, H34 ~12-30, F ~01-06, K ~01-12 |
| FA6 | `FA6_demo_decision_brief.md` | owner brief; T1-T7 snapshot honest; switch LOCKED rc=7 |
| FA7 | `FA7_integrity_dashboard.md` | pytest 335/0 (323+12 new); paths 7/7; merge 16/17 (device-fetch skip disclosed); secret scan clean (real-credential patterns 0); hist 8,125,655 EXACT; never_summed flag verbatim |
| FA8 | `FA8_decision_support.md` | day-30 = 2027-01-11T16:53:54Z ladder; A/G forks; no decision beyond ruin default |

## Hard-rule ledger (nothing crossed)

R1 no orders (pass-set=0 everywhere; rc=7 invariant intact) | R10 no bar
lowering (bars imported, never redefined — tested) | R11 demo before live |
R13 prereg committed before evaluation | R16 ops owner-word-gated | R25 no
auto-promotion (PROPOSAL-only engine) | R44 delivery artifacts committed | R45
gate-passing+computable only | R46 accrual-max posture | R47 G stays RESEARCH
| R48 collector-extension carries | R49 demo-activation BUILD-ONLY | R50
pre-staged actions pre-declared + fire only on live crossing (both engines
rehearsed live to honest no-op) | historical 8,125,655 never summed with
forward.

## STOP

Cycle-1 complete. Awaiting owner words (any of): CONNECT MT5 / AUTONOMOUS
DEMO / CONNECT LIVE / AUTONOMOUS LIVE / PROMOTE RELAXED / RELAX WR40 / RELAX
RR15 / KEEP BAR / ACCEPT_HONEST_ZERO / STOP CAMPAIGN / ROTATE NOW / RAISE
FORWARD N / RETIRE F / RETIRE A / REBUILD NOW (Railway deploy step) /
TINY-SIZE-ACK / AUTHORIZE NEW HYPOTHESIS.

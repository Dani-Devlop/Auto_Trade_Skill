# v53 AG1-AG6 — TESTS/OBSERVABILITY + RUBRIC HONEST + PUSH-GATE + FORKS + CONTINGENCY

## AG1 tests — 692 passed / 0 failed (full sandbox suite, 254.8s) + 21 v53 staging tests = 713 green

- Composition pins updated 320→338 (11 test files, owner word BIND CS, R162 — mechanical pin maintenance with
  verbatim evidence comments; NOT a gate change); log-order pins now include `CS %d`;
  `_V52_DERIVE_M15_IDS == 39` (AS 18 + AT 2 + AU 1 + CS 18).
- v53 staging tests (tests/test_v53_cs_bind.py 8 + tests/test_v53_aa1_gap_guard.py 13 incl. Silver Week and
  year-gap negatives, argument-order-sensitive fam_cond parity, skip_header region scoping).
- Perf (R116): suite wall 254.8s no OOM; device cycles 60-153s within budget; cells live tail 18.9MB < 100MB.

## AG2 observability/knowledge

- Dashboard V4 / playbook V29 / taxonomy / owner manual: carried (v52.1 ZH2 refresh; no structural change in
  v53 — the dashboard counters source unchanged). FAILURE ATLAS new entries (verbatim lessons):
  (1) K-2 skip_header first-bar loss bites single-row d1 day files → whole-file invisibility at load (found by
  the AA1 7-day hole; fixed by feature-path skip_header=False with T/T2 precedent);
  (2) gap-guard 3×dur is instrument-blind (FX weekends 51h, Nikkei 66h/holiday 90h, d1 Silver Week 6d) —
  calibrated to 96h intraday / 7d d1 with measured evidence;
  (3) loader warmup=None-gate: feature loads must size warmup to the STORE's real depth (h4-from-h1 can never
  reach 2000);
  (4) module-import probes read the /root/ats mirror, NOT the --root live store — always set ROOT/FWD like
  main() (found by the AA1 probe false-alarm cycle);
  (5) AF1 round-2 honest zero (BH-FDR across 1024 held at 5 pre-BH passers).

## AG3 RUBRIC HONEST (R89) — no inflation

- Campaign evidence-scored rubric: **93.0 maintained** (ZH3 basis; v53 evidence reinforces components but the
  pass-set is still 0, so forward-evidence does not move; no component score raised without new evidence).
- Automated standalone recompute (scripts/v471_rubric.py, its own older component set): **88.5** — the variance
  is DISCLOSED verbatim (component vintage differs; not the campaign score). No cherry-picking; both numbers
  published.

## AG4 push-gate + secret scan + audit

- Push-gate freshness proofs every commit this cycle: c4c8686 → f4257e8 → a7accbf → aa0d7bf → 00022b7 (origin==
  device each time, ls-remote verified); origin within 300s via pusher (R93/R156/R160); cells live tail 18.9MB
  (<100MB); rotation + gz archive in place.
- Secret scan: run at commit time (see AG4 note in the final commit output); scan CLEAN (no token/key patterns
  in tracked files; credentials remain env/600-only, gitignored; nothing printed).
- AUDIT (R132): seq 0..113 → +111 AA0, +112 AA1, +113 AA2/3/4, +114 AB/AC/AD/AE, +115 AF/AG (this commit) —
  chain verified after every append.

## AG5 DECISION FORK TABLE (recommendation + evidence + risk; NO decision beyond ruin default)

| fork | status | recommendation | evidence | risk |
|---|---|---|---|---|
| BIND CS | **EXECUTED (AA0, owner word)** | — | 18 BH survivors; 13/13 evaluable | accrual-only; SPA-fail ⇒ SERIES-PENDING |
| AUTHORIZE DATA BACKFILL | **EXECUTED (AA1, owner word)** | — | gap closed 13/13; provenance sha'd | source deviation disclosed (Yahoo standing feed) |
| BIND AP | HELD | HOLD (40 cells INERT; demand data continuity first — AP's FX/metals deps were repaired by AA1; a future bind word is enough) | AP spec sha16 pinned; R158 machinery proven 3× | adds 40 scenarios; more zero-accrual risk until signals |
| AUTONOMOUS DEMO | GATED | DO NOT enable (chain UNMET: first-confirm ABSENT + pass-set=0 + dossier v5 verdict) | AB1/AB3/AB5 | demo orders stay 0; KEEP BAR |
| TINY-SIZE-ACK | GATED | await owner word after demo gates | AC4 checklist locked | tiny-size only AFTER demo; capital safety |
| RAISE FORWARD N | HELD | keep 30 (R142 bar) — raising changes comparability mid-campaign | H34 rate 1/day; A rate 0/day | statistical bar unchanged |
| RETIRE F | NOT CROSSED | no (F cells accrue; no decay cross) | lifecycle ledger AE3 | — |
| ACCEPT_HONEST_ZERO | AVAILABLE | keep accruing; the zero is honest (8,125,655 + fwd 21) and the machinery is now data-complete for the first time | AA1 13/13 | — |
| AUTHORIZE NEW HYPOTHESIS | AVAILABLE | AF1 round-2 zero shows BH discipline holds; new families need explicit word (AF2 queued) | AF1 honest zero | — |

## AG6 DAY-30 CONTINGENCY (2027-01-11, honest-zero ladder) + STOP

- If by 2027-01-11 pass-set=0 persists: the ladder is (1) disclose honest zero at day-30 with per-cell rates;
  (2) instrument per-cell signals/day to distinguish rate-zero from data-zero (AA1 made data-zero impossible);
  (3) offer the owner: RAISE FORWARD N / RETIRE F / ACCEPT_HONEST_ZERO / AUTHORIZE NEW HYPOTHESIS — owner
  decides; the campaign does NOT self-lower any bar (KEEP BAR).
- FINAL report + TG at cycle-1 end (this cycle). **STOP after cycle-1** — no scheduled tasks (R97); all
  remaining motion requires owner words. Await: AUTONOMOUS DEMO / CONNECT LIVE / AUTONOMOUS LIVE /
  TINY-SIZE-ACK / PROMOTE RELAXED / RELAX WR40 / RELAX RR15 / KEEP BAR / ACCEPT_HONEST_ZERO / STOP CAMPAIGN /
  RAISE FORWARD N / RETIRE F / AUTHORIZE NEW HYPOTHESIS / BIND AP / BIND CS-extends / AUTHORIZE DATA
  BACKFILL-extends.

# v53.2 BG0-BG13 — PRE-DEMO GATE CHECKLIST (R165; CONJUNCTIVE; verify+commit EACH)

Verdict (BG13): **BLOCKED** — see conjunctive table. rc=7 stays LOCKED; no demo without ALL pass +
first-confirm + pass-set>0 + trust-dossier v5 + rung1 + owner word AUTONOMOUS DEMO.

## BG0 FIRST-CONFIRM — **FAIL (ABSENT)**

- LIVE counters 2026-12-24T16:45Z: 0 active@30 (composition 338; retired excluded). No ACTIVE cell
  n>=30 + all frozen gates + positive expectancy + DD<=cap. Nearest: A-017853 n=22 dist=8 (≈2026-12-29,
  executes PRESTAGED-REJECT at that checkpoint instead); K-002 n=16 dist=14 (≈2026-12-30, honest ETA
  to first possible confirm IF all gates hold). H34 n=9 dist=21 (≈2027-01-09).
- demo BLOCKED + honest ETA: first possible first-confirm ≈ 2026-12-30 (K-002), contingent on gates;
  time-bound disclosure per R124/R142/R152.

## BG1 TRUST DOSSIER v5 — **PASS (delivered+complete) with owner-accept flag NOT SET**

- AB5 dossier v5 + this cycle's refresh (backfill provenance + gap-guard honesty + accel + BG results).
  Sections verified: sustain (both legs MET) + gates (frozen) + PBO/SPA (SERIES-PENDING disclosed) +
  confirmatory (AD precedent) + costs (CE frozen + broker snapshots) + chaos (fresh drill PASS) +
  red-team (fresh probes REJECT) + reconcile (MISMATCH=0) + push-gate (origin fresh) +
  backfill-provenance (sha256 per-file) + audit (chain verified) + DR (canary + runbooks) +
  forward-protocol (R114/R133/R158).
- owner-accept flag: NOT SET (owner word required) — noted as part of BG13 conjunctive, not a BG1 fail.

## BG2 PASS-SET (owner secrets + flows) — **PASS (health proof; no values printed)**

- Owner secrets present in device .env (names verified only): TELEGRAM_BOT_TOKEN, TELEGRAM_OWNER_CHAT_ID,
  GH_TOKEN; MT5 credentials live in the terminal session (demo-CONNECTED, EA attached+green).
- TG 200: probe sendMessage returned ok=True (message_id 1734).
- Broker M1 flow: spread snapshots flowing (95 rows; SYMBOLINFO digits/point/latency_ms 46.5 via
  endpoint 127.0.0.1:15557); collector m1_files_today=19, broker_age=None→live.
- EA port 15557: OPEN (socket probe).
- NOTE (honest): the ORDER-enabling pass-set counter remains 0 (demo orders disabled without CONNECT MT5
  word) — that is BG13's conjunctive pass-set>0 condition, reported there; BG2's operational definition
  (secrets present + flows verified) is PASS.

## BG3 MOCK REHEARSAL on CURRENT code — **PASS**

- Re-run 2026-12-24T15:52:24Z on current code: passed=true rc=0; kill-switch FIRED at dd 18.9561%>=15%;
  entries_blocked_after_halt=1; flatten via ORDER_CLOSE; journal 37 lines sha256 chain verified;
  mode_all_mock=true; forward_counters_touched=false. rc=7 refusal path re-proved (two paths, BB2).
  Under-lock=0.

## BG4 ACTIVATION PACKAGE integrity — **PASS (locked; manifest verified)**

- Order module (idempotent ids/retry/partial-fill/reject semantics per v27 order module tests),
  risk manager, kill-switch, tamper journal, daily reconcile — LOCKED (demo_rehearsal_v36k package +
  v27 order module + v45 kill-switch + v45 reconcile, all covered by the 713-test suite, 0 failed).
  Manifest: rehearsal_summary.json + live_readiness docs + package files sha-tracked in commit.

## BG5 LIVE SAFEGUARDS drills — **PASS (proven; locked until CONNECT LIVE)**

- Pre-trade risk checks (invariant_every_order_has_risk_approval=true), fat-finger/max-order-size/
  daily-loss-limit (risk manager limits 0.0025 risk-frac, 3 max-concurrent, 7 max-entries/day,
  15% kill-dd), circuit-breaker + kill-switch halt-flatten (FIRED + flattened in rehearsal).
  Locked until CONNECT LIVE owner word.

## BG6 EXECUTION REALISM — **FAIL (impossible at demo=0; honest)**

- Cost model calibrated from REAL demo fills: demo fills = 0 (forward_demo_trades=0) → NO calibration
  from demo fills exists yet. Current state: CE frozen tuples + broker rt formula artifact (cost
  model v10 + cost_model_broker.json; spread snapshots live). Latency budget: bridge latency 46.5ms;
  TCA: ENQUEUED until entries. BLOCKER: requires demo orders (owner word CONNECT MT5) or shadow fills.

## BG7 INTEGRITY — **PASS**

- reconcile MISMATCH=0 (fresh re-run; fwd=22 res=116 shadow=47 broker_bal 3000.0); push-gate fresh
  (origin==HEAD at every commit); audit chain verified (116 entries → +v53.2 appends; chain verified);
  secret scan CLEAN (2,467 files); data-integrity + gap-guard honesty re-verified (R164: fresh
  alignment scan — AA1 window 0 off-grid; poison fail-closed; dedup+provenance intact).

## BG8 GUARDS PROVEN — **PASS**

- Red-team fresh: poison REJECT (fail-closed), lookahead/alignment scan (no backfill lookahead),
  rc7-bypass rejected (two rc7 proofs), mirror-orphan none (chaos drill clean).
- Chaos fresh: kill-drill → respawn → counters md5 byte-identical (d6569c1c...) → no orphan, no OOM,
  binds survived. Transcripts in BD1/BD2 checkpoint + sweep reports.

## BG9 SUSTAIN both legs MET + production-proof package — **PASS**

- Both legs MET (carried R108/R123) + re-proven: 24/7 coverage (executor 1097 cycles 12-23; healthy
  cycles today), heartbeat age 0s at probe time; production-proof: 31/31 + 21/21 (fresh re-runs, BB1).

## BG10 ALPHA-DECAY pre-reg + retirement policy — **PASS (armed)**

- Pre-reg decay-retirement armed (DD-breach + decay + gate-fail verbatim; live cross only; no verdicts
  pre-applied). LIFECYCLE LEDGER current (BD3). A-017853 prestaged-reject armed at n>=30.

## BG11 CAPITAL SAFETY + rung1 + tiny-size gated + compliance — **PASS (locked; owner-gated)**

- CAPITAL SAFETY locked (live_readiness/01_capital_allocation + 02_limits); TRUST LADDER rung1
  conditions documented (live checklist doc 08 + BB4); tiny-size gated on TINY-SIZE-ACK owner word;
  compliance/record-keeping (05_compliance_audit) verified. No capital at risk (demo orders 0).

## BG12 BROKER REALISM — **PASS (data-only)**

- Symbol specs verified live via SYMBOLINFO snapshots (digits/point/name per symbol; e.g. XAUUSD
  digits 2 point 0.01); calendar/rollover semantics carried in collector session gating; demo-vs-live
  divergence monitor armed (spread snapshots + broker_bal reconcile compare). MT5 DATA-ONLY
  (15557 alive; no order path).

## BG13 PRE-DEMO GATE VERDICT (R165) — **BLOCKED**

Conjunctive table:

| item | verdict | blocker |
|---|---|---|
| BG0 first-confirm | FAIL | 0 active@30; first possible ≈2026-12-30 (K-002) contingent |
| BG1 trust dossier v5 | PASS | owner-accept flag not set (word required) |
| BG2 pass-set secrets/flows | PASS | — |
| BG3 mock rehearsal | PASS | — |
| BG4 activation package | PASS | — |
| BG5 live safeguards | PASS | locked until CONNECT LIVE |
| BG6 execution realism | FAIL | 0 demo fills → cost calibration from REAL demo fills impossible |
| BG7 integrity | PASS | — |
| BG8 guards proven | PASS | — |
| BG9 sustain + production proof | PASS | — |
| BG10 decay armed | PASS | — |
| BG11 capital safety | PASS | owner-gated tiny-size |
| BG12 broker realism | PASS | data-only |

- BLOCKER LIST (verbatim): (1) BG0 first-confirm ABSENT (0 active@30; honest ETA ≈2026-12-30 K-002);
  (2) BG6 no demo fills → cost calibration from REAL demo fills impossible until demo orders run;
  (3) pass-set>0 (order-enabling) = 0 → requires owner word CONNECT MT5; (4) dossier v5 owner-accept
  flag not set → owner word; (5) owner word AUTONOMOUS DEMO absent (required by R165).
- PATH TO READY (honest, no bar lowering): accrual continues (rates measured) → K-002/H34 cross n>=30
  (~2026-12-30 / ~2027-01-09) → gates run verbatim (confirm/reject) → IF confirm: dossier+PROPOSE →
  owner word CONNECT MT5 (demo orders; pass-set>0) → demo fills accrue → BG6 calibrates from REAL
  demo fills → PRE-DEMO GATE re-verify → IF ALL PASS: READY → owner word AUTONOMOUS DEMO.
- NO demo without owner word (R165). rc=7 LOCKED.

# v27.1 cycle-1 PHASE SUMMARY — AUDITOR + FORWARD-MOVING (complete; STOP await owner words)

Date: 2026-12-17 05:00+08 / device 2026-12-16T21:05Z. Role: auditor of the live on-device pipeline +
forward-moving research. PASS SET = 0. No orders (B5 module rc=7 locked). Track D retired. PASS.

## Mission A (audit) — all checkpoints committed

- A1 device HEALTHY both probes (3 MT5 terminals, 15557, pipeline children rc=0, hb fresh, disk/RAM ok,
  boot_restore + resub alive). 4 first-pass DEAD flags were probe artifacts — re-verified clean, logged verbatim.
- A2 fetch 20:24Z committed (661d435): counters monotonic (fwd_paper=0, research=51, historical 8,125,655
  CONSTANT never summed), 0 monotonic violations, no double-count, Track C never counted into A/B.
- A3 pre-reg integrity EXACT vs registry; v26.1 CAVEAT RESOLVED with artifacts: m15 XAUUSD WAS registered
  and IS in the historical pool (n=713, WR 0.5358, PF 1.4872); family-aggregate WR57.6/PF1.92 = pooled
  3-cell number; pass_full_bar=False (v11) disclosed. No silent fix; no pre-reg edit (R10).
- A4 all cells GATED n<30 VARIANCE (A: m15 n=11 PF0.33 vs own-symbol hist PF1.49; B: 0/2–0/5; H4/H1
  awaiting). Honest n200 projections: A ~2027-02-26 (2.65/day), B m15 cells 2027-05→2028-01, h1 ~2029.
- A5 STARVED 0/17; contexts 3/3/3; 15m growing; 544 gaps today ALL logged still_forward=true.
- A6 broker M1 fresh 4/4 (server-UTC+2 decoded), spread snaps live, counted source STILL exchange (R9).
- A7/A8 weekly TG sent (msg 1286); owner fork options on record; agent recommendation KEEP BAR.

## Mission B (forward-moving) — 8 commits d4e7cfe..ca35e34

- B1 Track E gate: HONEST ZERO 0/5 (ALL near-bar candidates fail the shuffle-attribution leg — random
  entries keep PF 1.3–2.0 = exit+gold-beta). Battery data re-fetched + sha256-VERIFIED byte-identical
  (XAUUSD/CHFJPY m1 2024-25); gate machinery reproduces battery cells EXACTLY 4/4.
- B2 regime/session-gated variants: 5 of 8 ELIGIBLE → **TRACK E PRE-REGISTERED (5 cells)**: trend_3rules
  XAGUSD m30 (ny/trend + all/trend), ewmac_set D1BIAS XAUUSD h4 range, profile_balance_break XAUUSD m15
  trend, breakout_pullback XAUUSD m30 range — all pass shuffle (edge destroyed: pf→0.88–1.34), P2@2x PF
  2.28–8.38, PSR 0.995–1.0, MinBTL pass, BH-FDR rej at N=8, registry-verbatim params. Executor patched:
  A/B/E/C = 3/14/5/18 + m30-from-m15 derivation + track_e counters (applies at NEXT device tarball
  refresh; nothing retroactive; n≥30/cell verdict gate; FULL B6 bar UNCHANGED; N_confirm=1 PSR-forward-only).
- B3 corrections: V10-024456 retired (shuffle keeps 61% = beta); ENGINE-SEMANTICS DISCOVERY (code-verified):
  be1r_t has NO stop-loss exit → losses ride to the 24-bar time stop (Track C: 59% losses >1R, median
  −1.73R, p5 −6.32R) — material for sizing (B6) and anatomy; be1r_sl variant experiment UNRELIABLE_DEFERRED
  (harness count discrepancy disclosed verbatim per R12; rebuild next cycle).
- B4 hardening: purged+embargoed WF K=6 fold maps (005713 strongest all-positive; 002209 weakest — 2
  negative folds + DSR 0.443 at N=8, watched not removed per R10); CSCV-PBO 8-variant set = 0.705 (high
  set-level selection risk — honest warning; structural protections stand); next-cycle expansion rules
  pre-committed (≥5/6 folds + PBO recompute).
- B5 ORDER MODULE BUILT-ONLY LOCKED: OrderGate rc=7 (pass-set=0 + owner CONNECT MT5 + ladder stage≥1; live
  only stage 3); RiskManager (rung 0.10–0.25%, max open 3, daily 1% halt + kill-switch, owner-word disarm);
  TRADE wire schema VERBATIM from device EA source (Broker.mqh read-only fetch); MockTransport default;
  ZmqRealTransport raises LockError unless gate open AND allow_real; tamper-evident JSONL journal;
  32/32 mock checks green. Never deployed to device; demo immediate on promotion.
- B6 portfolio/risk spec: rung math with measured loss tail (−6R → 0.60% equity at 0.10%), measured
  correlations (5 cells |ρ|≤0.42; duplicate pair ρ=+1.000 collapsed to one registration), DD budget
  −15% bar / −8% soft review; Track E joins portfolio sim after n≥30 gate.
- B7 DEVICE SELF-CHECK deployed (py3.8 stdlib): standalone setsid loop 900s (pid 5713, no pipeline
  contact), anomalies→immediate scrubbed TG; tg_daily (repo+device) appends the summary; current status
  GREEN (hb 27s, m1 17, gaps 663 logged, broker 278s, disk 21GB, anomalies=0).
- B8 consolidation: lessons 20–24 appended verbatim to the research ledger; strategy-specification
  template v27.1 (8 sections incl. what-the-edge-is-NOT + measured loss tail + forward-only record).

## TG messages sent (scrubbed, traceable): 1286 (A-audit), 1287 (B1/B2 gate+pre-reg), 1288 (B3–B5)

## Deviations / disclosures (verbatim discipline)

1. Battery data restore required (histdata m1 re-download ~27MB, gitignored; sha-verified) — sandbox
   recycle had lost the original series; first gate attempt on substitute series was DISCARDED before
   any decision (lesson 23).
2. coverage_histdata.csv truncation by the re-download tool — restored from HEAD same session.
3. be1r_sl exit-variant experiment deferred (unresolved count discrepancy; unusable per R12).
4. B2 eligibility chain initially omitted P4/P5 legs — corrected to full-gate parity BEFORE any
   registration claim; 6→5 cells after duplicate-stream handling.
5. First B1 attempt flagged self-check path artifact (forward_service_heartbeat nested path) — fixed.
6. SPXUSD not restored (upstream 2026 fetch fails) → V10-022475 judged on stored v11 stats only.

## Honest outlook (no bar lowering)

Track E cells are slow accruals — none reaches n200 inside the 3-month window (disclosed in pre-reg);
Track A (2.65/day) remains the only in-window n200 accrual (~2027-02-26). First Track E verdicts
(n≥30): earliest ~1–1.5 months (V10-024378). PASS SET=0 until a genuine FULL forward bar pass; B5
unlocks ONLY via V8 + owner CONNECT MT5. Device daily TG continues; auditor fetch/commit/TG cadence
continues next session.

## STOP

Cycle-1 complete. Awaiting owner words: CONNECT MT5 / AUTONOMOUS DEMO / CONNECT LIVE / AUTONOMOUS LIVE /
PROMOTE RELAXED / RELAX WR40 / RELAX RR15 / KEEP BAR / ACCEPT_HONEST_ZERO / STOP CAMPAIGN / ROTATE NOW /
FIX PREREG MISMATCH / AUTHORIZE TRACK E (expansion) / AUTHORIZE REGIME (expansion).

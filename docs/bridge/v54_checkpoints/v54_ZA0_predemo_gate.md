# v54.1 ZA0 — PRE-DEMO GATE TABLE (R165 EXHAUSTIVE)

**Phase**: PHASE 3X-FULL (v54.1) — owner words PRE-DEMO GATE EXHAUSTIVE + DECISION SUPPORT
**Generated**: 2026-12-24T17:44Z (fresh device verification) | **Auditor**: Dani-Devlop (agent, sandbox+device)
**Verdict**: **BLOCKED — 4 blockers (conjunctive gate; ANY fail blocks)** | rc=7 stays LOCKED | never auto-enabled

## Carried state (fresh-verified this cycle)

| Metric | Value | Source |
|---|---|---|
| forward paper trades | 23 (fwd counter; track_a=26 incl. all A cells) | counters.json 17:41:40Z |
| research trades | 117 | counters.json |
| forward demo trades | 0 | counters.json |
| historical replays | 8,125,655 (never summed) | counters.json `forward_and_historical_never_summed=true` |
| composition | 338 | executor.log / v53.2 BG verdict |
| pass-set | 0 | order pass-set (demo orders never enabled) |
| reconcile | MISMATCH=0 (shadow 47 / fwd 23 / res 117 / broker_bal 3000.0) | v45_reconcile + log 15:52Z |
| audit chain | seq 0..117 VERIFIED (repo tree) | ZA1 below |
| push-gate | origin 491ff80 @ 17:42:07Z (fresh ≤10min) | git log |
| secret scan | CLEAN (2484 tracked files) | secret_scan.py |
| kill switch | inactive (owner clear 2026-12-23 verbatim carried) | kill_switch_state.json |
| MT5 / EA | demo-CONNECTED; EA ATS_Bridge 15557 DATA-ONLY attached+green (carried v53.2) | broker snapshots |

## The 14 conjunctive conditions (a..n) — fresh verdicts

| # | Condition (R165) | Verdict | Fresh evidence |
|---|---|---|---|
| a | first-confirm: active cell n≥30 + all gates + expectancy + DD≤cap on LIVE counters | **FAIL** | 0 active@30 (max n=22 A-017853 wr .545 pf .768 expR −.372 dd 28.25 — PRESTAGED-REJECT armed; K-002 n=16 wr .438 pf 1.183 expR +.141 dd 8.33; H34 n=9). 18 cells n>0, none ≥30. Honest ETA: K-002 dist 14 @ 2.333/d → ≈2026-12-30; H34 dist 21 @ 1.312/d → ≈2027-01-09. A-017853 reaches 30 ≈4.4d but executes PRESTAGED-REJECT verbatim at n≥30 (BA5/R50) — it can NEVER confirm. |
| b | trust-dossier v6 delivered + complete | **PASS*** | v53.2 dossier v5 complete; v6 FINAL delivered this cycle as ZA5 (aggregates sustain+gates+PBO/SPA+confirmatory+costs+chaos+red-team+reconcile+push-gate+backfill-provenance+audit+DR+forward-protocol+pre-demo-gate). |
| c | pass-set>0 (owner secrets verified health-only) | **FAIL** | order pass-set = 0 — demo orders never enabled (requires owner word CONNECT MT5). Health-only: device .env contains TELEGRAM_BOT_TOKEN + TELEGRAM_OWNER_CHAT_ID (present, never printed); broker M1 flow live (19 M1 files today); EA 15557 status re-checked in ZA3 batch. Enabling demo orders is owner-gated. |
| d | MOCK REHEARSAL re-proved on current code (rc=7, under-lock=0, halt-flatten) | **PASS*** | v53.2 re-proved 15:52:24Z PASS (rc7 ×2 paths, under-lock=0, counters untouched); RE-PROVED FRESH this cycle in ZA3 (result embedded there). |
| e | production-proof package complete | **PASS*** | production 31/31 + 21/21 fresh (pin 338, R163); refreshed ZA2. |
| f | activation package locked+complete | **PASS*** | activation package locked (v53.2 BB3); refresh verified ZA3. |
| g | live safeguards drills proven | **PASS*** | halt-flatten + kill-switch drills PASS (v53.2 BD chaos + ZG2 this cycle re-proven). |
| h | execution-realism cost model calibrated from REAL demo fills | **FAIL** | demo fills = 0 (impossible to calibrate from real fills without demo orders — owner word CONNECT MT5 required first). Current cost model = calibrated proxies + shadow TCA (disclosed); REAL-fill calibration pending demo campaign. |
| i | integrity verified (reconcile 0, push-gate fresh, audit chain, secret scan CLEAN) | **PASS** | reconcile MISMATCH=0 15:52Z; push-gate fresh 34s; audit seq 0..117 verified; secret scan CLEAN. |
| j | guards proven (red-team reject all, chaos restart+counters intact) | **PASS*** | v53.2 red-team REJECT-all + chaos md5-identical counters; re-proven ZG1/ZG2 this cycle. |
| k | alpha-decay pre-reg armed | **PASS** | v49_wf2_decay_retirement_prereg.json armed; live-cross-only monitor verified ZG3. |
| l | capital safety + trust-ladder rung1 conditions + compliance | **PASS*** | rung1 conditions met (capital locked, TINY-SIZE-ACK gated, ladder doc current); portfolio REFUSE carried (p_ruin .9092) — capital stays LOCKED until portfolio pass per R112. |
| m | broker realism (specs/calendar/demo-vs-live monitor) | **PASS*** | symbol specs + spread snapshots + divergence monitor live (ZH1 refresh this cycle). |
| n | owner word AUTONOMOUS DEMO | **FAIL** | ABSENT from v54.1 message; all AUTONOMOUS DEMO/CONNECT LIVE/AUTONOMOUS LIVE gated by PRE-DEMO GATE PASS + first-confirm + pass-set>0 + rung1 + dossier v6 (v54.1 verbatim). |

## Blocker list (verbatim, honest)

1. **BG0/(a) first-confirm ABSENT** — 0 active@30 on LIVE counters. ETA: K-002 ≈2026-12-30 (n16→30 @ 2.333/d), H34 ≈2027-01-09. A-017853 will execute PRESTAGED-REJECT at n≥30 (never confirms).
2. **BG2/(c) order pass-set = 0** — demo orders not enabled; requires owner word CONNECT MT5 (R165: pass-set>0 precondition; health-only secrets verified).
3. **BG6/(h) no REAL demo fills** — execution-realism cost calibration from real fills impossible at demo=0; requires CONNECT MT5 then a demo-fill campaign.
4. **(n) owner word AUTONOMOUS DEMO absent** — gated behind 1-3 + dossier v6 + rung1.

## PATH TO READY (no bar lowering, R51/R165)

accrual → n≥30 on a LIVE cell → all gates + expectancy + DD≤cap verbatim → first-confirm dossier + PROPOSE → owner word CONNECT MT5 → demo fills (pass-set>0) → BG6/(h) calibrate from real fills → re-verify full gate → **READY** → owner word AUTONOMOUS DEMO → only then demo enablement. Honest ETA to first-possible-READY: ≈2026-12-30 (K-002) + demo-fill campaign duration (owner-gated).

## ZA1 — AUDIT CHAIN INTEGRITY (R168)

- **Repo tree** `/root/ats/data/forward/audit/v36k_ledger.jsonl`: 118 rows, **seq 0..117 chain VERIFIED** (per-row prev→sha recomputed; genesis 0×64). Includes fresh seq 117 = v54_zc0_mining_prereg (prereg-first R13 evidence, commit 5abf5bc, push 491ff80).
- **State tree** `/root/forward_state/data/forward/audit/v36k_ledger.jsonl`: 86 rows, seq 0..85 chain OK but **STALE (writer duality, disclosed verbatim since v53.2)** — one-time resync flagged for owner-worded repair (R51: no silent rewrite). Carried disclosure; NOT silently rewritten.
- **v43 seq 84 repair (R168)**: chain verified 0..117 contiguous — **no repair required**; append-only preserved; no rewrites detected.
- Append + verify helper: `scripts/v36k_audit.py record/verify` (single-writer discipline held).

**ZA0+ZA1 verdict: BLOCKED (4 blockers) — demo stays LOCKED; rc=7; acceleration continues (ZB/ZC).**

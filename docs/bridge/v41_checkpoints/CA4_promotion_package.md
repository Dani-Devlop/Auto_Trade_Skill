# v41.1 CA4 — PROMOTION-READY PACKAGE: top-2 by power/ETA (checkpoint)

- Owner word: **PROMOTION-READY PACKAGE** (v41.1). Mission: top-2 by power/ETA among (T-members / U / E / H34): dossier (StrategyAfterPassedBackTest row+block + stress + sizing + runbook + retirement) + capital plan + risk limits; commit; locked.
- **Selection (honest, from BA5/R39 power table + CA2/CA3):** Track U EXCLUDED (failed its gate, CA2 honest negative); Track E EXCLUDED (HOPELESS-negative at observed forward effect, expR -0.71R). **Top-2 = TRACKT-001-LLXAU-V10-017853-k24 (ETA ~2027-01-08..18 after bind, ~1.5/d EST) and TRACKH34-001-REGDIV-XAGUSD (n=2 already accrued, ETA ~2027-03-11).**
- Dossiers appended to `StrategyAfterPassedBackTest.md` as a clearly-fenced **PROPOSED (NOT PROMOTED, NOT EXECUTABLE, NO VOTE)** section — the registry table and PASS SET banner are UNTOUCHED; `tests/test_validated.py` re-run after the edit: **5/5 PASS** (loader still reads an empty promoted set; G9 voting still impossible; nothing can execute).

## Capital plan (from pre-registrations; NO new numbers invented)

| item | value | source |
|---|---|---|
| mode | PAPER (research, V8) — demo orders require pass-set>0 AND owner word CONNECT MT5; live requires CONNECT LIVE | prereg_v14.json + V8 guard (rc=7) |
| paper equity basis | 3000 (DEMO_EQUITY constant) | executor |
| risk per trade | 0.01 (1% of equity, trade-selection basis, Amendment A) | prereg_v14 Amendment A |
| sizing walk rung | 0.001 (0.10%) | prereg_v14 track_a.rung_frac |
| ladder ceiling | 0.35x rung = max DD-tolerated rung (BA6 MC: ruin 0.0000 / DD95 19.9% at 0.35x) | v40 BA6 (locked) |
| Kelly | REFUSED for all n<=30 books (BA6: estimation error dominates) — fixed-fraction rung only | v40 BA6 |
| first-demo account | MT5 DEMO (MetaQuotes-Demo), same 0.01 risk basis, micro-size; TINY-SIZE-ACK owner word required before any live sizing discussion | stop-word list |

## Risk limits (unchanged, enforced in code)

| limit | value | enforcement |
|---|---|---|
| max concurrent symbols | 3 | portfolio_sim (executor) |
| max entries per UTC day | 7 | portfolio_sim |
| pause after consecutive losses | 3 | portfolio_sim |
| kill-switch | ARMED (R11) — demo before live; halt path rehearsed (CA5) | executor + order module |
| ruin | <1% with REAL tail (R17) — verified by BA6 correlated-ruin MC 20k paths at 0.35x rung: 0.0000 ruin | v40 BA6 |
| tail dependence | XAU-XAG lambda 0.313 treated as ONE risk unit (no doubled metals exposure) | v40 BA6 (locked) |
| per-trade ledgers | required for EVERY counted cell (R36) | executor metrics_and_save |

## Runbook (bind → verdict → promotion review; identical shape for both dossiers)

1. **Bind** (device): boot_restore refreshes /root/ats → first post-patch cycle logs `... T 5 ... t_bound=UNBOUND` → agent commits the bind ts (two-deploy bind); T-001 starts accruing.
2. **Accrue**: per-trade ledgers persist (R36); counters monotonic; weekly + per-1k TG audits.
3. **Verdict at n>=30/cell** (mechanical, no judgment): P1 SPRT (bounds +3.466/−1.585, min-n 30) + DD-breach auto-REJECT + FULL B6 bar (WR>=55%, PF>=1.5, DD<=15%, costs incl) + C3 PBO-aware + R14 rider.
4. **CONFIRM path** → CA9 auto-fire generates the dossier refresh + PROPOSE to owner (never auto-promote). **REJECT path** → dossier retired verbatim without entering the registry table.
5. **Promotion review (owner words only)**: full B6 bar incl. >=200 occurrences AND >=2 symbols AND >=2 regimes (BOOK-level: T cells pooled after per-cell verdicts — a single cell mathematically cannot satisfy >=200 occ in this horizon) → row+block moved into the registry table by owner instruction → tests re-run → only then CONNECT MT5 class words become meaningful.

## Stress summary (both dossiers; traceable)

- Costs: non-binding — all negative cells stay negative 1x→8x and positive cells stay positive (BA7 frontier = expectancy).
- Shuffle-attribution: PASS at enqueue for both (random same-count subset PF < filtered PF, seed 1234).
- Multiple testing: both survived BH-FDR within their declared families (T: 108 trials; H34: 8 trials) — deflation-aware selection (R14 rider attached: PBO>0.5 ⇒ n>=300+deflated).
- Known weakness disclosed: T-001 evidence is OOS n=142 historical rows; the forward window is a different regime mix; the ~1.5/d cadence is an ESTIMATE until measured post-bind.

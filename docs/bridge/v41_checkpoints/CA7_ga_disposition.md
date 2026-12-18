# v41.1 CA7 — G/A DISPOSITION (checkpoint; owner words applied, forks presented)

- Owner words: **RECLASSIFY G RESEARCH** (applied, R47) + **KEEP A UNTIL GATE** (applied — default stands). Mission: present the fork; no auto-retire of any counted track (R25).

## G — V10 meta-label ML XAU/XAG (TRACKG-001/002): RECLASSIFIED RESEARCH (NOT COUNTED) — APPLIED

- Executor patch (committed this CA): `TRACK_G_STATUS = "RESEARCH"` with the owner word cited verbatim; counters emit `track_g_status` + an updated `track_g_note` (R47 language); G scenarios STAY in the executor (46 scenarios unchanged — trades and per-trade ledgers keep accruing for research value, R36); G is **excluded from counted verdict accounting** (n>=30 gates, CONFIRM/REJECT paths, CA9 auto-fire, promotion books) by the auto-fire script (CA9) which skips cells whose track status is RESEARCH.
- Evidence recorded (unchanged by this reclass): v40 BA5 — XAG cell verdict ETA 2028-01 at 0.078 kept-trades/d (HOPELESS); XAU cell DATA-STARVED (0 entries post-bind); forward keep-rate 0/3 (binomial p=0.58 — not evidence against, disclosed AE2); historical side remains ROBUST 5/5 (v38 AD2: PF 2.2372 CI95 [1.64, 3.08]).
- What reclass does NOT do: it is not a retirement, not a data deletion, not a bar judgment. Re-classification back to counted requires an explicit owner word.
- Residual owner forks on G: **RETIRE G** (stop accrual + remove cells; requires owner word; NOT executed autonomously) | **RAISE FORWARD N** (more symbols/cadence — would need a new pre-reg) | keep as RESEARCH (current state).

## A — V10-017853 (XAUUSD m15 pullback long): KEPT UNTIL GATE (default stands) — APPLIED

- A keeps accruing under the campaign forward_start; **the pre-declared v39.1 auto-REJECT fires MECHANICALLY at the first n>=30 checkpoint** (DD-breach rule): observed n=11 at the 2026-12-18T10:29:30Z pull, cadence 1.99/d when last trading — verdict due ~2026-12-28 if cadence resumes; a drought simply delays the checkpoint (nothing fabricated).
- Evidence assembled across v40/v41: BA2 atlas — the SAME family/symbol historically loses in the quiet regime (PF 0.7803, n=317) and wins in trend regimes (2.34/3.31); the forward window was quiet-dominated → DD-breach is regime-structural, not execution noise. CA2 — the FIX (ADX-gated Track U) **failed its pre-registered gate** (p_t 0.0522 + shuffle leg), so the regime fix is NOT enqueued; A's negative forward drift (expR -1.96R) stands on its own data.
- Residual owner forks on A: **RETIRE A now** (owner word; removes the cell at next device sync) | **KEEP (default, current)** — auto-REJECT will record the verdict verbatim | **REGIME-GATE A** — requires AUTHORIZE NEW HYPOTHESIS + NEW pre-reg; NOTE the CA2 honest negative means the simple ADX construction is already adjudicated — a NEW construction would have to be genuinely different (e.g., multivariate causal scoring with a verified forward pipeline).

## Track T pruning fork (carried from v40 BA9, unchanged, owner-word-gated)

- The committed queue holds 12 survivors; 5 enqueued (R45). A one-cell-per-BASE prune (AE4 precedent) would keep 3 of the 5: T-007-class (EUR→017853 — BLOCKED-FEATURE, moot), T-004 (XAG→017850-k12 PF 9.75), T-012 (XAU→002209-k24 PF 3.82) — i.e., the prune would drop T-001 (the highest-cadence cell!). **Agent recommendation recorded honestly: DO NOT prune** — the prune criterion (AE4 one-per-family dedup at enqueue) was about mining selection, and T-001's cadence profile makes it the single most valuable counted cell in the book (CA3). The 5-cell enqueue already implements a de-facto dedup by feature-availability. Default: keep 5. Owner word required for any prune.

## Integrity

- Executor patch verified: py_compile clean, 46 scenarios, G cells still selected (accrual continues), suites 52/52 PASS. No forward counter values changed by this patch (G counters keep emitting with the RESEARCH status flag; A counters untouched).
- No auto-retire executed anywhere (R25). All dispositions above are either applied owner words or presented forks awaiting owner words.

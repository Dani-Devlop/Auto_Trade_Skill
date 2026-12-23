# VE RESEARCH EXPANSION — v48 cycle-1 (owner word: RESEARCH EXPANSION)
All runs sandbox-side (R101); no counters touched; no orders; never summed with
historical 8,125,655.

## VE1 MINING N=1024 (prereg BEFORE run, R13) — 29 BH-FDR survivors => Track AK staged INERT
- Prereg: docs/preregistration/v48_mining_prereg_k1.json commit 98da4f5 BEFORE
  run, sha16 23f43a0aa70454d3. K-series (KA..KP) 16 NEW families x 16 registry
  bases x 4 ks = 1024; tag-collision proof 16 vs 192 prior prereg tags (miner
  assert); frozen gates identity asserted (n>=50 / pf>=1.5 / pf>=1.2*base /
  dd<=15 / cost2x pf>=1.5 / cost2x expR>0 / shuffle<filt / p_t<=0.05) + BH-FDR
  alpha 0.05 across ALL 1024 + shuffle seed 1234 + IS 0.75 r[13]==1 + C1/C2.
- RUN: 19.0s; 29 survivors (target >=10 MET), 173 near-miss-one-leg disclosed.
  Family diversity 13 tags; base diversity 7 bases.
- Spec: data/preregistration/trackak_cells_v48.json sha16 b44ee00f9d619f2e,
  mechanical order NO selection, staged INERT UNBOUND — NO executor patch this
  cycle; binding requires owner word (lesson-26; VA0 AJ BIND precedent).

## VE2 REGIME REFINEMENT — RUN VOID: PREREG-SEQUENCING VIOLATION DISCLOSED (honest handling)
- Design: vol_pct_rank tercile states x freshness (fresh/stale) x 16 bases = 96
  cells (state variable NEW: prior regime grids used ATR pctile / ADX pctile).
- SEQUENCING VIOLATION VERBATIM: the prereg file
  docs/preregistration/v48_ve2_regime_prereg.json (sha16 4c8ad60527aced75) was
  WRITTEN to disk before the run but its git COMMIT landed AFTER the run
  completed — the R13 letter (commit-before-run) is VIOLATED for this run.
- HONEST HANDLING (no fabrication, no bar movement): the 4 gate-passers / 4
  BH survivors are marked EXPLORATORY-ONLY, VOID for staging and counting; NO
  Track staged from VE2; the prereg + results are committed WITH this
  disclosure so the record is complete; re-run requires a NEW prereg commit
  BEFORE run (no post-hoc rescue, R112/R113 spirit).

## VE3 MICROSTRUCTURE — HONEST ZERO (scope fact)
- funding / OBI / taker-flow / depth / term-structure feeds are ABSENT from the
  collector stores (Binance m1 OHLCV + Yahoo OHLC only; metals volume ABSENT) —
  historical eval IMPOSSIBLE without fabrication (R45 scope fact).
- Spread-proxy variant (broker BROKER_DEMO spread snapshots): forward-only data
  (Dec 16+ snapshots), NO historical corpus => no gate eval possible => NOT
  staged. Honest zero, no fabrication.

## VE4 ML META-LABEL (R118) — HONEST ZERO (n-gate FAIL by construction)
- Purged 5-fold CV (embargo 2 slots) logistic meta-label on the largest counted
  base ledger V10-022775: n usable=19 < filt_n_min=50 => FAILS n-gate BY
  CONSTRUCTION. CV AUC 0.3333 / acc 0.5625 disclosed verbatim (no cherry-pick).
- NOT staged (R118: ensemble/ML enqueues only on SAME frozen gates + BH-FDR +
  OOS). Honest zero.

## VE5 CONFIRMATORY CARRY (R113) — FAIL TO REJECT (honest)
- Single pre-registered hypothesis (NO re-shopping): XAU h1 Asia-session mean
  return > US-session mean return. Stat -5.988e-05 (n_asia 4136 / n_us 3567);
  permutation p (10k) = 0.9222 vs own alpha 0.025 => FAIL TO REJECT.
- The v47.1 carry asymmetry remains NOT CONFIRMED; no further variants (R113).

## VE6 DIVERSITY/STABILITY
- K1: 13-family / 7-base diversity (29 survivors); J1: 9 survivors (carried).
- Year-split stability requires per-row ts which mining results do not carry —
  recorded as scope limitation (no fabrication). Cluster diversity: 3 clusters
  (carried in VD).

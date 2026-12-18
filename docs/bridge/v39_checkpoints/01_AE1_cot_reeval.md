# v39.1 Checkpoint 01 — AE1 COT-CORRECTED RE-EVAL (R33 mandatory)

Generated: 2026-12-18 (cycle-1, PHASE 3D.1). Owner words in effect: RE-EVAL COT CORRECTED;
KEEP BAR; no bar lowering; no fabrication. PASS SET=0 preserved; no orders.

## Scope declared (every COT-gated hypothesis)

| Hypothesis | Status | COT-dependent | Action |
| --- | --- | --- | --- |
| M7 = Track N base V10-024378 (XAGUSD m30) + CGATE | prereg'd v36, forward-accruing (TRACKN-001-COT-XAGUSD) | YES | Re-evaluated (stale vs fresh legs) |
| O5 = V10-017850 (XAGUSD h4) + CGATE | v38 mining trial, gate_pass=false | YES | Re-evaluated |
| H34 (TRACKH34-001-REGDIV) | prereg'd, accruing | NO (ADX<25 regime overlay; grep of trackH34_regimealloc_v34.md shows no COT/CGATE reference) | Out of scope, evidence logged |
| I34 (funding extremes + taker ratio) | v34 prereg | NO (funding/taker, not COT) | Out of scope, evidence logged |
| Track D grid v25 / prereg_v13 CGATE rows | DISCARDED / RETIRED (B retired v38) | historical only | Not live; disclosed; replay window 2024-25 unaffected by recency extension |

## Panel facts (measured, sha-pinned)

- STALE battery panel `data/universe/cot_history_v10.json` (sha16 cfba9308667c7338): XAG/XAU 105 rows, last 2025-12-30 — this is what v36/v38 local evals read.
- FRESH forward panel `data/forward/cot/cot_merged_v10.json` (sha16 70d7844e8e87331d, device-fetched, XAG source fresh 2026-12-14): XAG 166 rows, XAU 210 rows, last 2026-12-14.
- **Overlap proof (measured, not assumed): shared span 2024-01-02..2025-12-30 = 105 rows, VALUE-IDENTICAL for XAG and XAU (0 mismatches). Fresh adds 50 weekly rows 2026-01-06..2026-12-14.** The v37 fix was a RECENCY extension, not a historical correction.

## Engine-exact re-eval (script `scripts/v39_ae1_cot_reeval.py`, output `data/battery/v39_ae1_cot_reeval.json`)

| Trial | Leg | n | WR | PF | exp_R | DD@rung |
| --- | --- | --- | --- | --- | --- | --- |
| M7/TrackN | prereg reference (v36) | 110 | 0.7182 | 5.3889 | 1.2828 | 1.55 |
| M7/TrackN | STALE re-run | 110 | 0.7182 | 5.3889 | 1.2828 | 1.55 |
| M7/TrackN | FRESH re-run | 110 | 0.7182 | 5.3889 | 1.2828 | 1.55 |
| M7/TrackN | delta fresh-stale | **0** | 0 | **0.0000** | 0 | 0 |
| O5 | prereg reference (v38) | 121 | 0.8099 | 4.999 | 3.3507 | 7.99 |
| O5 | STALE re-run | 121 | 0.8099 | 4.999 | 3.3507 | 7.99 |
| O5 | FRESH re-run | 121 | 0.8099 | 4.999 | 3.3507 | 7.99 |
| O5 | delta fresh-stale | **0** | 0 | **0.0000** | 0 | 0 |

- prereg_reproduction=True for both (STALE leg reproduces the recorded numbers exactly — replay chain is deterministic).
- **delta_zero_on_replay_window=True**: mechanism — panels value-identical on the shared span AND local replay bars end 2025-12, so 2026 COT rows cannot change any replayed trade.
- **Verdicts unchanged: M7/TrackN still passes its frozen prereg gate (ALREADY REGISTERED, forward-accruing — NOT "newly passing", no action). O5 still fails the filt>=1.2*base leg (NOT registered — no action). newly_passing=none → NO new pre-reg, NO new enqueue from AE1.**

## 2026 recency probe (INFORMATIONAL ONLY — n<30, NO gate verdict, NO promotion credit)

Device-fetched XAGUSD m30 60d window (2026-10-25..2026-12-17, 1720 bars) replayed with the 024378 family engine + CGATE on FRESH panel: base_trades=44, **cgate_kept=0** (all 44 entries dropped by z-misalignment/missing-coverage rules as designed). Consistency check: 44 trades/60d ≈ 5 trades/6d observed forward on the same base cell — consistent. Honest implication: the CGATE overlay is currently in a highly selective regime; Track N forward accrual n=0 is expected behavior under this gate, not a fault (full diagnosis belongs to AD7 sequential reporting).

## Deliverable included in this commit

- Battery panel SYNCED to fresh values verbatim: `data/universe/cot_history_v10.json` XAG 105→166 rows (last 2025-12-30→2026-12-14), XAU 105→210 rows (same extension); FX series untouched (EUR/GBP/JPY/CHF/AUD/CAD/NZD remain 105 rows to 2025-12-30 — disclosed: forward COT fetcher supports metals + reports CHFJPY "unsupported", so FX COT-gating stays unavailable-forward; no FX CGATE cell is live).
- `scripts/v39_ae1_cot_reeval.py` + `data/battery/v39_ae1_cot_reeval.json` committed as evidence.

## Honesty notes

- No bar touched; no promotion; no enqueue; PASS SET=0.
- The probe is labeled INFORMATIONAL_ONLY_NO_VERDICT inside the artifact itself.
- Panel sync is a data-recency fix under R33; it cannot alter any already-recorded historical verdict (proven by delta=0 above).

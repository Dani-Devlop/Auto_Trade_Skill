# v36 AC2 — DEEPEN MINING + ENQUEUE TRACK M/N (verbatim record)

Owner words: "DEEPEN SCIENCE"; conditional "enqueue if gate pass" (v36 AC2). Target:
2-3 new genuine-edge candidates. Disclose N.

## Family N=10 (DECLARED + FROZEN before evaluation; v36_ac2_mine.py)

Classes (per owner mission list): 4 regime-conditional, 2 session-conditional,
2 alt-data gates, 2 meta-label variants (Track K architecture on NEW bases).
Multi-TF class declared EXHAUSTED verbatim: AB2 (v35.1) already tried the HTF-slope
overlay on ALL 24 counted bases (family d806332); sole survivor V10-017853 = Track L2,
enqueued AC1. No NEW multi-TF hypothesis exists on counted bases.

Gate (ALL of; identical to AB2 frozen gate d806332):
filt.n>=50 AND filt.pf>=1.5 AND filt.pf>=1.2*base.pf AND filt.dd<=15 AND cost2x.pf>=1.5
AND cost2x.expR>0 AND shuffle.pf<filt.pf AND pvalue_t<=0.05 AND bh_reject.
BH-FDR alpha 0.05 within THIS family; shuffle = keep-mask permutation (rng 1234,
pre-declared); meta trials: logistic trained on TRAIN only (75% boundary, 64-bar purge),
theta in {0.50,0.55,0.60} picked on TRAIN by max train WR at coverage>=30% (pre-declared).

## Results (verbatim; data/battery/v36_ac2_mine.json)

| trial | class | base | filt n | filt PF | base PF | p_t | gate | BH |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M1 | regime | V10-017853 keep reg==1 | 53 | 1.8105 | 1.454 | 0.052199 | FAIL (p_t) | — |
| M2 | regime | V10-022226 keep reg==1 | 53 | 2.396 | 3.157 | 0.000969 | FAIL (PF<1.2x) | — |
| M3 | regime | V10-002209 keep reg==2 | 52 | 3.0388 | 2.3553 | 0.001823 | PASS | REJECT |
| M4 | regime | V10-024378 keep reg==1 | 296 | 4.3902 | 4.4593 | 0.0 | FAIL (PF<1.2x) | — |
| M5 | session | V10-017853 keep s∈{1,2} | 187 | 1.454 | 1.454 | 0.032045 | FAIL (no-op filter) | — |
| M6 | session | V10-022206 keep s∈{1,2} | 85 | 0.6865 | 0.6865 | 0.048365 | FAIL (no-op filter) | — |
| M7 | altdata | V10-024378 + CGATE | 110 | 5.3889 | 4.4593 | 0.0 | PASS | REJECT |
| M8 | altdata | V10-023912 + FGATE | 0 | — | 8.6458 | — | FAIL (kept 0) | — |
| M9 | metalabel | V10-024378 theta .55 | 99 | 4.6504 | 4.4593 | 0.0 | FAIL (PF<1.2x) | — |
| M10 | metalabel | V10-016567 theta .55 | 24 | 7.9557 | 4.5697 | 0.0 | FAIL (n<50) | — |

BH: 9 valid p_t, rejected rank 7/9 -> M3 + M7 both TRUE. HONEST NEGATIVES recorded
verbatim (M5/M6 no-op cause: registry session masks already restrict entries; M8 cause:
XAGUSD funding |rate| never reaches P90 in the battery window).

## New pre-registrations (R13) + enqueue

- Track M: trackM_range_xau_v36.md -> TRACKM-001-RNG2-XAUUSD (V10-002209 + entry
  ADX14<20, NaN dropped; registry regime mask STAYS).
- Track N: trackN_cot_xag_v36.md -> TRACKN-001-COT-XAGUSD (V10-024378, intel_gate
  none->CGATE = the ENGINE's registered gate, semantics verbatim from vb.gate_filter;
  no custom code; forward COT already merged every cycle by merged_cot_file).
- Enqueue read of the owner conditional: "enqueue if gate pass" (v36 AC2) treated as
  the explicit grant; enqueue = PAPER accrual only, pass-set=0, NO promotion (R25/R26
  unchanged). Flagged verbatim in the TG report.

## Lesson-26 mechanical bind (verbatim)

refresh-3 completed 21:52:14Z (33/33 markers OK incl mn_*). First post-patch cycle:

```
2026-12-17T21:52:16Z v14 executor: 53 scenarios (A 3 / B 14 / E 5 / F 5 / G 2 / K 2 / H34 1 / L2 1 / M 1 / N 1 / C 18), forward_start=2026-12-12T16:53:54Z, warmup=600, f_bound=2026-12-17T09:32:37Z, g_bound=2026-12-17T13:13:52Z, k_bound=2026-12-17T20:15:24Z, h34_bound=2026-12-17T20:15:24Z, l2_bound=2026-12-17T21:35:08Z, m_bound=UNBOUND, n_bound=UNBOUND
```

-> TRACK_M/N_FORWARD_START_UTC = "2026-12-17T21:52:16Z" committed (1b82202), refresh-4
21:53:57Z. Verified: 53 scenarios, m/n bound, ledgers live (0 trades at 21:56:02Z fetch).

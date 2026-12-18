# v39.1 Checkpoint 02 — AE2 G FORWARD VIABILITY (owner word DIAGNOSE G/A FORWARD)

Generated: 2026-12-18. Device-side engine-exact offline replay of the executor's own cycle
computation (`/root/v39_ae2_g_viability.py` — module import of v14_executor, NO loop start,
NO orders, read-only; artifact `/root/forward_state/data/forward/reports/v39_ae2_g_viability.json`).

## Why G forward n=0 (root cause, measured)

| Cell | Base entries since campaign start | Post-bind entries (bind 12-17T13:13:52Z) | Meta-p of post-bind entries | theta | Kept | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| TRACKG-001-ML-XAUUSD (XAU m15) | 52 | **0** (152 bars ≈ 38h) | n/a | 0.55 | 0 | **BASE SIGNAL DROUGHT** — meta filter never evaluated; not a threshold issue |
| TRACKG-002-ML-XAGUSD (XAG m15) | 89 | 3 (12-17T19:08Z, 12-18T06:16Z, 12-18T07:01Z) | 0.4803 / 0.4172 / 0.4149 | 0.55 | 0 | Normal meta rejection: max_p 0.4803 is 0.0697 below theta; **binomial P(0 kept \| 3 entries, hist keep rate 0.1649) = 0.582 → NOT anomalous** |

- Signal rate: G-001 base produced 52 entries in the ~92h before bind, then 0 in 38h after —
  pullback_ma entries cluster (trend-regime dependent); the post-bind window is a drought.
- Base health: Track A cell V10-017853 (same family, registry-gated) shows the same pattern:
  all 11 forward trades occurred 12-16T21:29Z..12-17T13:13Z, 0 since (227 bars). Cross-cell consistency.
- Meta-threshold: G-002 rejections are close (max_p 0.4803 vs 0.55) but within normal historical
  behavior (58% probability of 0 kept from 3 entries). **NO threshold change (R10; bar unchanged).**

## Expected cadence + proj n200 (mechanical projection, no verdict)

| Cell | Observed bars/day | Raw entries/bar | Hist keep rate (pinned, OOS) | Expected kept/day | proj days→n200 | ETA | UNDERPOWERED |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TRACKG-001-ML-XAUUSD | 179.1 | 0.00000 (post-bind) | 0.2526 | 0.000 | undefined (0 raw) | undefined | **YES** |
| TRACKG-002-ML-XAGUSD | 179.1 | 0.01974 | 0.1649 | 0.583 | 343.2 | 2027-11-26 | **YES** |

- Both G cells carry the UNDERPOWERED flag. At observed post-bind cadence G-001 has produced no
  entries at all; G-002 would need ~11.4 months to reach n=200 at historical keep rates.
- Counter-factual for scale: even the RAW (pre-filter) stream reaches 200 only in ~57 days (G-002).

## Independence from Track A

TRACKG-001's base stream is the SAME family/symbol/tf as Track A cell V10-017853
(pullback_ma__p1__be1r_t__long XAUUSD m15) — G is a meta-label SUBSET layer on the same entry
stream (G base is session=all/regime=all; A keeps its registry gates). Forward G-001 and A
results are therefore correlated by construction and must NOT be read as independent evidence
(disclosed in the artifact). G-002 (XAG) is independent of A's XAU stream.

## Owner fork (NO auto-decision taken; default = keep accruing unchanged)

1. **CONTINUE** (default, no owner word needed): keep both cells accruing under unchanged bars;
   UNDERPOWERED flagged in every daily report until cadence changes.
2. **RAISE FORWARD N** (owner word): extend the confirmation horizon beyond n=200 for
   low-cadence cells (documented in the sequential monitor as well).
3. **PARK TRACK G** (owner word RETIRE-style): freeze counters, keep as research-only.
4. **ACCEPT UNDERPOWERED + AWAIT REGIME SHIFT**: no action; drought regimes historically alternate
   (52 entries in 92h immediately before bind shows the density exists in trend regimes).

No bar lowering; no threshold change; no enqueue; PASS SET=0.

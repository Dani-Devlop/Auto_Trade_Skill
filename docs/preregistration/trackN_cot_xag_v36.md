# PRE-REGISTRATION — Track N (COT z-alignment gate on V10-024378) — v36 (3A)

- generated_utc: 2026-12-17T21:49Z (device clock ref 2026-12-17T21:48Z)
- Trigger: AC2 mining trial M7 passed the FROZEN gate (identical to the AB2 frozen gate
  d806332) AND BH-FDR reject within the declared N=10 AC2 family (9 valid p_t, BH
  rejected rank 7/9).
- NEW pre-registration (R13). Replaces nothing; no retroactive edits (R10).
- UNLOCKS NOTHING (R25/R26): forward accrual = PAPER, pass-set=0; enqueue authorized by
  the owner's explicit conditional "enqueue if gate pass" (v36 message AC2); promotion
  remains gated by FULL bar + dossier + owner CONNECT MT5.

## Variant definition (frozen constants)

- Base cell: V10-024378 = trend_3rules__p1__R3__long, XAGUSD m30, session all,
  regime trend, intel_gate none (registry_v10, unchanged).
- Overlay (the ONLY change): intel_gate none -> CGATE (the ENGINE's existing COT
  gate, semantics verbatim from vb.gate_filter): at entry, look up COT net-position
  z-score of the XAG contract as of the entry date; keep the trade iff
  side * z > 0 (positions aligned with trade direction); missing COT data = dropped
  (engine semantics, disclosed). Entry-side only (R15); exits unchanged; costs unchanged.
  Forward COT supply: the collector's weekly COT feed is already merged into the
  executor cost context every cycle (merged_cot_file, live since v14) — the gate is
  forward-ready with NO new data dependency.
- Cell id (ENQUEUED per owner conditional): TRACKN-001-COT-XAGUSD.
- No other parameter changes.

## Frozen evidence at registration (battery bar-OOS)

| Leg | n | WR | PF | expR | DD@0.10% rung |
| --- | --- | --- | --- | --- | --- |
| base OOS | 301 | — | 4.4593 | — | — |
| COT-gated OOS | 110 | — | 5.3889 | — | — |
| cost-2x (gated) | 110 | — | gate leg pass | >0 required | — |
| shuffle (keep-mask perm, seed 1234) | 110 | — | < gated PF | — | — |

- p_t (gated OOS pnl) = 0.0; BH rank within 7/9 valid => reject (TRUE).
- Trial M7 of family N=10 (v36_ac2_mine.json; method frozen before evaluation).
- Disclosures: CGATE is the engine's own registered intel-gate mechanism (not a new
  filter implementation); COT coverage gaps drop trades (structural, disclosed);
  base PF 4.4593 is unusually high — the 1.2x improvement leg required >=5.35 and the
  gated PF cleared it on n=110; treat base-cell PF level itself as subject to the FULL
  forward bar (no credit for battery PF).

## Forward confirmation plan

- Executor scenario TRACKN-001-COT-XAGUSD appended as a COUNTED cell with own counter
  track_n_trades_forward, own bind (lesson-26 mechanical bind on first observed
  post-patch cycle), NO change to existing cells; select_scenarios 51 -> 53.
- Verdict path unchanged: P1 SPRT (bounds +3.466/-1.585, min-n30, DD-breach=reject,
  sigma default 3.0), FULL B6 bar incl cost-2x + shift1 + shuffle + C3 PBO-aware gate,
  R14 rider if PBO>0.5 (n>=300 forward + deflated SR), ruin<1% with REAL tail; dossier
  + owner CONNECT MT5 only (R25).
- Honest-negative clause: if forward accrual fails any bar, recorded verbatim as an
  honest failure; no bar lowering (R10/R24).

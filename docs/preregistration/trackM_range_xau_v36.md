# PRE-REGISTRATION — Track M (range-ADX variant on V10-002209) — v36 (3A)

- generated_utc: 2026-12-17T21:49Z (device clock ref 2026-12-17T21:48Z)
- Trigger: AC2 mining trial M3 passed the FROZEN gate (identical to the AB2 frozen gate
  d806332: n>=50, PF>=1.5, PF>=1.2x base, DD<=15%, cost2x PF>=1.5 & expR>0, shuffle
  PF<filt PF, p_t<=0.05) AND BH-FDR reject within the declared N=10 AC2 family
  (9 valid p_t, BH rejected rank 7/9).
- NEW pre-registration (R13). Replaces nothing; no retroactive edits (R10).
- UNLOCKS NOTHING (R25/R26): forward accrual = PAPER, pass-set=0; enqueue is authorized
  by the owner's explicit conditional "enqueue if gate pass" (v36 message AC2); promotion
  remains gated by FULL bar + dossier + owner CONNECT MT5.

## Variant definition (frozen constants)

- Base cell: V10-002209 = breakout_pullback__p1__be1r_t__long, XAUUSD m30, session all,
  regime range, intel_gate none (registry_v10, unchanged; registry regime mask STAYS).
- Overlay (the ONLY change): at entry bar, require the frozen ADX class reg==2
  (ADX14 < 20, the same classification used by Tracks G/H34/AB4); ADX NaN = dropped
  (conservative, disclosed). Entry-side only (R15); exits unchanged; costs unchanged.
- Cell id (ENQUEUED per owner conditional): TRACKM-001-RNG2-XAUUSD.
- No other parameter changes.

## Frozen evidence at registration (battery bar-OOS)

| Leg | n | WR | PF | expR | DD@0.10% rung |
| --- | --- | --- | --- | --- | --- |
| base OOS | 63 | — | 2.3553 | — | — |
| filtered OOS | 52 | — | 3.0388 | — | — |
| cost-2x (filtered) | 52 | — | gate leg pass | >0 required | — |
| shuffle (keep-mask perm, seed 1234) | 52 | — | < filtered PF | — | — |

- p_t (filtered OOS pnl) = 0.001823; BH rank within 7/9 valid => reject (TRUE).
- Trial M3 of family N=10 (v36_ac2_mine.json; method frozen before evaluation).

## Forward confirmation plan

- Executor scenario TRACKM-001-RNG2-XAUUSD appended to the registry as a COUNTED cell
  with own counter track_m_trades_forward, own bind (lesson-26 mechanical bind on first
  observed post-patch cycle), NO change to existing cells; select_scenarios 51 -> 53.
- Verdict path unchanged: P1 SPRT (bounds +3.466/-1.585, min-n30, DD-breach=reject,
  sigma default 3.0 per p1_sequential_v32.md default class), FULL B6 bar WR>=55 / PF>=1.5
  / DD<=15 incl cost-2x + shift1 + shuffle + C3 PBO-aware gate, R14 applies if set-level
  PBO>0.5 (n>=300 forward + deflated SR), ruin<1% with REAL tail; dossier + owner
  CONNECT MT5 only (R25).
- Honest-negative clause: if forward accrual fails any bar, recorded verbatim as an
  honest failure; no bar lowering (R10/R24).

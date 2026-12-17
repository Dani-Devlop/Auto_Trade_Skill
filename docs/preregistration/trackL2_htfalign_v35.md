# PRE-REGISTRATION — Track L2 (HTF h1 slope-confirmation variant on V10-017853) — v35.1 (2Z.1)

- generated_utc: 2026-12-17T21:05Z (device clock ref 2026-12-17T20:56:09Z)
- Trigger: AB2 multi-TF overlay trial V10-017853 passed the FROZEN gate (method d806332,
  committed BEFORE evaluation) AND BH-FDR reject within the declared 24-trial family.
- This is a NEW pre-registration (R13). It REPLACES nothing; v34 Track L (HTF+RSI, N=16,
  0/14 valid) stands as recorded honest-negative. No retroactive edits (R10).
- UNLOCKS NOTHING (R25/R26): forward accrual for this variant requires OWNER WORDS
  (executor enqueue is a PROPOSAL; pass-set=0; demo/live separate gates).

## Variant definition (frozen constants)

- Base cell: V10-017853 = pullback_ma__p1__be1r_t__long, XAUUSD m15, session kill_ny,
  regime all, intel_gate none (registry_v10, unchanged).
- Overlay (the ONLY change): at entry bar, require sign(EMA50 slope of H1 close) == +1
  (long side), where slope = sign(ema50[t] - ema50[t-1]) on H1 series, aligned by entry ts
  (searchsorted, forward-fill semantics identical to v32/v34 HTF feature f4).
- Cell id (PROPOSED, not enqueued): TRACKL2-001-HTF-XAUUSD.
- No other parameter changes; no exit change (R15); costs = v10 CostEngine unchanged.

## Frozen evidence at registration (historical battery bar-OOS, n=147)

| Leg | n | WR | PF | expR | DD@0.10% rung |
| --- | --- | --- | --- | --- | --- |
| base OOS | 187 | 0.5134 | 1.4540 | 0.4696 | 6.75% |
| HTF-filtered OOS | 147 | 0.5442 | 1.9390 | 0.8755 | 3.63% |
| cost-2x (filtered) | 147 | 0.5442 | 1.8674 | 0.8282 | 3.79% |
| shuffle (seed 1234) | 209 | 0.6172 | 1.6464 | 0.5304 | 1.93% |

- p_t (filtered OOS pnl) = 0.001486; BH rank 13/20 valid tests rejected (alpha 0.05).
- Gate checklist (ALL true): n>=50 (147) ; PF>=1.5 (1.939) ; PF>=1.2x base (1.939>=1.745) ;
  DD<=15% (3.63) ; cost2x PF>=1.5 (1.867) ; cost2x expR>0 (0.828) ; shuffle PF<filt PF
  (1.646<1.939) ; p_t<=0.05 (0.001486) ; BH-reject (TRUE).

## Forward confirmation plan (PROPOSAL — needs owner words)

- Executor scenario TRACKL2-001-HTF-XAUUSD appended to the registry as a COUNTED cell with
  own counter track_l2_trades_forward, own bind (lesson-26 mechanical bind on first observed
  cycle), NO change to existing cells; select_scenarios stays 50 + 1.
- Verdict path unchanged: P1 SPRT (bounds +3.466/-1.585, min-n30, DD-breach=reject), FULL bar
  WR>=55 / PF>=1.5 / DD<=15 incl cost-2x + shift1 + shuffle + R14 (B4 PBO 0.705>0.5 =>
  forward n>=300 + deflated SR for promotion), ruin<1% with REAL tail; dossier + owner
  CONNECT MT5 only (R25).
- Honest-negative clause: if forward accrual fails any bar, the variant is recorded as an
  honest failure verbatim; no bar lowering (R10/R24).

## Disclosures

- N=24 trials declared pre-eval (d806332); 20 valid p_t; survivor = V10-017853 only.
- Multiple-testing context: AB2 family is ONE family of 24; BH applied within family as
  pre-declared. v34 Track L prior (0/14) disclosed; L2 slope-only differs from L (L added
  RSI gate and ran on family bases, L2 runs on the registry cell with its kill_ny mask).
- Historical evidence is battery bar-OOS (2y FX/metals store); forward is the ONLY counter
  that can confirm; historical NEVER summed with forward (standing rule).

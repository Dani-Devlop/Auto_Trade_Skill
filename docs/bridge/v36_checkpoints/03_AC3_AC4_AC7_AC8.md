# v36 AC3/AC4/AC7 — ATTRIBUTION + TRACK B GATE-FIRE (verbatim record)

## AC3 attribution (data/battery/v36_ac3_attribution.json; descriptive, no gates)

Kept-vs-dropped decomposition (battery bar-OOS):
- L2 (V10-017853 + h1 slope): kept 147 PF 1.939 expR +0.8755 vs DROPPED 40 PF 0.275 —
  the overlay drops systematically worse trades (real information; wr delta positive).
  Kept set: trend n40 +1.2556 / range n78 +0.3192 / mid n29 +1.8478 (all positive) =>
  ROBUST flag. Kept set session-constant s2 (base kill_ny mask) — f2_session feature
  weight is a degenerate-variance artifact (excluded from interpretation, disclosed).
- M (V10-002209 + ADX<20): kept 52 PF 3.039 vs dropped 11 PF 0.637. Kept set is
  range-class by construction => REGIME-DEPENDENT(flag) = the registered hypothesis.
  Sessions: s1 London n15 +2.49 strongest; s0 Asia n14 -0.073 (only negative bucket).
- N (V10-024378 + CGATE): kept 110 PF 5.389 vs dropped 191 PF 4.062 (base strong; gate
  trims). COT z separation clean: kept mean +0.6955 (p5 +0.1139) vs dropped mean
  -1.1287 (p5 -1.5155). Kept set trend-class by construction => REGIME-DEPENDENT(flag).
- Feature importance (descriptive single-feature standardized logistic on the L2 base):
  f5_rsi 1.8957 > f1_regime 0.8288 > f4_h1_slope 0.2361 > f3_atr_ratio 0.1889
  (f2_session degenerate — excluded).

## AC4/AC7 Track B pool n>=30 gate-fire (data/battery/v36_ac4_trackb_gatefire.json)

Trigger: B pool crossed n=30 (34 trades; owner words ACCELERATE TO n>=30 + N>=30
AUTO-FIRE). B verdict unit = POOL (trackb_registry.json: full B6 bar on FORWARD data,
strictest governs). Device auditor (v36_b_audit_device.py) rebuilt the pool engine-exact:
per-cell forward n 6/16/0/0/8/0/0/0/0/3/0/0/0/1 = 34 == deployed executor aggregates
exactly; per-cell WR/expR cross-checked vs metrics_and_save (4dp rounding tolerance).

DISCLOSURE: live recompute shows 022208 wr .1875 / expR -.4718 vs the stale v35.1 fetch
.25 / -.4275 — backfilled bars changed open-trade exits; the executor recomputes the
full window idempotently each cycle (by design); counters monotonic at track level.

Gate pack (frozen before evaluation):
- G1 FORWARD FULL B6 BAR: FAIL. Pool n=34 WR .2353 (bar .55), PF .4441 (bar 1.5),
  expR -.3948R, DD@0.10/0.16/0.25% = 1.80/2.87/4.46% (all <=15). 9 of 14 cells 0
  forward trades; pool carried by 5 cells.
- G2 RUIN MC: FAIL at all rungs. 20k paths, day-block bootstrap on the REAL forward
  tail, horizon 200 trades, seed 20261218: P(DD>=15%) = .025% (pass) but P(eq<=90%) =
  14.34% (fail) — negative-drift decay, not tail-ruin.
- G3 battery-side stress P1-P5: PASS (pool base OOS n=521 PF 1.6236 expR +.3738 DD
  3.78%; cost2x pass; latency expR>0; shuffle PF<base; sessions 3/4 positive; tail ok).
- G4 CSCV PBO = 0.9225 > 0.5 => R14 rider: n>=300 forward + deflated SR REQUIRED for
  any future promotion of this set (8 cells excluded <20 OOS rows, disclosed).

VERDICT: B pool NOT CONFIRM-CANDIDATE at n=34 — HONEST-FAIL recorded verbatim; KEEPS
ACCRUING (AC7 else-branch). No bar lowering (R24). Per-cell P1 SPRT unchanged (all B
cells n<30 HOLD). Pool-level SPRT computed and recorded DESCRIPTIVE-ONLY (the
pre-registration p1_sequential_v32.md is per-cell; no retroactive edit, R10).

## AC8 dossier pipeline

0 CONFIRM-CANDIDATE => 0 dossiers (correct readiness state). Pipeline verified ready;
first CONFIRM auto-triggers dossier build + PROPOSAL; promotion needs owner CONNECT MT5.

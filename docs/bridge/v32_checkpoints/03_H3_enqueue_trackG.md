# v32.1 — MISSION H / H3 ENQUEUE TRACK G (cycle-1) + H4/H5/P2 HONEST NEGATIVES

## Gate summary (data/battery/v32_ghij_gates.json; pre-regs committed BEFORE evaluation)

| Track | Pre-reg | Result | Enqueue? |
| --- | --- | --- | --- |
| G meta-label | docs/preregistration/trackG_metalabel_v32.md | **PASS** (leakage-fixed) | **YES — done this cycle** |
| H regime | docs/preregistration/trackH_regime_v32.md | FAIL (honest negative) | no |
| I alt-data | docs/preregistration/trackI_altdata_v32.md | FAIL (honest negative) | no |
| J high-cadence | docs/preregistration/trackJ_highcadence_v32.md | FAIL (honest negative) | no |

Track G numbers (engine-exact, battery convention OOS=last 25%, bar-OOS split + 64-entry
boundary purge, theta 0.55 selected on TRAIN folds only): pooled base PF 1.4089 n=4910 ->
filtered PF 2.2372 n=976, expR +1.0941, DD 8.88% @0.10 rung; XAUUSD PF 2.2754 / XAGUSD
2.2048; cost2x PF 2.1997/1.8945 (>=1.5 both); shift1 base expR +0.44/+0.38; shuffle
attribution clean (shuffle PF 1.33 < base, expR 0.29 < 0.5x base); p-value 0.0 both, BH 2/2.
Weights/mu/sd PINNED: data/battery/v32_trackG_model_params.json.

## Enqueue record (verbatim device executor.log)

- Patch deployed (SFTP, sha-verified compile): TRACK_G_MODEL (pinned weights, no on-device
  fit R10), TRACK_G_SPEC 2 cells (TRACKG-001-ML-XAUUSD / TRACKG-002-ML-XAGUSD,
  pullback_ma__p1__be1r_t__long m15, session=all regime=all — the ungated research base the
  model was trained on), entry-side-only filter (R15), `_track_g_meta_p` feature fn EXACTLY
  as harness (f1 ADX regime, f2 session, f3 ATR14/ATR100, f4 h1 EMA50 slope, f5 RSI bucket).
- Restart 1 (R19): killed PID 2738 by exact PID (cmdline verified) -> graceful stop
  `2026-12-17T13:13:46Z forward service stopped gracefully (221 cycles, 0 failed cycles)`
  -> respawn **`2026-12-17T13:13:52Z v14 executor: 47 scenarios (A 3 / B 14 / E 5 / F 5 / G 2 / C 18), forward_start=2026-12-12T16:53:54Z, warmup=600, f_bound=2026-12-17T09:32:37Z, g_bound=UNBOUND`**
  (V8 re-armed: `forward_demo_trades locked at 0 (pass-set=0, no CONNECT MT5 word)`).
- Bind (lesson-26 mechanical bound, Track E v28.1 / Track F v31 precedent):
  **TRACK_G_FORWARD_START_UTC = 2026-12-17T13:13:52Z** (first post-patch cycle ts, observed
  verbatim above). Restart 2: killed PID 4621 (exact PID, cmdline verified) ->
  **`2026-12-17T13:15:02Z v14 executor: 47 scenarios (A 3 / B 14 / E 5 / F 5 / G 2 / C 18), forward_start=2026-12-12T16:53:54Z, warmup=600, f_bound=2026-12-17T09:32:37Z, g_bound=2026-12-17T13:13:52Z`**
  counters line `forward_paper_trades=0 research_trades=51 (demo 0; historical 8,125,655 never summed)`.
- Track G has OWN counters namespace (`track_g_trades_forward`, `track_g_cells_forward`,
  `track_g_bound_utc`), NEVER summed with anything; FULL B6 bar + n>=30/cell verdict gate +
  C3 PBO-aware gate UNCHANGED; PBO precondition: Track G's own PBO measured at gate time.
- Disclosed: feature burn-in uses the same 600-bar warmup context as every registered cell;
  h1 features read the device h1 stores (Yahoo source, counted=exchange R9); feed difference
  vs histdata training data disclosed (same disclosure pattern as Track F).

## Honest negatives (recorded verbatim, no silent retry, R12)

- **Track H**: rule-based regime meta-model adds nothing — keep-regimes cover ~all trades
  (train-window regimes were already profitable in 8/8 cells; registered cells already carry
  their own regime/session gates); materiality leg (cond PF >= 1.1x uncond) fails 8/8.
  BH n_tests=8 rank 7. NOT enqueued. Lesson: conditional allocation needs a classifier with
  real discriminative power, not threshold rules on already-gated cells (feeds H12 options).
- **Track I**: pre-registered funding filter constant (+1e-4 / -1e-4) NEVER binds in the
  2024-2026 funding series (mean 4.8e-5, p90 1e-4): filtered == unfiltered exactly. Base
  ewmac crypto m5 is losing (PF 0.46/0.53). NOT enqueued. OBI + taker-buy-ratio legs are
  UNTESTED-DEFERRED (data fields not in local stores; future pre-reg required, no silent
  source change). BH n_tests=2 rank 2 (mechanical; gate fails on effect legs).
- **Track J**: 24 pre-registered trials (6 crypto x 4 long families, m5): cadence is high
  (88-105/day ewmac) but ALL PF 0.35-0.53 (losing after real costs incl funding); 0
  survivors; BH n_tests=0 (no trial reached the p-value leg). NOT enqueued. Honest reading:
  crypto m5 long edges are cost-dominated at current taker+slip tiers.

PASS SET=0. No orders. Historical 8,125,655 never summed. No bar lowering (gates as
pre-registered; failures reported as failures).

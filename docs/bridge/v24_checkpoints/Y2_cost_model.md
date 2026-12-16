# Y2 — cost_model_broker.json + Track A/B re-price (v24.1 cycle-1)

Generated: 2026-12-16T11:59:59Z
Artifact: `data/forward/broker/cost_model_broker.json`
sha256=3101ce34768460dbbe88d089c5041cc8174b930ff78bf448d3b0f769a6809e0c
Builder: `scripts/bridge/v24_y2_cost_model.py`

## Measured broker costs (latest snapshot per symbol, on-device MT5 MetaQuotes-Demo)

| symbol | session | spread(pts) | rt_broker(2x) | rt_v10 | ratio | swap L/S (pts/night) | commission |
|---|---|---|---|---|---|---|---|
| EURUSD | london | 3 | 6e-05 | 9e-05 | 0.6667 | -0.7/-1.0 | NOT-EXPOSED (band 7.0 USD RT/lot) |
| XAUUSD | london | 15 | 0.3 | 0.27 | 1.1111 | -12.6/-4.6 | NOT-EXPOSED (band 6.0 USD RT/lot) |
| XAGUSD | london | 6 | 0.012 | 0.026 | 0.4615 | -2.3/0.2 | NOT-EXPOSED (band 6.0 USD RT/lot) |
| CHFJPY | london | 9 | 0.018 | 0.017 | 1.0588 | -0.5/-0.1 | NOT-EXPOSED (band 7.0 USD RT/lot) |

## Track A re-price (exp_R, linear cost algebra)

| scenario | symbol | family | n | exp_R@1x_v10 | slope src | ratio | exp_R broker 1x | broker 2x | commission-add | note |
|---|---|---|---|---|---|---|---|---|---|---|
| V10-017850 | XAGUSD | pullback_ma__p1__be1r_t__long | 1361 | 1.9851 | OWN | 0.4615 | 2.0583 | 1.9956 | 2.0521 | rt-only re-price (linear algebra on committed sensitivity artifact); swap delta disclosed separately |
| V10-017900 | CHFJPY | pullback_ma__p1__be1r_t__long | 1361 | 0.9867 | OWN | 1.0588 | 0.9824 | 0.9053 | 0.9821 | rt-only re-price (linear algebra on committed sensitivity artifact); swap delta disclosed separately |
| V10-017853 | XAUUSD | pullback_ma__p1__be1r_t__long | 1361 | 0.4766 | OWN | 1.1111 | 0.4692 | 0.3947 | 0.4543 | rt-only re-price (linear algebra on committed sensitivity artifact); swap delta disclosed separately |

## Track B re-price (exp_R, linear cost algebra)

| scenario | symbol | family | n | exp_R@1x_v10 | slope src | ratio | exp_R broker 1x | broker 2x | commission-add | note |
|---|---|---|---|---|---|---|---|---|---|---|
| V10-022206 | CHFJPY | squeeze_break__p1__mm__long | None | None | - | - | - | - | - | NOT-REPRICED (no own cost-sensitivity artifact entry: no exp_R@1.0 and no own slope; same-family+symbol proxy insufficient because exp_R@1.0 must be the scenario's own); deferred to engine rerun |
| V10-022208 | XAGUSD | squeeze_break__p1__mm__long | None | None | - | - | - | - | - | NOT-REPRICED (no own cost-sensitivity artifact entry: no exp_R@1.0 and no own slope; same-family+symbol proxy insufficient because exp_R@1.0 must be the scenario's own); deferred to engine rerun |
| V10-022211 | CHFJPY | squeeze_break__p1__mm__long | None | None | - | - | - | - | - | NOT-REPRICED (no own cost-sensitivity artifact entry: no exp_R@1.0 and no own slope; same-family+symbol proxy insufficient because exp_R@1.0 must be the scenario's own); deferred to engine rerun |
| V10-022212 | CHFJPY | squeeze_break__p1__mm__long | None | None | - | - | - | - | - | NOT-REPRICED (no own cost-sensitivity artifact entry: no exp_R@1.0 and no own slope; same-family+symbol proxy insufficient because exp_R@1.0 must be the scenario's own); deferred to engine rerun |
| V10-022223 | XAUUSD | squeeze_break__p1__mm__long | None | None | - | - | - | - | - | NOT-REPRICED (no own cost-sensitivity artifact entry: no exp_R@1.0 and no own slope; same-family+symbol proxy insufficient because exp_R@1.0 must be the scenario's own); deferred to engine rerun |
| V10-022226 | XAUUSD | squeeze_break__p1__mm__long | 292 | 0.668 | OWN | 1.1111 | 0.6667 | 0.6541 | 0.6642 | rt-only re-price (linear algebra on committed sensitivity artifact); swap delta disclosed separately |
| V10-022227 | XAUUSD | squeeze_break__p1__mm__long | None | 1.1532 | OWN | 1.1111 | 1.1516 | 1.1354 | 1.1483 | rt-only re-price (linear algebra on committed sensitivity artifact); swap delta disclosed separately |
| V10-026129 | XAUUSD | vol_breakout_lowvol__p0__R3__long | None | None | - | - | - | - | - | NOT-REPRICED (no own cost-sensitivity artifact entry: no exp_R@1.0 and no own slope; same-family+symbol proxy insufficient because exp_R@1.0 must be the scenario's own); deferred to engine rerun |
| V10-026130 | XAUUSD | vol_breakout_lowvol__p0__R3__long | None | None | - | - | - | - | - | NOT-REPRICED (no own cost-sensitivity artifact entry: no exp_R@1.0 and no own slope; same-family+symbol proxy insufficient because exp_R@1.0 must be the scenario's own); deferred to engine rerun |
| V10-026133 | XAUUSD | vol_breakout_lowvol__p0__R3__long | 388 | 0.6755 | OWN | 1.1111 | 0.6739 | 0.6579 | 0.6707 | rt-only re-price (linear algebra on committed sensitivity artifact); swap delta disclosed separately |
| V10-026134 | XAUUSD | vol_breakout_lowvol__p0__R3__long | None | 1.2578 | OWN | 1.1111 | 1.2558 | 1.2353 | 1.2517 | rt-only re-price (linear algebra on committed sensitivity artifact); swap delta disclosed separately |
| V10-026168 | XAUUSD | vol_breakout_lowvol__p0__R3__long | None | None | - | - | - | - | - | NOT-REPRICED (no own cost-sensitivity artifact entry: no exp_R@1.0 and no own slope; same-family+symbol proxy insufficient because exp_R@1.0 must be the scenario's own); deferred to engine rerun |
| V10-026169 | XAUUSD | vol_breakout_lowvol__p0__R3__long | None | None | - | - | - | - | - | NOT-REPRICED (no own cost-sensitivity artifact entry: no exp_R@1.0 and no own slope; same-family+symbol proxy insufficient because exp_R@1.0 must be the scenario's own); deferred to engine rerun |
| V10-026179 | XAGUSD | vol_breakout_lowvol__p0__R3__long | None | None | - | - | - | - | - | NOT-REPRICED (no own cost-sensitivity artifact entry: no exp_R@1.0 and no own slope; same-family+symbol proxy insufficient because exp_R@1.0 must be the scenario's own); deferred to engine rerun |

## Survive/fail disclosure (expectancy level only; PF/DD pending engine rerun)

Promotion bar context (WR>=55, PF>=1.5, DD<=15): re-price shifts expectancy only;
PF/WR/DD are NOT recomputed without a full engine rerun (deferred, disclosed).

## Honesty notes

- commission NOT exposed by EA v3.04 -> commission-add band labeled ASSUMED.
- swap is REAL per symbol (SYMBOLINFO points); converted to notional frac at current mid;
  NOT folded into ratio (rt-only re-price).
- 11/17 Track B scenarios lack artifact cost slopes -> same-family+same-symbol proxy
  where available, else NOT-REPRICED (no invention).
- Historical 8,125,655 replays never summed; forward counters unchanged; no prereg edits.

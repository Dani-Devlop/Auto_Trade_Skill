# VA4 BIND ALL GATE-PASSERS (pooled promotion bar)

Generated: 2026-12-28T20:17:10Z. Verdict: **HONEST ZERO — 0 of 12 families pass the pooled promotion
bar; bind_candidates=[]; NOTHING bound.** Cell-level pre-BH gate-passers (61) and
BH survivors (27) are NOT bound: (a) family-level promotion bar unmet — binding
criterion is the campaign promotion bar (WR>=0.55, PF>=1.5, DD<=15, costs incl,
n>=200, >=2 symbols>=10 trades, both-halves net-positive), and (b) all cell-level
BH survivors sit on d1 replay semantics that the registry NEVER validated
(zero d1 scenarios in registry_v10; weekend-gap loss understatement documented in
the artifact disclosures) — staging them would be fabrication-by-artifact.

## Pooled family promotion-bar table (verbatim from artifact)

| family | pooled n | wr | pf | expR | syms>=10 | 2024H2+2025H1 pnl | 2025H2+ pnl | failed checks | verdict |
|---|---|---|---|---|---|---|---|---|---|
| breakout_donchian__p0__R3__long | 1319 | 0.329 | 1.0702 | 0.0463 | 64 | -0.7 | 61.8 | wr>=0.55, pf>=1.5, dd<=15, cost2x.pf>=1.5, cost2x.expR>0, p_t<=0.05, both_halves_netpos | FAIL |
| breakout_donchian__p0__R3__short | 1238 | 0.3619 | 1.174 | 0.1052 | 50 | -3.3 | 133.5 | wr>=0.55, pf>=1.5, dd<=15, cost2x.pf>=1.5, both_halves_netpos | FAIL |
| breakout_pullback__p0__be1r_t__long | 467 | 0.4475 | 0.8589 | -0.148 | 12 | 0.7 | -69.8 | wr>=0.55, pf>=1.5, dd<=15, cost2x.pf>=1.5, cost2x.expR>0, p_t<=0.05, both_halves_netpos | FAIL |
| breakout_pullback__p0__be1r_t__short | 448 | 0.6161 | 1.9795 | 0.8067 | 18 | 0.0 | 361.4 | both_halves_netpos | FAIL |
| divergence__p0__be1r_t__long | 402 | 0.3806 | 0.5807 | -0.3434 | 9 | -0.7 | -137.3 | wr>=0.55, pf>=1.5, dd<=15, cost2x.pf>=1.5, cost2x.expR>0, both_halves_netpos | FAIL |
| divergence__p0__be1r_t__short | 455 | 0.5077 | 0.7186 | -0.1944 | 15 | -0.2 | -88.2 | wr>=0.55, pf>=1.5, cost2x.pf>=1.5, cost2x.expR>0, both_halves_netpos | FAIL |
| nr_breakout__p0__R3__long | 153 | 0.268 | 0.9544 | -0.0337 | 2 | 0.0 | -5.2 | n>=200, wr>=0.55, pf>=1.5, cost2x.pf>=1.5, cost2x.expR>0, p_t<=0.05, both_halves_netpos | FAIL |
| nr_breakout__p0__R3__short | 175 | 0.3486 | 1.5375 | 0.3436 | 2 | 0.0 | 60.1 | n>=200, wr>=0.55, cost2x.pf>=1.5, both_halves_netpos | FAIL |
| pullback_ma__p0__be1r_t__long | 3630 | 0.5248 | 1.3765 | 0.596 | 73 | -18.9 | 2182.4 | wr>=0.55, pf>=1.5, dd<=15, cost2x.pf>=1.5, both_halves_netpos | FAIL |
| pullback_ma__p0__be1r_t__short | 3776 | 0.5403 | 1.099 | 0.2122 | 73 | -23.4 | 824.7 | wr>=0.55, pf>=1.5, dd<=15, cost2x.pf>=1.5, both_halves_netpos | FAIL |
| pullback_ma__p1__be1r_t__long | 3516 | 0.5242 | 1.376 | 0.5908 | 71 | -18.9 | 2096.2 | wr>=0.55, pf>=1.5, dd<=15, cost2x.pf>=1.5, both_halves_netpos | FAIL |
| pullback_ma__p1__be1r_t__short | 3652 | 0.5422 | 1.0873 | 0.1865 | 71 | -23.4 | 704.6 | wr>=0.55, pf>=1.5, dd<=15, cost2x.pf>=1.5, p_t<=0.05, both_halves_netpos | FAIL |

## Composition / counters / kill

- composition UNCHANGED (no new binds): counters scenarios_meta total stands at the
  device-pushed value; NO executor spec patch shipped this cycle for VA (zero passers).
- counters EXACT: fwd paper n=9 / demo 0 / hist 8,125,655 NEVER SUMMED; pass-set=0;
  rc=7 LOCKED; kill armed; no orders; no scheduled tasks (R97).

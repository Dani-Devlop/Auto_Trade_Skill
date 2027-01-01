# v79.2 WD — LEARNING (post-mortem ladder armed; n=0 honest)

Date: 2027-01-01.

## WD0 — post-mortem every loss

- No demo trades yet (fwd_demo=0, smoke pending market-open) => **zero post-mortems due**;
  the ladder fires per-loss automatically once fills exist (decisions.jsonl PAPER_EXIT/
  ORDER events -> post-mortem anatomy: missed-factor decomposition -> repair-ladder entry
  -> entry-quality feedback into G8 components). Tooling carried (v76 sd0 trade-log builder
  staged; device sd0 rerun scheduled with first fills).

## WD1 — retire/scale rules ARMED (verbatim)

- RETIRE: expectancy < 0 at n>=50 => verbatim retire disclosure + registry zero-delete append.
- SCALE PROPOSAL: n>=100 AND expectancy>0 AND PF>1.5 AND DD<15% => scale proposal written,
  ACTIONABLE ONLY on owner word SCALE_UP_ACK (no auto-decide; fork table).
- Learning ledger: this checkpoint = the v79.2 ledger entry; Learned4BookAfterBackTest.md
  carries the research ledger (zero-delete law); per-fill learning appends start with the
  first fill (expected window: FX reopen 2027-01-03T22:00Z + 1-24h per WC3 ETA).

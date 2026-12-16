# v28.1 C4 — be1r_t TAIL ACCOUNTING (note; NO engine change — R15)

## Fact base (measured, artifacts cited)

- Engine semantics (code-verified, v27.1 + v28.1): be1r_t has NO executing stop-loss.
  The BE flag is a no-op; losses ride to the 24-bar time stop (or cap400 for open-ended
  holds). D1 measured the true OOS tails (battery-faithful, real costs):

| cell | base p5 (R) | base worst (R) |
| --- | --- | --- |
| V10-017853 XAUUSD m15 | -4.89 | -10.24 |
| V10-017850 XAGUSD h4 | -6.84 | **-16.60** |
| V10-017900 CHFJPY h4 | -10.44 | -11.64 |
| V10-019306 CHFJPY h1 | -3.69 | -8.51 |
| Track C pool (n=51, v27.1) | -6.32 (p5) | (median loss -1.73R; 59% losses beyond -1.01R) |

- D1 (this cycle) PROVED exit-side fixes destroy the edge (be_sl -> expR negative on
  3/4 cells). Therefore the ONLY honest tail handling is sizing/accounting.

## Accounting rules (binding for any be1r_t-family promotion and for B5 risk manager)

1. **Size for the measured tail, not nominal 1R.** Per-trade equity impact at rung r on a
   loss of T_R is `r * T_R`. At rung 0.10%: p5 tail = 0.68% equity (017853), worst
   measured = **1.66% equity (017850 -16.60R)** — larger than the 1% daily-loss halt.
   This is INTENTIONAL: one worst-case trade can trip the daily halt; that is the system
   protecting itself, disclosed as designed behavior.
2. **B6 ladder unchanged**: 0.10% default; 0.25% only after forward DD evidence. At 0.25%
   the worst measured be1r_t tail = 4.15% equity — the ladder's DD budget (-15% hard bar /
   -8% soft review) remains the binding constraint; no be1r_t cell may be sized at 0.25%
   before forward evidence, per B6.
3. **Portfolio DD budget unchanged** (B6): aggregate -15% bar, -8% soft review; be1r_t
   tail events are treated as correlated within a family for budget purposes.
4. **B5 order module (LOCKED)**: risk manager already enforces max open 3 + daily 1% halt
   + kill-switch; with be1r_t families the daily halt trip by a single tail event must be
   reported in the journal (not suppressed) so the owner sees the true tail in operation.
5. **D1 conclusion binds**: no exit-engine fix may be re-proposed for be1r_t families
   (retired verbatim); any future tail-mitigation research goes through NEW pre-reg with
   the same pre-committed dual thresholds (material_tail AND edge_retained).

No numbers changed anywhere in B5/B6; this note cross-references D1 evidence and states
the sizing interpretation. R15 honored: engine untouched.

Cross-refs: docs/bridge/v28_checkpoints/01_D1_exit_engine.md ;
data/battery/v28_d1_exit_engine.json ; B6 spec (v27.1) ; B5 module (v27.1).

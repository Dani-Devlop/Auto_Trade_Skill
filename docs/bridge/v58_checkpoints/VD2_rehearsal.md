# VD2 ACTIVATION PACKAGE LOCKED + MOCK REHEARSAL RE-PROVE

Generated: 2026-12-28 cycle-1.

## Mock rehearsal re-proof (sandbox, this cycle)

- canonical v45.1 driver re-run: shadow engine over REAL committed exchange M1
  bars with synthetic MOCK_SANDBOX signals => n=45 fills, equity 2999.51,
  max DD 1.30%, halted=False, journal sha-chain VERIFIED, forward counters
  untouched, rc=0, no orders anywhere (R52).
- SHORTFALL DISCLOSED VERBATIM: n=45 < 50-row tooling bar ("validation
  incomplete" assertion) — the SAME sandbox tooling shortfall recorded in the
  v56.1 era (45/50 note, canonical device-side validation PASSED historically).
  Sandbox arm earns no counted credit (R54); the canonical device rehearsal
  remains the counted proof.
- **rc=7 adversarial re-proof: PASS (fresh this cycle)** — with
  ATS_ALLOW_REAL_ORDERS=1 the shadow engine refuses: "FATAL rc=7: must never run
  under a real-order unlock (R52)" (module guard, exit 7).

## Kill-switch / halt-flatten legs

- The kill-fire rehearsal leg (DD>15% halt, entries blocked after halt, flatten
  via ORDER_CLOSE) was last proven on the device plane (v55/v56.1 canonical PASS,
  activation package LOCKED since). Sandbox re-run of that leg is NOT available
  without the device broker path — disclosed honestly; package stays LOCKED;
  nothing is re-certified beyond the rc=7 + mock-chain legs above.

## Invariants re-asserted

- mode_all_mock; forward_counters_touched=false; counters EXACT
  fwd=9/demo=0/hist 8,125,655 never_summed; rc=7 LOCKED; no orders.

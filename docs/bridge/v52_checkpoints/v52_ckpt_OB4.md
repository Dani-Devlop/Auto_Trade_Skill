# PHASE 5A (v52) OB4 — PARITY MINER==EXECUTOR/JOURNALER (on-chain + confirmatory)

## On-chain parity (new, test-pinned)
`tests/test_v52_ob_confluence.py::test_parity_journaler_equals_lib`: for every
crypto signal row the journaler verdict MUST equal a direct
`v52_onchain_features.last_feature_before` join on identical inputs (PASS).

## Confirmatory (BE1) parity
Executor binding reuses the miner's implementation by construction (executor
source verbatim: "IDENTICAL implementation the BE1 round-3 miner ran (parity by
construction)"); spec sha16 fail-closed assert keeps base verbatim; counters
frozen-namespace; no miner drift possible without sha16 assert failing.

## Suite status
OA3 (9 tests) + OB (7 tests) = 16 new tests ALL PASS sandbox-side (canonical
suite count updates at OH1 to 724 + v52 pins = target ≥724/0).

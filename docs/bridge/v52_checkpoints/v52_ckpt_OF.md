# PHASE 5A (v52) OF — PORTFOLIO/RISK + RED-TEAM + CHAOS/DECAY + DATA/REPRO/GOV/SEC/OPS

## OF1 ledgers+correlation+cluster: DEFER (honest)
33 cells / 339 rows pulled; max pairwise overlap days = **4** (best pair
V10-017853 x V10-019311) << 20-day unlock bar → matrix/HRP/BL computation would
be fabricated (v53.2 3M IC5 fabrication-guard precedent). Overlap-days counter
accrues; matrix computed mechanically at bar. Artifact:
data/battery/v52_of1_correlation.json. HRP/BL DEFERRED verbatim; REFUSE
diagnostics unchanged (3 blockers carried: first-confirm / pass-set / overlap).

## OF2 ruin MC fresh (BUILD-ONLY, non-governing) — 10k t(3) fat-tail
Pool: 339 R-rows (33 cells, mean +0.2382R, wr 53.1%) — grew from v54's 322.
Conventions verbatim (0.25%/trade, 4x horizon, $3k): p_ruin50 **3.7%**,
p_ruin_full 0.04%, **p_dd>=15% 86.0%** (maxDD-path convention — more
conservative than v54's 1.31% end-window convention; BOTH disclosed), ES1%
$1,011.61, CVaR5% DD 67.4%, stress-2x p_ruin50 **100%**. GOVERNING: REFUSE
(R10 structural-empty universe, carried p_ruin 0.9084); capital LOCKED;
TINY-SIZE-ACK owner-gated. Artifact: data/battery/v52_of2_ruin_mc.json (1.9s).

## OF3 red-team (sandbox-side, guards reject)
NEW test_v52_of3_redteam.py 6/6 PASS: A1 future-dated feature never returned;
A2 duplicate-ts determinism disclosed; A3 stale fail-closed; A4
provenance-less audit survives; A5 poisoned NaN/empty passed through with
documented consumer-guard contract; A6 zero-sign trap (0.0 confirms neither
side). Device-side red-team re-drills: PENDING_DEVICE (carried v48F PASS +
v54 ZG1 REJECT-ALL verbatim).

## OF4 chaos kill-drills: PENDING_DEVICE (honest)
Carried proofs cited verbatim: v48F 3 drills PASS (counters byte-stable, binds
survive) + v54 ZG2 4 drills + pusher auto-restart verified. Device dark → no
re-run claim (NO fake green).

## OF5 decay monitor + retirement pre-registration
F-001 dd 14.86 vs 15.0 bar margin 0.14 — DD-breach retirement PRE-REGISTERED
(fires verbatim at checkpoint crossing; no owner word needed — declared in the
bar; monitor hourly via autofire+v52_gatemon). A V10-017853 dd 28.25 →
prestaged-REJECT armed (R50). SPA-fail GC SERIES-PENDING carried.

## OF6 data/repro/broker/safeguards/gov/sec/ops
- DATA: on-chain provenance chain + quarantine policies committed (OA3);
  forward ledgers pulled consistent (339 rows).
- REPRO: sandbox rebuild parity shown by held-out replay reproducing staged
  lineage (9/9 staged bases recovered); device bit-identical miner re-runs
  carried (v54 ZE4 verbatim); device re-proof PENDING_DEVICE.
- BROKER/SAFEGUARDS: carried LOCKED (v54 ZH2); live broker feed evidence
  carried (v54 ZF5: XAUUSD spread 16.52, latency 55.9ms); re-drill PENDING_DEVICE.
- GOV: model inventory sha-pins carried (38+138, v54 ZG4); change-control:
  every v52 code artifact committed BEFORE use (OA/OB prereg + script-frozen
  method disclosed).
- SEC: readiness verified carried (v54 ZG5 health-only NO-rotation;
  ROTATE owner-gated); v52 wrote NO secrets anywhere; sshd key-only carried.
- OPS: supervisor programs v52_onchain + v52_confluence + v52_gatemon added
  WITHOUT touching pipeline_loop children (uptimes preserved at wire time);
  DEVICE_DARK from ~10:38Z — children supervisor-managed (expected alive);
  UNVERIFIABLE_DARK until SSH returns (3H precedent).

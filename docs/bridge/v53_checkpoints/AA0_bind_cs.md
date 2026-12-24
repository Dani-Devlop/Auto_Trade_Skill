# v53 AA0 — BIND CS (18 cells, R162 accrual-only)

- Phase: PHASE 4A (v53), mission AA0. Owner word (v53 message 2026-12-24, verbatim): `BIND CS`.
- Spec: `data/preregistration/trackcs_cells_v52.json` sha16 `8f0bb143e9fe5843` (device==sandbox byte-identical).
  18 BH-FDR survivors of the v52.1 ZG1 C-series mining N=1024 (prereg sha16 `7d849fcaaf04ba03`, AMENDMENT-1
  committed `49d077b` BEFORE the run; gates tuple frozen 50/1.5/1.2/15/1.5/0.05/0.05/1234).
- Shared predicate module `scripts/v51_families_q.py` sha16 `7063dcdb844f4644` device==sandbox (parity by
  construction with the ZG1 miner, now also parity-VERIFIED).

## Bind mechanics (lesson-26 mechanical bind, AS/AT/AU precedent)

1. Deploy 1 (`scripts/z4a_aa0_bind_cs.py`, backup `v14_executor.py.pre_v53aa0_20261224T135920Z`, atomic tmp+replace):
   - CS spec block + `TRACK_CS_*` ids/map/UNBOUND start; `_track_cs_keep` = `ffq.fam_cond` passthrough over the
     Track AS feature cache (identical series needs); `_track_cs_scenarios` registry-copy pattern;
     select_scenarios meta+appends; cycle-loop CS filter (UNBOUND => trades=[]); fwd ledger dict; pools dict;
     attribution chain (`track_cs` before else); m-fields; counters + note; composition log `CS %d` +
     `cs_bound=%s`; `_V52_DERIVE_M15_IDS` extended (harmless: FX m15 uses direct m15 stores).
   - All 11 anchors matched exactly once (fail-closed); py_compile OK. New sha16 `4427483b9bcada17`.
2. R159 regression tests BEFORE deploy: `tests/test_v53_cs_bind.py` — 8 passed / 0 failed (sandbox staging on the
   byte-identical device file; parity test is argument-order sensitive with real synthetic series + `_ind`,
   non-vacuousness asserted >=10 non-None cells).
3. First post-patch cycle observed verbatim in device executor.log:
   `2026-12-24T14:01:14Z v14 executor: 338 scenarios (... / AS 18 / AT 2 / AU 1 / CS 18 / ...), cs_bound=UNBOUND, ...`
   — composition **320 + 18 = 338** verbatim; no traceback; pre-patch cycles 13:56:25Z/13:58:34Z still 320.
4. Deploy 2 (`scripts/z4a_aa0_pin.py`, backup `v14_executor.py.pre_v53aa0pin_20261224T140211Z`): pinned
   `TRACK_CS_FORWARD_START_UTC = "2026-12-24T14:01:14Z"`. Verified next cycle 14:03:23Z shows
   `cs_bound=2026-12-24T14:01:14Z`. New executor sha16 `47db20da8ef02d41`.

## Post-bind state (14:05Z, verbatim)

- `counters.json`: `track_cs_trades_forward = 0`; `track_cs_cells_forward = {"TRACKCS-003": 0, "TRACKCS-004": 0}`
  (XAUUSD m15 cells: series present, zero entries since bind so far); `track_cs_note` embedded (R158 accrual-only,
  forward-gated promotion, never summed with historical 8,125,655).
- Cells ledger rows for all 18 TRACKCS ids; FX/metals/indices cells disclose
  `"insufficient forward/context bars yet"` (fail-closed, zero accrual) until AA1 data backfill lands.
- Counters monotonic (idempotent recompute); kill-switch armed (halt-before-consume, `active=false`); rc=7 LOCKED;
  no real orders (V8); no scheduled tasks (R97); honest zero 8,125,655 untouched.

## Discipline

- R162 accrual-only binding: promotion STILL requires frozen forward gates R142/R145 on LIVE counters; SPA-fail =>
  SERIES-PENDING; no backtest promotion; no auto-promotion.
- R159 hotfix discipline honored: backup -> patch -> py_compile -> regression tests -> deploy -> observe healthy
  cycle -> pin -> verify. Rollback path: the two `pre_v53aa0*` backups on device.

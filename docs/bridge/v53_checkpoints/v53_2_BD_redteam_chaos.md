# v53.2 BD1-BD5 — RED-TEAM/CHAOS/DECAY + DATA/REPRO + BROKER/SAFEGUARDS + GOV/SEC/OPS

## BD1 RED-TEAM re-run incl gap-guard/backfill — GUARDS REJECT (fresh probes this cycle)

1. **POISON probe (fresh)**: fabricated malformed store file (context/poison_probe_v53_2.csv.gz with
   non-numeric ts rows) → executor `load_forward_series('POISON','h1',0,260)` → **None (fail-closed
   REJECT)**; probe file removed after; no store mutation.
2. **LOOKAHEAD/ALIGNMENT probe (fresh, full scan)**: all 38 yah_*_context store files (95,321 data rows +
   7 header rows): intraday 87,414 rows → **28 off-grid** (SPXUSD h1 4, XAGUSD h1 12, XAUUSD h1 12) —
   PRE-EXISTING v51-upload rows (BEFORE the AA1 window; disclosed verbatim in v53 AE1; unchanged);
   **AA1-window rows (ts >= 2026-12-24T14:18:02Z): 0 off-grid** → the AA1 backfill's own appends are
   100% closed-aligned; NO lookahead introduced by the backfill (R48/R161 guards held). d1 7,907 rows →
   4,448 off-grid = Yahoo d1 session-open semantics (DISCLOSED convention, carried; not a defect).
3. Dedup-by-strict-increase + per-file sha256 provenance: carried (AA1 + AE4).
4. rc7-bypass/mirror/poison/orphan family: rc7 re-proved twice this cycle (BB2); no orphan processes
   (chaos drill below); mirrors separate namespace.

## BD2 CHAOS kill-drills — PASS (fresh drill)

- Fresh drill 2026-12-24T16:2xZ: executor child (pid 63340) killed -9 mid-stream → supervisor respawned
  (new child pid 63447; parent 50038 healthy) → next cycle ran normally; **counters.json md5 IDENTICAL
  before/after (d6569c1c994a809eb177cd270e14e505)** — idempotent recompute byte-proof. No OOM; binds
  survived (cs_bound pinned through the drill). Carried: 6 real kill/restart drills + v53 AE2 drill.

## BD3 DECAY MONITOR + LIFECYCLE LEDGER

- Decay monitor armed, LIVE-CROSS-ONLY; no decay crosses this cycle. Pre-reg decay-retirement machinery
  unchanged (retire on DD-breach + gate-fail, verbatim; A-017853 prestaged, C-cells/K-001 executed).
- LIFECYCLE LEDGER: CS ACTIVE (bound 14:01:14Z); AS/AT/AU ACTIVE (11:05:24Z); BE1-001..003
  INERT_UNBOUND (enqueued this cycle); C V10-019296/V10-022762 RETIRED (R99 frozen); K-001 RETIRED
  (R107); B pool RETIRED (owner word v38, frozen n=35); AP HELD.

## BD4 DATA INTEGRITY (R164 re-verified) + REPRO + BROKER REALISM + LIVE SAFEGUARDS

- Data integrity: fetch_coverage_v53aa1.json fresh (per-symbol store spans; bnc_* m1 13 files/symbol,
  span 11.92d, staleness 0.06h; yah_* context stores fresh); reconcile re-run this cycle: OK — shadow n=47
  fwd=22 res=116 broker_bal=3000.0, **MISMATCH=0** (read-only; counters-namespace monotonic).
- REPRO: executor recompute byte-identical (fresh chaos md5 proof above).
- BROKER REALISM: MT5 DATA-ONLY (EA bridge 15557 alive; terminal64 attached; SYMBOLINFO digits/point
  verified via snapshot; spread snapshots flowing; cost_model_broker.json formula carried). Demo-vs-live
  divergence monitor: armed data-side (spread snapshots + reconcile broker_bal compare); demo orders
  remain 0 without owner word.
- LIVE SAFEGUARDS: locked (rc=7; no live path in the process at all; kill-switch armed; pre-trade risk
  checks proven in rehearsal journal invariants).

## BD5 MODEL INVENTORY + GOV/SEC/OPS

- Model inventory: v52.1 ZF5 + v53 entries + v53.2 additions: Track BE1 (3 cells INERT, staging spec
  trackbe1_cells_v53_2.json, prereg sha16 7299a1db3f1afdb8, commits 85118dc/d348558), production-check
  pin fix (backup pre_v53_2pin_<ts>), conftest test-isolation fix (tests/conftest.py, commit 9ee30b6,
  tests-first disclosed).
- Change-control: R159 hotfix discipline held (backups + verbatim evidence + tests-before-deploy for the
  pin fix; conftest verified by full-suite re-run 713/0).
- Rotation: NO ROTATE (owner word standing). Watchdog/supervisord unchanged; log rotation + disk quota:
  cells live tail ~18.9MB < 100MB budget; host disk 914GB free; selfcheck re-run: anomalies=0
  (hb=21 m1=19 gaps=3677 cells_tail=229).

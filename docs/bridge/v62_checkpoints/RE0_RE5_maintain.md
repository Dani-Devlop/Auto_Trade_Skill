# v62 RE0-RE5 — MAINTAIN ALL — 2026-12-29 cycle

## RE0 — Tests + pins + parity + PERF

- **Canonical full suite: 873 passed / 0 failed in 273.66s** (canonical scope: tests/ minus the two standalone scripts test_merge_integrity_v39.py + test_paths_v39.py which carry module-level sys.exit and run standalone — v39.1 precedent carried).
- **12 NEW boot-bundle pins (tests/test_boot_bundle_v62.py): 12/12 PASS** — **combined full-suite re-run INCLUDING pins: 885 passed / 0 failed in 278.20s** (governing bar >=873/0 KEPT and RAISED; single-run evidence, 2026-12-29).
- Parity miner==executor: engine parity pins unchanged (v561 completed-bar parity suite inside the 873); RA/RB touched no strategy code.
- PERF: no OOM — suite green; the 60MB device rotation + ZA1 90MB repo tail-rotation guards hold the cells/postmortems stores bounded (postmortems dup-append defect tracked in RC0/I-62.4 — GH side safe, device-side dedup fix open).
- Pins added this cycle: boot bundle (12). NO existing test modified (additive-only).

## RE1 — Rubric honest recompute

- Canonical carried rubric scripts/v471_rubric.py: **88.5 UNCHANGED** (R54 recompute-as-no-op: zero new COUNTED evidence — sandbox-side verifications earn NO rubric credit per the R89 zero-device-credit precedent; rubric artifacts committed: reports/v471_rubric.json + v321_rubric.json [77.0 legacy two-week rubric, informational only]).
- No inflation: the 12 new pins are infrastructure tests, not counted evidence; rubric band reconciliation KEEP BAR carried.

## RE2 — Push-gate + secret scan + audit chain

- **Push-gate origin<=10min: PASS** — device pusher cadence measured 5.0-5.1 min per checkpoint (12-commit sample, max gap 5.1 min); sandbox mission commits interleaved (1.2-3.1 min gaps).
- **Secret scan: CLEAN (2881 tracked files, 0 hits)** — canonical scripts/secret_scan.py.
- **Audit chain: VERIFIED 154 entries** (canonical verify ok=true; seq153 appended this cycle; repo-authoritative R132 mirror guard intact).

## RE3 — Dashboard v4 + playbook + taxonomy

- Dashboard v4 rebuilt (v52_dashboard_v4.py): docs/dashboard/index.html + mirror + snapshot (sha16 fcea730abbd865af) — fresh n/trades/rubric/audit digest.
- Playbook **v21 -> v22**: section 30 v62 addendum with 5 verbatim failure-atlas entries (I-62.1 inbound-plane death w/ live egress + DEVICE_SSH_DARK vs DEVICE_DARK label discipline; I-62.2 device-ephemeral fixes regress => repo-owned bundle rule; I-62.3 executor output stale while rc=0 — rc=0 necessary-never-sufficient; I-62.4 logging without dedup grows unbounded; I-62.5 repo mirror tail-rotation can desync cells last-rows vs counters — mirror-artifact class, device reconcile stays canonical).
- Taxonomy = the failure-atlas additions above (no separate file; single source of truth in playbook).

## RE4 — Portfolio / risk refresh

- Canonical recompute (v321_lc_portfolio.py): **p_ruin_10k_at_cap 0.9061, refuse_stands=true** — REFUSE governing UNCHANGED (identical to v58 FD1 carry; heat gate null; not a re-shop, verdict refuse either way per frozen rule). CAPITAL stays LOCKED.

## RE5 — Red-team + chaos

- Red-team pins: **27/27 PASS** (tests/test_v49_we_redteam.py + test_v541_guardrails.py: poison/lookahead/stale classes).
- Six-F adversarial chaos generators: **19/19 PASS** (-k 'sixf or chaos').
- Crash-safety properties of collector/executor (resume-safe, idempotent recompute, no-drift) remain pinned in test_v14_service/test_v14 within the 873.
- Device-side chaos drill (kill collector/pusher on the live device => recover, counters intact; v58 FD3 wrapper self-heal precedent): **PENDING_DEVICE** (SSH dark) — not simulated sandbox-side (R51/R52); the RB1 watchdog + wrappers are the committed recovery path for the device-side drill.

**RE verdict: all six RE items executed or honestly device-gated; bars KEPT (873->885), rubric 88.5 unchanged, REFUSE stands, secret-scan CLEAN, audit 154 verified.**

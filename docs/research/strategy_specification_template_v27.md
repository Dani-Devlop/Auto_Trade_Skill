# Strategy Specification Template v27.1 (for the eventual promoted strategy)

Purpose: the promotion path (B9/V8) requires a single, complete, auditable specification of the
strategy that passed the FULL forward bar. This template fixes the slots and the discipline that
fills each one, consolidated from the 42-anchor learning program, lessons 1–24, and the v10–v27
artifacts. Fill EVERY slot; "N/A" must be justified, never silent.

## 0. Identity

| slot | content rule |
| --- | --- |
| strategy name + version | semver; version bump ONLY on V8 promotion |
| primitive + exit_family + dir | verbatim family_id from registry (no param edits post pre-reg) |
| source pre-reg | path to committed pre-reg JSON + its gate artifacts |
| sha provenance | sha256-12 of the data series every verdict was computed on (lesson 23) |

## 1. Entry logic (attribution-proven)

| slot | content rule |
| --- | --- |
| primitive semantics | indicator definitions verbatim (engine-semantics disclosures, e.g. Track A's EMA20-not-EMA25 note) |
| session / regime / intel gates | registered values + the structural note that regime-gated cells are single-regime by construction |
| attribution proof | shuffle-leg result (shuffle pf & expR vs base; lesson 20) + shift1 + params ±20% + OOS halves |
| what the edge IS | one sentence: what information the entry uses (e.g. ADX-gated 3-rules trend alignment on silver m30) |
| what the edge is NOT | beta/exit-structure statement (lesson 20) — mandatory honesty slot |

## 2. Exit logic (semantics disclosed)

| slot | content rule |
| --- | --- |
| exit family | exact replay semantics INCLUDING absence semantics (lesson 21: be1r_t has no SL — state the loss tail explicitly) |
| measured loss tail | p5/median/p95 of R from forward trades (not the nominal 1R) |
| time/holding caps | bar counts + 400-bar cap behavior |
| costs | per-symbol cost model + measured broker spread (calibration only) + 0.5/1/2x sensitivity |

## 3. Sizing and portfolio (B6 spec binding)

| slot | content rule |
| --- | --- |
| rung_frac | pre-registered value only (0.10% Track A/E convention); exact-walk DD headroom (AD-016) |
| loss-tail sizing | rung × measured p5 loss ≤ daily-loss budget share (B6 math) |
| portfolio controls | max open 3, daily 1% halt, kill-switch, dedupe — B5 module reference |
| correlation note | measured pairwise ρ at registration + refresh cadence (B6 §2) |

## 4. Validation record (P1–P5 + B4 hardening)

| slot | content rule |
| --- | --- |
| P1 structural | no lookahead / monotonic timestamps / gap handling / no-survivorship statement |
| P2 costs | 0.5/1/2x table (expR + PF at each) |
| P3 robustness | shift1 / shuffle / sub-period halves / ±20% params table |
| P4 coverage | regimes + sessions (set-level for gated cells; structural caveat) |
| P5 statistics | PSR_no_deflation, DSR disclosed at ALL granularities (never hidden), MinBTL, BH-FDR with disclosed N, CSCV-PBO at set level (lesson 24) |
| walk-forward | purged+embargoed K-fold map (≥5/6 folds positive rule) |
| multiple-testing | N tested, N rejected, family-wise context (v11 granularity N_confirm=99 / N_cell=19324 / N_global=29586) |

## 5. Forward record (the ONLY promotion evidence)

| slot | content rule |
| --- | --- |
| forward_start | exact epoch; per-track; nothing retroactive (never summed with historical 8,125,655) |
| cell ledger | per-cell n/WR/PF/expR/DD at rung, per-cycle snapshots (cells_v14.jsonl path) |
| verdict gates | n≥30 per cell before any verdict; n<30 = VARIANCE |
| FULL bar evaluation | WR≥0.55, PF≥1.5, DD≤15% at rung, costs incl + 2x, ≥200 occ, ≥2 symbols, ≥2 regimes — on FORWARD returns |
| statistical confirmation | PSR at pre-reg N_confirm on FORWARD returns only (AD-017); DSR on forward data disclosed |
| retirement log | R1–R6 firings verbatim (retired cells stay retired; R12 no revival) |
| gap backfills | pause-gap backfill entries count + still_forward flag (disclosed, never silent) |

## 6. Deployment ladders (R11)

| stage | entry condition | evidence slot |
| --- | --- | --- |
| Stage0 paper | NOW (default) | executor counters (no orders, rc=7) |
| Stage1 demo-real | FULL forward bar pass AND owner word CONNECT MT5 | B5 gate opens (pass_set>0 set by V8 path) |
| Stage2 demo campaign | ≥1000 demo trades or ≥30 days | WR60–70 / PF≥1.5 / DD≤15 measured on demo journal |
| Stage3 live | owner word CONNECT LIVE only | separate gate flag; never auto-live |

## 7. Monitoring and operations

| slot | content rule |
| --- | --- |
| device self-check | v27_selfcheck.py checks list + anomaly alert wiring (B7) |
| auditor cadence | SFTP-fetch → commit → weekly TG; counters monotonic + historical-constant checks |
| loss post-mortems | per-trade when trades files exist (n≥30); anatomy refresh per cycle (B3) |
| kill-switch drill | armed-state test at every stage transition (B5 tests as template) |
| change control | device = codeload tarball refresh via boot_restore one-liner; repo = commit+push with verbatim messages |

## 8. Honesty contract (non-negotiable slots)

- Every number traces to a committed artifact; UNTESTED is labeled UNTESTED.
- Negative results are recorded verbatim (Track D grid 0/20; B1 0/5; deferred experiments stay
  deferred until their harness proves itself — lesson 22).
- No bar lowering; no retroactive pre-reg edit; new hypotheses = new pre-reg through the gate.
- PASS SET=0 until the FULL forward bar passes on forward data; promotion = V8 mechanics
  (StrategyAfterPassedBackTest row+block, version bump, README, test_validated green, 2 final).

# StrategyAfterPassedBackTest.md — EXECUTABLE PASSED-STRATEGY REGISTRY (v9 F6)

Contract (v9 F6): EVERY strategy that passed the backtest bar is registered
here with exact entry/exit/SL/TP/layer plan/sizing/session/gates, source cites,
evidence cells, metrics, version and run ids. **ONLY strategies present in this
file may vote (G9) or execute** — `tests/test_validated.py` enforces that the
promoted set in code matches this file, and `strategy-library/validated.py`
loads its pass-set at runtime. Learned4BookAfterBackTest.md remains the
research ledger; this file is the executable registry. Update on every
promotion / retirement / adaptation-repass.

## PASS SET: **0 STRATEGIES** (honest zero — 2B + 2B-EXT, 2026-12-11)

No strategy has ever passed the promotion bar:

> WR >= 55%, PF >= 1.5, DD <= 15%, costs included, >= 200 occurrences,
> >= 2 symbols AND >= 2 regimes.

An empty pass-set is an allowed, honest outcome. NOTHING votes or executes.
Paper/demo trading may still run for research via the standard pipeline, but
G9 consensus cannot include validated strategies while this table is empty.

## Evidence chain for the zero (traceable artifacts)

| run | date | real replays | survivors -> verdict |
| --- | --- | --- | --- |
| 2B stage-1 screen | 2026-12-10/11 | 4,272,580 | 2,321 cells -> **0 survivors** (expected-max factor 3.937 disclosed at N=2321 trials) |
| 2B-EXT stage-1 (intel-gated r2) | 2026-12-11 | 3,853,075 | 2,321 cells -> **20 CGATE survivors** |
| 2B-EXT stage-2 full matrix | 2026-12-11 | (incl. above) | 2,060 cells -> **0 CANDIDATES: all 20 RETIRED** (WR 0.255-0.381, PF 0.819-0.948, DD 57.8-99.8%) |

- Cumulative REAL replay trades: **8,125,655** (2B 4,272,580 + EXT 3,853,075).
  Monte-Carlo equity paths: 10,000 — counted SEPARATELY, never summed.
- 2B-EXT r2 intel gates: `__FGATE` (measured Binance funding p90-contra, crypto)
  produced 0 stage-1 survivors; `__CGATE` (COT TFF leveraged-money z-align,
  FX/metals) produced 20 stage-1 survivors, every one of which FAILED the full
  matrix at stage-2 (sub-period instability + full-grid cost decay). Verdict
  evidence: `data/battery/cells_ext1.jsonl`, `cells_ext2.jsonl`,
  `battery_report_ext.json` (DSR/MinBTL/shock/AR1 per scenario),
  `survivors_ext.json` (prune bar verbatim).
- Cost basis: crypto = MEASURED Binance funding history (positive-funding-only,
  conservative) + assumed spread/comm/slip; FX/metals/CFD = assumed session
  table (histdata bid-only; MT5 broker calibration pending 2C-C4).

## Registry table (populate ONLY on promotion; one row per passed strategy)

| id | version | run_ids | symbols | TFs | session | direction | entry trigger | exit / SL / TP | layer plan | sizing rule | gates required | source cite | evidence cells | WR | PF | DD% | n | verdict date |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| (none — pass set is honestly zero) | | | | | | | | | | | | | | | | | | |

### Per-strategy registration template (keep this structure verbatim on promotion)

```
### <id> v<version>
- run_ids: <battery run ids + trades sha12 list>
- symbols/TFs/session/direction: ...
- entry trigger (exact): ...
- invalidation / SL (exact): ...
- TP / exit rules (exact): ...
- layer plan: ...
- sizing rule: ...
- gates required (self >= 8/11, external >= 9/11 + G12): ...
- source cite: learned anchor page/figure ids OR agent_derived label
- evidence cells: cells_ext*.jsonl paths + sha256_12
- metrics (cost-incl): WR / PF / DD% / n / quarters / symbols / regimes
- DSR / MinBTL / PBO / shock / AR1: ...
- retirement conditions (pre-registered): ...
```

## Update protocol

1. Promotion requires the full B6 bar + DSR/MinBTL/PBO disclosure + ±20%
   perturbation stability + >=2 symbols AND >=2 regimes, all cost-inclusive.
2. On promotion: append the row + per-strategy block; bump version; update
   README validated tables; `tests/test_validated.py` must pass with the new
   set; then commit + push.
3. On retirement/adaptation: mark the row RETIRED with date + reason; the
   strategy stops voting immediately (validated loader reads this file).
4. Adaptations that touch user locks (SL/TP/TF/session/layer ratios) are NEVER
   self-applied — they are proposals to the owner (v9 F10).
5. NEVER lower the bar; NEVER fabricate metrics; honest zero is always allowed.

# v27.1 B6 — Portfolio / risk specification (multi-pass future, pre-commitment)

Status: SPEC (no active multi-pass portfolio exists; PASS SET=0). This doc PRE-COMMITTES the risk
framework so that if ≥1 candidate passes the FULL forward bar, execution wiring is deterministic,
not improvised. Numbers trace to committed artifacts (B5 module, B2 gate, B4 hardening).

## 1. Position sizing (per trade)

- Rung ladder: 0.10% (default, Track A convention, owner v13 word) to 0.25% (upper rung), step
  confirmed by exact-walk DD monotonicity at rung (AD-016). User cap 1% (Amendment A basis).
- Promotion-time rung = the pre-registered rung of the passing track (Track A 0.10%; Track E cells
  0.10% per trackE_v27.json). NEVER sized above the pre-registered rung (R10).
- Loss-tail consideration (B3 engine-semantics discovery: be1r_t has NO stop-loss exit — losses ride
  to the 24-bar time stop; Track C measured p5 = −6.32R): at 0.10% rung a −6R trade costs 0.60%
  equity; three simultaneous such trades = −1.8% equity (worst-tail cluster). Daily-loss halt at 1%
  (B5 RiskManager) caps the day. 0.25% rung is permitted ONLY after forward DD evidence at 0.10%
  supports headroom (never before; R10).

## 2. Cross-candidate correlation (measured on B2 OOS per-trade series, v27 hardening artifacts)

Pairwise correlations (truncate-to-min-length alignment — disclosed approximation; per-trade series
are event-time, not clock-time):

- Registered 5 Track E cells: |ρ| ≤ 0.42 across all 15 pairs; notable: V10-002209↔V10-005713 +0.32
  (both XAUUSD range-gated — the only same-regime pair), V10-023912↔V10-016567 −0.42 (DIVERSIFYING).
  Conclusion: the registered set is genuinely diversified (no hidden same-bet duplication; the
  duplicate pair V10-016321/V10-016567 ρ=+1.000 was reduced to one registration for exactly this reason).
- Track A/B forward cells: per-trade forward series not yet saved (n<30 → trades_file=null by
  executor convention). Correlation vs Track E is UNMEASURABLE until forward trades files exist —
  disclosed; will be measured per-1k or at n≥30 whichever first.

## 3. Portfolio-level controls (locked by B5 module; wired at ladder stage ≥1)

- Max simultaneous open positions: 3 (RiskManager).
- Max daily loss: 1% equity → day halt + auto kill-switch arm; disarm requires owner word.
- Kill-switch: armed state persists; halt-all overrides every other check (B5 tests cover).
- Order journaling: tamper-evident JSONL (seq + prev-hash chain) for every gate/risk/order event.
- Dedupe: one position per symbol; one execution per signal dedupe_key (idempotent).
- Gate: rc=7 until pass_set>0 AND owner CONNECT MT5 AND demo ladder stage ≥1; live ONLY at stage 3
  (R11 ladder: Stage0 paper NOW → Stage1 demo-real on FULL forward bar pass + owner word → Stage2
  ≥1000 demo trades or ≥30 days with WR60–70 / PF≥1.5 / DD≤15 → Stage3 live only on owner CONNECT LIVE).

## 4. Aggregate DD control (forward, multi-pass future)

- Portfolio paper sim (executor's portfolio_sim, A+B today) remains the aggregation engine; Track E
  joins the portfolio sim ONLY after its own per-cell n≥30 gate (mirrors Track A/B unlock; no new
  pre-reg needed for aggregation — mechanics pre-committed here).
- DD budget at 0.10% rung: campaign kill line −15% (FULL bar), soft review line −8% (owner-visible
  TG marker, no automatic action beyond reporting).
- New pre-reg addition to the portfolio: requires the same R13 gate (P1–P5 + BH-FDR at the enlarged
  set N) + B4 hardening rule (≥5/6 purged-WF folds positive + CSCV-PBO recomputed at enlarged N).

## 5. What this spec does NOT do

- Does not enable any order path (B5 module locked; PASS SET=0).
- Does not change any bar, rung, or pre-reg (R10).
- Does not measure Track A/B↔Track E forward correlation before the data exists (no fabrication).

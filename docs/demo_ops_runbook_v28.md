# v28.1 D5 — DEMO-OPS RUNBOOK (BUILD-ONLY, LOCKED; owner word: BUILD DEMO-OPS LOCKED)

Status: **LOCKED** — rc=7 until pass_set>0 AND owner word `CONNECT MT5` AND ladder
stage>=1 (R14/R16/R11). Unit-tested with MOCK transport ONLY (22/22 PASS; no sockets,
no MT5, no real orders). Nothing in this runbook is enabled.

## Module

`scripts/v28_demo_ops.py`:
- `OrderGate` — rc=7 unless pass_set>0 + CONNECT MT5 word + stage>=1 + kill-switch armed
- `DemoOpsRunbook` — pre-trade checklist (below)
- `PaperToDemoTransition` — blocked transition raises LockError in every locked state
- `KillSwitchHarness` — one-command HALT + FLATTEN-ALL, tamper-evident JSONL journal
  (seq + prev-hash chain; resumes across runs; verified)

## Pre-trade checklist (ALL must PASS before any future order)

1. **Order gate**: pass_set>0, CONNECT MT5 word recorded, ladder stage>=1, KS armed
2. **Spread cap** (broker quotes): FX_major <= 1.5 bps, FX_cross <= 2.5, XAUUSD <= 4.0,
   XAGUSD <= 8.0 — else NO trade (measured thresholds from v24 cost calibration era,
   tightened 50% for demo)
3. **Session open** for the symbol (no weekend/rollover entries)
4. **Risk headroom**: daily loss < 1.0% halt, open positions < 3 (B5/B6 constants)
5. **Kill-switch armed** (self-check daemon + manual harness both functional)

## Slippage / fills

- Tolerance (reject-and-log if exceeded): FX_major 1.0 bps, FX_cross 1.5, XAUUSD 3.0,
  XAGUSD 5.0 — measured against the pre-reg bar (0.10% rung absorbs <= 0.5 bps silently)
- Partial fills: journal every partial; never chase (no re-quote orders in v28 engine);
  the trade is recorded at the FILLED volume only
- No gap modeling is assumed anywhere in the paper engine — demo will MEASURE actual
  slippage and the journal keeps the paper-vs-demo delta for the Stage2 review (>=1000
  trades / >=30d / WR 60-70 / PF>=1.5 / DD<=15, R11)

## Reconnect logic (demo stage)

- MT5/bridge drop: executor enters SAFE_HOLD (no new entries, positions kept, broker
  M1 age monitored); reconnect => re-sync positions from broker state, journal the gap
- >2 reconnects in 1h or bridge age > 15min: kill-switch HALT (manual review gate)
- State on persistent volume; executor recompute semantics make restarts drift-free

## End-of-day flat option

- Configurable EOD-FLAT: at 21:55 UTC flatten all (FX/metals session gap protection);
  DEFAULT OFF for demo stage 1 (be1r_t holds to 24-bar time stop — EOD-flat would change
  strategy semantics = NEW pre-reg only, R15). Documented so the owner can choose at
  CONNECT MT5 time.

## Kill-switch harness

- `KillSwitchHarness.halt_and_flatten(reason)` — one command: HALT (no new orders) +
  FLATTEN-ALL + tamper-evident journal (HALT + FLATTEN_ALL events, hash-chained)
- Journal verification: `verify_journal()` recomputes the whole chain
- Mock-tested: halt sets flag, all positions flattened, new orders raise LockError,
  chain verifies — 22/22 PASS

## Transition sequence (paper -> demo, executed ONLY after owner word)

1. Verify FULL B6 forward bar pass on the candidate (C9/D10) — pass_set>0
2. Owner word `CONNECT MT5` recorded in the decision log
3. Initialize order journal (empty, seq=0), arm kill-switch
4. `PaperToDemoTransition.transition()` — returns stage record or LockError
5. Demo rung = 0.10% (B6 ladder), max open 3, daily 1% halt armed
6. First 20 demo trades: manual review gate before continuous operation

Cross-refs: B5 module (v27.1, 32/32 mock), B6 portfolio/risk spec, C4 tail accounting,
R11 demo ladder. Everything stays rc=7 until the promotion + owner words arrive.

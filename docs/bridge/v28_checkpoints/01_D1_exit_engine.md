# v28.1 D1 — EXIT-ENGINE RESEARCH (owner word: AUTHORIZE EXIT-ENGINE RESEARCH)

## Root cause of the v27.1 `UNRELIABLE_DEFERRED` be1r_sl discrepancy (RESOLVED, verbatim)

v27.1 B3 deferred with: "OOS count discrepancy 187vs388/85vs237 unresolved in 3 bounded
attempts". v28.1 root-caused it in one run, code-verified:

1. **LEV_CAP entry skip**: `v10_battery.replay_fast` skips entries with
   `RISK/risk_ret > LEV_CAP` (RISK=0.01, LEV_CAP=10.0 -> risk_ret < 0.1% skipped). The
   v27.1 variant replay did not replicate this skip. On tight-stop TFs (XAUUSD m15 1.5*ATR
   stop ~ 0.1% of price) the engine skips roughly HALF the entries -> variant took 388
   "trades" where the engine takes 187.
2. **BE stop-move**: the engine's be1r_t branch sets `st = entry` at MFE>=1R, but the
   generic SL-execution branch EXCLUDES be1r_t — so the BE flag is a NO-OP (no exit ever
   executes at entry). The v27.1 variant also never executed BE, but kept st=-1R pre-BE
   (a different, inconsistent semantic).

**Verification leg**: engine base fresh OOS == battery v10_cells OOS n on ALL 4 cells
(187 / 121 / 26 / 85) and full n (713 / 545 / 103 / 531) — the BASE was battery-faithful
all along; only the variant replay was wrong. Root cause closed.

## Variant results (OOS = last 25% window, battery convention; costs = CostEngine real)

Pre-committed thresholds (written before the run): MATERIAL_TAIL = p5_R >= base+2.0 AND
worst_R > base worst_R; EDGE_RETAINED = expR >= 0.6*base AND PF >= 1.0 AND WR >= base-0.10.

| cell (sym/tf) | variant | n | PF | expR | p5 | worst | mat | edge |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 017853 XAUUSD m15 | base | 187 | 1.454 | +0.470 | -4.89 | -10.24 | — | — |
| | cap10 | 187 | 1.047 | +0.040 | -1.95 | -8.51 | Y | N |
| | cap12 | 187 | 1.235 | +0.209 | -1.98 | -8.51 | Y | N |
| | cap15 | 187 | 1.192 | +0.184 | -2.18 | -8.51 | Y | N |
| | be_sl | 187 | 0.525 | **-0.283** | -1.06 | -1.08 | Y | N |
| | be_cap12 | 187 | 0.476 | **-0.345** | -1.26 | -1.28 | Y | N |
| | decay | 187 | 1.401 | +0.359 | -3.85 | -8.72 | N | Y |
| 017850 XAGUSD h4 | base | 121 | 4.999 | +3.351 | -6.84 | **-16.60** | — | — |
| | cap10..15 | 121 | 3.8-4.0 | +1.67..+2.03 | -1.38..-1.77 | -6.84 | Y | N |
| | be_sl | 121 | 0.706 | **-0.150** | -1.22 | -1.38 | Y | N |
| | be_cap12 | 121 | 0.626 | **-0.214** | -1.42 | -1.58 | Y | N |
| | decay | 121 | 3.100 | +2.219 | -5.54 | -12.31 | N | N |
| 017900 CHFJPY h4 | base | 26 | 1.065 | +0.129 | -10.44 | -11.64 | — | — |
| | cap10/12/15 | 26 | 0.62-1.19 | -0.36..+0.19 | -1.08..-1.59 | -1.09..-4.34 | Y | N |
| | be_sl | 26 | 0.598 | **-0.381** | -1.08 | -1.09 | Y | N |
| | be_cap12 | 26 | 0.526 | **-0.511** | -1.28 | -1.29 | Y | N |
| | decay | 26 | 1.056 | +0.100 | -7.44 | -8.75 | Y | N |
| 019306 CHFJPY h1 | base | 85 | 1.586 | +0.491 | -3.69 | -8.51 | — | — |
| | cap10..15 | 85 | 1.27-1.37 | +0.20..+0.26 | -1.45..-1.59 | -4.53 | Y | N |
| | be_sl | 85 | 0.562 | **-0.218** | -1.09 | -1.09 | Y | N |
| | be_cap12 | 85 | 0.492 | **-0.289** | -1.28 | -1.29 | Y | N |
| | decay | 85 | 1.775 | +0.503 | -2.88 | -5.38 | N | Y |

## Conclusions (honest; 0 gate legs; 0 pre-reg proposals)

1. **24/24 variant legs failed the combined pre-committed bar** (BH-FDR m=0 by construction:
   no leg entered the gate). No variant is proposed for pre-registration. NO bar adjustment
   post-hoc (R10 spirit applied to the research gate itself).
2. **Decisive anatomy finding**: executing be1r_t's nominal BE intent (be_sl: SL=1R pre-BE,
   SL=entry post-BE) bounds the tail perfectly (worst -1.09..-1.58R) but turns expectancy
   NEGATIVE on 3/4 cells (PF<1 on 4/4). **The be1r_t edge IS the drawdown-riding**: the
   same trades that produce the deep time-stop tails also produce the winners that recover
   through them. Capping exits converts the tail into small losses and destroys the
   recovery path simultaneously.
3. The engine's BE flag being a no-op is NOT a bug — it is the edge. Any "add SL to
   be1r_t" hypothesis family is hereby RETIRED VERBATIM (fails edge-retention structurally).
4. Tail must be handled by SIZING (C4 accounting: size promoted be1r_t candidates for the
   measured tail), not by exit modification (R15: no engine change proposed or applied).
5. Near-miss disclosed without action: decay on 019306 (Track C research cell) IMPROVED
   expR (+0.491 -> +0.503, PF 1.586 -> 1.775) while trimming p5 by +0.81R — below the
   pre-committed +2.0R material threshold. Recorded for potential future NEW pre-reg if
   owner authorizes; NOT pursued this cycle.

Artifact: `data/battery/v28_d1_exit_engine.json` (includes all legs + conventions +
disclosures). Lessons 25-26 appended to the research ledger.

# PRE-BUILT FULL DOSSIER — TRACKH34-001 (FA4, PRE-STAGED, awaiting live CONFIRM)

Owner word PRE-STAGE H34-CONFIRM (v44, 2026-12-19). Target window ~2026-12-30
(eta 12.1d at last-known cadence, n=2/30 at the 2026-12-18T17:04Z run).

STATUS: **PRE-STAGED — NOTHING HERE IS A VERDICT.** The engine
`scripts/v44_gate_actions.py` (wired hourly in pipeline_loop.sh) generates the
LIVE dossier + PROPOSE the moment the live gate actually crosses (R50). This
document is the pre-built scaffold; every metric slot below is filled from the
live cell row AT FIRE TIME — values observed today are quoted only as
"last-known", never as verdicts.

## 1. Row (structure; filled from cells_v14.jsonl last row at fire time)

| slot | last-known (2026-12-18) | at fire time |
| --- | --- | --- |
| scenario | TRACKH34-001-REGDIV-XAGUSD | verbatim live id |
| symbol / tf | XAGUSD m15 (regime-divergence family) | verbatim |
| n | 2 / 30 | live n (must be >= 30) |
| win_rate | (accruing) | live WR |
| profit_factor | (accruing) | live PF, gate > 1.2 |
| expectancy_R | (accruing) | live E[R], SPRT expR leg |
| max_dd_pct | 5.01 (last-known) | live DD@rung, gate <= 15 |

## 2. Block (gate bundle — frozen constants, NO bar lowered, R10)

Pre-registered P1 bundle, evaluated forward-only by the same code as the
auto-fire engine (single source of truth, imported constants):

- SPRT WR leg: P0 .50 / P1 .55 / alpha .025 / beta .20 — LN_A +3.4657, LN_B -1.5841 — state at fire time must not be REJECT.
- SPRT expR leg: Delta_R .10 / sigma 3.0 default — state at fire time must not be REJECT.
- DD gate: live DD@rung <= 15% at n>=30.
- PF gate: live forward PF > 1.2.
- Ruin proxy: circular block bootstrap (block 20, 10k paths, seed 20261218) on the live R-series at 1% risk basis — PASS iff median DD < 15% AND P(DD >= 15%) < 1%.
- All five computable legs must PASS simultaneously, else NO fire (honest no-op).

## 3. Stress (disclosure discipline)

SPRT+DD+PF+ruin are the computable legs the engine can evaluate autonomously.
The full slippage / partial-fill / disconnect injection harness (v38 AD8
listing) runs at dossier stage on the live trade ledger. If the harness result
is not yet available at fire time it is DISCLOSED as PENDING in the auto-dossier
— never assumed, never fabricated. Demo sizing does not begin until the
harness attaches.

## 4. Sizing (pre-registered ladder reference)

- Ladder: v11 sizing book (`data/battery/v11_sizing_ladder.json`), 1% equity risk basis (the same basis the ruin proxy uses).
- Demo rung: the SMALLEST ladder rung; any sizing above 0.25x ladder additionally requires owner word `TINY-SIZE-ACK`.
- Kelly/closed-form sizing stays OUT (n<=30 books are estimation-error dominated; v40 BA6 verdict carried).

## 5. Runbook (what happens after the live CONFIRM fires)

1. Engine writes the auto-dossier into `<state>/dossiers_autofire/` + ledger entry + Telegram PROPOSE (scrubbed, verbatim evidence attached).
2. Owner reviews the dossier. NO code path promotes anything (R25).
3. Owner word `PROMOTE` (pass-set > 0) THEN owner word `CONNECT MT5`.
4. v43 EA5 activation switch checks T1-T7 (T4 device-reachable now includes the rebuilt supervised-sshd path).
5. ONE mock order end-to-end on demo creds (structural rc=7 gate stays armed); journal + kill-switch verified.
6. Demo campaign accrues in `forward_demo_trades` — NEVER summed with the 8,125,655 historical replays.

## 6. Retirement (pre-declared symmetric rule)

If the forward DD crosses 15% post-confirm, the same v39.1 DD-breach
pre-declaration semantics apply (v44_gate_actions ACTION A_REJECT pattern);
the cell retires mechanically, counters frozen, never rewritten.

## 7. Honest time-base disclosure

At the last-known state (2026-12-18T17:04Z run, repo mirror of the device
push 2026-12-18T10:37Z): n=2, eta ~12.1d. If the device cadence changes
(post-rebuild restore, gap backfills), the ETA moves — the engine reads the
LIVE state at fire time, so the window (~2026-12-30) is an honest estimate,
not a commitment. If the gate does NOT cross (SPRT HOLD indefinitely, DD
breach, PF shortfall), NO proposal happens and the accrual continues — the
honest-zero contingency is FA8.

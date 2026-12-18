# v40 BA9 — G/A DISPOSITION: OWNER FORK (no auto-action; default = keep accruing)

Sandbox synthesis of BA2 (regime atlas) + BA5 (power table) + BA7 (cost frontier). R25: no auto-promotion, no auto-retire of counted tracks. STOP after marathon awaits owner words.

## A — V10-017853 (Track A, XAUUSD m15 pullback long) — n=11, PF 0.330, expR -1.96R, maxDD 28.25%
Evidence assembled this phase:
- BA2 atlas: the SAME family on the SAME symbol has historical PF **0.78 in the quiet regime** (n=317, IS+OOS) vs 2.34/3.31 in trend regimes. The forward window is dominated by quiet-regime bars for XAU — the DD-breach is regime-structural, not execution noise.
- BA5: effect is NEGATIVE at the observed sample; no n confirms it at the bar. Auto-REJECT (pre-declared v39.1) fires at first n>=30 checkpoint; at 1.99 trades/d that is **~2026-12-28**, but the cell stopped trading 12-15 — if the drought persists, the checkpoint simply waits.
- BA7: costs irrelevant (negative at 1x).
**Default (no owner word): KEEP ACCRUING** — auto-REJECT verdict will fire mechanically at n>=30 per the v39.1 pre-declaration.
**Owner forks**: RETIRE A (remove cell from executor at next device sync) | KEEP | REGIME-GATE A (NEW hypothesis fork: would require AUTHORIZE NEW HYPOTHESIS + NEW pre-reg + engine construct + full battery; the BA2 atlas supplies the feature, NOT the authorization).

## G — TRACKG-001/002 (meta-label ML XAU/XAG m15) — n=0 forward
Evidence:
- Historical side remains ROBUST 5/5 (v38 G deep-dive: hist PF 2.2372 CI95 [1.64,3.08], regime-uniform, rsi_gap-dominant).
- Forward drought: XAU cell 0 entries post-bind; XAG 3 entries post-bind, 0 kept at theta .55 (keep-rate observed 0/3 vs hist 16.5%; binomial p=0.58 — NOT evidence against, disclosed AE2).
- BA5: XAG verdict ETA ~2028-01 at current cadence; XAU DATA-STARVED (0 entries).
**Default (no owner word): KEEP ACCRUING** (UNDERPOWERED flag stays; R34 forbids calling G promotable).
**Owner forks**: RETIRE G | KEEP | RAISE FORWARD N | RELAX keep-theta would be BAR LOWERING (refused by rule; not offered).

## Track T queue pruning fork (12 committed queue cells)
- Queue `data/preregistration/v40_track_st_queue.json` holds all 12 gate+BH survivors (engine-compatible entry-side filters, UNBOUND, UNTESTED device-side).
- Per-cell verdict gates need 2027-05..2028-02 at engine cadences (BA5) for all 12; 9 of 12 are >180d.
- **AE4 precedent exists**: one-cell-per-family dedup was applied at enqueue (Track P/R got 1 cell each). An equivalent one-cell-per-BASE prune would keep 5 cells: T-007 (EUR->017853-k24 PF 2.86 n=114), T-004 (XAG->017850-k12 PF 9.75), T-009 (JPY->024378-k4 PF 5.53), T-012 (XAU->002209-k24 PF 3.82), T-008 (EUR->005713-k4 PF 10.74).
- **No default pruning invented**: the committed queue stays 12 cells unless the owner words a prune; device enqueue patch (when SSH returns) will apply EXACTLY the committed queue.

## Stop-list reminder (owner words)
CONNECT MT5 | AUTONOMOUS DEMO | CONNECT LIVE | AUTONOMOUS LIVE | PROMOTE RELAXED | RELAX WR40 | RELAX RR15 | KEEP BAR | ACCEPT_HONEST_ZERO | STOP CAMPAIGN | ROTATE NOW | RAISE FORWARD N | RETIRE F | RETIRE G | REBUILD NOW | TINY-SIZE-ACK | AUTHORIZE NEW HYPOTHESIS.

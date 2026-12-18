# v44 FA4 — PRE-STAGE H34-CONFIRM (~2026-12-30) (checkpoint)

Owner words: PRE-STAGE GATE EVENTS / PRE-STAGE H34-CONFIRM; R50 + R25 binding.

## What was pre-built (committed this cycle)

1. **Engine**: `scripts/v44_gate_actions.py` ACTION H34_CONFIRM — hourly
   pipeline child (wired in `pipeline_loop.sh` beside the autofire child),
   read-only over `/root/forward_state` UNTIL the live gate crosses:
   - Predicate: live `TRACKH34-001*` cell at n>=30 AND all five computable
     legs of the pre-registered v38 AD5/AD8 bundle pass (SPRT WR not REJECT,
     SPRT expR not REJECT, DD <= 15%, PF > 1.2, ruin proxy median DD < 15%
     AND P(DD >= 15%) < 1% at 1% risk basis).
   - Fire: auto-generates the FULL dossier from LIVE data into
     `<state>/dossiers_autofire/` (row + block + stress + sizing + runbook +
     retirement sections, per the pre-built scaffold
     `FA4_h34_confirm_dossier_prebuilt.md`) + PROPOSE via Telegram.
   - NEVER promotes (R25): the proposal message states verbatim that no order
     was placed (R1) and the awaited owner words are PROMOTE -> CONNECT MT5
     (demo first, R11/R49).
2. **Pre-built dossier scaffold**: `FA4_h34_confirm_dossier_prebuilt.md` —
   full section structure with every metric slot marked "filled from live
   data at fire time"; last-known values quoted as last-known only.
3. **Bug caught and fixed in rehearsal** (disclosed): the live H34 cell id is
   the FULL registry id `TRACKH34-001-REGDIV-XAGUSD`; the engine's first
   draft matched the bare alias `TRACKH34-001` and would have silently NEVER
   fired ("H34_n=None" in the live no-op rehearsal). Fixed to PREFIX
   matching + regression-tested. This is exactly why FA4 pre-stages BEFORE
   the window instead of wiring it on the day.

## R50 proof (live rehearsal, this cycle)

Run against the last-known device state (n=2/30, eta ~12.1d => ~2026-12-30):
**honest no-op, exit 0, no dossier, no ledger entry** — the confirm CANNOT
pre-apply below the bar.

## After fire (locked sequence, no discretion)

dossier + PROPOSE (TG + ledger) -> owner reviews -> owner PROMOTE (pass-set>0)
-> owner CONNECT MT5 -> v43 EA5 T1-T7 unlock check -> ONE mock order e2e on
demo creds -> demo accrual (forward_demo_trades, never summed with 8,125,655).

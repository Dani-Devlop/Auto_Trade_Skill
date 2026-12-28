# AC1 — FIRST-CONFIRM PUSH (WAIT — R252)
- Status: WAIT (by design; nothing to fire)
- FIRST-CONFIRM ABSENT carried: no ACTIVE cell has n>=30 + all gates (expectancy>0, PF>1.5, DD<15%, wr>0.5) + portfolio unlock (p_ruin<0.05). 0 cells active@30 at carry; device recompute mid-backfill shows 0 active@30 as well.
- Therefore: no dossier push, no PROPOSE, no owner brief trigger this cycle. Gate monitor tracks distance+ETA hourly; when any ACTIVE cell first crosses n>=30 with all gates, AC1 fires (dossier + PROPOSE + brief, await owner word).
- Portfolio unlock precondition FAILS independently (p_ruin pool 0.9061 REFUSE — see AF0/AF1): even a hypothetical n>=30 cross could not unlock until portfolio passes.

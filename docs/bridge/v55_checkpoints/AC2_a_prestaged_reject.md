# AC2 — A PRESTAGED-REJECT (verbatim, never pre-applied)
- Status: ARMED (carried) — monitor line shows "[PRESTAGED-REJECT armed]" on V10-017853.
- Carry verbatim (v53 TC3): "V10-017853 n22 dd28.25 PRESTAGED-REJECT ARMED not applied" (DD breach vs the frozen DD<15% gate at n>=30).
- Rule honored: the verdict is applied ONLY if/when the cell reaches n>=30 on the live cross (R50 fire-on-live-cross only); never pre-applied; no orders; counters frozen at rejection per R99 semantics.
- Monitor continues to show it armed hourly until the cross or retirement.

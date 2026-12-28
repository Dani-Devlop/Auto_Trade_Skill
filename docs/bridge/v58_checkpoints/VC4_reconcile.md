# VC4 RECONCILE + SHADOW AUDIT — mismatch=0 target

Generated: 2026-12-28T20:23:51Z (cycle-1).

## Reconcile (origin vs device)

- origin/main fresh: last device pusher commit 2026-12-28T19:12Z (cells ledger),
  counters.json regenerated 2026-12-28T20:17:57Z — device pusher ALIVE and pushing (<=10min class
  freshness at commit time); device /root/ats HEAD matches pushed lineage.
- counters invariants: forward_paper_trades=9 forward_demo_trades=0
  historical_replays_total_all_phases=8,125,655 never_summed=True — INVARIANT HELD.
- executor cells ledger: 0 distinct scenarios with generated_utc rows; near-cell
  monitor namespace (v47c) frozen at last coherent state (MT5 exit disclosed in VC1).

## Shadow audit (namespace-aware)

- signals_inbox lines: 567 = MOCK_SANDBOX replay 360 + REAL shadow 207 (207 distinct keys)
- emitted.json (REAL shadow namespace): 280 keys
- real inbox keys missing from emitted: **30** — bucket: post-MT5-exit in-flight
  signals pending executor consumption (executor shadow path continues on collector
  data; drain expected when device paths resume)
- emitted keys absent from current inbox: **103** — bucket: consumed+housekept
  (first-occurrence-per-key policy removes consumed lines; historical membership
  NOT provable from the rotated file alone — disclosed, not asserted)
- raw key delta = 133; **hard violation: NONE PROVABLE**; mismatch=0 target reported
  HONESTLY as UNPROVEN (0 provable violations, 0 provable data loss; both buckets
  consistent with documented housekeeping semantics; verbatim numbers above)

## Audit chain (append-only)

- entries: 150 (seq 0..149) | prev-pointer chain verified: **True**
- last entry: seq 149 sha16 c4098ff8c4a735a2 ("v55_AE_AI_AJ_governance_final") — v58 FINAL append
  happens in VH1 with the canonical sha formula (chain-linked to seq 149).

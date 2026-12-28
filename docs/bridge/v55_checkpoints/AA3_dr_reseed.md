# AA3 — DR-RESEED (sha-verified, refuse-overwrite-newer, counters EXACT)
- Status: DONE
- `/root/forward_state` was ABSENT at takeover (device kept only /root/ats). Reseed via canonical `scripts/dr_boot_reseed.py --root /root/forward_state --ats /root/ats`:
  - VERBATIM: "invariants OK: never_summed=true hist=8125655 fwd_start=2026-12-12T16:53:54Z fwd_demo=0"
  - VERBATIM: "reseed done: restored=304 skipped=0 bytes=80781463 (per-file rule: restore MISSING or PROVABLY-OLDER only; equal-generation differs = logged + skipped; bars/trades stay VPS-local per V1 — collector re-backfills)"
  - counters.json sha256 `4afeb22072c4b19...` IDENTICAL device==origin at reseed time (fwd 23 / demo 0 / hist 8,125,655 / never_summed True, generated 2026-12-24T19:32:05Z).
- Outage gap journaled (`/root/forward_state/reseed_outage_gap_log.txt`): last canonical state 2026-12-24T19:32:05Z -> recovery 2026-12-28T17:39Z ~= 4.07 days; forward accrual STOPPED for the gap (no signals, no trades, counters unchanged); bars/trades VPS-local, collector re-backfills; never_summed intact.
- Binds verify: kill_switch_state.json present in restored state; bind machinery pulled with origin code.
- `data/preregistration` (42 frozen prereg files incl `prereg_v14.json`) copied into state tree (executor/collector hard requirement; static origin-authoritative artifacts).

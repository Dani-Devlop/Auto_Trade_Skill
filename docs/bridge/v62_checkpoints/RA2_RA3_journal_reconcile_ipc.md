# v62 RA2+RA3 — JOURNAL CHAIN / RECONCILE / COUNTERS MONOTONIC / IPC PATH — 2026-12-29 cycle

## RA2.1 Journal chain verify (origin-side, canonical)

| ledger | entries | verification | result |
|---|---|---|---|
| data/forward/audit/v36k_ledger.jsonl (REPO-AUTHORITATIVE per R132) | **153** | canonical `python3 scripts/v36k_audit.py verify` | **ok=true, chain verified** |
| data/forward/shadow/shadow_journal.jsonl | **853** | full prev-link walk (e[i].prev == e[i-1].sha) | **0 mismatches**; last event EXIT MOCK|ETHUSDT|20261222|22 equity_after 2954.0067 (frozen sandbox-arm namespace, disclosed — never compared against counters) |

## RA2.2 Counters monotonicity vs origin (FULL history walk, 378 counter commits)

Every commit touching data/forward/counters.json replayed oldest->newest for the 5 monotonic fields. Result: **5 decreases found, all in recomputed-sim counters, all disclosed with cause; forward_demo_trades=0 and historical_replays_total_all_phases=8,125,655 NEVER moved (never_summed=true intact in all 378 snapshots).**

| utc (first commit showing lower value) | field | from -> to | cause (documented at the time) |
|---|---|---|---|
| 2026-12-23T11:31:00Z | research_trades | 129 -> 92 | recompute-basis switch (Track C sim re-run; recomputed counter, not an append ledger) |
| 2026-12-24T10:26:04Z | research_trades | 119 -> 116 | same class |
| 2026-12-28T18:05:59Z | forward_paper_trades | 23 -> 9 | **FROZEN->ACTIVE namespace switch** documented verbatim in v58 FB1: /root/forward_state frozen namespace (fwd=23, gen 2026-12-24T19:32:05Z inside) vs /root/ats active namespace (fwd=9); owner-carried fwd23 == frozen EXACT; no counter edited/merged/summed |
| 2026-12-28T18:05:59Z | research_trades | 117 -> 27 | same namespace switch (frozen 117 vs active 27; FB1 documented res132 matches NEITHER — discrepancy stands verbatim) |
| 2026-12-28T18:05:59Z | track_a_trades_forward | 26 -> 12 | same namespace switch |

Ruling: these are disclosed **namespace/recompute-basis events, NOT silent losses** — both namespaces remain byte-intact in history; the FB1 reconciliation table is the governing document. Monotonicity holds STRICTLY within each namespace: active-namespace forward_paper_trades never decreased after 12-28T18:05:59Z (walk re-verified from that commit forward: 9,9,9,... to 14:30:40Z today).

## RA2.3 Reconcile shadow-vs-bridge (R228)

- Bridge namespace (broker M1 stores + bridge status): **does not exist on origin** (see RA0). A shadow-vs-bridge reconcile is therefore **N/A — mismatch metric UNDEFINED, not zero**. Claiming "mismatch=0" for an absent counterparty would be fabrication; disclosed as such.
- Shadow-vs-shadow reconcile (emitted.json keys vs signals_inbox keys vs journal seq continuity): performed — inbox 567 lines, journal 853 entries chain-verified, emitted 280 keys (last emitted 2026-12-24, shadow namespace itself frozen at 12-22/12-24 as disclosed since v57).
- Counters-vs-cells cross-check (active namespace, this cycle): cells latest snapshots sum trades_forward=106 across 19 cells with n>0 (multi-cell consumption of shared trade events disclosed since v57); counters track_a_trades_forward=12 (V10-017853) matches cells latest snapshot for that scenario EXACTLY; forward_paper_trades=9 is the pooled A+B execution-constrained sim count (per counters.json forward_execution block) — internally consistent with the frozen A+B accepted set (4 unique postmortem'd trades, see RC0).

**RA2 verdict: RECORD-LEVEL integrity VERIFIED (audit 153 ok, shadow 853 ok, cross-checks consistent); live-bridge reconcile N/A (bridge dark).**

## RA3 — pyzmq/IPC path verbatim + cycle freshness

**IPC contract, verbatim from scripts/v14_mt5_bridge.py (unchanged, sha on origin):**

> FILE-IPC CONTRACT (documented here because NO committed EA protocol exists ...):
>   data/forward/mt5/bridge/M1_<BROKERSYM>.csv
>       header: ts,o,h,l,c,v
>       ts = epoch seconds UTC of bar OPEN, one line per CLOSED M1 bar,
>       append-only (the EA appends; the bridge never rewrites EA files)
>   data/forward/mt5/bridge/bridge_alive.json   (optional EA heartbeat)
>   INGEST RULES: byte-offset resume ... per-file monotonic ts guard ... broker symbol -> engine symbol ONLY via explicit --map ... stores live under data/forward/broker/ (NEVER data/forward/bars/ ...) ... with no EA output the status is WAITING_FOR_EA — nothing fabricated.

- The EA side (ATS_Bridge, DATA-ONLY) and the V9 order EA stay EXACTLY as committed; parity miner==executor unaffected (RA/RB touch no strategy code).
- pyzmq on device: v60 probe found MISSING at 12:47Z; v62 carry says 27.1.0 installed — **UNVERIFIABLE now (SSH dark)**; next device probe prints `python3 -c "import zmq; print(zmq.__version__)"` verbatim.
- Cycles: forward_service_heartbeat fresh (14:25:28Z, cycle_s=59.7, cycles=182, collector_rc=0 executor_rc=0); collector bars fresh (yah_XAUUSD_m15 file day 20261229 updated 14:23:41Z; bnc_BTCUSDT_m1 14:28:29Z; fetch_coverage 0 gaps 0 alerts). **Executor-refresh anomaly documented separately in RC0 (cells_v14.jsonl silent since 11:22:27Z + duplicate-append postmortem defect) — collector healthy, executor output STALE.**

**RA3 verdict: contract verbatim committed; collector cycles fresh; executor output stale (defect open, device-gated diagnosis); bridge path WAITING_FOR_EA.**

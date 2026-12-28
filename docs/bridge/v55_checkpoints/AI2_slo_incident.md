# AI2 — SLO / ERROR-BUDGET + INCIDENT RUNBOOK + ANOMALY + BACKLOG
- Status: DONE
- SLO table (observed this cycle): push-gate origin==device freshness <= 10 min (observed fresh 18:11:13Z, cadence 300 s); executor cycle 60 s SLO (observed); collector cycle ~133-160 s (backfill mode); gate monitor 3600 s; confluence 120 s; on-chain 900 s; news-veto 900 s. Error budget: any silent push-gate skip = alert (R156; 0 this cycle); OOM = P1 (sshd oom-protected; 0 this cycle).
- INCIDENT RUNBOOK: device-dark lineage (I-52.3/I-54.7 -> v55 recovery) codified: SSH probe -> supervised sshd check -> supervisor status -> reseed script -> pipeline/pusher restart order -> push-gate heal (cred helper) -> pusher fresh check. REF: this checkpoint set AA0-AA5.
- ANOMALY DETECTORS: counters monotonic, never_summed flag, torn-read flag, stale heartbeats (honest dark), R156 no-silent-skip.
- HYPOTHESIS BACKLOG: AUTHORIZE NEW HYPOTHESIS (round-2 mining), PBO tooling reconcile + re-run (AF3), MT5 wine upgrade decision (owner), sshd restart drill (owner-attended), pytest full suite on device post-backfill.

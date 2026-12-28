# AD0 — ON-CHAIN + CONFLUENCE (MONITOR_ONLY, fail-closed)
- Status: DONE (LIVE on device)
- onchain_loop supervised (900s). First device run VERBATIM: "onchain run 2026-12-28T18:10:25Z: sources_ok=4 feats=1046 moves=2 prov=84 whales=60" — the sandbox-side v54.3 refresh failure (I-54.3 hang) is RESOLVED on device (sources_ok=4, whale watchlist 60 HL + 9 CEX groups carried sha16 d5a79388aa526ecb lineage).
- confluence_loop supervised (120s) VERBATIM: "confluence journaler: processed=0 appended=0 feats_rows=3541 feats_skipped=0 torn=False" — no confluence fires (honest zero; torn-read guard clean).
- Layer discipline carried: confluence gate = promotion-eligibility (stricter-only R201), never a signal filter; whale data = research input namespace (R203); STALE-UNAVAILABLE fail-closed (R202).
- research namespace only: no order paths (NV8/RC invariants green in device test subset).

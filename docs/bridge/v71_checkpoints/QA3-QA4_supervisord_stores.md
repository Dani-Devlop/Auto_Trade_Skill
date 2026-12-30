# v71.2 QA3 + QA4 — 2026-12-30T22:xxZ

## QA3 supervisord safety (R266, read-only verify + bounded patch)
- children: slim/dbus/envstart/x11vnc RUNNING; metatrader FATAL (pointer-exe root cause) -> after repair RUNNING (pid 2294)
- bounded patch disclosed: environment=DISPLAY=:0 insert + /config:/root/ats/device_run/mt5_login.ini append; reread/update only; no supervisord restart; stanza re-verified
- boot self-check evidence: /root/forward_state/v712_qa_evidence.json (deps DEPS_OK; procs snapshot)

## QA4 REAL backfill stores (warmup-only; provenance committed)
- ROOT CAUSE of empty stores: per-year histdata + crypto singles are UNTRACKED in git (only manifests committed); old copies lived in wiped writable layer
- restored 202 files (139,421,584B tar; sha-governed upload): data/universe/histdata 199 files 128.2M (14 EA-allowlist FX symbols x m5..d1 2020..2025) + data/historical 6 crypto singles 5.5M (BTCUSDT/ETHUSDT h1/m15/m5)
- loader probe 11/11 LOADED_OK (verbatim): USDJPY m30 n=24904 last=1767198600; USDJPY m15 n=49806; XAUUSD m30 n=23662; XAGUSD m15 n=47291; EURUSD m15 n=49866; GBPUSD m30 n=24935; CHFJPY m15 n=49718; BTCUSDT h1 n=17160 last=1797091200; ETHUSDT h1 n=17160; XAUUSD m15 n=47319; AUDJPY m15 n=49826
- GAPS DISCLOSED verbatim: FX bars end 2025-12-31T13:25Z (histdata 2026 per-year not in committed stores; 11-month gap to device-now), crypto end ~2026-12-11T16:00Z; stores are WARMUP-ONLY (never summed with forward counters, carried law); device collector extends forward from here

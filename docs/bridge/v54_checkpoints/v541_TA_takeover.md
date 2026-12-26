# PHASE 6A-FULL (v54.1) — MISSION TA CHECKPOINT (TA0-TA3)
Generated: 2026-12-26T16:20Z (sandbox-side). Owner words: NEW-DEVICE TAKEOVER.

## TA0 PROBE new endpoint — PENDING_OWNER_ENDPOINT (honest)
- Evidence: `data/forward/reports/v541_ta0_probe.json` (utc 2026-12-26T16:20:23Z).
- OLD endpoint reseau.proxy.rlwy.net:59322: DNS ok (66.33.22.224), TCP edge OPEN
  (45ms, Railway proxy plane), **NO SSH banner** => container not serving sshd =>
  OLD_DARK. Consistent with owner statement "old Railway credit exhausted => dark".
- NEW endpoint: v54.1 config carries `<NEW_HOST>/<NEW_PORT>/<NEW_VNC_HOST>` placeholders
  => per R87/R94 **no credential guessing**, verdict PENDING_OWNER_ENDPOINT.
- Tool: `scripts/v541_ta0_probe.py` is endpoint-parameterized: when owner delivers
  `/home/z/my-project/.newendpoint` (chmod 600, never committed/printed) with
  NEW_SSH_HOST/NEW_SSH_PORT/NEW_SSH_USER/NEW_SSH_PASSWORD(=NEW_VNC on the same box
  no-vol image), the SAME tool probes and runs the health batch (supervisor status,
  /root/ats, /root/forward_state, MT5 terminal64.exe, python/zmq, listeners 15557/5900/6080).
  TA1-TB4 activate with zero re-coding on AUTH_OK_HEALTH.

## TA1 MT5 LFS repair — PENDING_DEVICE (gated on TA0 AUTH_OK_HEALTH)
- Real binaries cached sandbox-side (`cache_mt5_lfs/terminal64.exe.ee0871f4ee8e`,
  `metaeditor64.exe.6d35e9ab5907`, sha16 suffixes) from v52 PA1; deployment script
  pattern carried (`scripts/v52_pa1_lfs_fetch.py`, `v52_pa2c_chunked_deploy.py`).
- Plan on AUTH_OK: LFS fetch sha-verify => upload => DISPLAY=:0 wine start =>
  supervisor RUNNING check. NOT RUN (device dark) — disclosed, not fabricated.

## TA2 OWNER VNC login + EA attach — PENDING_DEVICE + PENDING_OWNER
- Owner performs VNC MT5 login + ATS_Bridge attach on the new box (owner-side action).
- Verification tool ready: port 15557 LISTEN + M1 data + round-trip check
  (v52 PA2/PA3 pattern). NOT RUN.

## TA3 day-trader-skill + Agent-Reach — COMPLETE_SANDBOX_SIDE
- `third_party` clones (read-only study, NOT committed into the campaign repo —
  vendored under /home/z/my-project/third_party/, tracked via methods-extraction only):
  - **day-trader-skill** (Jakeschincariol): methods adopted for v54.1 —
    trader-news (Yahoo RSS + SEC EDGAR 8-K, "headlines are leads, not facts"),
    trader-timemachine (10k MC replays from asset's own bars + historical rule
    replay) adapted into NV6 `honest_odds`; trader-risk (independent PASS/BLOCK
    pre-order gate) adapted into GA2 RiskManager. Exit codes/stdout behavior studied.
  - **Agent-Reach** (Panniantong): install = `uv tool install .../agent-reach.zip`
    + `agent-reach setup` (NEVER pip install agent-reach); channels twitter/reddit
    are optional/experimental; login is owner-side (optional secondary account,
    read-only usage; any keys go to .env 600, never printed). TERTIARY tier only
    (R207). Until installed+logged-in device-side, TERTIARY layer is INERT
    (fail-closed) — social claims can never pass corroboration without sources.
- Keys: none provided this cycle; .env contract documented (600 perms).

## Mission verdict
TA0 evidence COMPLETE; TA1/TA2 PENDING_DEVICE (honest); TA3 COMPLETE sandbox-side.
No demo/live orders; rc=7 LOCKED; no scheduled tasks (R97).

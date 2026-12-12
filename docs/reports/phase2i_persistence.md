# PHASE 2I-PERSIST — PERSISTENT EXECUTION ENVIRONMENT + MT5 BRIDGE (BUILD REPORT)

Date: 2026-12-13 · Trigger: owner message "PHASE 2I — MT5 CONNECTION + LIVE
FORWARD EXECUTION" (STEP 1 Option A) · Baseline: remote HEAD `3f4adf6`
(build `1736cc2`: prereg/collector/pusher/executor/mt5-attempt, suite 290 GREEN).
**Bars/locks UNCHANGED; counters 0/0/0; no bar touched by this build.**

## 1. Owner-message interpretation (disclosed, V8)

| owner message element | committed implementation |
|---|---|
| "persistent execution environment / systemd service `ats-forward`" | `scripts/forward_execution.py` (supervisor) + `scripts/v14_vps_bootstrap.sh` (idempotent installer of `ats-forward.service` + `ats-pusher.service` + optional `ats-bridge.service`) |
| `scripts/forward_execution.py` ExecStart | exactly that path; owner's `Restart=always`, `RestartSec=10` preserved; `EnvironmentFile=-…/.env` added |
| "persistent MT5 bridge" | `scripts/v14_mt5_bridge.py` — broker M1 **DATA-ONLY** ingest (cost calibration/evidence); **NO order code** |
| "execute forward trades in real-time" | **PAPER** execution on live forward bars at 60 s cadence (Track A + Track B[0] + Track C) — "LIVE" here = live DATA. Owner words `CONNECT MT5`/`CONNECT LIVE` are ABSENT and pass-set == 0, so demo/live order placement is IMPOSSIBLE in this build (V8; prereg_v14 counters contract) |
| Option A pip line `pandas numpy requests pyyaml` | kept verbatim in bootstrap (executor needs `numpy`; rest are harmless) |

## 2. New artifacts

- `scripts/forward_execution.py` — persistent supervisor: startup context
  fetch (600 pre-forward warmup bars, never counted) → per cycle
  `v14_collector.py --once --resume` then `v14_executor.py --once`;
  heartbeat `data/forward/forward_service_heartbeat.json`; graceful SIGTERM;
  subprocess isolation (executor crash never stops collection);
  **V8 refusal guard**: any of `ATS_ALLOW_ORDERS/ATS_FORCE_ORDERS/
  ATS_REAL_DEMO/ATS_CONNECT_LIVE/ATS_CONNECT_MT5` present → rc=7, verbatim log.
- `scripts/v14_mt5_bridge.py` — persistent EA file-IPC ingest, byte-offset
  resume, per-file monotonic-ts guard, symbol mapping ONLY via explicit
  `--map BROKER=ENGINE` or identity (XAUUSD/XAGUSD/CHFJPY); unmapped symbols
  logged verbatim + skipped; stores under `data/forward/broker/`
  (isolated from the executor's `bars/`+`context/` globs — broker bars can
  NEVER silently mix into candidate series; any future series-source change
  requires a NEW pre-registration, AD-017); manifest kind `broker_m1`;
  status `data/forward/mt5_bridge_status.json` (+ `mt5_ingest_log.jsonl`);
  with no EA output the verdict is `WAITING_FOR_EA` (M7 fallback stands,
  nothing fabricated). Same V8 refusal guard.
- `scripts/v14_vps_bootstrap.sh` — idempotent owner-side installer: clone/ff
  update → deps → `.env` (600, gitignored, empty template, never echoed) →
  data dirs → systemd units (or `FALLBACK_NO_SYSTEMD=1` nohup variant for
  session VPS) → optional `ENABLE_BRIDGE=1`, `INSTALL_MT5_DEPS=1`
  (wine64/xvfb/xdotool, then bounded `v14_mt5_attempt.py --go`).
- `scripts/v14_pusher.py` WHITELIST += `forward_service_heartbeat.json`,
  `mt5_bridge_status.json`, `mt5_ingest_log.jsonl` (agent orchestrates via
  GitHub artifacts; raw broker/bars stores stay VPS-local per V1).

## 3. Erratum fixed (honesty)

`docs/preregistration_2I_v14.md` line "forward_start (binding)" was committed
at `1736cc2` still showing the stale digit string `1765560834` (2025-dated
transcription typo) although the state record said "corrected BEFORE commit" —
true for the BINDING JSON (`1797094434`, test-verified epoch==timegm) but NOT
for the render. Render corrected with an inline ERRATUM note; window,
semantics, bars/locks UNCHANGED.

## 4. V0 + push connectivity (standing evidence)

- V0 SSH: **blocked at auth layer** (2 bounded tries, verbatim in AD-018) →
  OWNER-BOOTSTRAP path stands; no new VPS endpoint was provided this turn
  (`root@YOUR_VPS_IP` placeholder), so no new tries were spent.
- GitHub push from this sandbox: **FAILED, verbatim** —
  `fatal: could not read Username for 'https://github.com': terminal prompts
  disabled` (sandbox recycle lost the previous token; no credential helper,
  no `.env`, no token env). Commits are staged locally in the working clone;
  push is the single BLOCKING item (the VPS bootstrap clones from GitHub, so
  the new service files must reach `main` before bootstrap). Owner options:
  (a) paste a fresh `GH_TOKEN` in chat (rotate after campaign per v14 spec),
  or (b) push from any machine with credentials — then run the bootstrap.

## 5. Owner actions (unchanged + new)

1. `bash scripts/v14_vps_bootstrap.sh` on the VPS (after `git pull` once the
   push lands; or FALLBACK_NO_SYSTEMD=1 on session VPS).
2. Track B word: `USE DEFAULTS` (activates the pre-registered top-2-by-PF
   rule mechanically, zero agent judgment) or two named families.
3. Optional: `ENABLE_BRIDGE=1` + `INSTALL_MT5_DEPS=1` for the V4 bounded
   MT5 attempt; bridge waits for the EA (data-only).
4. `CONNECT MT5` / `CONNECT LIVE` remain locked behind pass-set > 0 (V8).

## 6. Counters (never summed)

`forward_demo_trades=0` (locked) · `forward_paper_trades=0` (bootstrap not
yet run) · `research_trades=0` (bootstrap not yet run) · historical
8,125,655 replays untouched and never summed. Timeline honesty: Track A
needs ≥200 forward occurrences ≈ ~3 months at the historical 3-cell rate
(≈1.9 trades/day) — evaluation only on forward data (V6), no acceleration.

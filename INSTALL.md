# INSTALL — Auto_Trade_Skill (Phase-2B validated build)

## 1. Requirements
- Python 3.11+ (stdlib only for the core; pandas/numpy needed for the
  Phase-2B research battery: `pip install pandas numpy`)
- Git 2.30+
- Optional: MetaTrader 5 terminal (Windows/Wine) for Phase-2C bring-up.
  The bot NEVER requires MT5 before the owner-issued `CONNECT MT5` word.

## 2. Fresh install (verified by `scripts/p2b_safety_check.py` → fresh_install_check)
```bash
git clone https://github.com/Dani-Devlop/Auto_Trade_Skill.git
cd Auto_Trade_Skill
python3 -m venv .venv && source .venv/bin/activate
pip install pandas numpy pytest
cp config.example.json config.json      # defaults: paper ON, live OFF
python3 -c "import bootstrap; print('bootstrap OK')"
python3 -m pytest -q tests/ -k "not mt5 and not exchange"   # must be green
```

## 3. Credentials (optional; never placeholders)
Only needed for GitHub bookkeeping pushes and Telegram reports.
Create `.env` in the repo root (chmod 600, gitignored) with one key per line:
`GH_TOKEN` (GitHub PAT, repo scope) · `TG_BOT_TOKEN` (from @BotFather) ·
`OWNER_CHAT_ID` (numeric chat id). The agent refuses to invent credentials.
Without `.env` the bot still runs locally (paper mode) and queues reports
instead of sending them.

## 4. Runtime safety defaults (must never be flipped casually)
| flag | default | meaning |
|---|---|---|
| `runtime_mode` | `paper` | paper broker only |
| `live_mode` | `false` | live orders are impossible until owner words `CONNECT LIVE` AND typed per-order approval |
| `approval.per_order` | `true` | every order needs typed owner approval |
| `universe.small_caps` | `enabled:false, research_only:true` | T3/small-caps are research-only |
| `universe.small_caps.liquidity_gate` | `min_quote_volume_usd_24h: 5,000,000; max_spread_bps: 80` | T3 liquidity gate |
| leverage cap | `10x` (hard, battery skip-counter enforces in replay) | sizing never exceeds 10x notional |
| risk limits | `3/day, 7/week`, pause after 3 stops, kill-switch always armed | risk-manager module |

## 5. Cost feasibility bar (G5)
Expected profit after costs must exceed **2x total costs**; round-trip cost
floor tested at **$1.40** with **$5 minimum notional**
(`scripts/p2b_safety_check.py` → cost & min-notional feasibility).

## 6. Running the Phase-2B battery (research only)
```bash
python3 scripts/p2b_registry.py            # B1 scenario registry (451 scenarios)
python3 scripts/p2b_universe.py            # B2 data universe (manifest + coverage)
python3 scripts/p2b_battery.py --stage 1   # B3 screen (checkpointed, resume-safe)
python3 scripts/p2b_stage1_report.py       # prune -> survivors.json
python3 scripts/p2b_battery.py --stage 2 --survivors data/battery/survivors.json
python3 scripts/p2b_battery_report.py      # perturbation + MC + DSR/PBO/MinBTL + verdicts
python3 scripts/p2b_safety_check.py        # B7 10/10 gate
```
Missing data cells are labeled UNTESTED — never retired-by-absence, never
fabricated. Monte Carlo paths are counted separately from real replays.

## 7. Phase order (non-negotiable)
2B validation -> (owner word `CONNECT MT5`) -> 2C demo bring-up ->
(owner word `CONNECT LIVE`) -> 2D 25%-risk ladder. Live is never
auto-enabled; kill-switch is always armed.

## Intel module (v9)
No extra installs — stdlib only. Live probe: `python3 intel/intelprobe.py`
(one polite pass; blocked feeds are answered from registry evidence without
network unless forced). Cache lives in `intel/cache/` (gitignored) with
`intel/CACHE_MANIFEST.json` (committed) carrying sha256_12 + fetch timestamps.
G6/G11 wiring is automatic through `evidence.to_gate_extra()`; paid keys are
optional and OFF by default in `trader/config.json` (`intel.paid_keys_enabled`).

## FX intraday data (v9 F3)
`python3 scripts/p2d_histdata.py` — histdata.com free ASCII M1 (bid-only),
verified token+POST flow, 2024+2025 per symbol (2026 not yet published for
download), M5/M15/M30/H1/H4/D1 derived by resampling. Manifest +
coverage committed; raw csv.gz gitignored. Spreads are NOT measurable from
bid-only data — cost calibration still requires MT5 (2C-C4, owner Windows VPS).

## VPS forward campaign (2I v14/v15; PATH A — OWNER-BOOTSTRAP)

The forward campaign runs on the owner's VPS (sandbox SSH is blocked at
the auth layer — never faked). The owner runs the bootstrap ONCE PER VPS
SESSION (idempotent), then the agent orchestrates via GitHub artifacts:

```bash
git clone https://github.com/Dani-Devlop/Auto_Trade_Skill.git ats && cd ats
printf '%s\n' "GH_TOKEN=<paste>" "TG_BOT_TOKEN=<paste>" "OWNER_CHAT_ID=<paste>" > .env && chmod 600 .env
bash scripts/v14_vps_bootstrap.sh
# session-VPS (no systemd): FALLBACK_NO_SYSTEMD=1 bash scripts/v14_vps_bootstrap.sh
# optional: ENABLE_BRIDGE=1 (broker-M1 ingest) and/or INSTALL_MT5_DEPS=1 (wine/xvfb, V4)
journalctl -u ats-forward -f
```

Services: `ats-forward` (scripts/forward_execution.py — per cycle
`v14_collector --once --resume` then `v14_executor --once`; PAPER on
forward data; startup 600-bar warmup context is NEVER counted;
V8 refusal rc=7 on any ATS_* order-env) and `ats-pusher`
(scripts/v14_pusher.py — whitelist checkpoints committed+pushed every
5 min; author==committer Dani-Devlop; .env never staged).

**Pause/resume (instabox realities):** sessions auto-pause when idle and
have a runtime cap. Everything is checkpoint-resume: the collector keeps
append-only csv.gz stores + sha256-12 manifest and backfills pause gaps
from Binance REST / Yahoo on resume — backfilled ranges are logged
verbatim with `still_forward=true` (bars with ts >= forward_start
2026-12-12T16:53:54Z / epoch 1797094434 are FORWARD, never historical;
the 8,125,655 historical replays are NEVER summed with forward counters).

**MT5 bridge (optional, DATA-ONLY):** `mt5/AgentBridge.mq5` implements the
file-IPC contract of `scripts/v14_mt5_bridge.py` (closed-M1 dumps
`ts,o,h,l,c,v` + alive heartbeat + commands -> results+sha256). It is
compiled on the VPS under wine (bounded <=3 variants) per `mt5/README.md`;
until it attaches, the bridge status stays `WAITING_FOR_EA` (honest) and
the campaign continues via the collector. Broker M1 lands ONLY under
`data/forward/broker/` — isolated from the executor's series globs per
AD-017 (cost-calibration/evidence until any source change is
pre-registered).

**Gates (V8, unchanged):** no order code exists anywhere in this build;
real-demo orders require pass-set>0 AND owner words `CONNECT MT5`; live
orders require `CONNECT LIVE`; autonomous only `AUTONOMOUS LIVE`. Track B
DEFAULTS (owner word USE DEFAULTS 2026-12-13) evaluate on the FULL B6 bar
on FORWARD data only, DSR/PSR at N_confirm=3; see
data/preregistration/prereg_v14_trackb_defaults.json.

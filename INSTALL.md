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

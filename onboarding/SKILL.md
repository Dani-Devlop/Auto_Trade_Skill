---
name: onboarding
description: first-run questionnaire (17 questions, safe defaults) that writes trader/config.json; re-run via /setup
---

# onboarding

Run once before anything else. Interactive: `python3 onboarding/onboarding.py`.
Programmatic: `run_onboarding(answers={...})`. Defaults are safe: hybrid style,
forex majors + XAUUSD, AUTO timeframe ladder and session, 1% risk, 3/7 daily and
weekly losing-trade limits, pause after 3 consecutive losses, hard cap 4
concurrent trades, balanced personality, standard gate strictness (self >= 8/11,
external >= 9/11 + G12), 10x effective leverage cap, consensus 2, turbo OFF,
live OFF with per-order approval ON.

Rules for the agent:
- NEVER store credentials here; trader/config.json holds preferences only.
- Secrets go to the local gitignored `.env` (see .env.example).
- Turbo mode carries a hard warning; live mode requires typed per-order approval.
- Small balances: use `suggest_risk(balance)` to propose a lower risk %.

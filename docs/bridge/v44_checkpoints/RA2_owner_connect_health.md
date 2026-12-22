# 3R cycle-1 checkpoint RA2 — OWNER CONNECT MT5 (health poll, R87) (2026-12-22)

Verdict: **MT5 TERMINAL RUNNING — BROKER NOT CONNECTED — OWNER-PENDING (R87 held; agent never writes broker credentials).**

## Health evidence (polls 21:20–21:52Z, R87 = agent polls health only)

| Check | Result |
| --- | --- |
| MT5 terminal (supervisord metatrader) | RUNNING pid 16673 (uptime growing; see RA1 ledger) |
| Port 15557 (AgentBridge EA listener) | **ABSENT** (p15557=0 in every watcher sample) — EA attach requires owner VNC |
| Broker M1 flow | **NOT PRESENT** (no broker login yet; no wire freshness) |
| VNC for owner | x11vnc RUNNING, raw port 5900 LISTEN — owner path: `ballast.proxy.rlwy.net:25873 -> :5900` |
| Telegram send path | OK (RA0 TG delivered, message_id 1548) |
| Bridge health probe | 15557 + M1 flow + TG 200 = 2/3 present (TG OK) |

## Owner action required (verbatim runbook path, R87)

1. Open raw VNC to `ballast.proxy.rlwy.net:25873` (maps to device :5900).
2. In the MT5 terminal window: File -> Login to Trade Account -> broker DEMO
   credentials (owner writes them; agent never handles them, R87/R94).
3. Enable the **Algo Trading** button (toolbar) once logged in.
4. Attach the **AgentBridge** EA to one chart (EA listens on 15557, DATA-ONLY).
5. Agent then re-polls: 15557 LISTEN + broker M1 flow + TG 200 = RA2 PASS.

## Honest state

- MT5 restart (RA1) succeeded; the terminal is UP but logged OUT (fresh start).
- Shadow real-quote sustain (RA4/R96) and bridge cost calibration stay
  **PENDING_REAL_QUOTES** until the owner completes the steps above.
- No fabrication: no M1 flow evidence is claimed anywhere in this cycle.

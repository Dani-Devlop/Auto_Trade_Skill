# Y8 — Demo Ladder status (v24.1 cycle-1)

Stage table (gated; never skip stages; R11: DEMO before LIVE, kill-switch always armed):

| Stage | Definition | Status TODAY | Blocker to next stage |
|---|---|---|---|
| Stage0 | PAPER on forward data; NO real orders | **ACTIVE** (pipeline LIVE: collector rc0 / executor rc0, 35 scenarios; V8 guard rc=7 on any order env var) | — |
| Stage1 REAL-DEMO | REAL demo orders via bridge | **LOCKED** | pass-set=0 (nothing votes/executes) AND owner word CONNECT MT5 absent; per-candidate forward bar n>=200 not yet accrued (Track A forward trades=0; Track B forward trades=0) |
| Stage2 DEMO-BAND | >=1000 demo trades OR >=30 days; demo WR 60–70% & PF>=1.5 & DD<=15 | LOCKED | requires Stage1 completion |
| Stage3 LIVE | owner words CONNECT LIVE (+ optional AUTONOMOUS LIVE); 25% risk 2 weeks | LOCKED | requires Stage2 qualify |

## Stage0 evidence this cycle
- forward_start unchanged 2026-12-12T16:53:54Z; counters: forward_paper_trades=0,
  research_trades=50 (Track C research series; never counts toward promotion).
- Track A (pullback_ma, 3 scenarios) + Track B (DEFAULTS, 14 scenarios): 0 forward
  trades so far — cells accrue per candidate toward n>=200 under FULL B6 bar.
- Demo ladder rung table (0.10–0.25% risk, max open 3, max daily loss 1%, kill-switch
  DD<=15%) is DEFINED in the executor LIMITS and will bind at Stage1 — nothing executes now.
- No order code exists in the running service (V8 refusal path verified rc=7 design).

## Owner decision points queued (awaiting owner words; none self-executed)
1. ACTIVATE BROKER SOURCE — wires broker M1 (AgentBridge, proven attach) as an
   ADDITIONAL forward source; requires prereg revision (broker prereg is
   PREREGISTERED-NOT-ACTIVE; R10: new prereg rev, not retroactive edit).
2. CONNECT MT5 — only meaningful after a candidate passes the FULL forward bar.
3. Historical-bars availability decision (unblocks Y6 D1/D2 backtests; see Y6 checkpoint).

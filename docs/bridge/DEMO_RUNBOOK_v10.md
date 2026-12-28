# DEMO RUNBOOK (v56.1 RG3) — gated; owner words required

## Preconditions (ALL required; any miss = NO demo)
1. OWNER WORD (one of: AUTONOMOUS DEMO / CONNECT MT5 demo orders via
   pass-set>0 path). TINY-SIZE-ACK requires first-confirm first.
2. pass-set > 0 (currently 0 — LOCKED).
3. First-confirm fired on a live-cross cell n>=30 (prestaged-reject armed
   otherwise).
4. Rung-1 sizing only; kill-switch armed; market open (FX open carried).
5. TRUST DOSSIER v10 current; MOCK rehearsal PASS current.
6. Device health green: sshd supervised, MT5 RUNNING, ATS_Bridge attached
   (owner VNC turntable:31442), 15557 listening, reseed counters EXACT.

## Device attach (owner, once SSH returns)
1. Railway console one-liner (permanent R219 fix):
   wget -qO /tmp/r561.sh https://raw.githubusercontent.com/Dani-Devlop/Auto_Trade_Skill/main/scripts/v561_rescue_device.sh && sh /tmp/r561.sh
2. Agent resumes RA1..RA6 autonomously (driver scripts/v561_recovery.py).
3. Owner VNC (turntable.proxy.rlwy.net:31442): login, attach ATS_Bridge EA
   to EURUSD M1 chart, Allow DLL, confirm 15557 DATA-ONLY listener.
4. NO Redeploy (R92); Restart-only if needed (R91).

## Kill-switch / halt
- daily-loss halt 5% / max-DD halt 15% / stale-cycle kill / duplicate block
  (R211 independent risk manager; RD5 policy REFUSES relaxations without
  owner word).

## Post-demo
- first demo fills refine the cost model (RG0); reconcile daily (mismatch=0
  gate); never summed with historical 8,125,655 (R114).

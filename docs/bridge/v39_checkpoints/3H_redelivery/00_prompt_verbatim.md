# 00 — INBOX PROMPT VERBATIM (PHASE 3H (v39) redelivery)

Received 2026-12-22 (sandbox clock 13:47 UTC). Stored verbatim for the record
(3N_cycle1 precedent). Nothing below is paraphrased.

---

# PHASE 3H (v39) - DEVICE ACTIVATION + RESEED + SHADOW START
# Supersedes all previous phases

## STATUS
- Railway ports: SSH:53142→22, VNC:6080, ZMQ:15557
- Device needs: rebuild (if not done), health check, reseed from repo mirrors
- Target: device healthy + shadow recording started

## MISSION
1. CONNECTIVITY VERIFY: Test SSH/VNC/ZMQ from sandbox (owner noVNC:6080 optional)
2. DEVICE HEALTH: Verify supervised services + 48 scenarios + gates + MT5 demo login
3. RESEED: Pull state from repo mirrors (counters/ledgers/binds) + sha-verify + monotonic
4. SHADOW START: Launch shadow child on REAL broker demo quotes (rc=7 locked)
5. GATE MONITOR: Start gate-fire monitoring (H34/A/F/K)
6. INTEGRITY: Tests green + dashboard refresh + daily TG

## HARD RULES
- R1: No real orders (rc=7 locked)
- R2: No bar lowering (1.5x PF floor)
- R3: No auto-promotion (await CONNECT MT5)
- R4: Shadow = REAL broker demo quotes + SYMBOLINFO median spreads + conservative fills
- R5: Reseed sha-verified + monotonic + refuse-overwrite-newer
- R6: All artifacts committed + pushed + TG reported

## SSH CONNECTION
ssh root@tramway.proxy.rlwy.net -p 53142
# Password: <from Railway environment variables>
## DELIVERABLES
- [ ] SSH connectivity verified (pass/fail)
- [ ] Device health check (48 scenarios + services)
- [ ] Reseed complete (counters monotonic + sha match)
- [ ] Shadow child launched (rc=7 + risk manager + kill-switch)
- [ ] Gate-fire monitoring active (H34/A/F/K distances)
- [ ] Dashboard v2.2 + playbook v8 + daily TG
- [ ] Rubric post% (target 77% → 80% after shadow)
- [ ] Send Report to the telegram bot
## STOP
After cycle-1 complete; await owner words: CONNECT MT5 / AUTONOMOUS DEMO / CONNECT LIVE / ...

# TRUST DOSSIER v11 — PHASE 7B-RESUME (v62) cycle-1

Generated 2026-12-29T15:0xZ. Supersedes v10 (v56.1). Required for demo per
R213; demo remains OWNER-WORD gated. rc=7 LOCKED; order EA V9 undeployed;
CAPITAL LOCKED; no orders; counters EXACT fwd9(active)/demo0/hist 8,125,655
never_summed.

## 1. State carried (EXACT, origin truth)
composition **398** (VWA bound; cells latest snapshots count 398 scenarios);
tests bar **885/0** (873 canonical + 12 new boot-bundle pins; full-run RE0);
rubric **88.5** (RE1 recompute-as-no-op — zero new counted evidence); audit
seq **154**; pass-set=4 (walk-forward, owner-granted: AS-013 USDJPY n58 /
AK-015 XAUUSD n56 / AS-007 XAGUSD n59 demo-eligible; AK-005 thin n15
excluded); portfolio REFUSE governing (p_dd>=15% 0.8603 DD-gate hard fail —
v58 FD1; CAPITAL TINY owner-gated only).

## 2. NEW in v11 (vs v10)
- **BRIDGE-VERIFY (R228) adjudicated for this cycle: UNVERIFIED.** Two
  blockers: DEVICE_SSH_DARK (inbound planes dark since (12:47Z,14:27Z];
  egress alive) + EA DATA PATH ABSENT ON ORIGIN (manifest bnc365/yah437,
  zero broker stores; mt5_bridge_status.json never committed). => NO accrual
  claims; 2026-12-29 signals/day = 0 forward trades (verbatim; last fwd
  trade 12-28T20:15Z).
- **BOOT-STABILITY DURABLE (R227)**: repo-owned bundle committed (slim-safe
  pgrep-gated / x11vnc-wait 120s / envstart ONESHOT autorestart=false /
  additive idempotent backup-first supervisord patcher / watchdog 15557
  dark>300s=>TG+1 reattach per episode fail-closed / restart drill
  restart-only). 12 pins ALL PASS. Root cause of recurrence: FA fixes were
  DEVICE-EPHEMERAL. Apply+drill PENDING_DEVICE.
- **EXECUTOR OUTPUT STALE defect OPEN** (device-gated): cells_v14.jsonl
  silent since 11:22:27Z; per-cell forward_bars frozen while collector bars
  fresh; postmortems duplicate-append +4 identical rows/run (~+240/h; ZA1
  tail-rotation guards GH limit). Collector healthy (0 gaps 0 alerts).
- **Counters monotonicity full-walk (378 snapshots)**: fwd_demo=0 + hist
  8,125,655 invariant ALWAYS; 5 disclosed recompute-basis/namespace events
  (12-28T18:05 frozen->active per FB1); strict monotonic within active
  namespace since.
- **Demo pre-stage re-proofs (all sandbox-side)**: rc=7 adversarial x3 PASS;
  v36k MOCK rehearsal passed=true (DD 18.9561% fires kill-switch, block
  after halt, ORDER_CLOSE flatten, journal chain ok, counters untouched);
  v41 CA5 5/5 (bridge zero orders under lock); v34 Z4 7/7 (daily-loss
  circuit-breaker, spread-cap slippage block, EOD flatten, stale-quote,
  gates LOCKED; "UNTESTED on real demo" carried).

## 3. Demo gate (R213 ladder — UNCHANGED, all seven required)
owner word + first-confirm (walk-forward layer SATISFIED per owner grant;
live-cross layer n>=30: 0 cells, A dist=18) + pass-set>0 (4) + rung1 sizing
+ dossier current (this doc) + market-open + kill-switch armed. **Remaining
blockers, in order:** (1) OWNER WORD (absent); (2) R228 bridge verify
(currently UNVERIFIED); (3) device safeguard enablement + V9 deploy decision
(owner-gated); (4) executor-refresh defect resolved. Demo does NOT start
from this dossier — it arms the owner brief only.

## 4. Owner brief (single-glance)
- System is HONEST-PAUSED at the bridge layer; nothing is broken silently:
  every gap above has a named owner action OR a named pending device probe.
- Highest-leverage owner actions: (a) Railway dashboard restart / VNC
  console check to restore inbound planes (then the RB1 bundle + drill +
  watchdog apply in one command); (b) any owner word (AUTONOMOUS DEMO /
  TINY-SIZE-ACK application / KEEP BAR / STOP CAMPAIGN).
- Runbook: docs/bridge/DEMO_RUNBOOK_v10.md (structure carried; v62 deltas:
  apply_boot_bundle.sh one-liner + restart_drill.sh + watchdog unit).

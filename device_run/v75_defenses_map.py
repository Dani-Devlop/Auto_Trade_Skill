#!/usr/bin/env python3
"""v75 MM0-MM2 — 6F defenses wiring map (honest status; no overclaim)."""
import json, pathlib, subprocess, time
ROOT = pathlib.Path("/root/ats")
def has(pattern, files):
    hits = []
    for f in files:
        try:
            if pattern in (ROOT / f).read_text(errors="ignore"):
                hits.append(f)
        except Exception:
            pass
    return hits
m = {
 "schema": "v75-mm-defenses-map",
 "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
 "policy": "stricter-only; research modules are evidence stores unless wired into dispatcher/executor",
 "items": {
  "F1_crowding_decay": {"modules": ["scripts/v28_d7_quality_monitor.py", "data/research/v75_regime.json"],
      "status": "RESEARCH-STORED", "wired": "decay monitor report; executor wiring NOT present (honest)"},
  "F2_liquidity_sweep": {"modules": ["p2b_primitives.p_failure_fade", "scripts/v75_entry_quality.py (sweep-reclaim)"],
      "status": "ENGINE+SCORER", "wired": "engine-exact primitive + MH scorer confluence"},
  "F3_spoof_passive": {"modules": [], "status": "NOT-WIRED", "wired": "no L2/orderbook store -> honest zero (no fabrication)"},
  "F4_regime_shift": {"modules": ["scripts/v27_b2_regime_sweep.py", "engine regime_grid masks", "data/research/v75_regime.json"],
      "status": "ENGINE+RESEARCH", "wired": "regime masks enforced in engine; MO0 refresh this cycle"},
  "F5_adversarial_failclosed": {"modules": ["v70_dispatcher G0 rc=7", "v701_forward_engine V8 guard"],
      "status": "ENFORCED", "wired": "rc=7 live lock; tests carried + pinned"},
  "F6_live_vs_shadow_divergence": {"modules": ["scripts/v32_h8_exec_quality.py", "data/forward/reports/*reconcile*"],
      "status": "RESEARCH-STORED", "wired": "forward divergence alert requires bridges (DOWN -> honest zero this cycle)"},
  "news_veto": {"modules": [], "status": "NOT-WIRED", "wired": "no calendar store; MT5 NewsEnable=0; fail-closed stance: veto blocks without data once wired; disclosed"},
  "whale_onchain_confluence": {"modules": ["data/onchain/btc_balances.csv", "data/onchain/eth_balances.csv", "data/onchain/features_hourly.csv"],
      "status": "STORE-CARRIED", "wired": "stores carried (2026-12-30); refresh needs on-chain API creds (absent) -> NOT attempted, disclosed; crypto stricter-only forward-only policy carried"}
 }
}
(ROOT / "data/research/v75_defenses_map.json").write_text(json.dumps(m, indent=1))
print("defenses map written")

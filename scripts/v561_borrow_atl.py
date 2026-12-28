#!/usr/bin/env python3
"""PHASE 6C-FULL (v56.1) — RD0 decision-log + RD2 standardized risk metrics +
RD5 configurable risk-policy (borrowed from ATL; additive, secondary-only).

Decision-log: append-only JSONL, per-record sha256 chain (tamper-evident),
per-trade reason fields; feeds dossier/audit. NO orders; rc=7-compatible.

Risk metrics: standardized VaR/CVaR/ES/Sharpe/Sortino/Calmar/maxDD/TUW on R
units (and at-rung USD when a rung fraction is given).

Risk policy: configurable, fail-closed; RELAXING any limit REFUSES without an
explicit owner word (R2 no bar lowering).
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import time
from typing import Dict, List, Optional, Sequence

import numpy as np


# ================================================================ RD0 log
def dlog_append(path: pathlib.Path, record: Dict) -> Dict:
    """Append one decision record with a sha256 chain. Returns the written
    envelope. Fields required: ts, decision, reason. Chain: prev -> sha."""
    lines = path.read_text().splitlines() if path.exists() else []
    prev = ""
    if lines:
        try:
            prev = json.loads(lines[-1]).get("sha", "")
        except Exception:
            prev = ""
    env = {"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "ts": record.get("ts"),
           "decision": record.get("decision"),
           "reason": record.get("reason"),
           "cell": record.get("cell"),
           "symbol": record.get("symbol"),
           "side": record.get("side"),
           "defense_layer": record.get("defense_layer", "none"),
           "gate_state": record.get("gate_state", "rc7_locked_pass_set_0"),
           "prev": prev}
    env["sha"] = hashlib.sha256(json.dumps(env, sort_keys=True).encode()
                                ).hexdigest()[:16]
    with path.open("a") as fh:
        fh.write(json.dumps(env, sort_keys=True) + "\n")
    return env


def dlog_verify(path: pathlib.Path) -> Dict:
    """Recompute the chain over the whole log; report entries + break point."""
    lines = path.read_text().splitlines() if path.exists() else []
    prev = ""
    broken = None
    for i, line in enumerate(lines):
        try:
            env = json.loads(line)
        except Exception:
            broken = i
            break
        payload = {k: v for k, v in env.items() if k != "sha"}
        sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()
                             ).hexdigest()[:16]
        if env.get("prev") != prev or env.get("sha") != sha:
            broken = i
            break
        prev = env["sha"]
    return {"entries": len(lines), "chain_ok": broken is None,
            "broken_at": broken, "head": prev}


# ================================================================ RD2 metrics
def risk_metrics_R(pnl_R: Sequence[float], rung_frac: float = 0.001,
                   equity: float = 3000.0) -> Dict:
    """Standardized risk metrics on R units (ATL-style). pnl_R chronological.
    TUW = time (in trades) underwater maximum. All floats; empty-safe."""
    a = np.asarray(list(pnl_R), dtype=float)
    n = int(a.size)
    if n == 0:
        return {"n": 0}
    eq = equity * np.cumprod(1.0 + rung_frac * a)
    peak = np.maximum.accumulate(np.maximum(eq, equity))
    dd_usd = peak - eq
    dd_pct = dd_usd / peak * 100.0
    tuw = 0
    cur = 0
    for i in range(n):
        if eq[i] < peak[i]:
            cur += 1
            tuw = max(tuw, cur)
        else:
            cur = 0
    ret = a
    sharpe = float(ret.mean() / ret.std() * np.sqrt(252.0)) if ret.std() > 0 else None
    downside = ret[ret < 0]
    sortino = (float(ret.mean() / downside.std() * np.sqrt(252.0))
               if downside.size and downside.std() > 0 else None)
    total_ret_pct = float((eq[-1] / equity - 1.0) * 100.0)
    yrs = max(n / 252.0, 1e-9)
    calmar = (float((total_ret_pct / 100.0) / yrs / (dd_pct.max() / 100.0))
              if dd_pct.max() > 0 else None)
    var99 = float(np.percentile(a, 1)) if n >= 100 else None
    cvar99 = (float(a[a <= np.percentile(a, 1)].mean())
              if n >= 100 and (a <= np.percentile(a, 1)).any() else None)
    return {"n": n, "exp_R": float(a.mean()), "std_R": float(a.std()),
            "sharpe_ann": sharpe, "sortino_ann": sortino,
            "max_dd_pct": float(dd_pct.max()),
            "tuw_trades": int(tuw),
            "var99_R": var99, "cvar99_R": cvar99,
            "total_return_pct": total_ret_pct, "calmar": calmar,
            "final_equity_usd": float(eq[-1])}


# ================================================================ RD5 policy
DEFAULT_POLICY = {
    "schema": "v561-risk-policy",
    "mode": "paper",
    "require_owner_word_demo": True,
    "require_owner_word_live": True,
    "daily_loss_halt_pct": 5.0,
    "max_dd_halt_pct": 15.0,
    "max_concurrent": 3,
    "heat_cap_pct": 3.0,
    "kill_stale_cycles": 5,
}

RELAX_KEYS = {"require_owner_word_demo", "require_owner_word_live",
              "daily_loss_halt_pct", "max_dd_halt_pct", "max_concurrent",
              "heat_cap_pct", "kill_stale_cycles"}


def load_policy(path: Optional[pathlib.Path] = None) -> Dict:
    if path is not None and path.exists():
        pol = json.loads(path.read_text())
        for k, v in DEFAULT_POLICY.items():
            pol.setdefault(k, v)
        return pol
    return dict(DEFAULT_POLICY)


def validate_policy_change(current: Dict, proposed: Dict,
                           owner_word: Optional[str]) -> Dict:
    """Fail-closed: any RELAXATION requires an explicit owner word; tightenings
    are allowed. Returns {allowed, relaxations, verdict}."""
    relax = []
    for k in RELAX_KEYS:
        if k not in proposed:
            continue
        c, p = current.get(k), proposed.get(k)
        if c == p:
            continue
        if k in ("require_owner_word_demo", "require_owner_word_live"):
            if c is True and p is False:
                relax.append(k)
        else:
            try:
                if float(p) > float(c):
                    relax.append(k)
            except (TypeError, ValueError):
                relax.append(k)
    allowed = not relax or (owner_word or "").strip() != ""
    return {"allowed": allowed,
            "relaxations": relax,
            "verdict": "ALLOWED" if allowed else
                       "REFUSED_RELAX_REQUIRES_OWNER_WORD (R2 no bar lowering)"}


def policy_drill(pol: Dict, kill_state: Dict, day_loss_pct: float,
                 stale_cycles: int, duplicates: int) -> Dict:
    """Additive drill: evaluate kill conditions against a policy (no orders)."""
    fires = []
    if day_loss_pct >= pol["daily_loss_halt_pct"]:
        fires.append("daily_loss_halt")
    if kill_state.get("dd_pct", 0.0) >= pol["max_dd_halt_pct"]:
        fires.append("max_dd_halt")
    if stale_cycles >= pol["kill_stale_cycles"]:
        fires.append("stale_kill")
    if duplicates > 0:
        fires.append("duplicate_block")
    return {"fires": fires, "halt": bool(fires),
            "verdict": "HALT_FLATTEN" if fires else "NOMINAL"}

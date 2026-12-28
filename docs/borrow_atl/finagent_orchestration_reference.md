# Borrowed-from-ATL: FinAgent-style orchestration — OPTIONAL REFERENCE (RD6)

Status: **reference/design-only** (v56.1 RD6). Nothing here is activated; the
frozen gates, the executor pipeline, and the R211 guardrails are UNCHANGED.

## Mapping FinAgent-style multi-agent orchestration onto the existing stack

| FinAgent role | Existing ATS counterpart | Delta required |
|---|---|---|
| Trading agent | `forward_execution.py` cycle engine (V8 guard, rc=7) | none |
| Tool agents (data) | `v14_collector.py` (Binance/Yahoo, T1/T2/T3-gated) | none |
| Reflection agent | gate monitor `v313l_gate_monitor.py` + RC6 divergence alert | none |
| Memory | `forward_state` ledgers + audit chain (R-serialized) | none |
| Risk manager | `v541_guardrails` (independent pre-order risk mgr) + RD5 policy | none |
| Human approval | owner words (R2/R87; CONNECT MT5 / AUTONOMOUS DEMO) | none |

Conclusion recorded for the dossier: the campaign ALREADY implements the
FinAgent control pattern with stronger guarantees (pre-registration, frozen
gates, honest-zero discipline). No component is adopted that would bypass an
owner gate; orchestration remains supervisord (R219) — no scheduler (R97).

## Why this stays reference-only
- Any autonomous "agent deciding to trade" layer would violate R171/R172
  (capital LOCKED; pass-set=0).
- The executor's only change path is a fail-closed, anchor-counted patch
  (AA0 pattern) committed to the repo — never a runtime agent decision.

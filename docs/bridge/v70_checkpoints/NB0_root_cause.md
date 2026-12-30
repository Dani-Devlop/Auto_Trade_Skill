# v70.1 NB0 — EMISSION-LOCUS ROOT-CAUSE TABLE (R258) 2026-12-30T12:05Z

Symptom: 45min+ watch dirr=0 / "signal pending" while MC2 proved 34/34 engines
FIRE on their own validated windows => drought is PLUMBING, not strategies.

## Repo-plane evidence (byte-verified this session)

| Component | Path / mechanism | State |
| --- | --- | --- |
| Legacy shadow plane (writer) | v14_executor.py `_v45_shadow_emit` -> appends `data/forward/shadow/signals_inbox.jsonl` + `shadow/emitted.json` (SHADOW_EMITTED) | emitted.json stale since 12-24; shadow trio frozen 2026-12-28T17:37:45 (carried truth + probe to confirm device-side) |
| Shadow executor (fills sim) | v45_shadow_engine.py consumes the same inbox, journals fills | frozen with the trio |
| Dispatcher locus | v70_dispatcher.py read `INBOX = /root/forward_state/data/forward/shadow/signals_inbox.jsonl` ONLY (pre-patch) | reads the FROZEN plane => 0 new lines => dirr=0 (plumbing proof) |
| Executor log | fresh (post 12-28T18:05 namespace switch per carried truth) | executor ALIVE but its signal emission not reaching the dispatcher locus |
| Engine truth | MC2 34/34 FIRE (de2928f); ME 42 promoted (0a248cd) | strategies live; emission broken |

Root cause (repo-plane): DISPATCHER-WRITER LOCUS MISMATCH. The dispatcher is
wired to the frozen shadow-plane inbox; no live writer feeds that path since
12-28T17:37:45. Device-plane confirmation (fresh executor emission file path,
shadow child liveness) pending NA1 probe; this table is updated by NB1 deploy.

## Fix shipped sandbox-side (R214 additive, deployed at NB1/NC windows)

1. `v701_forward_engine.py` — NEW per-bar writer: evaluates ALL 93 registry
   cells (v70_paper_allowlist_v2.json = v68 promoted 50 + v70 ME promoted 42 +
   P7 pass-set 3; dedup keeps deepest ladder, 2 dual-ladder cells disclosed)
   on each NEW COMPLETED bar (R220) via the engine-exact path (vb.indicators ->
   primitive -> vb.apply_masks; entry_once day-dedup replicated; 250-bar warm
   guard; flood guard min_ts). Emits schema-compatible FORWARD_SIGNAL lines to
   BOTH loci: LEGACY inbox (what the dispatcher already reads) + FRESH mirror
   `v70_dispatch/engine_inbox.jsonl`. Only 15557 DATA verbs; rc=7 guard; NO
   retune (scen = variants(scen_of(base, symbol))[rung] — the exact variant the
   miner promoted; parity: 90/93 EXACT recompute, 3 pass-set window-by-construction
   disclosed, 0 mismatches shipped).
2. `v701_allowlist_v2.py` + `v70_paper_allowlist_v2.json` — registry with
   per-entry scen_sha16, metrics, source, parity verdict; conservative
   full-series exp_R for pass-set cells (G7 cost-floor input; XAGUSD -0.291
   full-series exp_R disclosed => its signals will be cost-floor-gated, honest).
3. `v70_dispatcher.py` patch — INBOXES = [LEGACY, FRESH] union with per-locus
   cursors (legacy single-cursor state migrated one-time, additive);
   load_allowlist() v2-first with v1 fallback; G3 lookup klass|symbol then
   klass; drained loci => verbatim "signal pending" (semantics unchanged).
4. Tests 20/20 (`tests/test_v70_dispatcher.py` updated: dual-locus union,
   migration, v2 registry shape 93/90/0, pass-set conservative metrics).
5. Engine smoke (sandbox): 93/93 cells initialized, 0 emitted (first-run
   only-future mode), 0 skips; flood-guard proof 211->105 after cut, strictly
   newer, risk_ret in range; static-only disclosure path exercised.

Device deploy + live replay proof = NB1 device window (SSH R257 backoff);
NB2 drought A/B on the LIVE window follows the same root-cause table.

# v46 MIRROR INTEGRITY — state->repo mirror gap DISCLOSED + FIXED

## Discovery (this cycle, honest)
- The repo-tree copies of counters.json / cells_v14.jsonl / checkpoints.json / backfill_log.jsonl / reports/ / audit/ were STALE since 2026-12-18T10:37Z (last fresh commit 36fc278) — 5 days. GitHub-as-transport was broken for counted-state while appearing healthy (shadow/broker writers touch the repo tree directly, so those flowed).
- The carried belief "push-gate proven" held only for the shadow namespace.

## Defects found and fixed (all disclosed in commit messages verbatim)
- D1: first mirror cycle (279f8ab) let the STALE state-tree shadow journal (853 lines, 2026-12-22T18:07Z leftover) overwrite the FRESHER repo-tree journal (1277 lines, live) — evidence truncation PUSHED. Fixed: restored from git history (2e19eef), mirror v2 copies ONLY when the state-tree source is strictly NEWER (mtime guard).
- D2: counters/cells absent from the first mirror commit — closed by mirror v2 + append-sync: append-only jsonl ledgers sync by tail-append with prefix-sha256 verification (cells_v14.jsonl 52MB -> ~150KB delta per cycle; proven: "+147388 bytes" log line).
- D3: gitignore bare-dir variant ("data/forward/trades" without slash) survived the slash-form fix — trades npz ledgers initially not staged. Fixed (commit a8e560d); 23 ledgers tracked (~100KB).

## Post-fix state (verified)
- 542b38b: counters.json fresh (generated 11:29:51Z) + cells +118,206 lines + checkpoints/manifest/postmortems/heartbeats/cot/reports — ALL fresh on origin.
- WHITELIST += retirements.json, kill_switch_state.json (R107), data/forward/audit/, data/forward/trades/ (owner word TE1: per-trade ledgers via GitHub; raw bars stay VPS-local per V1 — gitignore amended, NOT removed).
- §2 TG reports now read FRESH counters (previously the stale repo-tree copy — disclosed).

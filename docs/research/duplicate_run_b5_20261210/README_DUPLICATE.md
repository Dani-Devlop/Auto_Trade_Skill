# DUPLICATE — divergent B5 re-run snapshot (2026-12-10) — DO NOT COUNT

**STATUS: DUPLICATE. Everything under this directory is archived evidence of a
divergent duplicate B5 re-run. It is EXCLUDED from anchors, state.json, anchor
counts, playbook-candidate counts, and every derived statistic in this repo.
Never double-count B5. Never merge shas from this tree into the canonical
ledger.**

## Provenance

- Source snapshot: `phase2_b5_20261210_114151.tar.gz` (sha256-verified against
  its `.sha256` sidecar, archived here as
  `phase2_b5_20261210_114151.tar.gz.sha256`), produced 2026-12-10 during an
  earlier state-recovery attempt driven by a faulty prior instruction (now
  REVOKED by the owner in master prompt PHASE 2 RECONCILE & PUSH FINAL v6,
  §4.3).
- Tree shape: `state-recon/Auto_Trade_Skill/` — 365 text files (225 .md,
  119 .json, 18 .py, 2 .sh, 1 .txt), ~16.5 MB, no binaries, no raw book bytes.
- The tree carries its own `Learned4BookBeforeBackTest.md` listing 35 book
  anchors: a re-run that re-created B1-B5 state along a divergent chain. It has
  no `.git` history of its own.
- The `.sha256` sidecar of the canonical B5 snapshot of 2026-12-09
  (`phase2_b5_20261209_134818.tar.gz.sha256`) is archived alongside for
  provenance contrast: that snapshot's chain IS the canonical history (it is
  contained in the restored b7 chain); this directory's chain is not.

## Relationship to the canonical chain

- CANONICAL learning chain = the repo's own commit history ending at the B7
  closeout commit `a26bc12` (restored from `phase2_b7_20261209_215314.tar.gz`).
  Canonical ledger: 42 anchors, banner
  "Learned4BookBeforeBackTest.md COMPLETE — 7 batches, 42 anchors".
- The canonical B5 books (harris_te, lien_dts, laidi_cti, menkhoff_cm,
  menkhoff_op, gao_mim = Books 30-35) were learned ONCE on the canonical chain
  (commits `2aeb081`, `bdb3610`, `c7f1ffb` and siblings). The artifacts here
  are a parallel re-run of overlapping scope and MUST NOT be referenced as
  learning evidence for B5.

## Integrity note

Files are preserved byte-for-byte as extracted from the snapshot (including
this directory label). Nothing in this tree feeds `inbox/state.json`, the
canonical ledger, or any count. It exists so the divergent artifacts remain
inspectable without contaminating the canonical chain (§7 honesty: no double
anchors).

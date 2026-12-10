#!/usr/bin/env bash
# Phase-2 B5 durability snapshot (download/ persists across sandbox recycles).
# Adapted from phase2_b4_snapshot.sh for the state-recon fresh clone layout.
set -uo pipefail
SNAP_DIR=/home/z/my-project/download
REPO=/home/z/my-project/state-recon/Auto_Trade_Skill
NAME="phase2_b5_$(date +%Y%m%d_%H%M%S).tar.gz"

cd /home/z/my-project
tar czf "$SNAP_DIR/$NAME" \
  --exclude='state-recon/Auto_Trade_Skill/inbox/raw' \
  --exclude='state-recon/Auto_Trade_Skill/inbox/figures' \
  --exclude='state-recon/Auto_Trade_Skill/.git' \
  --exclude='workspace/tmp' \
  state-recon/Auto_Trade_Skill/scripts \
  state-recon/Auto_Trade_Skill/task.md \
  state-recon/Auto_Trade_Skill/inbox/intake_log_b5.txt \
  state-recon/Auto_Trade_Skill/inbox/state.json \
  state-recon/Auto_Trade_Skill/inbox/batch5_intake.json \
  state-recon/Auto_Trade_Skill/Learned4BookBeforeBackTest.md \
  state-recon/Auto_Trade_Skill/docs/research/learned \
  2>/dev/null
( cd /home/z/my-project && sha256sum "$SNAP_DIR/$NAME" > "$SNAP_DIR/$NAME.sha256" )
echo "SNAPSHOT $SNAP_DIR/$NAME"
echo "sha256_12: $(cut -c1-12 "$SNAP_DIR/$NAME.sha256")"

#!/usr/bin/env bash
# Phase-2 B4 durability snapshot / restore (post-recycle recovery aid).
# download/ persists across sandbox recycles; repo workspace does not.
# Usage:
#   phase2_b4_snapshot.sh           -> create snapshot in download/
#   phase2_b4_restore.sh <file>     -> restore snapshot over the tree
set -euo pipefail
SNAP_DIR=/home/z/my-project/download
REPO=/home/z/my-project/Auto_Trade_Skill
WS=/home/z/my-project/workspace
NAME="b4_workshop_$(date +%Y%m%d_%H%M%S).tar.gz"

if [ "${1:-}" != "restore" ]; then
  cd /home/z/my-project
  tar czf "$SNAP_DIR/$NAME" \
    --exclude='Auto_Trade_Skill/inbox/raw' \
    --exclude='Auto_Trade_Skill/inbox/figures' \
    --exclude='Auto_Trade_Skill/.git' \
    --exclude='workspace/tmp' \
    Auto_Trade_Skill/scripts \
    Auto_Trade_Skill/task.md \
    Auto_Trade_Skill/inbox \
    Auto_Trade_Skill/Learned4BookBeforeBackTest.md \
    Auto_Trade_Skill/docs/research/learned \
    workspace/pages \
    workspace/digests \
    2>/dev/null
  ( cd /home/z/my-project && sha256sum "$SNAP_DIR/$NAME" > "$SNAP_DIR/$NAME.sha256" )
  echo "SNAPSHOT $SNAP_DIR/$NAME"
  echo "sha256_12: $(cut -c1-12 "$SNAP_DIR/$NAME.sha256")"
else
  FILE="${2:?usage: phase2_b4_snapshot.sh restore <file>}"
  cd /home/z/my-project
  tar xzf "$FILE"
  echo "RESTORED $FILE"
fi

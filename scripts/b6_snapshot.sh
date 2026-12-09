#!/usr/bin/env bash
# Phase-2 B6 durability snapshot / restore (recycle-recovery aid, v2).
# download/ persists across sandbox recycles; workspace + repo .git do not.
# v2 FIX: INCLUDES Auto_Trade_Skill/.git (v1 excluded it — cost B5 history twice).
# Raws are excluded (byte-deterministic re-intake from upload/ is cheap).
# Usage:
#   b6_snapshot.sh                    -> create snapshot in download/
#   b6_snapshot.sh restore <file>     -> restore snapshot over the tree
set -euo pipefail
SNAP_DIR=/home/z/my-project/download
NAME="phase2_b6_$(date +%Y%m%d_%H%M%S).tar.gz"

if [ "${1:-}" != "restore" ]; then
  cd /home/z/my-project
  tar czf "$SNAP_DIR/$NAME" \
    --exclude='Auto_Trade_Skill/inbox/raw' \
    --exclude='Auto_Trade_Skill/inbox/figures' \
    --exclude='workspace/tmp/b6_scan' \
    Auto_Trade_Skill \
    workspace/pages \
    workspace/digests \
    workspace/tmp/b6_chunk_plan.json \
    2>/dev/null
  ( cd /home/z/my-project && sha256sum "$SNAP_DIR/$NAME" > "$SNAP_DIR/$NAME.sha256" )
  echo "SNAPSHOT $SNAP_DIR/$NAME"
  echo "sha256_12: $(cut -c1-12 "$SNAP_DIR/$NAME.sha256")"
else
  FILE="${2:?usage: b6_snapshot.sh restore <file>}"
  cd /home/z/my-project
  tar xzf "$FILE"
  echo "RESTORED $FILE"
fi

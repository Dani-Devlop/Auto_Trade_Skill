#!/usr/bin/env bash
# v81 R300: session-start bootstrap — set TRUE identity in EVERY fresh clone
# before any commit is possible. Run right after `git clone` / on session start:
#   bash scripts/clone_bootstrap.sh [repo_path]
# Fail-closed: exits nonzero if the guard cannot establish the TRUE identity.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="${1:-$(git rev-parse --show-toplevel 2>/dev/null || echo "$HERE/..")}"
python3 "$HERE/ats_identity_guard.py" --fix --repo "$REPO"
python3 "$HERE/ats_identity_guard.py" --verify --repo "$REPO"
echo "bootstrap: identity pinned to Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com> in $REPO"

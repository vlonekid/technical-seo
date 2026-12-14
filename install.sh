#!/usr/bin/env bash
set -euo pipefail

SLUG="technical-seo"
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST="${XDG_CONFIG_HOME:-$HOME/.config}/opencode/skills/$SLUG"

if [[ ! -f "$SRC/SKILL.md" ]]; then
  echo "SKILL.md not found next to install.sh" >&2
  exit 1
fi

mkdir -p "$DEST"
if command -v rsync >/dev/null 2>&1; then
  rsync -a --delete \
    --exclude '.git' \
    --exclude 'node_modules' \
    --exclude '__pycache__' \
    --exclude 'audit-shots' \
    "$SRC"/ "$DEST"/
else
  (cd "$SRC" && tar --exclude=.git --exclude=node_modules --exclude=__pycache__ --exclude=audit-shots -cf - .) | (cd "$DEST" && tar -xf -)
fi

echo "Installed '$SLUG' to: $DEST"
echo "Restart OpenCode, then use: @$SLUG"

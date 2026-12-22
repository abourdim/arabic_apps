#!/usr/bin/env bash
# ============================================================
# Workshop-Diy — 02_clone_all.sh
# Update arabic_apps, and fill repos/ with every app:
#   - a link to its folder in arabic_apps
#   - or a clone of its own GitHub repo (see app-repos.sh)
# ============================================================

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/app-repos.sh"
DEST_DIR="$SCRIPT_DIR/repos"
mkdir -p "$DEST_DIR"

echo "🔄 Updating $APPS_REPO..."
git -C "$APPS_ROOT" pull --quiet --ff-only || echo "  ⚠️  Could not update $APPS_REPO"

total=0
for name in $(list_apps) $OTHER_REPOS; do
  if ! has_own_repo "$name"; then
    # A clone from before the move stays as it is
    [ -e "$DEST_DIR/$name" ] || ln -s "../../$name" "$DEST_DIR/$name"
  elif [ -d "$DEST_DIR/$name" ]; then
    echo "  ♻️  Updating $name"
    git -C "$DEST_DIR/$name" pull --quiet 2>/dev/null || echo "  ⚠️  Failed: $name"
  else
    echo "  📦 Cloning $name"
    git clone --quiet --depth 1 "https://github.com/$GITHUB_USER/$name.git" "$DEST_DIR/$name" 2>/dev/null || echo "  ⚠️  Failed: $name"
  fi
  total=$((total + 1))
done

echo ""
echo "✅ Done! $total apps in $DEST_DIR"

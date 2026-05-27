#!/bin/bash
set -e

INSTALL_DIR="$(cd "$(dirname "$0")" && pwd)"
TARGET_REPO="${1:-.}"

if [ ! -d "$TARGET_REPO/.git" ]; then
    echo "Error: '$TARGET_REPO' is not a git repository"
    exit 1
fi

HOOK_FILE="$TARGET_REPO/.git/hooks/prepare-commit-msg"

echo "Installing commit-gen dependencies..."
pip install -e "$INSTALL_DIR" --quiet

echo "Writing hook to $HOOK_FILE..."
sed "s|__COMMITGEN_DIR__|$INSTALL_DIR|g" "$INSTALL_DIR/hooks/prepare-commit-msg" > "$HOOK_FILE"
chmod +x "$HOOK_FILE"

echo ""
echo "commit-gen installed in: $TARGET_REPO"
echo ""
echo "Next: export OPENROUTER_API_KEY=<your-key>"
echo "Then: git add <files> && git commit"

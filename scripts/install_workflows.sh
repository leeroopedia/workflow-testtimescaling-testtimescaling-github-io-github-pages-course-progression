#!/usr/bin/env bash
# Install GitHub Actions workflow files from the workflow_templates/ directory
# into .github/workflows/ so they become active.
#
# Usage:
#   bash scripts/install_workflows.sh
#
# This is needed because GitHub requires the `workflow` scope on personal access
# tokens to push workflow files. When cloning from the template, the workflows
# are stored in workflow_templates/ and must be copied into place.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(dirname "$SCRIPT_DIR")"

SOURCE_DIR="$REPO_ROOT/workflow_templates"
TARGET_DIR="$REPO_ROOT/.github/workflows"

if [ ! -d "$SOURCE_DIR" ]; then
    echo "Error: workflow_templates/ directory not found at $SOURCE_DIR"
    exit 1
fi

mkdir -p "$TARGET_DIR"

count=0
for f in "$SOURCE_DIR"/*.yml; do
    if [ -f "$f" ]; then
        cp "$f" "$TARGET_DIR/"
        echo "Installed: $(basename "$f")"
        count=$((count + 1))
    fi
done

echo ""
echo "Installed $count workflow files to .github/workflows/"
echo ""
echo "Next steps:"
echo "  git add .github/workflows/"
echo "  git commit -m 'Install course progression workflows'"
echo "  git push"

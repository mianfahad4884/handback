#!/usr/bin/env bash
set -euo pipefail

TARGET="${HOME}/.claude/skills/handback"
mkdir -p "$TARGET"
cp "$(dirname "$0")/SKILL.md" "$TARGET/SKILL.md"
cp "$(dirname "$0")/validate_handoff.py" "$TARGET/validate_handoff.py"
echo "Installed Handback to $TARGET"
echo "Say 'save handoff' in any Claude Code session."
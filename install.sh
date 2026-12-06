#!/usr/bin/env bash
set -euo pipefail
TARGET="${HOME}/.claude/skills/handback"
BASE="https://raw.githubusercontent.com/mianfahad4884/handback/main"
mkdir -p "$TARGET"
curl -fsSL "${BASE}/SKILL.md" -o "$TARGET/SKILL.md"
curl -fsSL "${BASE}/validate_handoff.py" -o "$TARGET/validate_handoff.py"
echo "Installed Handback to $TARGET"
echo "Say 'save handoff' in any Claude Code session."

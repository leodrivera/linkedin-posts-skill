#!/usr/bin/env bash
# Idempotent installer for the LinkedIn Posts skills.
#
# - Installs Python deps (playwright) via uv.
# - Installs the Chromium browser used by scripts/render_hero.py.
# - Symlinks both sub-skills into ~/.claude/skills/ for global discoverability.
#
# Safe to re-run.

set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_DIR="${HOME}/.claude/skills"

echo "==> Installing Python dependencies (uv sync)"
( cd "${REPO_DIR}" && uv sync )

echo "==> Installing Playwright Chromium browser"
( cd "${REPO_DIR}" && uv run playwright install chromium )

echo "==> Linking skills into ${SKILLS_DIR}"
mkdir -p "${SKILLS_DIR}"
ln -sfn "${REPO_DIR}/skills/linkedin-curator" "${SKILLS_DIR}/linkedin-curator"
ln -sfn "${REPO_DIR}/skills/linkedin-post-generator" "${SKILLS_DIR}/linkedin-post-generator"

echo "==> Done"
echo
echo "Skills installed:"
echo "  - linkedin-curator"
echo "  - linkedin-post-generator"
echo
echo "First skill invocation will create the two Notion databases (with your"
echo "confirmation) under the 'LinkedIn Posts' page — no separate setup step needed."

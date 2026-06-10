#!/bin/bash
set -euo pipefail

# Uniquement en environnement remote (Claude Code on the web)
if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ]; then
  exit 0
fi

cd "${CLAUDE_PROJECT_DIR:-$(git rev-parse --show-toplevel)}"

echo "→ Installation des dépendances Python (uv sync)..."
uv sync

echo "→ Installation de QMD..."
npm install -g @tobilu/qmd

echo "→ Installation des pre-commit hooks..."
uv run pre-commit install

echo "→ Enregistrement des collections QMD..."
bash scripts/setup-qmd.sh

echo "→ Mise à jour de l'index QMD..."
qmd update

echo "✓ Environnement prêt."

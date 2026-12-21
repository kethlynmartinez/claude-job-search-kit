#!/usr/bin/env bash
# Installs the kit's agents, skills and templates.
# Usage: ./install.sh [en|pt-BR] [workspace_dir] [user|project]
set -euo pipefail
LANG_DIR="${1:-en}"
WORKSPACE="${2:-$PWD}"
SCOPE="${3:-user}"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$ROOT/$LANG_DIR"
[ -d "$SRC" ] || { echo "Unknown language folder: $LANG_DIR (use en or pt-BR)"; exit 1; }

if [ "$SCOPE" = "user" ]; then CLAUDE="$HOME/.claude"; else CLAUDE="$WORKSPACE/.claude"; fi
mkdir -p "$CLAUDE/agents" "$CLAUDE/skills"

for f in "$SRC"/agents/*.md; do
  dest="$CLAUDE/agents/$(basename "$f")"
  if [ -e "$dest" ]; then read -r -p "$(basename "$f") exists. Overwrite? (y/N) " a; [[ "$a" =~ ^[yYsS] ]] || { echo "kept  $dest"; continue; }; fi
  cp "$f" "$dest"; echo "agent $dest"
done

for d in "$SRC"/skills/*/; do
  name="$(basename "$d")"; dest="$CLAUDE/skills/$name"
  if [ -e "$dest" ]; then read -r -p "$name exists. Overwrite? (y/N) " a; [[ "$a" =~ ^[yYsS] ]] || { echo "kept  $dest"; continue; }; fi
  rm -rf "$dest"; cp -R "$d" "$dest"; echo "skill $dest"
done

if [ -e "$WORKSPACE/job-search" ]; then
  echo "job-search/ already exists in $WORKSPACE. Templates NOT copied (your data is safe)."
else
  mkdir -p "$WORKSPACE"
  cp -R "$SRC/templates/job-search" "$WORKSPACE/job-search"
  echo "templates -> $WORKSPACE/job-search"
fi
mkdir -p "$WORKSPACE/scripts" && cp "$ROOT/scripts/ats_check.py" "$WORKSPACE/scripts/"
echo
echo "Done. Next: open Claude Code in $WORKSPACE and fill job-search/profile/PROFILE.md and job-search/RULES.md."

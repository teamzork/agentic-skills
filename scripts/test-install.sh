#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
sandbox="$(mktemp -d)"
trap 'rm -rf "$sandbox"' EXIT
mkdir -p "$sandbox/home" "$sandbox/project"
cd "$sandbox/project"
HOME="$sandbox/home" CODEX_HOME="$sandbox/home/.codex" XDG_CONFIG_HOME="$sandbox/home/.config" \
  DO_NOT_TRACK=1 npx --yes skills@1.12.2 add "$root" --skill '*' -a codex -y
python3 "$root/scripts/validate.py" --installed "$PWD/.agents/skills"

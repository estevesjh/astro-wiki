#!/usr/bin/env bash
#
# start-agy.sh — launch Antigravity CLI (agy) inside the Astro LLM Wiki repo.
#
# Usage:
#   ./start-agy.sh                          # starts interactive agy with gemini-4-hydrogen-high
#   ./start-agy.sh --model gemini-4-neon-high
#   ./start-agy.sh -p "Query the wiki..."   # forwards all flags to agy
#
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENV_FILE="${ENV_FILE:-${SCRIPT_DIR}/.env}"

if [[ -f "$ENV_FILE" ]]; then
  set -a
  # shellcheck disable=SC1090
  source "$ENV_FILE"
  set +a
fi

if ! command -v agy >/dev/null 2>&1; then
  echo "error: 'agy' CLI not found on PATH" >&2
  exit 1
fi

has_model=0
for arg in "$@"; do
  if [[ "$arg" == "--model" || "$arg" == --model=* ]]; then
    has_model=1
    break
  fi
done

cd "$SCRIPT_DIR"
export LLM_PROVIDER="${LLM_PROVIDER:-agy}"

if [[ "$has_model" -eq 0 ]]; then
  DEFAULT_MODEL="${AGY_MODEL:-gemini-4-hydrogen-high}"
  echo "Starting agy in $SCRIPT_DIR (model: $DEFAULT_MODEL)..."
  exec agy --model "$DEFAULT_MODEL" "$@"
else
  echo "Starting agy in $SCRIPT_DIR..."
  exec agy "$@"
fi

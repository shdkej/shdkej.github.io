#!/usr/bin/env bash
set -euo pipefail
repo="$(cd "$(dirname "$0")" && pwd)"
if [[ "$#" -eq 0 && "$(uname -s)" == Darwin ]]; then
  set -- --local
fi
exec python3 "$repo/scripts/sync_obsidian.py" "$@"

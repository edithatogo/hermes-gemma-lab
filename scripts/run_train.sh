#!/bin/bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TRACK_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
HUB_ROOT="${HERMES_HUB_ROOT:-$(cd "$TRACK_ROOT/.." && pwd)}"
exec bash "$HUB_ROOT/hermes_pipeline/run_train.sh" "$TRACK_ROOT" "$@"

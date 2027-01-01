#!/usr/bin/env bash
# Open the native ToTEngine start screen with the Alexander King AI option.
set -euo pipefail

tools_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
export TOTENGINE_DIR=${TOTENGINE_DIR:-/workspace/scratch/tot-ebcf3c06}
export CIVTOT_HOME=${CIVTOT_HOME:-/workspace/scratch/CIVTOT-lab}
export TOTENGINE_ALEXANDER_KING_RUNNER="$tools_dir/run-alexander-king-ai.sh"
export TOTENGINE_ALEXANDER_KING_SEED=32103
exec "$TOTENGINE_DIR/target/release/totdesktop" "$@"

#!/usr/bin/env bash
# Run a fresh King game, optionally returning its recording to the desktop.
set -euo pipefail

tools_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
engine_checkout=${TOTENGINE_DIR:-/workspace/scratch/tot-ebcf3c06}
export CIVTOT_HOME=${CIVTOT_HOME:-/workspace/scratch/CIVTOT-lab}
export SEAT="$engine_checkout/target/release/examples/seat"
export PYTHONDONTWRITEBYTECODE=1
policy_dir="$tools_dir/../campaigns/alexander-prince/king-ai"

if [[ ${1:-} == --help ]]; then
    cat <<'HELP'
Run from a Linux desktop terminal:
  run-alexander-king-ai.sh [seed] [--turn=N] [--film]

To install the desktop menu on another Linux workstation, see the King AI
README. Use TOTENGINE_DIR for an ebcf3c06 engine checkout with release seat
and totdesktop binaries, and CIVTOT_HOME for the matching scenario install.
HELP
    exit 0
fi

orders_only=false
if [[ ${1:-} == --orders-only ]]; then
    orders_only=true
    shift
fi
seed=${1:-32103}
if (( $# > 0 )); then
    shift
fi
if [[ ! $seed =~ ^(0|[1-9][0-9]*)$ ]]; then
    echo 'Supply one numeric seed, or use --help.' >&2
    exit 2
fi
if [[ ! -x $SEAT || ! -f $engine_checkout/tools/player/judge.py ]]; then
    echo "Build the release seat in the ebcf3c06 checkout at $engine_checkout." >&2
    exit 1
fi
if [[ ! -f $CIVTOT_HOME/Scenario/ALEXANDR/Alexandr.scn ]]; then
    echo 'Set CIVTOT_HOME to the Test of Time folder containing the Alexander scenario.' >&2
    exit 1
fi

run_dir=$(mktemp -d)
trap 'rm -rf -- "$run_dir"' EXIT
echo "Playing Alexander AI on King with Restless Tribes, seed $seed…" >&2
PYTHONPATH="$policy_dir" JOBS=1 python3 "$engine_checkout/tools/player/judge.py" \
    alexander_king "$seed" --difficulty 3 --barbarians 2 --orders "$run_dir" >&2
orders="$run_dir/alexander_king-$seed.orders"
if [[ ! -s $orders ]]; then
    echo 'The AI did not finish its game.' >&2
    exit 1
fi
if $orders_only; then
    cat -- "$orders"
else
    "$engine_checkout/target/release/totdesktop" "--replay=$orders" --follow=1 --speed=4 "$@"
fi

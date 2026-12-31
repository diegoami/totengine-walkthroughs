#!/usr/bin/env bash
# Run the custom Macedonian player from turn 1 and watch its new game in ToTEngine.
set -euo pipefail

if [[ ${1:-} == --help ]]; then
    cat <<'HELP'
Usage: run-alexander-ai.sh [seed] [--turn=N] [--film]

The default seed is 31419, the Warlord development win with Restless Tribes
and the original rival AI. The program plays first, then the desktop opens.
Example: run-alexander-ai.sh 31419 --turn=150

Outside the Cloud workspace, set TOTENGINE_SOURCE to a ToTEngine Git checkout
containing 02e64d96, TOTENGINE_DIR to a built ebcf3c06 checkout with the release
seat and totdesktop, and CIVTOT_HOME to your Test of Time installation.
HELP
    exit 0
fi

source_checkout=${TOTENGINE_SOURCE:-/workspace/totengine}
engine_checkout=${TOTENGINE_DIR:-/workspace/scratch/tot-ebcf3c06}
export CIVTOT_HOME=${CIVTOT_HOME:-/workspace/scratch/CIVTOT-lab}
export SEAT="$engine_checkout/target/release/examples/seat"
desktop="$engine_checkout/target/release/totdesktop"
seed=${1:-31419}
if (( $# > 0 )); then
    shift
fi
if [[ ! $seed =~ ^(0|[1-9][0-9]*)$ ]]; then
    echo 'Supply one numeric seed, or use --help.' >&2
    exit 2
fi

if [[ ! -x $SEAT || ! -x $desktop ]]; then
    echo "Build the release seat and totdesktop at ebcf3c06 under $engine_checkout." >&2
    exit 1
fi
if [[ ! -f $CIVTOT_HOME/Scenario/ALEXANDR/Alexandr.scn ]]; then
    echo 'Set CIVTOT_HOME to the Test of Time folder containing the Alexander scenario.' >&2
    exit 1
fi

run_dir=$(mktemp -d)
trap 'rm -rf -- "$run_dir"' EXIT
git -C "$source_checkout" archive 02e64d96074ea12965b09f9f456cc78a4e03d6ed \
    tools/player docs/play/alexander-assisted/31001.orders |
    tar -xf - -C "$run_dir"

echo "Playing Alexander as Macedonians on Warlord (seed $seed)…"
JOBS=1 python3 "$run_dir/tools/player/judge.py" alexander_convoy "$seed" \
    --difficulty 1 --barbarians 2 --orders "$run_dir"
orders="$run_dir/alexander_convoy-$seed.orders"
if [[ ! -s $orders ]]; then
    echo 'The AI did not produce a game for the desktop to open.' >&2
    exit 1
fi

"$desktop" "--replay=$orders" --follow=1 --speed=4 "$@"

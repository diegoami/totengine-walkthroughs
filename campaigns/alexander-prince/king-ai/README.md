# Watch the Macedonian King AI

Open **ToTEngine** and choose **Watch Alexander AI (King)**. It is at the
bottom of the start screen and under **Game** on the map screen. The start
screen prefills **32103**. The **Game** menu uses 32103 and asks you to confirm
before leaving the current game.

To try a different game, click **Generated seed**, replace its value, then
click **Watch Alexander AI (King)** directly.

The AI starts the Alexander scenario from turn one as Macedonian Greeks on
**King**, with **Restless Tribes** and the **original rival AI** in the other six
seats. After it plays the game, the map opens in the same window and follows
Macedonia. Press **G** and enter **150** to see the verdict.

The player learned the first eight turns from the King hand game. It checks
live actors, city locations and prices. Subsequent turns use the current
board to assemble convoys, pick ready siege forces, garrison cities and
respond to threats. [Hand route](../king-desktop.md)

## Another Linux desktop

Apply [the desktop menu patch](totdesktop.patch) in a ToTEngine checkout at
`ebcf3c06` with the usual ToTEngine build dependencies. Configure the scenario
installation and AI runner when building the game.

```sh
git apply /path/to/walk/campaigns/alexander-prince/king-ai/totdesktop.patch
export TOTENGINE_DIR="$PWD"
export CIVTOT_HOME=/path/to/your/matching/CIVTOT
export TOTENGINE_ALEXANDER_KING_RUNNER=/path/to/walk/tools/run-alexander-king-ai.sh
cargo build --release -p totui --example seat
cargo build --release -p totui --features desktop --bin totdesktop
target/release/totdesktop
```

To run the AI on a chosen seed and skip directly to the result, run
`/path/to/walk/tools/run-alexander-king-ai.sh SEED --turn=150` from the desktop
terminal.

## Verified seed

Seed **32103** is the development game that finished with a **21/30 Macedonian
Marginal Victory** at the turn-150 deadline. The AI held Tyre from T53, Gaza
from T63, Ancyra from T97 and Memphis from T101. The terminal board is
`b17528e9cf007f91`.

The best finish across the 14 fresh-seed follow-up games was 17/30.

[First transfer tests](https://github.com/diegoami/totengine-lab/tree/main/results/alexander-king-ai) · [Follow-up results and verified orders](https://github.com/diegoami/totengine-lab/tree/7b8bf4a/results/alexander-king-ai/follow-up)

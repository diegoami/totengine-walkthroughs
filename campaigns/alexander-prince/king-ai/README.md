# Watch the Macedonian King AI

On the Cloud desktop, run `/workspace/walk/tools/start-totengine.sh` from Terminal
or open **ToTEngine.desktop** from the walkthrough's `tools` folder. Choose
**Watch Alexander AI (King)** at the bottom of the ToTEngine start screen. To use
a particular seed, click **Generated seed**, replace its value, then click
**Watch Alexander AI (King)** directly.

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
`ebcf3c06` with the usual ToTEngine build dependencies. From that checkout run

```sh
git apply /path/to/walk/campaigns/alexander-prince/king-ai/totdesktop.patch
cargo build --release -p totui --example seat
cargo build --release -p totui --features desktop --bin totdesktop

export TOTENGINE_DIR="$PWD"
export CIVTOT_HOME=/path/to/your/matching/CIVTOT
/path/to/walk/tools/start-totengine.sh
```

To run the AI on a chosen seed and skip directly to the result, run
`/path/to/walk/tools/run-alexander-king-ai.sh SEED --turn=150` from the desktop
terminal.

## Test result

The launcher ships the version tested on seed **32103**. It first held Tyre
on turn 53, Gaza on turn 63, and Pelusium on turn 102. It peaked at **17/30**
and finished at **16/30** after losing Pelusium and Gaza. Victory required
**21/30**. The native menu started and displayed the full run.

The lab follow-up includes the later 21/30 development win, a desktop script
to run it from turn one, and the fresh-seed results.

[First transfer tests](https://github.com/diegoami/totengine-lab/tree/main/results/alexander-king-ai) · [Follow-up results and desktop script](https://github.com/diegoami/totengine-lab/tree/main/results/alexander-king-ai/follow-up)

# The walkthrough workflow, and where everything is saved

This is the one place that says where a walkthrough goes. A walkthrough is one seat of one scenario played as a
person would play it: first by hand (or an opening by hand), then by a program or character, judged on fresh seeds
against `original-units-1` in every other seat. The whole record is kept, including what failed.

Nothing is finished while it lives only in `/tmp`, a session directory or an uncommitted local folder. Push it to one
of these two repositories.

## Where each thing goes

| What | Where | What it is |
| --- | --- | --- |
| Canonical judged record | `diegoami/totengine` (public), `docs/play/<scenario>/` on a `play/*` branch, merged by PR | `strategy.md` (plan in ten points), `diary.md` (mistakes and attempts), `judged.md` (criterion declared before the games, seeds, three arms, results), `.orders` records that replay. Add the row in `docs/play/README.md`. |
| Private record index | `diegoami/totengine-walkthroughs`, `walkthroughs.json` and generated `WALKTHROUGHS.md` | One canonical index entry per judged walkthrough, linking to its public `docs/play/...` folder; the working records in `records/`; scenario management in `scenarios/`. |
| Working or hand-played record | `diegoami/totengine-walkthroughs`, `records/<name>/` via `tools/walkthrough.py` | `record.json`, `orders.json`, `session.log`, including the scenario's difficulty and barbarian activity (`difficulty`, `barbarian_level`; from `hello.difficulty`/`hello.barbarian_level`). Use this for a human playthrough started here, or `import` an existing orders file. |
| New scenario tests and surveys | `diegoami/totengine-walkthroughs/scenarios/` | `tested.md`/`tested.jsonl` and dated surveys under `scenarios/surveys/<engine-commit>/`, with their reports. Reports never stay only in `/tmp`. |
| Raw computer-player experiments | `diegoami/totengine-lab` (public) | Experiment registration before games, raw arena JSONL, summaries. |
| Catalogue of specialized players | `diegoami/totengine-lab` (public), `SPECIALISTS.md` | Every specialized `character-1` sheet and player program, scenario/seat, judged results, controls, frozen baseline and status. |
| Game files, saves, checkpoints, pictures, sounds, readme text | Nowhere in git, GitHub issues or chat | Keep them in the private installation or a scratch folder outside both repositories. |

The public software repository rules are in `docs/play/handover/README.md`; the private repository rules are here and
in `scenarios/README.md`.

## Making a walkthrough

### 1. Prepare the seat

Before the first move, [initialize a campaign diary](campaigns/README.md) and define intermediate goals. Resume from its evidence and open questions on subsequent sessions.

- Read `totengine/docs/play/handover/README.md`, `player.md`, `protocol.md` and the scenario's ReadMe. Check the
  used-seed tables before choosing seeds; never tune on judged seeds and never pick a seed because it won.
- Point `CIVTOT_HOME` at a working copy of the installation with the scenario installed. Never change existing
  folders in the owner's `CIVTOT`; use `CIVTOT-lab` or a copy.
- Build the examples you need in the software checkout:
  `cargo build --release -p totui --example seat --example arena --example scenario_facts --bin totplay`.

### 2. Play by hand

- **By hand means no automation before the first win.** Do not run an existing scenario program or character, do not use
  `builtin-1`/`builtin-2`/`original-units-1` as your seat, do not use a modified seat, and do not write a script or
  program until the scenario has been won by hand. Use only single human orders in `hand.py` or the client; do not use
  `hand.py`'s `w`, `d` or `py` helper commands to generate the playing.
- Exception: if `totengine-lab/SPECIALISTS.md` already lists a proven winning specialized program for this seat, a
  session assigned to renew it may verify it on fresh seeds and report it as the existing solution (never as a new hand
  win). A new strategy or a seat without a proven player still starts by hand.
- Start the headless prompt (or remember its commands) through `tools/player/hand.py`:
  ```sh
  python3 tools/player/hand.py serve /tmp/play.sock Scenario/NAME/FILE.scn <civ> <seed> &
  printf 's\nc\no\n' | python3 tools/player/hand.py ask /tmp/play.sock
  ```
- Keep a diary as you go: what you tried, what went wrong, how many tries it took, and any extra knowledge you
  used. A game with a turn taken back is practice, never a counted win. `h` in the prompt is Home City; `?` is help.
- If you start a counted human record here, use the private tool instead of a bare server, so the session is kept:
  ```sh
  python3 tools/walkthrough.py start RECORD-NAME \
    --scenario Scenario/NAME/FILE.scn --side 6 --seed 20001 --side-name British \
    --note "first private attempt"
  python3 tools/walkthrough.py ask RECORD-NAME "s" "c"
  python3 tools/walkthrough.py ask RECORD-NAME "e"
  python3 tools/walkthrough.py finish RECORD-NAME
  ```
  `finish` stops the prompt, writes `orders.json` and updates `records/RECORD-NAME/` and `WALKTHROUGHS.md`.
  You can also add an existing game with
  `python3 tools/walkthrough.py import NAME --scenario S --side N --seed N --orders FILE --result TEXT`.

### 3. Turn the plan into a program or character

- Write the plan in ten points a person can follow, and the diary with failures included.
- Implement it in `tools/player/<name>.py` (using the shared skills) or as a character sheet/skill. Follow the
  handover's rules: the seat sees only what the player sees, pays normal costs, and never weakens the engine.
- Declare the criterion and fresh seed range in `totengine-lab` before playing the judged games. Judge with the three
  arms (`program`, `idle`, `original-units-1` in the seat), no crashes/hangs, and keep the raw lines.
- Save records that replay: `tools/player/judge.py ... --orders DIR` writes `.orders` files; copy the final record
  into `docs/play/<scenario>/` with the plan, diary and `judged.md`.

### 4. Save the public record

Work on a `play/*` branch of `diegoami/totengine` (or the branch your session was told to use). Put the plan, diary,
judgement and orders under `docs/play/<scenario>/`, add or update the row in `docs/play/README.md`, run the checks the
handover names (at least `python3 -m unittest test_player` in `tools`, plus formatting/tests if code changed), open a
pull request and merge it when the checks are green. Never push directly to `main` for a play result.

### 5. Save it in the private record list

- For a canonical judged record that is now merged in `totengine/docs/play/`, add an entry to `walkthroughs.json`
  under `canonical` with id, scenario, side, status, result, engine commit and URL, then run:
  ```sh
  python3 tools/walkthrough.py sync
  ```
  This regenerates `WALKTHROUGHS.md`.
- For a hand or working record, keep it under `records/<name>/` from `tools/walkthrough.py`.
- For a new scenario test or survey, update `scenarios/tested.md`/`tested.jsonl` or add a dated folder
  `scenarios/surveys/<engine-commit>/` with its README and raw lines, and link it from `scenarios/README.md`.
- Commit and push this repository.

### 6. The specialized-player deliverable checklist

A new or renewed specialized player is complete only when all of these are saved:

- **Public canonical record** (`diegoami/totengine`, `docs/play/<scenario>/` on a `play/*` branch, merged by PR):
  `diary.md` (complete, including losses and mistakes), `strategy.md` (ten-point strategy from the hand win),
  `judged.md` (hand result plus criterion, fresh seeds, three arms and losses of the judged program — always naming
  the scenario's **difficulty** and **barbarian activity**, e.g. `5 Deity / 3 Raging Hordes`), replayable `.orders`
  (with `difficulty` and `barbarian_level`, never saves/assets), and the updated row in `docs/play/README.md`. No win
  rate or walkthrough claim is complete without these levels.
- **Private record** (`diegoami/totengine-walkthroughs`): the hand/working record under `records/<name>/` with
  `tools/walkthrough.py` (or `import` of the existing orders); the canonical entry in `walkthroughs.json` plus
  `python3 tools/walkthrough.py sync`; and any scenario survey/report under `scenarios/surveys/<engine-commit>/`
  linked from `scenarios/README.md`.
- **Lab deliverable** (`diegoami/totengine-lab`): criterion and fresh seeds committed before the judged games, raw
  games and summary under `results/`, and one row in `SPECIALISTS.md` with artifact, scenario/seat, status, judged
  result, three-arm controls, frozen `builtin-2` baseline beside it, engine commit and evidence. Mark failures and
  unfinished attempts there too; never delete the baseline or present an existing program as a new hand win.
- **Provenance:** say which session wrote the artifact, what was played by hand, what is an existing specialized
  solution, and which commit/series the result belongs to.

### 7. If the private repository is not available in your session

Cloud sessions may only have the public checkout. In that case still save the canonical record under
`docs/play/<scenario>/` on the `play/*` branch, push it and open the pull request. In your report name the private
indices and working records the owner still has to sync; do not leave the only copy in `/tmp` or a local session folder.

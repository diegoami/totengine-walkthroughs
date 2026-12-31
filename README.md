# ToTEngine walkthroughs (private)

Private companion to [ToTEngine](https://github.com/diegoami/totengine): scenario management, the index of walkthrough records, and working records for our own walkthroughs. The public software repository remains the home of the **canonical judged records** under [`docs/play`](https://github.com/diegoami/totengine/tree/main/docs/play); this repository keeps their list and the new records we make.

- [Campaign practice](campaigns/README.md) — start a diary, reproduce a decision, try alternatives and request review.
- [WALKTHROUGHS.md](WALKTHROUGHS.md) — generated list: canonical records with links, then working records stored under `records/`.
- [WORKFLOW.md](WORKFLOW.md) — the full walkthrough workflow and where every file (public record, private index, working record, scenario survey) is saved.
- [walkthroughs.json](walkthroughs.json) — the canonical record index (simple JSON now; a real database can come later).
- [records/](records/) — one folder per record created here: `record.json`, `orders.json`, `session.log`. Records and new orders save the scenario's difficulty and barbarian activity (`difficulty`, `barbarian_level`), as the seat reports them.
- [scenarios/](scenarios/README.md) — scenario inventory, install history, survey results and the plain-words zips report. No scenario files, images, sounds, saves or readme text belong in either part.

## Where walkthroughs are saved

- **Canonical judged record:** public `diegoami/totengine`, `docs/play/<scenario>/` (plan, diary, judgement, `.orders`) plus its row in `docs/play/README.md`, merged on a `play/*` branch.
- **Private index:** this repository, `walkthroughs.json` and `WALKTHROUGHS.md` (run `python3 tools/walkthrough.py sync`).
- **Working or hand-played record:** this repository, `records/<name>/` via `tools/walkthrough.py`.
- **Scenario tests and survey history:** this repository, `scenarios/`.
- **Never only in `/tmp` or a session folder.** The full flow is in [WORKFLOW.md](WORKFLOW.md).

## Start and save a walkthrough

Requirements: a built ToTEngine checkout (default sibling `../totengine`, or `TOTENGINE_DIR`), and `CIVTOT_HOME` pointing at a Test of Time installation with the scenario. For the headless prompt `tools/walkthrough.py` uses the software repository's `tools/player/hand.py`; commands for that prompt are in the software repository's `docs/play/handover/player.md` (`s` state, `e` end turn, `m` move, `q` city, `?` help, `quit` to finish).

```bash
export CIVTOT_HOME=/path/to/CIVTOT-lab
export TOTENGINE_DIR=/path/to/totengine          # default: ../totengine from here

# 1. Create a record and start its prompt in the background
python3 tools/walkthrough.py start falklands-20001 \
  --scenario Scenario/Falklands/falkland.scn --side 6 --seed 20001 \
  --side-name British --note "first private attempt"

# 2. Play it (one command at a time; reads/writes that record's session)
python3 tools/walkthrough.py ask falklands-20001
# or script several lines:
python3 tools/walkthrough.py ask falklands-20001 "s" "b 10 10 4" "e"

# 3. Finish: the server writes orders.json and updates record.json + WALKTHROUGHS.md
python3 tools/walkthrough.py finish falklands-20001

# Other helpers
python3 tools/walkthrough.py list
python3 tools/walkthrough.py show falklands-20001
python3 tools/walkthrough.py sync

# Add an existing recorded game (for example from tools/player/judge.py)
python3 tools/walkthrough.py import old-program-win \
  --scenario Scenario/Falklands/falkland.scn --side 6 --seed 10001 \
  --orders /path/to/program-seed1001.orders --result "24 of 24 judged" --note "copied record"
```

`orders.json` has the same shape as the canonical `.orders` files: scenario, civ, seed, policy, engine commit and accepted orders, plus the ending board when the game finished. Replay it with the software command:

```bash
python3 tools/player/seat.py replay ../totengine-walkthroughs/records/falklands-20001/orders.json
```

Saves and checkpoints stay outside Git, as do all scenario files and assets. Every new record names the engine commit it was made on; a build change means a new seed/record.

## Canonical records

See [WALKTHROUGHS.md](WALKTHROUGHS.md) and, in the software repository, [`docs/play/README.md`](https://github.com/diegoami/totengine/blob/main/docs/play/README.md), `docs/play/handover/player.md` and `docs/play/protocol.md`.

# Scenarios and their history

This folder keeps the **management record** for the scenarios used with ToTEngine: what is installed, where it came from, what opens, what each computer player did, and what is still missing or failing. It holds no scenario files, pictures, sounds, saves or readme text; those stay in the private installation folders.

- [`MY-SCENARIOS.md`](MY-SCENARIOS.md) — the generated page of installed scenarios, by age: file path inside `CIVTOT-lab`, side to play, how it is won, and Play/Watch commands.
- [`installed-zips.txt`](installed-zips.txt) — the 55 archives supplied on 2026-12-29: date, archive, folder, whether it opened, duplicates and issues.
- [`tested.md`](tested.md) and [`tested.jsonl`](tested.jsonl) — the dated survey of every installed scenario with both computer players (`tools/scenario_survey.py`). A row says whether it opens and how far each bot got in the 60-second test, not who won.
- [Baseline scenario preflight](surveys/51f43cd9/README.md) — available starts and exclusions for the frozen `builtin-2` investigation at engine commit `51f43cd9`.
- [Local coverage and difficulty, 2026-12-30](surveys/58f1fdaa/README.md) — a 187-start compatibility survey and a ten-scenario difficulty pilot at engine commit `58f1fdaa`.
- [`zips-report.md`](zips-report.md) — the plain-words report for the zips set: opens, play side, how it is won, what does not work, one watch command.
- [`manifests/`](manifests/) — machine-readable copies: `manifest.json` (download URLs and names), `list.txt` (scenario survey list), `list_zips.txt`, `zips_meta.json`, `survey.jsonl` (every raw survey line including older editions and first runs).

## What the history is kept for

Run history and success are recorded in three places:

1. **Opens/runs smoke history** — `tested.md` / `tested.jsonl` here. Each table is tied to a date and engine commit. Use a new commit-named survey file when recounting on a newer engine.
2. **Win-rate history** — raw games and criteria in the public [`totengine-lab`](https://github.com/diegoami/totengine-lab) (experiment 07 for the scenario guide, 08 for scenarios by age) and the software repository's `docs/scenario-guide.json` / `docs/scenario-guide.md`.
3. **Human/program walkthroughs** — the canonical judged records (plans, diaries, `judged.md`, `.orders`) live in the public software repository under `docs/play/`; this private repository keeps their index in [`../walkthroughs.json`](../walkthroughs.json) and [`../WALKTHROUGHS.md`](../WALKTHROUGHS.md), plus working records under `records/`. See [`../WORKFLOW.md`](../WORKFLOW.md) for where every file goes. A win is proved by replaying the recorded orders on the named engine commit and board checksum. Never leave a report or walkthrough only in `/tmp` or a local session folder: put scenario surveys here under `surveys/<engine-commit>/` and link them above.

## Local paths and private material

`MY-SCENARIOS.md` uses `/path/to/totengine` and `/path/to/CIVTOT-lab` placeholders. Keep your real installation and working copy outside Git:

- original game installation (`CIVTOT`) — never commit, never change existing folders;
- working copy (`CIVTOT-lab`) — scenarios are installed here for testing;
- downloaded archives, unpacked trees and saves — never commit.

When an opened scenario from the zips folder was also copied into the original `CIVTOT/Scenario`, only the folder name was recorded in `installed-zips.txt`; no scenario content is in this repository.

To regenerate `tested.md` / `tested.jsonl` with the software checkout:

```bash
cd /path/to/totengine
python3 tools/scenario_survey.py LIST OUT.jsonl --bots original-units-1,builtin-1 --seconds 60 --jobs 31
```

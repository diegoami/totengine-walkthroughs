# Walkthrough records

Private working list. Canonical judged records remain in the public software repository under [docs/play](https://github.com/diegoami/totengine/tree/main/docs/play); new records live here under `records/`.

## Canonical judged records (in ToTEngine)

| Record | Scenario | Side | Status | Result | Records |
| --- | --- | --- | --- | --- | --- |
| [ancient-empires-3500-assyrians](https://github.com/diegoami/totengine/tree/main/docs/play/ae3500) | Ancient Empires 3500 BC | Assyrians | not won | 0/24 on fresh seeds 23501-23524, no second capital; the original AI in that seat reached three capitals eight times (5 needed for a marginal victory). | docs/play/ae3500 |
| [falklands-british](https://github.com/diegoami/totengine/tree/main/docs/play/falklands) | The Falklands War | British | won | 24 of 24 on fresh seeds 10001-10024 (all decisive); original AI in the same seat 12. Won by hand on seed 1. | docs/play/falklands |
| [fall-of-rome-west-romans](https://github.com/diegoami/totengine/tree/main/docs/play/rome) | The Fall of Rome | West Romans | won | 23 of 24 on fresh seeds 5001-5024, 19 decisive, by the ToTPP rules the scenario asks for; original AI in the same seat 2. | docs/play/rome |
| [alexander-macedonians](https://github.com/diegoami/totengine/tree/main/docs/play/alexander) | Alexander the Great | Macedonians | not won | Best 7 points on four development seeds, 21 needed; not won by hand or program. | docs/play/alexander |
| [hannibal-carthaginians](https://github.com/diegoami/totengine/tree/main/docs/play/hannibal) | Hannibal | Carthaginians | won | 23 of 24 on seeds 3401-3424 (22 decisive) with the author's parts; won by hand on seed 31 with 46 of 46 points. | docs/play/hannibal |
| [hannibal-road-carthaginians](https://github.com/diegoami/totengine/tree/main/docs/play/hannibal) | Hannibal (author's five-part road) | Carthaginians | won | 24 of 24 on fresh seeds 3701-3724; author's victory by hand on turn 74, seed 51. | docs/play/hannibal |
| [napoleon-french](https://github.com/diegoami/totengine/tree/main/docs/play/napoleon) | Napoleon I, 1805 to 1815 | French | not won | Not won by hand; stopped at turn 51 of 120 on seed 2 with 5 of 10 cities needed. No program. | docs/play/napoleon |
| [caesar-romans](https://github.com/diegoami/totengine/tree/main/docs/play/caesar) | Caesar's Gallic Wars | Romans | not won | Not won by hand: six games, best 32 points, 50 needed; Lua scenario. | docs/play/caesar |
| [american-revolution-british](https://github.com/diegoami/totengine/tree/main/docs/play/independence) | The American Revolution | British | in progress | Won by hand with a marginal victory, 28 points (seed 41). Program not judged; best practice 17 of 48. | docs/play/independence |

## Working records (in this repository)

| Record | Scenario | Side | Seed | Status | Result |
| --- | --- | --- | ---: | --- | --- |
| [ae-assyria-20001](records/ae-assyria-20001/record.json) | Scenario/Ancient Empires 3500 BC (Assyrians)/AE-3500B.SCN | Assyrians | 20001 | finished | {"ending": "Some(Ending { cause: Defeat, turn: 343, year: -90, civ: Some(3), score: Some(Score { citizens: 0, achievements: 0, pollution: 0, peace: 0, future: 0, barbarians: 25, casualties: 0, betrayals: 0, ship: 0, total: 25, bonus: 0 }) })", "event": "Some(EventGameOver { turn: 343, endscreens: true })", "reason": "GameOver", "turn": 343, "type": "game_over", "won": null} |
| [ae-assyria-20003](records/ae-assyria-20003/record.json) | Scenario/Ancient Empires 3500 BC (Assyrians)/AE-3500B.SCN | Assyrians | 20003 | unfinished | - |
| [ae-assyria-20004](records/ae-assyria-20004/record.json) | Scenario/Ancient Empires 3500 BC (Assyrians)/AE-3500B.SCN | Assyrians | 20004 | finished | {"ending": "Some(Ending { cause: Defeat, turn: 302, year: -500, civ: Some(3), score: Some(Score { citizens: 0, achievements: 0, pollution: 0, peace: 0, future: 0, barbarians: 25, casualties: 0, betrayals: 0, ship: 0, total: 25, bonus: 0 }) })", "event": "Some(EventGameOver { turn: 302, endscreens: true })", "reason": "GameOver", "turn": 302, "type": "game_over", "won": null} |
| [ae-babylon-20007](records/ae-babylon-20007/record.json) | Scenario/Ancient Empires 3500 BC (Babylonians)/AE-3500B.SCN | Babylonians | 20007 | finished | {"board": "8eaa7739b52f9722", "deciding": 1, "own": 1, "reason": "deadline", "total": 7, "turn": 352, "type": "game_over", "verdict": "Decisive Defeat", "won": false} |
| [ae-egypt-20005](records/ae-egypt-20005/record.json) | Scenario/Ancient Empires 3500 BC (Egyptians)/AE-3500B.SCN | Egyptians | 20005 | finished | {"board": "c2d1733774a16ec2", "deciding": 1, "own": 1, "reason": "deadline", "total": 7, "turn": 352, "type": "game_over", "verdict": "Decisive Defeat", "won": false} |
| [ae-hittites-20006](records/ae-hittites-20006/record.json) | Scenario/Ancient Empires 3500 BC (Hittites)/AE-3500B.SCN | Hittites | 20006 | finished | {"board": "763b02012f0a0a6a", "deciding": 1, "own": 1, "reason": "deadline", "total": 7, "turn": 352, "type": "game_over", "verdict": "Decisive Defeat", "won": false} |
| [ae-persia-20002](records/ae-persia-20002/record.json) | Scenario/Ancient Empires 3500 BC (Persians)/AE-3500B.SCN | Persians | 20002 | finished | {"ending": "Some(Ending { cause: Defeat, turn: 276, year: -760, civ: Some(5), score: Some(Score { citizens: 0, achievements: 0, pollution: 0, peace: 0, future: 0, barbarians: 25, casualties: 0, betrayals: 0, ship: 0, total: 25, bonus: 0 }) })", "event": "Some(EventGameOver { turn: 276, endscreens: true })", "reason": "GameOver", "turn": 276, "type": "game_over", "won": null} |

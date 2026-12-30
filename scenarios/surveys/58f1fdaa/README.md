# Local scenario coverage and difficulty

Engine commit `58f1fdaac7bfd70b4a0d570945601edccb826ada`. The installation is the local CIVTOT-lab copy. The screen covers the 187 starts listed in MY-SCENARIOS.md.

## Engine coverage

186 of 187 starts opened. Both bots completed a round on 172 starts in the eight-second screen and on 173 after the Warring States follow-up.

Against the versioned survey, Sobieski opens and both bots advance in Colonialism. The other load and policy outcomes match, as do the start facts for scenarios that opened in both runs.

| Bot | Advanced | Deadline within 8 s | Game over within 8 s | Time budget reached |
| --- | ---: | ---: | ---: | ---: |
| `original-units-1` | 172 | 4 | 3 | 166 |
| `builtin-1` | 185 | 7 | 1 | 177 |

Both bots issued orders in Warring States but stayed in its first round at eight seconds. With 45 seconds each, original-units-1 reached turn 18 and builtin-1 reached turn 20.

One builtin-1 run reached the survey’s 400-round limit for scenarios without a deadline.

### Load and policy failures

- **Escape from Sol v1.2** failed to open. No civilization has units or cities in this file.
- **El Aurens v2** with `original-units-1`. original-units-1 cannot play this scenario: it has 4 maps, and the original's AI plays on all of them or not at all.
- **Battle of Iwo Jima 1945** with `original-units-1`. original-units-1 cannot play this scenario: it has 3 maps, and the original's AI plays on all of them or not at all.
- **Kyokujitsu beta (kbrink)** with `original-units-1`. original-units-1 cannot play this scenario: it has 4 maps, and the original's AI plays on all of them or not at all.
- **Kyokujitsu beta (kjitsu)** with `original-units-1`. original-units-1 cannot play this scenario: it has 4 maps, and the original's AI plays on all of them or not at all.
- **Vietnam 1965- 1975** with `original-units-1`. original-units-1 cannot play this scenario: it has 3 maps, and the original's AI plays on all of them or not at all.
- **Dalek Tyranny** with `original-units-1`. original-units-1 cannot play this scenario: it has 4 maps, and the original's AI plays on all of them or not at all.
- **Midgard (Test of Time)** with `original-units-1`. original-units-1 cannot play this scenario: it has 4 maps, and the original's AI plays on all of them or not at all.
- **Mordor (Extended Version)** with `original-units-1`. original-units-1 cannot play this scenario: it has 2 maps, and the original's AI plays on all of them or not at all.
- **Mordor (German Extended Version)** with `original-units-1`. original-units-1 cannot play this scenario: it has 2 maps, and the original's AI plays on all of them or not at all.
- **Necrociv - The Rise of the Necromancer** with `original-units-1`. original-units-1 cannot play this scenario: it has 2 maps, and the original's AI plays on all of them or not at all.
- **The Horror of Dracula** with `original-units-1`. original-units-1 cannot play this scenario: it has 4 maps, and the original's AI plays on all of them or not at all.
- **The Time Threat Paradox (Time)** with `original-units-1`. original-units-1 cannot play this scenario: it has 4 maps, and the original's AI plays on all of them or not at all.
- **The Time Threat Paradox (Time2)** with `original-units-1`. original-units-1 cannot play this scenario: it has 4 maps, and the original's AI plays on all of them or not at all.

### Unported AI reads during the screen

- **The Age of Napoleon** (`Scenario/Napoleon_I/Napoleon.scn`). `original-units-1` recorded 10 unported reads.
- **Battle of Italy 1943 - 1945** (`Scenario/Battle of Italy/BoI_1943.scn`). `original-units-1` recorded 760 unported reads.
- **Mafia** (`Scenario/Mafia/mafia.scn`). `original-units-1` recorded 295 unported reads.

## Difficulty pilot

Caesar’s Gallic Wars was furthest below its win threshold among the games that produced scores. Sobieski, Hannibal and Struggle for Empire also stayed short in the scored games. Roman Civil Wars and World War One v2.0 came within three and two points, respectively. Fall of Rome was strongly affected by opponent choice. Constantine won in both line-ups.

Three seeds per line-up (31001–31003). Both line-ups use `original-units-1` for the tested seat. The first uses that bot for everyone, and the second uses `builtin-1` for its opponents.

A win is a marginal or decisive victory under the game’s recorded verdict. The pilot counts Hannibal’s documented early loss when its event ends the game. Cases without a verdict or with unported reads stay out of the win counts.

| Scenario and side | Points for a win | Wins with original AI for all | Wins against builtin-1 | Best scored result |
| --- | ---: | ---: | ---: | --- |
| Caesar’s Gallic Wars, Romans | 50 | — | 0/3 | 4 (seed 31001) |
| Hannibal, Carthaginians | 40 | 0/3 | 0/3 | 33 (seed 31002) |
| Roman Civil Wars, Roman Senate | 24 | 0/3 | 0/3 | 21 (seed 31002) |
| Napoléon I, France | 10 | — | 0/0 | — |
| World War One v2.0, German Empire | 80 | 0/3 | 0/3 | 78 (seed 31002) |
| The First World War v2.0, Germans | 75 | 0/3 | 1/3 | 75 (seed 31003) |
| Sobieski, Poles and Lithuanians | 12 | 0/1 | 0/2 | 7 (seed 31002) |
| Struggle for Empire, Frenchmen | 42 | 0/3 | 0/3 | 33 (seed 31002) |
| The Fall of Rome, West Romans | 37 | 0/3 | 3/3 | 54 (seed 31003) |
| Constantine, Western Dyarchy | 12 | 3/3 | 3/3 | 23 (seed 31003) |

### Excluded from the win counts

- Caesar’s Gallic Wars, original, seed 31001. 165-second wall-clock cap.
- Caesar’s Gallic Wars, original, seed 31002. 165-second wall-clock cap.
- Caesar’s Gallic Wars, original, seed 31003. 165-second wall-clock cap.
- Napoléon I, original, seed 31001. unported engine reads.
- Napoléon I, original, seed 31002. unported engine reads.
- Napoléon I, original, seed 31003. unported engine reads.
- Napoléon I, mixed, seed 31001. 165-second wall-clock cap.
- Napoléon I, mixed, seed 31002. 165-second wall-clock cap.
- Napoléon I, mixed, seed 31003. 165-second wall-clock cap.
- Sobieski, original, seed 31001. early event without scored verdict.
- Sobieski, original, seed 31003. early event without scored verdict.
- Sobieski, mixed, seed 31001. early event without scored verdict.

### Napoléon I with builtin-1 in every seat

- 3 runs produced no result within the 165-second cap.

### Watch the best scored seed for each scenario

Run these from the ToTEngine checkout and replace the CIVTOT-lab path with your installation.

**Caesar’s Gallic Wars** (4 points)

```sh
CIVTOT_HOME=/path/to/CIVTOT-lab ./target/release/totplay --watch=Scenario/Caesar/Caesar.scn --seed=31001 --bots=builtin-1,6=original-units-1
```

**Hannibal** (33 points)

```sh
CIVTOT_HOME=/path/to/CIVTOT-lab ./target/release/totplay --watch=Scenario/Hannibal/Hannibal.scn --seed=31002 --bots=builtin-1,6=original-units-1
```

**Roman Civil Wars** (21 points)

```sh
CIVTOT_HOME=/path/to/CIVTOT-lab ./target/release/totplay '--watch=Scenario/Roman Civil Wars/RomCivWars.SCN' --seed=31002 --bots=builtin-1,1=original-units-1
```

**World War One v2.0** (78 points)

```sh
CIVTOT_HOME=/path/to/CIVTOT-lab ./target/release/totplay --watch=Scenario/WorldWarOne/worldwarone.scn --seed=31002 --bots=builtin-1,3=original-units-1
```

**The First World War v2.0** (75 points)

```sh
CIVTOT_HOME=/path/to/CIVTOT-lab ./target/release/totplay --watch=Scenario/WW1v2/WW1V2.SCN --seed=31003 --bots=builtin-1,3=original-units-1
```

**Sobieski** (7 points)

```sh
CIVTOT_HOME=/path/to/CIVTOT-lab ./target/release/totplay --watch=Scenario/Sobieski/sobieski.SCN --seed=31002 --bots=builtin-1,6=original-units-1
```

**Struggle for Empire** (33 points)

```sh
CIVTOT_HOME=/path/to/CIVTOT-lab ./target/release/totplay '--watch=Scenario/Struggle for Empire/frenchy.scn' --seed=31002 --bots=builtin-1,1=original-units-1
```

**The Fall of Rome** (54 points)

```sh
CIVTOT_HOME=/path/to/CIVTOT-lab ./target/release/totplay --watch=FallRome/ROMFALL.scn --seed=31003 --bots=builtin-1,1=original-units-1
```

**Constantine** (23 points)

```sh
CIVTOT_HOME=/path/to/CIVTOT-lab ./target/release/totplay --watch=Scenario/ToT_Constantine/Const.scn --seed=31003 --bots=builtin-1,5=original-units-1
```


The pilot measures difficulty for the tested AI seat. The project’s manual results also document an unfinished French run in Napoléon I (five of ten required cities on turn 51), a Roman best of 32 of 50 points in Caesar’s Gallic Wars, and a successful hand-played route through Hannibal. Colonialism has no objective verdict in this edition, so it remains in the compatibility screen.

## Run data

- [Compatibility screen](coverage.jsonl), 187 starts at seed 1 with eight seconds per bot.
- [Warring States follow-up](warring-states.jsonl), 45 seconds per bot.
- [Difficulty pilot](difficulty.jsonl), 60 runs across 10 scenarios and two bot line-ups. The all-`builtin-1` Napoléon I follow-up timed out in all three games, with no result files.

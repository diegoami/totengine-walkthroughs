# Minoans · Prince / Raging Hordes practice

## Current decision

Can the escort get from Kato Zakro to Knossos promptly with the same four towns guarded? The original Roving route fails at its first T25 command in the separate Raging game because the recorded index does not exist. Three prior matched checkpoints at T2, T15 and T25 had the same own counts and treasury. T25 unit identities by type and position match; the stock seat assigned different slots. No observed escort death explains the refusal. Forecast one to three turns to move one of the two Kato Zakro skirmishers across the visible corridor while leaving a defender. Stop and revise if the escort meets a raider, loses movement to blocked terrain or leaves an empty town. Assess still-visible units after the enemy response before committing the Early Sail to a new route.

## Reproduction

AE-3500B-ToT, Evnt-M, seat 7, Prince (2), Raging Hordes (3). Engine ebcf3c06, corrections 6194331862, seed 32107, six original-units-1 rivals. Separate staged file `Scenario/AE3500 Minoans Prince Raging/AE-3500B.SCN` changes only byte 685 from the [Roving staging](../minoans-prince/diary.md). The T25 prefix is exact prior hand orders replayed under the new activity setting. All continuations are practice.

## Result at T27

The archived order to slot 30 failed at T25 because that slot was absent. The two skirmishers at Kato Zakro still existed as slots 18 and 103. I moved 18 onto forest (21,49) T25 and into Knossos T26, where it remained at full health after the round. Slot 103 stayed at Kato Zakro. Four towns, eight units, 48 gold and no local loss or expenditure through T27. The visible Warrior at (27,51) stayed in place. The setting changed unit numbering. Its effect on off-screen raids remains unknown.

## Single-passenger trial from `replacement-escort`

Send Early Sail 104 from Akrotiri to Knossos, board only the escorted skirmisher and return to Akrotiri. At three ship moves and one passenger, forecast 3–4 turns per leg from the earlier successful route, plus up to one turn to load. Keep both Palace Guards ashore and measure the actual passenger position after departure, after arrival and after the opposing round. If the escort is left behind, inspect the movement log and ship capacity before committing the Farmer. This test precedes any mainland assault plan.

At T27 I sent Early Sail 104 from Akrotiri. It reached Knossos at T29 with two movement points left. I sentried only skirmisher 18 and issued the return at T29. From the first sea tile (24,46) to (27,43) at T30 the skirmisher shared the ship's coordinates; it was the only troop aboard. The vessel and skirmisher reached Akrotiri at T31. I fortified 18 there and rechecked it ashore and healthy at T32. Both original Palace Guards stayed in their ports and both Farmers stayed on Crete. Four towns, nine units, 58 gold, one stationary Warrior in view and no losses or purchases. The hull had one passenger slot and three moves per full turn. Two separate deliveries on this same inter-island leg need at least three one-way legs from a loaded starting port. Start with a budget of 7 full-movement turns plus loading and unloading, then recalculate on the live route. No mainland landing or combat test is implied by this run.

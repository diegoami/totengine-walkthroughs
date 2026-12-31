# Minoans · Prince practice

**Who arrived at Akrotiri and how do we guard Grotta?**

Resume with `python3 tools/practice.py minoans-prince show crossing`. For an independent opinion use `review crossing` before reading the other branches.

Source [ae-minoans-32107](../../records/ae-minoans-32107/record.json), development seed 32107, seat 7, engine ebcf3c06, corrections 6194331862, rivals original-units-1. No evaluation seeds assigned.

turn 40 3120 B.C. difficulty 2 barbarians 1 gold 40 tax 4 lux 0 sci 6 cities 6 units 9

## Evidence and next decision

**Minoans.** Two starting cities and two farmers enabled six cities by T32. Ayia Triadha at 22,52 came first, then Grotta at 18,48. The first voyage from Knossos to Akrotiri delivered only the skirmisher, leaving the sentried farmer behind. The second delivered the farmer by T40. Guard Grotta, verify the manifest after departure, and schedule separate escort and settlement trips. Scout Mycenae and Memphis from the two island bases. Choose a staging port for Hattusas and Nineveh only after demonstrating a repeatable sea crossing.

At crossing both farmer 117 and skirmisher 30 are at Akrotiri. Grotta has 16 shields and no guard.

| Child | T42 observation | Decision |
|---|---|---|
| wait | 48 gold, Grotta empty, Farmers 20/40 | No loss yet, exposure remains |
| guard | 48 gold, Skirmishers finished T41, one guard, 2 shields toward another | Test switching back to Farmers |

Compare actual farmer completion turns and security before assuming the delay is worthwhile.

By T60 verify a defender and completed production in each new town. Check food or a deliberate military role. By T100 measure losses and replacement time on the route to a first foreign capital. Revise if a second wave cannot arrive safely. The deadline goal is five of seven capitals at T352.

## Local file checksums

- AE-3500B.SCN `58126201ed6d9e41ce37e1b6ec741cd10275d756a560275f38e007158a1f2305`
- Rules.txt `e36c593e2bd7e0c4e831f70dbfec5aef9dce6a56db56290de997c91f3ade85c5`
- events.txt `21ddefa91fe0afa6388835d4c8fd7046fb423ac85b90e738963146414079e0ea`

## Review and next attempts

Append the parent, prediction, order change, result after enemy moves and next decision. Keep failed branches.

### grotta-guard-then-farm · planned from `guard`

Can one built guard protect Grotta while the town returns to Farmers, and how many production turns does that cost? From guard at T42, return Grotta to Farmers while the new guard remains in town, then compare with the wait sibling through T48 or a raid. Prediction is a garrison at both checkpoints and fewer Farmer shields, with no change in settler cargo. Revise if a guard needs support or Warriors move.

### grotta-keep-farming · planned from `wait`

How far ahead does Grotta get if it stays on Farmers through the same response window? From wait at T42, keep Grotta on Farmers as the matched comparison through T48 or first hostile loss. Prediction is a lead in stored shields with zero defenders. Record the first contact and avoid treating the short calm interval as safety.

### Barbarian-level check from the actual start

Question recorded before the check. Can the exact existing opening prefix reach T40 at Prince if only barbarian activity changes? Start separate copies at Villages Only (0) and Raging Hordes (3), retaining Evnt-M, seed 32107, corrections, rivals and every recorded action and answer. Keep the existing Prince / Roving replay as the reference. Predict that scripted Crete threats persist, with possible additional units or order divergence under Raging Hordes. Compare visible units by position and type, treasury, counts and remaining exposures. An order refusal or changed answer makes the prefix infeasible for this check, so stop that replay there and do not repair its moves. This is replay-based practice, without a new hand game or an estimate of victory odds.

### grotta-transfer · planned from `crossing`

Can an Ayia Triadha skirmisher reach Grotta while preserving its Farmers? Route via Kato Zakro to avoid the visible earthquake. Forecast arrival by T42 or T43, Grotta retaining its T40 shield box, Ayia Triadha keeping one guard, and no expenditure. Compare both towns, Farmer shields and visible contact with `guard` and `wait` at T42 and through T53. Stop on contact or if a town is exposed beyond its existing minimum defense.

## Matched Grotta observations

| Branch | T42–43 defenses | First Grotta Farmer | Gold and losses at T61 |
|---|---|---|---|
| `grotta-guard-then-farm` from `guard` | Skirmishers finished T41. Returned to Farmers T42 and fortified the unit. | T61 | 143 gold, six towns, 16 units, no losses or purchases |
| `grotta-keep-farming` from `wait` | No military defender. | T53 | 143 gold, six towns, 15 units, no losses or purchases |

Spending the production box on a guard left an 18-shield gap at T42 and T52. That translated to eight turns of actual Farmer delay because the unguarded branch still needed to grow between T52 and T53. At T61 the locally trained guard cost Grotta one shield of support after its Farmer was completed. No Warrior advanced by T61. The earthquake at (21,49) appeared on T40 from Evnt-M; the T42 fleet appeared in response to that event. The two visible Warriors also occurred with ordinary activity disabled under Villages Only. This identifies their presence as a standing scenario hazard rather than evidence of an ordinary raid. No purchase, retaliation or replacement cost was incurred on either matched Grotta line. Short calm intervals do not establish the safety of an empty port.

## Activity comparison outcome

At Prince / Villages Only and Prince / Roving Bands, the exact recorded prefix reached T40 with the same six towns, nine units, 40 gold, city output and visible threats. At Prince / Raging Hordes it reached T25 with the same four towns, eight units and 44 gold, then the first attempted move for unit 30 was refused. Two healthy skirmishers remained at Kato Zakro with different IDs. This is a fixed-order replay divergence, with no local loss demonstrated. See the [separate Raging practice](../minoans-prince-raging/diary.md) for the later hand orders. Restless Tribes remains untested here. The exact matches are player-visible checks and leave the off-screen raids question open.

## Transfer result

The direct step toward (21,51) was refused on T40. I rerouted skirmisher 111 from Ayia Triadha by Kato Zakro, then through the forest at (20,48) on T41 to Grotta on T42. It fortified there and remained healthy through T53. The local-build guard was one turn faster. The transfer kept a guard in both Ayia Triadha and Kato Zakro and preserved the full Farmer progress. Grotta completed Farmers at T53, the same turn as the unguarded comparison and eight turns before the local-build branch. At T53 both Grotta and Ayia Triadha had two units, and the empire had six cities, 14 units, 103 gold and one capital. Ayia Triadha briefly dropped from two defenders to one and took on no new purchases. The transfer remained supported by its home city, allowing Grotta to keep two net shields after its Farmer completion. No losses, attacks or purchases were observed on this line. It is the strongest tested early defense/expansion compromise for this position. Training locally offers earlier coverage if the transfer route or Ayia Triadha comes under threat.

Next decision is a scouting voyage from Akrotiri with one passenger. Check the ship and both shore garrisons before departure and the cargo at sea, and turn back if a second arrival cannot be supplied. Read the [measured Prince/Raging leg](../minoans-prince-raging/diary.md) for a travel baseline. It must be recalculated on a foreign coast.

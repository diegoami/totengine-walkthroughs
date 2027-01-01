# Before playing another campaign

Start with a decision the player cannot yet make reliably. Use a short hand replay to find the earliest turn when the expected and observed positions differ. Keep that replay even if it ends in defeat.

## One-page field record

- **Setup** — scenario edition, side, event file, difficulty, barbarians, engine, opponent policy, seed, player version or hand orders.
- **Victory** — deadline, scoring rule, current points, reachable objectives and their values. Recalculate after a city disappears.
- **Prediction** — at turn ___ the position will be ___ because ___. State which observation would disprove this.
- **Evidence** — separate a rule checked in the engine, an observation from a turn, and an inference. If the interface cannot show the quantity, add a readout before depending on it.
- **Experiment** — name the baseline, the one changed decision, the checkpoint, the main outcome and what must remain affordable. Save orders for both runs. Record early losses.
- **Check after the opponent moves** — who holds each objective, which guards survived, where their support comes from, which passengers arrived, what actually completed and how much gold remains.
- **Decision** — continue, revise or abandon the route. Record the evidence that would change this decision. Keep seeds used to revise a plan out of its final evaluation.

## Alexander on Prince

Replay the loss of Thebes between turns 6 and 10. Compare the price of keeping it with the loss of three-point Halicarnassus. An extra city on the map can still leave the army behind on points.

For the next test freeze the baseline and the turn 5 walls plan funded by selling four marketplaces. Register unused paired seeds before running. Score both at turn 60 on simultaneous control of Pella, Athens, Thebes, Miletus, Ephesus and Halicarnassus. Count early defeats as failures. Also log the first loss of each city and total objective points. Keep turn 30 results for comparison with the earlier experiment.

At turns 10, 30 and 60 separate sale proceeds from recurring income, upkeep and purchases. Record disorder, surviving guards, a current Sardis revolt quote and the cost of replacing assault losses. Check the actual manifest on departure and the surviving force at Tyre. If the coast improves while the second wave stalls, isolate the funding or transport decision before committing to turn 150. Return to hand play to verify the route before extending the script.

## Ancient Empires on Prince with Roving Bands

Use the correct event set for each side. Resume each opening by hand. At turn 60 verify defenders, food surplus or military role, and completed production. At turn 100 record the route to a first foreign capital, losses and time to replace the first wave.

| Side | First practical check |
|---|---|
| Hittites | Can Kussara produce guards while the western towns supply farmers? |
| Assyrians | Can Calah reinforce Arbela without opening Nineveh to attack? |
| Egyptians | Can ordinary income support the shorter supplied route after guarding Thebes? |
| Persians | At what population does Rhagae actually complete the funded farmer? |
| Greeks | Can Argos supply a legal coastal settlement while Sparta produces escorts? |
| Minoans | Can a guarded Grotta and a verified passenger list support a repeatable crossing? |

Only extend the plan to five capitals once the first target can be held through a counterattack and reinforced. Record any alternative route that solves the same problem.

### Campaign closeout

Babylon verified the uninterrupted Prince win at 5/7. Hittites, Assyrians, Egyptians and Greeks reached 2/7 in practice. Persia and the Minoans held 1/7. All used Roving Bands. The campaign closed with the five remaining seats below the 4/7 target. [Public review](https://github.com/diegoami/totengine/pull/1031)

| Seat | Last recorded practice comparison |
| --- | --- |
| Hittites | Mursilis moved inside Nineveh and changed his home to that city at T273. The capital held the next response, and Assyria refused the ceasefire offer. [T274](campaigns/hittites-prince/early-eastern-depot-during-ceasefire.json) |
| Assyrians | Kirkuk had walls and completed a defender. Two chariots crossed south while the slow rams followed. Ur was still size one when last observed. [T254](campaigns/assyrians-prince/early-western-depot-and-southern-crossing.json) |
| Egyptians | Ramesses reached the Greek shore four turns sooner. Walled Mycenae had four defenders, and the Minoans had retaken Phaistos. [T264](campaigns/egyptians-prince/early-two-axis-muster.json) |
| Persians | One fork secured the 350-gold peace payment, founded two towns and reached 12 science per turn with Monarchy in research. In the late matched comparison paying 99 gold kept Bactra, although switching to a spear spent its shield reserve on defense. [T146](campaigns/persians-prince/early-mounted-research-from-t132.json) · [T296](campaigns/persians-prince/pay-bactra-and-preserve-ram-production.json) |
| Greeks | The naval research branch stopped before a new hull unlocked. The other branch spent 500-gold Minos proceeds on reinforcements, and Thebes survived another Persian response at the cost of defenders. [T188](campaigns/greeks-prince/early-sea-trade-and-tripled-lift.json) · [T301](campaigns/greeks-prince/thebes-home-reserve-and-minos-windfall.json) |

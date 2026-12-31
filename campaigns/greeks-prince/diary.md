# Greeks · Prince practice

**Can Argos supply a legal coastal settlement while Sparta produces escorts?**

Resume with `python3 tools/practice.py greeks-prince show opening`. For an independent opinion use `review opening` before reading the other branches.

Source [ae-greeks-32106](../../records/ae-greeks-32106/record.json), development seed 32106, seat 6, engine ebcf3c06, corrections 6328549526, rivals original-units-1. No evaluation seeds assigned.

turn 40 3120 B.C. difficulty 2 barbarians 1 gold 64 tax 4 lux 0 sci 6 cities 3 units 5

## Evidence and next decision

**Greeks.** The first farmer stopped at 9,29, short of the intended site. Argos nevertheless outproduced Mycenae. Sparta at 6,28 followed on T32. The next farmer stopped at 10,32 and the city order failed for proximity. Move it to a confirmed legal coastal tile. Use Sparta for spears while Argos supplies settlers. Test a protected transport to Knossos, then a second landing toward Memphis. Count the hulls needed to deliver and replace the assault force before planning Hattusas and Nineveh.

By T60 verify a defender and completed production in each new town. Check food or a deliberate military role. By T100 measure losses and replacement time on the route to a first foreign capital. Revise if a second wave cannot arrive safely. The deadline goal is five of seven capitals at T352.

## Local file checksums

- AE-3500B.SCN `58126201ed6d9e41ce37e1b6ec741cd10275d756a560275f38e007158a1f2305`
- Rules.txt `e36c593e2bd7e0c4e831f70dbfec5aef9dce6a56db56290de997c91f3ade85c5`
- events.txt `e22f8f6e170f81a700633a93ff0523926629d6a45300ced02d2e8b674468651a`

## Review and next attempts

Append the parent, prediction, order change, result after enemy moves and next decision. Keep failed branches.

### coastal-foothold · planned from `opening`

Can the waiting Farmer reach a legal coastal site under a Spartan escort? Check mapped coastal tiles and legal founding distance before moving Farmer 115. Expect at least one movement turn, with the Spartan Spearman as escort if available and all home cities guarded. Stop or change destination if the coastal tile is illegal or arrives undefended.

Farmer 115 left its illegal location at 10,32 on T40 via Mycenae and hills 7,33 and 8,34. At T43 it founded Corinth at 9,35 with Chariot I 57 already present. The Spartan Spearmen 112 arrived T44. Corinth held both after T44–45, with +1 food and 3 shields per turn. Sparta completed a replacement spear at T42 and kept it home. Mycenae lost its supported skirmisher 106 on the same turn; the engine reported a support disband, with no enemy visible. Chariot I appeared at 7,33 between T41 and T42; its origin was not needed for the plan. Four cities, five units, 89 gold, one support loss and no purchase. Corinth cannot build a transport in its current build list. Keep the coastal foothold and its spear, develop transport research and verify lift plus return time before planning a Knossos assault. An alternate quick land expansion would still need to solve the cross-sea capacity bottleneck for distant objectives.

## Continued hand play from T45

Test a mainland growth route while Corinth trains a reserve and works toward transport. Use the Chariot I to scout, maintain an actual combat unit at Corinth, and wait for Argos to grow before spending on Farmers. Forecast one mainland settlement in about 8–16 turns if the northern map yields a food-positive tile and a guard can be delivered. Measure available transports when the next advances arrive. Reassess upon a new shore, a blocking town or a failed delivery.

At T70 the mainland branch held eight towns with 312 gold and fifteen units. Tiryns (T52), Pylos (T55), Athens (T58) and Orchomenos (T67) were garrisoned. Full-movement chariot attacks on two known fixed Warriors succeeded at T53 and T63. Each triggered a one-off 50 gold and a veteran Farmer, which became Athens and Orchomenos. Mycenae's other Farmer cost 68 gold and became Pylos. The chariot recovered between engagements. Corinth still had no ship on its production list. Both spears there consumed enough support to leave zero net shields. The next comparison is research and support: preserve city output, infer the shortest remaining prerequisite chain to an actual Early Sail, and test a ferry before selecting any attack across water.

### Ship research, pirates and a round trip

Moving Corinth's spare spear to Pylos and rehoming it restored one shield by T72. Delphi was founded at T75 and garrisoned T76. The Argonaut event supplied its own two-slot Early Galley and Bronze Infantry. The ship carried two after reboarding at T80. One ship move toward land instead disembarked the first soldier, so I tracked both passengers by their coordinates. The second stayed aboard through the coastal reconnaissance. I returned the ship from the shore at (29,13) after seeing a Palace Guard and Warrior nearby. The expedition mapped both sides of the inlet and sighted barbarian defenders on the southern shore. The Fleece objective remained unreached. The locally built transport had a separate research constraint. Fishing completed at T82 and I selected The Sail. At +15 to +16 science, The Sail completed at T90. Corinth kept 19 of 20 shields when changing from Spearmen to the Early Sail. Its 2-gold purchase produced the hull on T91. This arm lost the Chariot I to support and Orchomenos to the scripted T88 pirates in the following round. [Sail research](sail-research.json)

From [T87](orchomenos-t87.json), spend 148 to complete City Walls at Orchomenos before entering T88. Forecast holding both defenders through T89 while preserving the T90 Sail completion and the first Corinth ship by T92. The walls completed at T88, costing one upkeep. At matched T89 the branch without walls had lost Orchomenos and both spears. The walls branch kept the town with spears at 7/10 and 4/10 HP. Both pirates were gone from view. The Sail and Corinth ship still completed at T90 and T91 respectively.

I boarded a Pylos spear at (10,34) on T92, with guards remaining in Corinth and Pylos. Eleven water steps across four movement turns brought the hull to (20,46) at T95. The spear stepped onto (19,47) at T96 and the ship sighted Knossos at (22,48). Its visible veteran Palace Guard was at full health behind walls, so I used the known passage to recover the scout. Reboarding at (20,46) succeeded on T97 and the hull docked in Corinth T101 as the spear stepped ashore at (8,34). Both remained at full health. No treaty or assault was needed. One such voyage proved a repeatable physical route with a one-slot ship in observed conditions. A new task force still has to deliver enough combat strength against the walls and replace its losses before an actual conquest is viable. [Orchomenos walls and voyage](orchomenos-walls.json)

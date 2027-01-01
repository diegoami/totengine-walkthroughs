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

### From the Knossos scout to a supported landing

I continued from [T101](orchomenos-walls.json) with a 20-turn objective of pairing lift with a fighting unit and a reserve. I bought two Early Sails for a combined 36 gold. Delos was founded under guard on T104. The scenario brought Greece and the Minoans to war, and the Minoan landing force killed a Farmer at (4,38). Pylos bought walls for 154 and retained its spear and sword. The Crete scout landed at (19,47) on T105. I left him there when a foreign spear appeared at (17,47) on T106. He fought off one attack and died to the next before his relief reached the island. A second loaded ship was in transit and could not help him that round. [Failed landing](crete-staging.json)

From [T106](crete-t106.json), I reboarded the scout before the counterattack and steered his ship and the Farmer offshore. At matched T107 the scout and Farmer were both healthy. A third ship landed a spear first on the island at (10,40) and the Farmer landed separately. Pelion was founded T108 with two guards by the end of the turn, and became the staging port. Chalcis and Elis were also founded under guard. I purchased walls at Tiryns for 142 and Delos for 146. The first Bronze Infantry II attack on Tiryns came before the walls completed and killed a spear. Tiryns lost two more defenders in later attacks until a veteran spear finally held. My T112 counterattack also lost a fresh skirmisher against the wounded attacker. The adviser gave it 52.65% and the attacker remained at 1/20 HP. Fortified Delos repelled its own attacker. The homeland case shows how quickly a good queue can be overtaken by an active threat and how expensive it is to buy defenses after contact.

The Wheel completed T118 and opened the Ladder Tower queue. A tower each at Pylos and Pelion completed T119 for a combined 56 gold in rushes. A third from Tiryns completed T120 for 19. The one-slot hulls carried siege equipment. The fleet moved in separate ships along the identified route with no fighting escort yet. A Minoan Trikonter sank the trailing transport and its tower during T122–123. I landed the surviving tower and a spear together in the forest at (20,48) on T123. At T124 the spear had beaten off three attacks and survived at 3/10 HP. The tower still had full health. Knossos had a full-strength veteran Palace Guard, a spear and a skirmisher. The ladder's estimated attack was 32 against 72 defense, with the defender at double firepower. The normal spear showed defense 144 against it. Both displayed win estimates rounded to zero. I ordered no attack. [Covered landing and original retreat](crete-covered-lift.json)

### Recovering the survivors

The fleet re-embarked both units on T124. I went east to escape the Trikonter at (20,44) and sighted the guarded port of Akrotiri. On T128 I issued a move from (15,43) to the nonadjacent coordinate (13,41) with one movement point. The prompt reported no moves left, but the ship had stepped to (13,43). A Trikonter sank it with the wounded veteran spear inside. From [T128](patrol-t128.json), I used adjacent steps to keep both ships offshore at (20,40) and (22,40), and verified both passengers alive at matched T129. Corinth already had walls at T128 and gained its second defender in both arms. A replacement Early Sail remained at Pylos.

The Troy scenario sequence paid 300 gold and awarded a Pentekonter at (47,71). This was a script outcome. No scoring capital changed hands. I moved the warship up the open-water route, keeping one movement point unused on deep-water turns, then met both transports offshore on T136–137. On T139 both transports unloaded at Pelion and docked with the escort. At T140 the veteran spear and tower were at full health, the Pentekonter and both transports were still in port, and thirteen Greek towns held with 54 units and 49 gold. The run verified an escorted return without a confirmed interception attempt. It did not establish control of the sea lanes. Writing finished T127 and Code of Laws T138. A 108-gold School of Scribes at Chalcis raised its city science from two to three at one upkeep. Monarchy was in research at T140. [Naval cover and verified return](crete-naval-cover.json)

For another offensive test, depart only with cover for the slowest hull, keep a separate reserve and select a weaker Minoan port before risking the capital. The target needs enough lift for the assault and an independent holding force. Akrotiri also had a Palace Guard in this branch, while Phaistos was visible but its defenders were unmeasured. Use one adjacent ship move at a time near patrols. On a refusal, confirm the hull's actual coordinates and manifest before passing the turn.

### Escort losses, a matched withdrawal and Monarchy

A veteran Pentekonter sank two visible enemy Trikonters after T140. I later spent its last movement point in deep water on T147 and lost the ship. A sibling replay omitted that final move and preserved it through the same round. [T147 fork](aegean-t147.json) · [T148 lost escort](aegean-development.json)

The restored escort led two loaded Early Sails toward Crete. A first Minoan strike sank a transport and its Ladder Tower. I sent the escort into a tile without confirming the defender and lost it against Minos. He then sank the other loaded transport. A second sibling used the T150 position to withdraw and unload at Pelion. The comparison at T153 preserved 60 units with the withdrawal versus 55 on the continued attempt, with identical treasury and research settings. [T150 fork](minos-t150.json) · [T153 attack and losses](aegean-escort.json) · [T166 withdrawal continuation](minos-offshore-hold.json)

Monarchy took effect at T152 and brought science from 24 to 30 at the earlier 60% rate. Raising science to 70%, adding schools and growing the economy brought it to 37 per turn at T182. The inland escorted settlement at Iolkos brought the total to 16. Bronze Age completed at T182 and Ranged Fire Tactics was selected. Bronze Weapons and Improved Harness remain on the route to Spoked Wheels. Minos returned to the coast and refused a peace proposal. The surviving fleet stays within a day's safe return while the land route and stronger weapons advance. [T182 research checkpoint](greek-chariot-research.json)

### The second naval screen and the peace convoy

The veteran escort sank additional Trikonters off Pelion while the ships and troops remained in port between fights. Bronze Weapons completed at T197 and the first veteran local Bronze Infantry followed. A guarded mainland town at (10,16) brought the total to 17. The Minoan emissary's T211 exchange restored peace and transferred 1,000 gold in two payments.

I bought the waiting walls at Pelion and two schools. The coastal shield and education bill left recurring cash flow negative at the 70% science rate. At T216 the expedition had two separate loaded Early Sails near the north coast of Crete and the veteran Pentekonter offshore. The peace reconnaissance saw a veteran Palace Guard, spear and siege tower in Knossos. Spoked Wheels was at 182/336, with 45 science per turn. [T216 peace convoy](aegean-screen.json)

### A permanent base at Pharsalos

On the first peace landing I sent the veteran Pentekonter beyond the coastal lane and lost it on its last move into deep water. The trial landed one sword and returned to the T216 checkpoint for a controlled alternate route. The replacement line held the escort in the coastal lane, landed a sword and a ladder, then ferried a Farmer across separately. [T217 loss](crete-peace-landing.json) · [T216 fork](aegean-screen.json)

The three units reached (20,50) overland. Pharsalos was founded at T226 and held with its two guards after the opposing round. Purchased walls completed at T228. Its observed food surplus was three and shield output three at size one. Metal Axle completed at T235, opening Chariot Tactics with 53 science per turn. Mycenae and Pharsalos were held. Knossos remained Minoan. [T235 defended base and research](crete-coastal-landing.json)
### Knossos captured and held

Chariot Tactics finished at T242. Pharsalos trained a veteran Chariot IV and the mainland supplied three more. A Pentekonter was lost on a deep-water turn-ending move. Early Sails completed the subsequent lifts. At T269 four Chariot IVs were on the Knossos approach, two being veterans. An envoy destroyed the temple and triggered war. The walls remained. A ladder and a regular Chariot IV died while reducing the Palace Guard to 11 HP. A veteran finished it, and two veterans cleared the three spears. The fresh Chariot II entered, followed by three surviving Chariot IVs and veteran bronze infantry. The capture added 580 gold. Disbanding the Chariot II supplied 25 shields, reducing the same-turn purchase of replacement walls to 110 gold. Both the Knossos counterattack and the separate Pharsalos attack were repelled. Three empty Early Sails were lost during the opposing round. At T270 Mycenae and Knossos were held together, for **2/7**. [Staging](pharsalos-staging.json) · [Before the assault](knossos-first-assault.json) · [T270 held position](knossos-breach.json)

### Holding Crete and approaching Egypt

Phaistos was captured on T272 and held through T295, giving the crossing a second harbor. Two Chariot IVs landed on the Egyptian coast on T288. A Minoan Trikonter had sunk a loaded Early Sail at (17,43) during T283–284. At T294, a newly built Trikonter used its last movement point in open water and sank. One escort remained, and a veteran Chariot IV defeated the two Spartan revolt units on T294. Both scoring capitals held at T295. [T295 position](crete-hold-and-crossing.json)

The practice command `coast X,Y [...]` checks each square and its eight neighbors using the player's observed map. Before spending a galley's last movement point, use a square with observed adjacent land or stop while movement remains. A distant `m` waypoint can spend more than one movement point, so check the individual steps.

Herakleia was founded on the Egyptian shore at T298 and razed at T300 during Egypt's declaration of war. Four empty transports sheltering there were lost. Two further transports had unintentionally disembarked their passengers onto an island at (33,49) after steering into land. Separate ships recovered both Chariot IVs from the adjacent water tile at (32,50). [T317 landing position](eastern-landings.json)

At T318 I landed a third Chariot IV near Meidum. Two chariots died on T319 when Egypt's mounted reserve counterattacked from (52,76). In the matched landing, a Greek Chariot IV attacked that exposed stack before ending T318 and removed both Egyptian chariots. All three Greek chariots survived T319. One was down to four HP after stopping the Egyptian ram. [First landing response](meidum-approach.json) · [T319 cleared reserve](clear-mounted-counterattack.json)
### Meidum and Tanis

Three Chariot IVs cleared the four spears in Meidum at T319. The nearly spent veteran entered and recovered to 20 HP. Meidum held through T320 with its original walls. I rushed barracks for 66 gold and used five entertainers to restore order by T324. The city then ran a food deficit against a large stored supply. Two veterans took Tanis at T325. One was out of movement, so only the occupier could defend. An Egyptian Chariot IV killed that garrison and retook Tanis during the response. The two veterans still in the field died during the following rounds.

The next arrivals reached the beach piecemeal. Four Egyptian mounted attacks stripped the Meidum garrison during the T329 response. At T331 Egyptian chariots took the town and destroyed the veteran, the newly purchased ram and the last chariot approaching overland. Greece still held Mycenae and Knossos. For the next crossing I returned to T270 to combine several ships from Phaistos with the first ship from Knossos, leaving a separate holding force on Crete. [T331 replay](delta-assault.json)

### A synchronized landing and a second garrison

In the T270 branch, three chariots landed before the comparable expedition from the later branch. Meidum fell on T283 and held on T284, 36 turns earlier. Tanis had fallen by T288, giving Greece Battering Ram. Advancing two rams with insufficient support cost both to Egyptian mounted units. I also left Tanis vacant. Egypt occupied it on T301. At T308, after losing the first newly arrived Chariot IV to an Egyptian sortie, the surviving veteran and two Bronze Infantry II held Meidum. Two fresh Egyptian Chariot IVs were visible nearby. [T308 replay](synchronized-delta-lift.json)

### Exact prefix before the Tanis defense

Meidum fell on T311 in the continued line from T308. During the last defense, the mounted reserve removed several Egyptian attackers, but another wave of siege and mounted units exhausted both bronze defenders and the remaining chariot. I extracted the T289 position, just after Tanis first held, to test rebuilding its walls and barracks before building rams. [T311 loss](meidum-attrition.json) · [T289 prefix](tanis-t289.json)

From T289, I restored both cities' defenses and trained veteran rams at Tanis. After Egypt broke the ceasefire, both garrisons held through T306. Egyptian Chariot IVs destroyed the two rams on the approaches on T302 and T303. The reserve defended the cities but could not prevent those attacks in the field. Mycenae and Knossos still held. [T306 garrison replay](tanis-garrison.json)

## Prince four-capital continuation

I reopened the T270 Knossos hold to try both expeditions. Pulling infantry away from Pharsalos exposed its home port. Pharsalos fell in the round ending T275 and the transport and infantry it supported were lost. A Minoan trikonter also sank the replacement transport carrying a chariot after it stopped at (28,48). Mycenae and Knossos still held. I kept this failed lift and returned to the T289 position, where Tanis and Meidum already provided two Egyptian staging towns. [T275 failed lift](dual-expedition.json)

### Tanis lost after the mounted reserve was depleted

From T289 I funded walls at Tanis and barracks in both Egyptian towns. Two more Chariot IVs reached the Delta. Two loaded Early Sails were sunk near Rhodes in the rounds ending T294 and T297, costing another chariot and a settler. Egyptian attacks depleted the Tanis defense between T301 and T304. Food shortage and unrest delayed its ram, and the final two chariots and ram fell before Tanis was taken in the T304 response. Mycenae and Knossos still held. The next comparison begins at T216, stages on Crete and probes the Anatolian coast before the early transports have to cross in wartime. [T304 replay](delta-hold-and-anatolia.json)

Pharsalos was founded on T223 and finished walls on T226 and barracks on T229. The assault troops landed while at peace. Back on the mainland, the Sea Peoples took Pylos during the response ending T231. The capture destroyed five supported Early Sails. Pylos had walls and the final garrison was a ladder tower. Greece held Mycenae alone among the scoring capitals. I extracted T230 to test paying the ransom and putting infantry back into the port. [T232 replay](early-two-front-staging.json) · [T230 branch point](pylos-ransom-t230.json)

### The Pylos ransom and an earlier Knossos hold

Paying the 58-gold ransom kept Pylos through the same response. Several unsupported transports still disbanded, so I rebuilt the lift while committing the first mounted assault to Crete. On T257 a Chariot IV and veteran bronze infantry cleared Knossos. The chariot occupied the city and held through T258. Greece held Mycenae and Knossos for **2/7**, 12 turns ahead of its previous verified hold. Pharsalos fell that round. The next branch must restore the staging port and provide permanent defenders before sailing toward the Delta and Anatolia. [T257 staging](protected-pylos-fleet.json) · [T258 hold](early-knossos-assault.json)

### Walled Cretan ports and an exposed Delta landing

Herakleia fell on T267. I recovered Pharsalos and kept a permanent garrison. Two spearmen defended Phaistos before the T280 capture, and its walls came up on T282. Persia razed Delphi and Plataea. The Beak enabled Pentekonters, but one was lost at sea and the campaign still lacked a Bireme. A Chariot IV and a ram crossed on separate Early Sails by a wider southeast route. The chariot had landed by T313, and Greece still held both scoring capitals. [T313 crossing](reinforce-knossos-and-herakleia.json)

The chariot fortified east of Canopus while the ram came ashore two tiles farther north. An Egyptian Chariot IV killed the isolated veteran in the response ending T316. Egyptian infantry then killed the ram in the T317 response. I retained this landing and returned to T258 to prepare a force that can land and hold together. [T317 failed landing](eastern-delta-bridgehead.json)

### A second Cretan port six turns earlier

This T258 branch reinforced Knossos with bronze infantry. The Hittites destroyed Herakleia at T261 despite a bronze defender. Attacks by both Minoan and Egyptian ships sank several transports. The Cretan Chariot IV then cleared and occupied Phaistos on T274, six turns ahead of the previous branch. City Walls completed on T278. On T281 the veteran still held Phaistos and Greece had learned Battering Ram. Mycenae and Knossos remained the two scoring capitals. The next force can train and load at Phaistos while keeping a local guard at both Cretan ports. [T281 port and research replay](crete-forward-lift.json)

Phaistos completed barracks on T286. A chariot and ram crossed on separate Early Sails and landed together, reaching the Canopus approach at (51,79) on T303. Canopus had walls and three spearmen. Two Egyptian chariots attacked the combined group in the next response and destroyed both units. Greece still held Mycenae and Knossos for **2/7**. The next comparison returns to the Cretan and Egyptian bases already held in the T289 branch and builds a larger force within the Delta walls. [T304 joint landing](phaistos-siege-production.json) · [T289 Delta bridgehead](tanis-t289.json)

From T289 I funded Tanis's walls and moved two damaged chariots inside. Reassigning workers to entertainment restored production there, at Meidum and at Phaistos. Tanis and Meidum trained veteran rams and repelled the first attacks when Egypt's ceasefire expired at T298. Two Tanis chariots and a veteran ram in Meidum removed several attackers. Meidum fell in the response ending T306 after its last defender died. Tanis held and completed a new veteran ram that round. Greece still held Mycenae and Knossos for **2/7**. [T306 Delta comparison](delta-concentrated-sorties.json)

Peace with Egypt reopened siege production in the walled Tanis base. Repairing the city's worker assignments restored food balance and yielded three veteran rams by T318. Hittite and Minoan warships destroyed the Cretan transports sent east. On T320 a Greek chariot defeated an Egyptian chariot north of Memphis. Moving both chariots and all three rams onto that tile exposed the force. An Egyptian Chariot II and a Bronze Infantry II defeated it in the next response, and Egypt took empty Tanis. The following board finally revealed walled Memphis at size ten. Mycenae and Knossos remained **2/7**. The next matched test leaves a reserve inside Tanis. [T321 sortie loss](fortified-tanis-and-anatolian-lift.json)

From the exact T320 position I repeated the attack on the Egyptian chariot and kept a reserve inside Tanis. The two chariots and all three veteran rams survived to T321. Five Egyptian Chariot IV attacks during the next response killed the rams and weakened the defenders. Egypt finished both chariots and recaptured Tanis in the response ending T323. Mycenae and Knossos still held on T324. The withdrawal bought two rounds at Tanis. The next comparison starts the naval and infantry buildup before Greece opens the Delta front. [T320 branch point](before-memphis-sortie-t320.json) · [T324 defensive comparison](defended-memphis-counterattack.json)

In the early naval comparison, a queued answer intended for a ransom remained unused and selected Currency at the next research prompt. Outrigger finished at T264 and enabled Bireme I. Two transports rescued stranded rams and landed them on opposite sides of Knossos. Four veteran rams and two bronze infantry joined them by T295 under the Minoan peace. The revolt took Sparta while the lift was operating. Mycenae still held and the empty scout was at (55,57) on the eastern route. [T295 naval muster](early-seafaring-and-protected-expeditions.json)

On T295 three rams died weakening the Knossos Palace Guard. A fourth defeated the spear and a fifth finished the Guard. Bronze infantry occupied the city, and a second infantry and the last unused ram entered before the response. The two wounded rams outside died to a Minoan swordsman. The two infantry survived inside, the captured walls remained intact and Knossos grew to size seven. Mycenae and Knossos held together for **2/7** after the T296 response. The eastern scout had reached (57,61), and the walled port held two naval escorts. [T296 siege and hold](massed-knossos-and-delta-scout.json)

In the next response, a Minoan Bireme sank a stack of three Greek ships off Crete. Two separately routed sails also sank during the following responses. Knossos trained a Bireme that sank the enemy Bireme on T299, survived in port, and defeated Minos on T300. The scripted 500-gold award left 565 in the treasury. The response ending T300 also announced Darius's landing near Marathon. Persian attacks at Thebes killed a chariot and a ram. The city still held, and the two rams assigned to the Anatolian reconnaissance survived. Mycenae and Knossos remained **2/7**. The next comparison spends part of the 500 on a home reserve and verifies the eastward crossing with those two veteran rams. [T300 replay](delta-and-anatolian-blocks.json)

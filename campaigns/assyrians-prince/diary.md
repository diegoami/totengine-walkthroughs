# Assyrians · Prince practice

**Can Calah reinforce Arbela without opening Nineveh to attack?**

Resume with `python3 tools/practice.py assyrians-prince show opening`. For an independent opinion use `review opening` before reading the other branches.

Source [ae-assyrians-32103](../../records/ae-assyrians-32103/record.json), development seed 32103, seat 3, engine ebcf3c06, corrections 6194331798, rivals original-units-1. No evaluation seeds assigned.

turn 40 3120 B.C. difficulty 2 barbarians 1 gold 49 tax 4 lux 0 sci 6 cities 4 units 7

## Evidence and next decision

**Assyrians.** I added Khorsabad at 110,38 and Arbela at 114,40 on T29. All four towns showed +2 food at T40. Use Calah to guard Arbela and keep Nineveh's reserve intact. Test Ur first, using Arbela as the last safe assembly point. Time the return to Nineveh before splitting east toward Ecbatana or west toward Hattusas. Memphis would be the fifth. The old Deity script took no second capital, so measure actual arrivals before scaling up.

By T60 verify a defender and completed production in each new town. Check food or a deliberate military role. By T100 measure losses and replacement time on the route to a first foreign capital. Revise if a second wave cannot arrive safely. The deadline goal is five of seven capitals at T352.

## Local file checksums

- AE-3500B.SCN `58126201ed6d9e41ce37e1b6ec741cd10275d756a560275f38e007158a1f2305`
- Rules.txt `e36c593e2bd7e0c4e831f70dbfec5aef9dce6a56db56290de997c91f3ade85c5`
- events.txt `5bb003b741b260a4a8f17e91f321bea13a0f9103ab98c7ad1ac9e0fe8fbb566b`

## Review and next attempts

Append the parent, prediction, order change, result after enemy moves and next decision. Keep failed branches.

### arbela-screen · planned from `opening`

Can Calah cover Arbela and scout south while the Nineveh guard stays put? Test a Calah reinforcement toward Arbela and a short southbound scout only if a defender remains. Expect an additional unit at Arbela within two turns and at least one capital guard. Revise when a blocking tile, support burden or visible attacker makes the move costly.

T40 orders moved skirmishers 110 from Calah to Arbela in two full movement points through 114,38. The original Arbela skirmisher 113 then scouted south. By T45, 113 was healthy and fortified at 115,47, 110 was healthy and fortified in Arbela, Calah still had two guards and Nineveh retained its Palace Guard. Four towns, seven units, 59 gold, no losses or purchases. The T43 sandstorm notice was a scenario event. The T45 Skirmishers at 107,39 were Hittite, not barbarian. Four turns opened nine rows south of Calah; they did not demonstrate arrival at Ur. Next compare a second reserve held near Nineveh with a forward road-builder escort. Recalculate if the Hittite unit approaches Khorsabad or the path to Ur reaches an unsupported choke point. Ur requires an occupier and a separately timed reserve before departure.

## Continued hand play from T45

Test southern expansion behind the existing scout while retaining the Khorsabad reserve. A land probe toward Ur can proceed in parallel. Predict two extra defended towns within about 12–20 turns if the funded queues clear on growth and the forest legion route is open. If a probe reveals attacks or colonial competition, reinforce the earliest safe site before extending. Test one diplomacy or delay alternative if contact blocks the route.

By T61 Ashur, Tikrit, Nisibis and Nimit Ishtar were all settled and guarded. The Hittite emissary's accepted peace payment added 300 at T53, separate from ordinary income of 3–5 per turn and a 13-gold reserve purchase. The southern scout bypassed two stream and forest bottlenecks. A Horsemen unit appeared at (123,59) between T55–56 and reached the grassland east of the ford. I ordered two steps without rechecking sight. The second, into (143,65) on T60, turned into a fatal attack. The remaining skirmisher was at (120,54), too far away to identify the defender. The westward Hittite probe remained peaceful. Keep this line and restart at the beginning of T60, then inspect after the first move and choose a different approach without rerolling the attack.

### Ur probe and northern raid

From [T60](ford-t60.json), I matched the first step, inspected the now-visible Warrior at (143,65), withdrew out of its zone of control and circled east. The scout survived the T61 check where the other line had lost it. On T63 Babylon agreed to peace and paid 150. A direct westward move was still blocked near the crossing. The scout worked around the west bank and saw Ur by T67–68. The veteran Palace Guard behind walls had estimated effective defense 144 against the Horsemen's attack 16. The reported win estimate rounded to zero. I turned the scout back. At T73 it was healthy at (129,61). A second trip by a slow relief unit remains unmeasured. [Eastern bypass](eastern-bypass.json)

A scripted Urartian attack razed Nimit Ishtar at T70 with four unfortified skirmishers inside. A late relief unit died on the approach at (111,35). From [T68](nimit-t68.json), I fortified all four, paid 19 for a fifth before contact and fortified it at T69. In the matched T70 window Nimit Ishtar held, all five defenders survived and veteran unit 80 took four damage. Fortification and an extra defender changed together. A different Bronze Infantry then razed Tikrit at T72, after I left just its one guard and sent the mobile reserve toward the new Farmer site instead. At T73 the Farmer and escort were together at (118,38), and Nimit Ishtar and Nineveh were intact. The capital count was one. Favor two staged reserves and evaluate each newly exposed town before extending the Ur road. [Fortified Nimit Ishtar](nimit-fortified.json)

### Guarded growth and renewed peace

The southern and southeastern screen supported 11 towns by T98. The first replacement mounted scout was lost after stepping toward an unverified occupant. The treaty with Persia signed on T86 lapsed and relations returned to war in this branch. [T98 development](ur-development.json)

The next two escorted sites brought the count to 13. At T107 Persia offered two 100-gold payments during the exchange that restored peace. Recurring net income was 8 gold per turn before the latest schools and 6 afterward. The schools at Nineveh, Ashur, Khorsabad and Calah contributed to the research effort, which reached 18 science per turn. Organized Warfare completed at T108 and Horse Training began. Nineveh retained its Palace Guard. The active southern route still needs a reliable crossing and an occupation force for Ur. [T109 research and diplomacy checkpoint](nineveh-industry.json)

### Southern staging and government

I lost a second southern scout by stepping onto (125,57) after the defender disappeared from the current view. An escorted Farmer took the settlement route instead. Suri was founded at (120,46) and Wassugani at (116,50). All 15 towns had guards when the northern threat abated. The last stretch to Ur remains the next reconnaissance problem.

Monarchy was learned at T142 and installed at T144. At T150, 70% science produced 26 science per turn, compared with 21 at T133. The extra 5 science per turn cost most of the recurring tax surplus. The walled capital and closer southern staging towns are in place. [T150 southern line](ur-supply.json)

### The cost of the southern invasion

The Amorite raids destroyed Halupe at T160 and captured walled Suri at T163. I moved a guard toward a wounded chariot and left it exposed before it could attack. Suri's 117-gold ransom was refused by the default prompt answer. The Desert Raider that captured it then held behind its walls. The nearby Chariot II had a displayed chance that rounded to zero, and the Royal Envoy received a Democracy refusal when pricing incitement. The north retained Nineveh while other attacks cut the town count to 12. The Wheel was at 223/300 on T214. [T214 southern pressure checkpoint](nineveh-monarchy.json)
### Retaking Suri in one round

The first envoy destroyed Suri's School of Scribes. Its walls remained. At T249, three Ladder Towers attacked the same defender in one turn. The first two lowered it from 20 to seven HP and were lost. The third won, a Chariot III removed the envoy, and the fresh Chariot II occupied the walled town. Six reinforcements entered before T250, when Suri still held. Suri is an ordinary town and Nineveh was the only scoring capital. The first southern scout died against a river defender despite favorable estimated odds. A second mounted unit and a ladder cleared two road blockers by T263. [Staged position](nineveh-bronze.json) · [Capture and road](suri-concentrated-assault.json)

### Opening the Kabul corridor

Persian positions south of Suri stopped the single scout. I founded Kirkuk at (122,54) and bought its walls using part of a 650-gold Babylonian peace payment. Six ladders reached the approach to Kabul on T290. Two defeated the visible defenders and a fresh ladder occupied Kabul. The city held its walls and survived the response despite losing a veteran Chariot I. [T290 before the assault](ur-land-approach.json)

Persian Desert Raiders captured Ashur on T293. Counterattacks later destroyed three ladders and four bronze infantry in exposed stacks at separate points on the route. Kabul was still Assyrian on T298, and three veteran bronze infantry had joined the Nineveh garrison. Ashurbanipal withdrew from the approaches to Nina at 14/30 HP. The last report listed Ur at size one, so a first military occupation could raze it. Nineveh was the sole scoring capital. [T298 position](kabul-corridor.json)

Cyrus caught the retreating Ashurbanipal before he could reach Kabul. Persia refused the peace proposal and retook Kabul on T300. The earlier siege branch will test an approach from north of Kabul and prioritize Battering Rams before the Persian offensive. [T300 loss](eastern-reserve.json)
### Ecbatana held at T320

After the Kabul loss, I returned to the T263 Suri position. Ashurbanipal defeated the Scythian Horde at T285. Babylonian and Persian peace payments at T289 and T291 supplied 2,100 gold in total. Walls absorbed part of it and I spent about 950 more on seven rams. Battering Ram finished at T295 and the purchased wave appeared at T296. Some of its regular units took over twenty turns to reach Ecbatana. The northern approach around Godin passed through (138,36), (144,38) and (145,41). Persian units repeatedly blocked the direct road while the treaty was in force.

At T319 Ecbatana had walls, a veteran Palace Guard and three spears. Three rams died weakening the guard. A fourth killed it with 2 HP left, and a fifth took the first spear. Ashurbanipal defeated the other two spears and finished at 27/30 HP. A Chariot II occupied the city. I fortified both units inside the intact walls. A Persian chariot killed an exposed ram during the response, and Ecbatana remained Assyrian at T320. Nineveh and Ecbatana together give **2/7**. The first Persian assault needed five rams and protected movement along both sides of the road. [T320 replay](early-ram-offensive.json)

### Holding Ecbatana against the Persian response

I reinforced the T320 capture with Bronze Infantry I and kept Ashurbanipal nearby. Persian siege towers killed several defenders during the next fifteen rounds. Ashurbanipal died defending the capital in the round ending T334. Two more defenders fell the next round and Persia occupied Ecbatana on T335. Nineveh stayed Assyrian. The next early offensive tests a cheaper route to Battering Ram and earlier replacement production. [T335 replay](eastern-capital-garrison.json)

### A second capture and a rebuilt garrison

In a separate line, Persia paid 1,000 gold during peace negotiations at T291. At T293 a veteran ram wounded the guard at Halupe, and Ashurbanipal cleared and occupied the town. Halupe held through T294. Five rams attacked Ecbatana together on T315 and died bringing the Palace Guard down to 8 HP. Ashurbanipal finished the guard and cleared the spearmen over two turns. A veteran Bronze Infantry I occupied Ecbatana on T316 and a second infantry reinforced it. Both held through T317 and newly purchased City Walls came up in the same round. Persia razed Bastoon during the response. Nineveh and Ecbatana held together at **2/7**. [T317 replay](southern-ransom-and-siege.json)

The Persian veteran Chariot IV retook Ecbatana on T318. In one branch it killed Ashurbanipal in the garrison. In the matched branch Persia refused a direct peace offer, and withdrawing Ashurbanipal to (144,40) kept him alive at 12/30 HP. Replacements purchased in T317 were too late for the defense. [Garrison loss](ecbatana-holding-force.json) · [Withdrawal](ecbatana-peace-proposal.json)

## Prince four-capital continuation

I reopened the T150 economy and began roads for separate armies. Egypt paid 300 gold for peace. An exposed farmer fell, and the Amorite attack took Halupe, Suri and Harada. The two ransoms together exceeded the available treasury that round. Nisibis and Ekallate held the approach. At T186, with four ladder towers assembled southwest of Suri, the first tower defeated the Desert Raiders and survived at 4 HP. Two chariots and three ladders entered the walled town. Suri held through T187, 63 turns before the earlier documented hold. Nineveh stayed Assyrian. The next branch splits the siege forces while scouting the approach to Ur. [T187 Suri replay](prince-early-siege-roads.json)

### Western siege column lost while the southern column advanced

Suri and Nineveh held. The Mitanni attack took Dibshiya and Khorsabad and destroyed Arrapkha. Three ladders and two Early Chariots reached the approaches to Ur, which still had one citizen at T233. A Chariot III killed a Warrior near (94,40) on T231, earned 50 gold and survived at 5 HP. The western towers converged on its tile over the next two rounds. A new barbarian attack in the response ending T233 destroyed the chariot and all six towers there. The replay preserves the group loss and the surviving southern position. [T233 replay](eastern-and-western-approaches.json)

I extracted the position at the start of T231, before the towers converged. The comparison moved the escort away from the original tile and gave the towers separate routes around it. [T231 branch point](before-western-stack-loss.json)

### Split marches and the loss of the intended southern base

All six western towers survived the separate march through T256. A lone Chariot III later attacked Karatepe before the rest of the force could support it. The chariot and western towers were lost. At Sippar a successful move onto the weakened size-two town removed the city, so the southern force gained no base for Ur. A separate Egyptian attack took Nisibis before peace. Nineveh stayed Assyrian and defeated Mursilis on T262, earning 500 gold. Persia took Suri in the response ending T279. I extracted T215 to take Ranged Fire Tactics ahead of Bronze Age and test whether earlier massed rams can replace unsupported attacks. [T256 march](split-marching-groups.json) · [T279 campaign](western-anchor-and-sippar.json) · [T215 branch point](before-bronze-t215.json)

### Battering Ram before Bronze Age

Ranged Fire Tactics finished on T234, Fortifications on T253 and Battering Ram on T269. Ashurbanipal arrived on T283. Babylonian attacks killed two southern farmers and took walled Wassugani in the response ending T295, destroying a supported ram. Persia took Ashur. The subsequent treaties replenished the treasury. Ashurbanipal removed both Warriors blocking the western pass, collecting 50 gold each. Four rams, two ladders, Ashurbanipal and a mounted occupier were at or within two moves of Ecbatana on T310. Nineveh still held for **1/7**. [T310 muster](ram-research-before-bronze.json)

Four regular rams and two ordinary ladders brought Ecbatana's Palace Guard to 11 HP on T312. Ashurbanipal defeated it at the cost of 22 HP, then killed one spear per turn, including a replacement, through T316. He finished at 5/30 HP. A Chariot I occupied the city and its walls remained intact. The chariot died in the opposing response and a purchased skirmisher was present in the city on T317. Ecbatana and Nineveh were held together for **2/7**. The first 50-gold Persian demand came during the response to the capture. [T317 hold](ecbatana-staggered-assault.json)

I returned to the start of T316 and accepted the 50-gold demand. The ceasefire preserved the occupying chariot through T317. Ashurbanipal recovered from 5 to 30 HP in the city by T319, and a veteran chariot and skirmisher joined the garrison. Ur was now visible as a walled size-eight city, with its Palace Guard and two spears. During the T319 response Persia broke the ceasefire. Ashurbanipal repelled a chariot outside the city, but the next attacks exhausted the two skirmishers and remaining chariot inside. Persia retook Ecbatana, and Ashurbanipal disappeared with the units supported by the city. Nineveh stayed Assyrian. The next matched test starts before the T319 response and uses the new Persian offer to try to extend the ceasefire. [T316 branch point](ecbatana-before-tribute-t316.json) · [T320 loss](pay-persian-demand.json)

Accepting the new ceasefire produced the same losses, followed by a ceasefire after Ecbatana had fallen. The defensive comparison kept Ashurbanipal and both chariots inside the walls, fortified the skirmishers and purchased a third chariot. The city repelled three Persian mounted attacks and held through T321, with Ashurbanipal at 29/30 HP. Persian diplomats destroyed its barracks and raiders took Nisibis with seven supported siege units. Assyria held Nineveh and Ecbatana for **2/7** after the response. [T319 branch point](ecbatana-ceasefire-renewal-t319.json) · [Renewed ceasefire](renew-ceasefire-and-hold.json) · [T321 garrison hold](fortified-ecbatana-reserve.json)

The two capitals still held on T323. Hittite and Egyptian attacks destroyed Nimit Ishtar, and Persia took Ekallate as the force approached Ur. Ekallate's fall destroyed part of that force, including its escort. The next comparison returns to the intact early settlement network to bring forward the siege research and give the frontier towns more defenders. [T323 plateau hold](defended-plateau-and-ur.json)

Returning to T187 brought Ranged Fire Tactics to T207, Fortifications to T221 and Battering Ram to T235. The Mitanni took Dibshiya on T205 after killing both defenders. A new Chariot III destroyed two attacking chariots on the next three turns. Reinforced Khorsabad, Arrapkha and the ten other towns held at T235. The new ram production starts 34 turns earlier than in the branch that captured Ecbatana. Nineveh still accounts for **1/7**. [T235 research and defense](early-barracks-and-staging.json)

The T235 siege branch founded Kirkuk and retained the home capital. Babylonian and Persian negotiations helped finance reinforcements. Seven rams reached the Ecbatana approach by T316, four of which died weakening its veteran Palace Guard. Two more defeated spearmen. Ashurbanipal finished the guard and one spear, and two chariots occupied Ecbatana. During the response Persia inserted a treaty cancellation prompt before its 50-gold demand. My three affirmative replies ran out before the ceasefire offer, and the renewed offensive killed both occupying chariots and destroyed rams on the southern approaches. Ecbatana's walls completed and the city still counted on T317. Ashurbanipal and two surviving rams entered it before the next response. The city completed another defender and held again on T318. Nineveh and Ecbatana accounted for **2/7** after two opposing rounds. [T318 replay](early-three-capital-columns.json)

I returned to the start of T316 and repeated the assault, construction and western orders. This time I accepted the emissary, the treaty cancellation, the 50-gold demand and the explicit ceasefire. At T317 the diplomacy report showed a Persian ceasefire. Both occupying chariots, Ashurbanipal and all eight rams on the southern approaches survived. Ecbatana finished its walls and grew to size five. Nineveh and Ecbatana still counted together for **2/7**. The preserved southern force can take the road toward Ur while a separate garrison holds Ecbatana. [T316 branch point](before-ecbatana-breach-t316.json) · [T317 matched replay](ecbatana-full-ceasefire.json)

In the continuation of the earlier line, veteran infantry and a ram reached (73,17) and revealed Hattusas at size five. Their support came from Aleppo. Hittite troops captured that town in the same response, removing the western detachment before it could assault Hattusas. Egypt also took Khorsabad. Nineveh and Ecbatana held at T324, with Ashurbanipal at full health inside Ecbatana. The matched ceasefire branch keeps an infantry garrison in Aleppo and trains a replacement before sending the western column. [T324 western supply loss](ecbatana-to-ur-and-hattusas.json)

In the matched ceasefire continuation, Ecbatana gained three additional bronze infantry and Ashurbanipal recovered to 30/30 HP. Egyptian and Persian ceasefires overlapped at T320, but the southern road was still constrained by units guarding the crossing. Three rams and a Chariot I stopped together at (122,60). A Hittite chariot destroyed all four in the sneak attack ending T321. Persia broke its ceasefire in the next response and destroyed two more rams and the southern Chariot III. Aleppo survived with its garrison at T325. Both western detachments fell in the open to Hittite chariots. Nineveh and Ecbatana held at **2/7** after the T325 response. The earlier comparison builds the western depot and southern routes before the late mounted attacks. [T325 protected capitals and failed columns](ecbatana-protected-columns.json)

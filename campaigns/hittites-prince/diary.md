# Hittites · Prince practice

**Can Kussara produce guards while the western towns supply farmers?**

Resume with `python3 tools/practice.py hittites-prince show opening`. For an independent opinion use `review opening` before reading the other branches.

Source [ae-hittites-32101](../../records/ae-hittites-32101/record.json), development seed 32101, seat 1, engine ebcf3c06, corrections 5389025430, rivals original-units-1. No evaluation seeds assigned.

turn 40 3120 B.C. difficulty 2 barbarians 1 gold 44 tax 4 lux 0 sci 6 cities 4 units 9

## Evidence and next decision

**Hittites.** I sent the initial farmer with the skirmishers west, then settled Goreme at 70,12 and Kussara at 73,19 on T29. The southern town produced four shields initially but had no surplus food. Use it for guards while the western pair supplies farmers. Scout a route east to Nineveh before funding a road. With that staging point, test Ecbatana and Ur, then Memphis. Measure the turns a healthy second wave needs to reach Nineveh.

By T60 verify a defender and completed production in each new town. Check food or a deliberate military role. By T100 measure losses and replacement time on the route to a first foreign capital. Revise if a second wave cannot arrive safely. The deadline goal is five of seven capitals at T352.

## Local file checksums

- AE-3500B.SCN `58126201ed6d9e41ce37e1b6ec741cd10275d756a560275f38e007158a1f2305`
- Rules.txt `e36c593e2bd7e0c4e831f70dbfec5aef9dce6a56db56290de997c91f3ade85c5`
- events.txt `9a33602e6cdbe8a67ff17d694de461b7570813c5731efa8a134033cfbae2ea44`

## Review and next attempts

Append the parent, prediction, order change, result after enemy moves and next decision. Keep failed branches.

### kussara-screen · planned from `opening`

Can Kussara produce a defender and reveal the eastern approach without pulling a western escort? At two shields per turn and 6/10, expect a skirmisher after two production turns if support stays steady. Scout southeast with one of its existing units while keeping a garrison. Check whether support or a new threat makes a route or continued guard production uneconomic.

At T40 skirmisher 29 took the road southeast from Kussara, costing 0.25 movement on each of the first two turns. The off-road hills cost its full turn. It reached plains at 77,23 on T44 and was fortified on T45. Kussara completed a skirmisher during T41–42 without gold and still had three guards at T45, but net output fell from 2 to 1 after the build and food stayed at zero. Hattusas, Ancyra and Goreme kept their guards. Four towns, ten units, 64 gold and no visible attacks or losses. Use Kussara for a bounded reserve while western towns grow, and recheck support before stacking more production there. Next measure how far the road actually extends and compare the hill route with a northern approach before building a road to Nineveh.

## Continued hand play from T45

Measure whether a scout can stay on productive or roaded terrain east of Kussara, then route a second unit on the discovered line. Hattusas already has a funded Farmer and should grow soon. Forecast a guarded settlement and safe east approach in 10–16 turns. Favor the route that preserves a Kussara reserve when compared with an approach north of the hills. Stop on contact to check terrain, relation and a return route before committing the Farmer.

[The eastward branch](kussara-east.json) added Kanesh T47, Alishar T51, Melitene T54, Karatepe T70, Senjirli T71 and Tarsus T76. All ten towns had a guard at T77. The scenario granted a chariot at T48. Its T52 attack on the Warrior at (83,15) lost despite an adviser estimate of 90.61%. Kanesh survived the Kaskan approach with its veteran at 8/10 HP on T57. Kussara had four supported units and zero net shields at T57. Changing skirmisher 116's home to Kanesh on T60 briefly restored one shield. At T77 Kussara again had four supported units and zero net food and shields. A fresh unit from that queue would cost 50 unless support moves. The eastern scout reached (112,34) by T65 and saw Nineveh's garrison. Accepted Assyrian peace added 500 that turn. Ordinary net income was +8 to +9 by T77. The scout remained alive on the way home, and the western escort reached the Tarsus Farmer before settling. This favors dispersed settlement and a reserve with productive home cities. The east has a reconnaissance route and peace. A second force has yet to measure the approach in wartime.

### Eastern contact and the northern raid

From T77, the scout reached the approaches to Nineveh at (111,35). The western and eastern settlements brought the total to 14 at T102. One northern outpost fell immediately when its planned escort was no longer present. The site was later resettled as Hamath with a guard. A separate raiding round destroyed Karatepe. [T102 development](nineveh-development.json)

Homs and Til Barsib brought the count to 16 at T109. The Kaskan attack destroyed Hamath and Til Barsib by T110 despite their single guards. Neither counted toward the capital goal. Schools financed from the treasury lifted research to 22 science per turn at T109 and Organized Warfare was in hand. Horse Training was underway. The saved position has 14 towns and 449 gold. Hattusas still has its original Palace Guard and walls. An immediate priority is to concentrate the mobile reserve behind defended towns, then use the eastward route once the northern line stabilizes. [T110 raid checkpoint](hatti-industry.json)

### Paying to preserve the northern screen

At T115 the original defense had lost five towns since the raid began. Kanesh then fell at T116 while its walls stood empty. A separate T114 branch left Kanesh unwalled, bought a skirmisher at Hattusas and refused the higher ransom. Both Melitene and Kanesh fell in that round. [T115 original line](kaskan-containment.json) · [T116 continued losses](hatti-core.json) · [T115 without Kanesh walls](unwalled-kanesh.json)

The matched replay used the exact T114 wall purchase and unit moves, then paid 77 gold. Melitene survived and its attacker disappeared from sight. The surviving chariot moved into Kanesh on T115 and became veteran while defending it. Both towns were still held at T132, with 12 towns and 35 units overall. Code of Laws completed at T132 and Monarchy entered the queue. [T114 fork](melitene-t114.json) · [T115 paid ransom](melitene-pay-77.json) · [T132 recovered line](kaskan-ransom-line.json)

### Monarchy and the second western invasion

Monarchy took effect at T144. The long quiet stretch allowed Harran, Catal Huyuk and Nesa to bring the count back to 15 at T194. I left the western defense too dependent on skirmishers. In the first Luwian response I let the ransom default to refusal, and the western line collapsed over four rounds. I also used the new Chariot III against a strong Desert Raider at low odds and lost it before Ancyra fell. Hattusas was still held at T198, with seven towns and 508 gold in this line. [T198 losing line](hatti-monarchy.json) · [Matched T194 fork](luwian-t194.json)
### Paying the Luwian ransom

At T194, I paid the 380-gold Melitene ransom from the matched board. At T195 the paying line had 15 towns, 60 units and 381 gold. The refusal line had 13 towns, 51 units and 737 gold. At T198 the paying line still held 15 towns with 63 units and 28 science per turn. The refusal line held seven with 38 units and nine science per turn. Bronze Weapons completed at T202 and The Wheel at T225. The advance party located Nineveh's walled river approach. Two exposed stacks of skirmishers fell during the T227–228 Sea Peoples attack near Kadesh, so I withdrew the local patrols and kept bronze infantry in the pass. [T228 paying line](luwian-ransom.json)

### Kadesh and the approach to Nineveh

Ramesses II attacked the Kadesh pass repeatedly. On T261 a veteran Chariot II dealt damage before dying and a veteran Bronze Infantry finished Ramesses II, surviving at three HP and earning 500 gold. Kadesh held on T262 and completed its barracks. By T271 the advance party had found the route south of Nineveh, and the ladders were beginning the march from Kadesh. [T271 checkpoint](nineveh-route.json)

Assyria broke peace on T280 and killed the envoy. At T284 Ashurbanipal killed Mursilis and three Chariot IIIs on one exposed tile. A Battering Ram destroyed another stack the following round. The Scythians also razed unwalled Catal Huyuk, while Kadesh and Hattusas held. The next branch buys walls at Catal Huyuk before the raid and splits the assault units among separate tiles until the siege train arrives. [T285 failed concentration](nineveh-concentrated-assault.json)

In the split deployment, Catal Huyuk survived through T284 and fell on T285 after losing its garrison. The isolated Mursilis also fell on T285. The branch preserved the town for one more opposing round, and it also faced a Minoan declaration and the loss of Nesa. The changes affected both diplomacy and the timing of the sieges. [T285 split line](split-nineveh-reserves.json)
### Rams and the Kadesh reserve

The early siege branch started at T228. Walls went up at Kadesh, Homs and Catal Huyuk. Leaving Mursilis exposed during the T231 response cost the hero and then a regular chariot. Ramesses broke through at Kadesh by T250. Selling Melitene's Artisan Quarter provided the cash to keep six tenths on science, and the branch reached Battering Ram at T270 with Hattusas and twelve towns. [T270 replay](early-ram-siege.json)

The later branch retained the Kadesh victory over Ramesses, paid for walls at Catal Huyuk and Nesa, and pulled Mursilis away from Nineveh. The first Scythian Horde took six defenders from Kadesh over two rounds and occupied it at T285. Mursilis and his escort shared the newly captured Amarna when Ashurbanipal attacked at T288. Both died. The second Horde weakened to 4 HP outside Catal Huyuk, but its final walled garrison was gone and I did not pay the 75-gold ransom. Catal Huyuk fell at T293. Hattusas held. An earlier replay from T262 can test keeping Mursilis near the approaches to Kadesh and spreading reserves before the Scythians arrive. [T293 replay](shield-and-counterattack.json)

### Keeping a local reserve at Kadesh

From the T262 local-reserve checkpoint, Mursilis and mobile reserves remained near Kadesh. Sending Mursilis into Catal Huyuk put him in reach of a Scythian Horde, which killed him in the round ending T283. Catal Huyuk fell on T289. Kadesh held through T290 and fell on T291 after the last defender died to an Egyptian ladder. The reserve extended the hold at Kadesh by six turns against the T285 loss in the earlier line. Hattusas remained Hittite among seven towns at T304. [T304 replay](kadesh-home-guard.json)

### The support city behind the first ram

The earlier branch learned Battering Ram on T263. A veteran from Kadesh reached (100,18) with two bronze infantry reserves nearby. Egyptian troops took Kadesh on T276, and the engine reported its ram lost with the city even though it was away on campaign. A second ram had already died with a weaker escort west of Kadesh. Ending production support in a front-line city can destroy a force already in transit. [T280 replay](earlier-hatti-siege.json)

## Prince four-capital continuation

I bought Kadesh's walls immediately from the T228 checkpoint. Ramesses broke through six defenders and captured the city by T239. Two groups positioned outside the city then fell in separate counterattacks. I also let the research priority expire after Fortifications, so Civil Service came before Battering Ram. At T270 Hattusas remained Hittite and the ram research was underway. The next branch returns to T194 with Mursilis near the main defenses and renews the priority at each discovery. [T270 early-wall attempt](prince-eastern-muster.json)

From T194 the Wheel and Fortifications led directly to Battering Ram on T237. Kadesh held and assembled veteran rams. Ramesses destroyed towns on the westward path after taking Tarsus. Mursilis died in a defensive duel at (70,10) in the round ending T259. Ramesses survived at 5 HP and recovered while the weaker follow-up attacks failed to kill him. Two veteran rams and their infantry escort later fell together to an Assyrian ram near (103,35). One remaining ram defeated that attacker but died in a later sortie. T275 held seven towns and Hattusas was the only scoring capital. I extracted T237 to test walls at Tarsus before its loss and a nearer reserve. [T275 replay](eastern-siege-before-ramesses.json) · [T237 branch point](first-ram-t237.json)

### Kanesh defended against Ramesses and lost to a later assault

Mursilis fell in the response ending T239. The walled Kanesh garrison killed Ramesses in the response ending T243 and received 500 gold. The eastern muster reached six or more rams, but Kanesh later fell in the response ending T275 and ten supported units disappeared, including five rams and bronze escorts. Hattusas held among thirteen towns at T277. The T271 prefix lets the next attempt reinforce Kanesh from Ancyra and Kadesh before the later assault. [T277 comparison](fortified-west-muster.json) · [T271 branch point](before-kanesh-breakthrough.json)

Reinforcing Kanesh with bronze infantry from Ancyra and Kadesh held it through T284 and preserved the siege units it supported. At Nineveh, Assyria declared war while the field army was still assembling and attacked before the Hittite assault. Ashurbanipal destroyed two rams together on T284. A second comparison from T271 began the eastern deployment sooner. Assyria declared war in the response ending T276 and immediately destroyed five rams across two tiles. Another died the following round. Kanesh and all fourteen towns held through T277 on that line. I returned to T132 to bring the Wheel and the ram prerequisites forward. [T284 reserve test](guard-kanesh-and-breach-nineveh.json) · [T277 earlier muster](nineveh-before-assyrian-mobilization.json)
### Nineveh held after the first early ram assault

Returning to T132 brought the Wheel to T152 and Battering Ram to T230, ahead of Bronze Age. I converted excess ladders to city production and used two barbarian engagements to help finance the first rams. Minoan chariots took Tarsus and Ramesses destroyed Kussara. The fortifications at Hattusas defeated Ramesses in the response ending T261, earning 500 gold. The western force retook Tarsus on T268, and the city survived the capture and opposing round.

Five regular rams died weakening Nineveh's Palace Guard from 20 to 3 HP on T272. Four ladders died wounding the spears, and the fifth ladder defeated one. Mursilis killed another spear and the Guard, surviving at 2/20 HP. A Chariot III killed the last spear and occupied the city. A second chariot joined it inside the intact walls and a swordsman completed during the response. Hattusas and Nineveh held together at **2/7** on T273 with 79 turns remaining. The next stage keeps a separate Nineveh garrison while raising escorted groups for Ecbatana and Ur. [T273 replay](early-ram-economy.json)

I put Mursilis behind Nineveh's walls before a wounded Ashurbanipal attacked. He repelled and killed Ashurbanipal in the response ending T285, surviving at 2/20 HP and earning 500 gold. The round also brought ransom demands for Catal Huyuk and Kadesh. Both were declined and the Scythians took the towns. Hattusas and Nineveh still held for **2/7** on T292. The exact T284 position allows the ransom decisions to be tested against the same attack. [T284 branch point](before-double-ransom-t284.json) · [T292 replay](nineveh-eastern-reserves.json)

Paying 270 gold for Catal Huyuk and 135 for Kadesh preserved both through T285. Their original garrisons had died. Egypt took empty Kadesh during the next response before its replacement could enter the city. Two swordsmen and a skirmisher reached Catal Huyuk, which held through T290. Mursilis recovered to full strength behind the walls and Nineveh finished barracks. Hattusas and Nineveh remained **2/7**. [T290 ransom comparison](pay-double-ransom-and-hold.json)

Mursilis and veteran rams thinned the Arbela garrison across several attacks. Assyrian chariots killed rams that had ended their turns forward of Nineveh. Mursilis cleared Arbela and occupied it on T317. The city's walls were lost on capture. Two chariots attacked the lone defender during the response and killed him. The next round took the empty city before replacement walls could complete. Hattusas and Nineveh still held for **2/7** on T319. The next comparison returns to T273, with two chariots and fresh siege units available to form a separate escort. [T319 Arbela loss](eastern-siege-from-nineveh.json)

At T280 I moved Mursilis out to scout Arbela while a veteran chariot and a ram followed. Assyrian zones of control barred the retreat into Nineveh. The opposing response killed all three units and retook Nineveh. Egypt also took Kadesh. At T282 Hattusas was the only scoring capital. The exact T280 checkpoint preserves the intact reserve before the sortie. [T282 sortie loss](early-eastern-capital-columns.json) · [T280 branch point](before-nineveh-zoc-t280.json)

Holding Mursilis inside Nineveh from T280 kept the city and both mounted veterans through the Assyrian assault. Mursilis defeated Ashurbanipal in the response ending T284 and received 500 gold. Kadesh fell in the first response. I spent most of the reward on two Artisan Quarters while Kanesh's garrison was shrinking. The Scythians took Kanesh on T287 and the Minoans took Ancyra on T310. Nineveh and Hattusas still held for **2/7** on T310. The exact T284 prefix permits the reward to go toward garrisons and veteran rams. [T310 defense and losses](guarded-nineveh-and-kadesh.json) · [T284 spending branch point](before-western-spending-t284.json)

In the continuation from the verified T310 board, Mursilis defeated four adjacent units from inside Nineveh. The Minoans took empty Alishar in the same response, removing him through city support. I replayed the same attacks, purchases and fortifications with one added order to move his home city to Nineveh before combat. Alishar still fell. Mursilis survived at 17/20 HP and Nineveh produced its third ram in the garrison. Hattusas and Nineveh both held after the response for **2/7**. [T311 loss](eastern-shield-and-western-advance.json) · [T311 matched rehoming](rehome-mursilis-at-nineveh.json)

At T311 I sent the three eastern rams to separate approach tiles, with a veteran chariot accompanying one ram. Three Assyrian attacks eliminated all three groups during the next response. The two rams that moved alone fell separately, and the escorted group fell together. Mursilis stayed inside walled Nineveh at 16/20 HP. Hattusas and Nineveh still held for **2/7** at T312. [T312 dispersed sortie](eastern-road-with-rehomed-hero.json)

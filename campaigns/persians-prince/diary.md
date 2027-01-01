# Persians · Prince practice

**At what population does Rhagae actually complete the funded farmer?**

Resume with `python3 tools/practice.py persians-prince show opening`. For an independent opinion use `review opening` before reading the other branches.

Source [ae-persians-32105](../../records/ae-persians-32105/record.json), development seed 32105, seat 5, engine ebcf3c06, corrections 6194331862, rivals original-units-1. No evaluation seeds assigned.

turn 40 3120 B.C. difficulty 2 barbarians 1 gold 93 tax 4 lux 0 sci 6 cities 4 units 6

## Evidence and next decision

**Persians.** Two initial farmers allowed three towns by T4. Behistun began empty, so I paid for a guard and switched its production. Nush-i Jan at 143,43 followed on T29. Rhagae had 108/40 shields for Farmers at T40 but only one citizen. Check growth and production eligibility before spending any more there. Scout both mountain crossings and stage at the one where a guard and farmer actually arrive together. Try Nineveh and Ur before committing to distant Hattusas and Memphis.

By T60 verify a defender and completed production in each new town. Check food or a deliberate military role. By T100 measure losses and replacement time on the route to a first foreign capital. Revise if a second wave cannot arrive safely. The deadline goal is five of seven capitals at T352.

## Local file checksums

- AE-3500B.SCN `58126201ed6d9e41ce37e1b6ec741cd10275d756a560275f38e007158a1f2305`
- Rules.txt `e36c593e2bd7e0c4e831f70dbfec5aef9dce6a56db56290de997c91f3ade85c5`
- events.txt `f0e5937392688d5d9e6c2b0be38a0e3975280eff47e2b95a3d94bdb9b086b0c1`

## Review and next attempts

Append the parent, prediction, order change, result after enemy moves and next decision. Keep failed branches.

### rhagae-grow · planned from `opening`

When will the fully funded Farmers in Rhagae complete on the current food assignment? Hold production and measure Rhagae's food. The engine requires size two. If the box is almost full, expect growth followed by Farmer completion with no new spending. Reconsider using the shields for immediate defense if growth is too slow or the nearby Warriors move.

Rhagae had 108/40 shields and 36 food at T40. The food box rose to 40 and shields to 120 at T44 while it was still size one. Ending T44 grew Rhagae and completed Farmers 130 immediately at T45, consuming the extra citizen. The town returned to size one, showed zero net food and an empty production box. No gold was spent, a veteran remained fortified in Rhagae and the nearby Warriors held at 141,41. Four cities, seven units and 103 gold at T45. Research news at T45 was a scenario event. The stock engine's settler production deducts a citizen, so a funded bar does not imply immediate eligibility. Assign a source of positive food before scheduling a second Farmer. Establish separate guard production, then use an escorted settlement to test a mountain crossing without exposing Ecbatana. Route timing toward Nineveh and Ur remains open.

## Continued hand play from T45

Send the horse west around the fixed Warriors, then use a guarded Farmer only after the actual route is visible. Forecast a guarded westward staging town in 8–14 turns if the hills have a continuous lane. Protect Rhagae with its veteran, and watch whether the original Farmer leaves Rhagae growing again. A refusal at a closed hill or a hostile contact is a reason to compare an open southbound pass.

### Settlements, support and eastern cavalry

Susa was founded at T48, Godin at T50 and Hasanlu at T55. Hasanlu received its guard at T56. It had zero net food and could train military units. Godin supported expansion more directly with growth and reserve production. A western horse probe found a zone of control at the mountain Warriors and a water barrier at (128,34). It returned alive by T67. The southern pass probe also returned alive, but the mountain at (137,45) cost three movement points and the storm blocked the exit nearer Nush-i Jan. A spear escorted the T70 Nush-i Jan Farmer and fortified at (137,43). That party founded Ziwiye T74 and kept it through T76.

I started a revolution on T51 after misreading discovery 41 as Monarchy. It was Leather Armor. Despotism was the only available choice at the next selection and the one round brought no tax revenue. Check named tech and the government choice before committing to a revolution. Rhagae was size one at T64 with a long growth wait and 57/40 stored shields. Switching to Spearmen completed the escort at T65, rather than leaving military production idle while waiting for population. [Western pass](western-pass.json)

On T73 a Light Cavalry unit was visible at (150,46). Leaving Behistun with one skirmisher while strengthening Ecbatana cost the town the next turn. From [T73](behistun-t73.json), I fortified that skirmisher and brought two reserves from Godin via (149,43). The town still fell at T74 and both reserves were lost. The basic skirmisher screen was inadequate under this attack resolution. The extra reserves did not cost gold directly, but two were lost and had to be replaced. Hasanlu subsequently kept its spears and Godin rebuilt a reserve. I saw the mounted attacker and its subsequent attacks. The visible record does not conclusively trace the cavalry to an ordinary or scripted spawn. The stronger T76 branch held seven towns, 15 units and 140 gold. It preserved the spare forces and the newly guarded western town. [Behistun relief](behistun-relief.json)

### Plateau recovery and a second route

A defended settlement restored the Behistun site under the name Pasargadae. Two further settlements brought the total to 10 at T102. The northern horse got past two early barriers, then died trying to enter an unchecked tile at (117,27). The southern Susa route still had a Warrior near (135,45). [T102 development](plateau-development.json)

Writing was selected at T103 after Copper Age, with Code of Laws and Monarchy the next economic targets. The treasury grew slowly, about 2 gold per ordinary round, and the ten towns produced 7 science per turn at T112. Nush-i Jan had enough shields for Farmers but was still size one at T109. Extra purchase spending could not accelerate that population gate. The event expedition has a Bronze Infantry unit and a small transport near the gulf. The proposed bounty is a hypothesis pending an observed landing and payoff. [T113 plateau and gulf checkpoint](persian-industry.json)

### Peace payment, a broken treaty and the walled capital

A westbound spear made Babylonian contact. The T119 peace exchange provided a one-off 400 gold, which paid for protected growth and walls at Ecbatana. Hamadan was founded at (147,47) then destroyed during the T130 Babylonian surprise attack. The capital's veteran Palace Guard survived the follow-up chariot attack at 16/20 HP behind its walls. A sword razed Godin before dying in a failed attack on newly walled Pasargadae. Babylonian peace was restored after the fighting. Separately, Ctesiphon starved on its first opposing round. The site needs a better food check before an escort and Farmer are committed again.

The gulf transport landed its Bronze Infantry at (146,64). It walked the southern shore and survived a Babylonian attack but had reached neither the treasure nor the intended overseas fortress by T150. The west route remains the better-known land approach. At T150, nine towns still produced 7 science per turn and Monarchy stood at 78/150. [T150 gulf and western route](gulf-and-pass.json)

### Monarchy and the eastern cavalry raid

Monarchy took effect at T164. Renewed eastern raids destroyed Hasanlu at T182. The walled Pasargadae and capital stayed Persian. The westward horse reached Nineveh's approaches, leading to a one-off 450-gold Assyrian peace payment. I sold the Ziwiye Artisan Quarter when its upkeep was weighing on cash. A temporary luxury adjustment failed to resolve Pasargadae's food shortage, which was relieved when the town shrank to one citizen. At T237 Persia held eight towns, and Bronze Weapons stood at 121/252 with 11 science per turn. [T237 western contact and research](persian-monarchy.json)
### Ur reconnaissance and the Scythian offensive

Bronze Weapons finished at T249. Ergili and Persepolis brought the plateau to ten towns. The coastal transport helped the envoy and infantry reach the approach at (143,75) by Ur. Ur had walls and four visible spears. Incitement was unavailable because the envoy was too close to the Babylonian Palace. I investigated the city while honoring the peace treaty. In the north, the first Scythian attack razed unwalled Persepolis. Nush-i Jan, Susa and Bactra fell by T294. Four veterans were already on the western march and Bactra's 50-gold ransom went unpaid. Ecbatana remained walled and held. [T284 production and landing](plateau-bronze.json) · [T294 reconnaissance and losses](ur-coast-probe.json)

### Earlier diplomacy and walls before Sargon

Starting from the T102 checkpoint, I sent the westbound spear through Babylonian and Assyrian territory. Babylon paid 500 gold at T123 and Assyria paid 400 during the round leading to T126. Ecbatana, Godin, Pasargadae, Bactra and Ziwiye finished walls before the attack described in the T130 notice. Sargon's chariots killed one Pasargadae spear and lost three attacks on T131. All ten towns remained held at T132. The treasury was 32 gold, and 50% science gave only three science per turn. [T132 checkpoint](early-plateau-economy.json)

A second Babylonian peace negotiation paid 350 gold at T142. I spent part of it on schools at Ecbatana and Godin and walls at Rhagae. Monarchy took effect at T160, four turns earlier than the previous branch. Hamadan, Ctesiphon and Ergili gave Persia 13 towns at T161. Road work and tile reassignment improved some local yields. The treasury was 27 gold, and 50% science generated five science per turn. [T161 checkpoint](fortified-plateau.json)
### Earlier weapons and the Scythian raids

The T161 branch reached Bronze Weapons at T228, twenty-one turns earlier than the first plateau line. The capital and twelve other towns still held at T280. A peace payment from Egypt supplied 800 gold at T269. Walls at Ergili and Hamadan and a barracks at Nush-i Jan absorbed 402 gold on T276. Hasanlu was still exposed and fell at T278. Several barracks towns had amassed infantry while the horse technologies were still under research.

Scythians arrived at T290. One destroyed Ctesiphon, while another exhausted the defenders at walled Dariush Kabir. I let the 50-gold ransom pass at T294, and the town fell in that response. Susa and Nush-i Jan also fell. With the loss of those towns and their schools, science fell to three per round at five tenths funding. Persia still held Ecbatana and eight other towns at T299. A comparison from T270 can spend the same peace payment ahead of the attack on Ctesiphon, Susa and other exposed settlements and leave a ransom reserve. [T299 replay](plateau-mobilization.json)

### Keeping the western towns through the Scythian attack

I bought Ctesiphon's walls earlier and held it two turns longer, until the T294 response. Cyrus later defeated the remaining Scythian attacker at its site. The city no longer stood to be retaken. Ecbatana stayed Persian, and the branch held 13 towns at T328, including Susa, Nush-i Jan and Bactra. The stronger defense kept those bases available but left the army without a second scoring capital. [T328 replay](keep-the-plateau.json)

### Schools and the price of a slower research choice

The T132 branch used 146 gold to buy schools at Ecbatana and Godin. It added Ctesiphon, raised parts of the road network, and reached 12 towns by T218. At T234, with 24 gold and nine science per round at half funding, Bronze Age still had 83 beakers remaining. A mounted sortie had earned 50 gold once, then the same chariot died attacking another Warrior. The earlier plateau branch already had Bronze Weapons at T228. The investment improved individual towns but gave this branch less time to field siege weapons. [T234 replay](trade-and-muster.json)

## Prince four-capital continuation

In the T161 restart, a veteran skirmisher defeated a warrior and earned 50 gold. I put 56 gold into finishing Ecbatana's Barter System. The plateau held all 13 towns through T230, but recurring upkeep exceeded tax receipts by three gold at half funding, the treasury stood at two gold and Ranged Fire Tactics remained in progress. I returned to T102 to test earlier contact payments and road commerce while advancing toward Monarchy and the siege technologies. [T230 plateau trial](prince-western-siege.json)

The T102 follow-up reached Monarchy by T168 and completed Use of Tin at T197. Raising science to six tenths produced ten beakers per turn at T194 and consumed five gold per round. I raised taxes as the treasury approached zero. A worker reassignment put Ecbatana in food deficit and it starved down to size one the next round. At T209 the state showed Bronze Age at 52/198 and Use of Tin absent from the known advances. The ten towns could cover most upkeep at half funding but produced four science per round. The westward scout still had only Babylonian contact. A separate T270 branch will use the larger treasury and existing bronze army to test whether ladder production and defense can overlap. [T209 replay](early-plateau-supply.json)

### Arbela held and the original Nineveh site inspected

The funded siege line lost Ctesiphon, Dariush Kabir, Ergili and Hamadan in the Scythian offensive. Cyrus killed a Horde at Hamadan on T300 and later cleared Arbela's two visible spears. A ladder entered on T317 and held through T318 in the city with walls and barracks. Cyrus died attacking the Palace Guard at the original Nineveh coordinates despite a favorable visible-duel estimate. [T324 assault](cash-funded-capital-sieges.json) · [T318 branch point](arbela-t318.json)

The next branch preserved Cyrus, accepted a ceasefire and retained Arbela. The T327 view showed a guard at (113,35) before it showed a city. A later branch demonstrated that city visibility can lag unit visibility after moving a scout. The T327 view alone leaves Nineveh's status unresolved. Ecbatana remained Persia's only scoring capital. The new economy branch returns to T161 to build roads and prioritize the Wheel and ram prerequisites before committing to bronze research. [T327 comparison](staged-nineveh-attack.json)

### Economy and horse prerequisites from the plateau

At T166 a veteran skirmisher defeated a Warrior and earned 50 gold. The province completed walls in Ergili, Hamadan and Ctesiphon, and schools in Rhagae and Bactra. An eastern Worker was killed by a mounted raider, and an isolated southern bronze infantry unit died attacking a Warrior on T182. All thirteen towns held through T203. With 69 gold and eleven beakers per turn at half funding, Horse Training was at 87/198. The Wheel and the siege advances were still ahead. The next branch starts at T40, develops Rhagae before committing to a second settler and tests advancing Writing and the government path earlier. [T203 plateau comparison](plateau-early-wheel.json)

In the T40 branch I used Rhagae's stored production for walls while its population grew. Writing finished at T64. Five schools were operating by T119. The westward horse passed the Warrior at (129,37) by traveling two tiles south and then west. Contacts yielded 100 gold from Assyria at T114 and another 100 from Babylon in the round ending T121. Copper Age finished and Monarchy entered research on T129. Babylon's assault then destroyed unwalled Susa and took walled Godin while it had no defenders. Persia held five towns and Ecbatana at T134. Those losses made the already defended ten-town T132 branch a better basis for testing early siege research. [T134 comparison](early-school-and-wheel.json)

### More towns and the limits of low-commerce improvements

I reopened the defended T132 plateau and kept thirteen towns from T170 through T249, including Hamadan at (135,41), Ctesiphon at (133,39) and Ergili at (142,38). Monarchy took effect at T168. Four early Barter Systems in towns with little trade added upkeep without improving the research rate. Selling those buildings at T199 raised 320 gold and reduced upkeep by four per round. I retained the better-producing towns and tested Schools of Scribes against their observed science output. Selling two schools in towns producing zero science subsequently prolonged the research budget.

Horse Training finished at T205 and The Wheel at T234. A Warrior defeated one Horsemen scout in the hills. The Hittites killed another after their peace offer was declined in the response ending T244. The southern bronze scout survived and reached (116,70) on T249. Persia still held Ecbatana for **1/7** and was researching Ranged Fire Tactics. The next test uses the southern scout and separate mounted routes to look for a diplomatic source of siege funding. [T249 replay](protected-commerce-to-early-siege.json)

The southern scout reached Egyptian territory and secured 600 gold on T285. Earlier negotiations in the west had brought in 200 gold from the Hittites. The treasury covered City Walls in exposed towns. Scythian attacks razed walled Ergili and Bactra after their ransom offers were declined and took Hamadan. Cyrus reached the walls of Ziwiye and survived an attack through T296. Persia still held Ecbatana for **1/7**. The T290 prefix preserves the 525-gold balance before Ergili's first demand. [T290 branch point](before-ergili-ransom-t290.json) · [T296 reconnaissance and losses](western-trade-contact.json)

One affirmative answer accepted both ransom demands for Ergili in the T290 response, costing 384 gold. Three chariots subsequently garrisoned Ergili and two went to Bactra. No Bactra demand followed on T292 in this comparison. I sold two Barter Systems to pay for Hamadan's City Walls. All thirteen towns held through T294, when Cyrus arrived. Ecbatana remained **1/7**. [T294 ransom and garrison comparison](pay-scythian-ransoms.json)

The thirteen towns still held at T316. Cyrus defeated two Warriors in the western passes, earning 100 gold and two labor units. Fortifications completed on T308. A mounted scout stopped beside the Nineveh coordinates on T316 and held through T317. The foreign-city report then revealed the original Nineveh at size four, with walls, its Palace Guard and one spearman. The previous turn had displayed only the units. Ecbatana was still Persia's only scoring capital. [T316 western deployment](fortified-western-deployment.json) · [T317 Nineveh reconnaissance](verify-original-nineveh.json)

Three regular rams reached the confirmed original Nineveh by T350 after traversing the corridor east of Arbela. The three siege attacks failed and the veteran Palace Guard was still at 20 HP. Two follow-up chariot attacks brought it to 19 HP. Cyrus withdrew alive. Persia held the original Ecbatana and all thirteen of its towns at the T352 deadline, scoring **1/7**. The next comparison aims to field veteran rams earlier and assemble them before opening war. [T352 replay](siege-of-confirmed-nineveh.json)

The T132 growth comparison reached fourteen surviving towns at T283. Two additional settlement attempts failed because the new size-one towns immediately ran out of food. Smaller support forces and the sale of one inactive school and one set of walls paid for more turns at six tenths science. Fortifications remained at 120/276 on T283, with Ecbatana still the only scoring capital. I opened the next comparison at T161 with thirteen towns already available for road and production work. [T283 growth and research](early-growth-and-siege.json)

The T161 line finished the Wheel at T231, Ranged Fire Tactics at T268 and Fortifications at T285. Selling completed Artisan Quarters at Susa and Ergili and selling low-output schools funded longer stretches at six tenths science. The trial at seven tenths science also displayed 17 science per round. Pasargadae shrank as its food supply deteriorated. At T291 Battering Ram was at 101/288. The Scythians killed the sole spearman in walled Bactra and razed the town after the 99-gold ransom was declined. Its production reserve was lost. Ecbatana held at **1/7**, and Ctesiphon still had a garrison. [T291 siege research and Bactra loss](early-veteran-siege-economy.json)

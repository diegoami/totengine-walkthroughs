# Egypt on Prince · wartime government, city growth and research

I replayed the five-year Egyptian position on Prince with Roving Bands, seed 32104, and the same ToTEngine build `7a85c9db`. I tested the government change at T206 and growth management from T242 through T291. The growth replay went **49 turns with zero disorder reports and zero support disbands**. The original run reported disorder on 45 turns in Tanis and six in Sais over the same interval. One Amarna starvation event remains in the replay. [Original campaign](cover-libyan-front.json) · [Growth and research replay](manage-nile-growth.json)

## When to switch governments

At T206 Egypt had just founded Amarna and was at war with the Minoans. Despotism gave each city a free support allowance equal to its population. This scenario gives Monarchy three free supported units per city. Memphis and Damietta were size four and Tanis was size five. Under Monarchy they paid for one, one and two additional units respectively. All three showed a one-shield deficit at T208. The next round removed three Skirmishers, including the veteran on Crete whose home was Damietta. [T206 board](before-egyptian-revolution.json) · [T208 board with deficits](monarchy-before-support.json)

| Matched board at T209 | Units | Gold | Wheel progress | Current beakers per turn |
| --- | ---: | ---: | ---: | ---: |
| Stayed in Despotism | 34 | 259 | 62/340 | 20 |
| Original Monarchy switch | 31 | 252 | 24/340 | 22 |
| Monarchy with homes reassigned before revolt | 34 | 252 | 24/340 | 22 |

I reassigned both Amarna defenders to Amarna, the Skirmisher in Bubastis to Bubastis and the Skirmisher in Abydos to Abydos. The last transfer left Abydos one shield short under Despotism. Sending one of its Farmers to Heliopolis and changing its home resolved that deficit before I started the revolution. After explicitly selecting Monarchy, the first check found Memphis and Tanis at zero net shields and Damietta at +1. All 34 units survived the transition. A second retry from T208 separately confirmed that the check can catch the old deficits and that transfers can still prevent the next turn's disbands. [Stay in Despotism](keep-despotism-for-landing.json) · [Plan the Monarchy transition](plan-monarchy-before-revolt.json) · [Repair the T208 deficits](prepared-monarchy.json)

The immediate switch gave up 38 beakers in progress on the Wheel over this window. It raised current output by two at the same rates and allowed a higher science setting. Keeping Despotism made sense if the landing force needed to stay intact and the player had yet to rearrange its support. The longer-term choice depends on what the extra science buys and whether each port can keep a shield reserve. Before starting a revolution, review anarchy, the new free-unit allowance, military policing or away-unit unhappiness, rate ceilings and each expedition's home cities. Republic can impose unhappiness on cities supporting units away from home. That effect matters more during a long war with overseas armies. The Egyptian comparison only tested Despotism and Monarchy. [Support rules](https://github.com/diegoami/totengine/blob/ebcf3c06/crates/engine/src/yields.rs) · [Mood rules](https://github.com/diegoami/totengine/blob/ebcf3c06/crates/engine/src/happiness.rs)

## Preventing disorder before growth

A city falls into disorder when it has more unhappy than happy citizens. The original T244 board showed Tanis at size five, 120/120 food, zero happy and zero unhappy. On the next processing turn it grew to six and had one unhappy citizen and no happy citizens. Growth was the immediate trigger. The government was already Monarchy and the luxury rate stayed at zero. Temples, luxury spending, entertainers and qualifying garrisons change the result. Losing a garrison or mood improvement can create the same imbalance without growth. [Tanis before growth](tanis-food-box-full.json) · [Original campaign](cover-libyan-front.json)

| City and decision | Before the change | Matched result and cost |
| --- | --- | --- |
| Tanis, prepare a temple at T242 | 114/120 food, +3 food per turn, no happiness margin | Paid 74 gold. Temple finished at T243. Tanis grew at T245 with zero unhappy citizens and stayed orderly through T291. |
| Tanis, entertainer when the box was already full at T244 | The growth check held the turn at 120/120 food. Reassigning the worker on tile 6 produced one happy citizen and also created a one-shield support deficit. | The support check then held the turn. Rehoming the Skirmisher in Bubastis let Tanis grow at T245 with one happy and one unhappy citizen, +1 net shield and no disband. No gold spent. The entertainer used a worker who supplied two food and one shield at T244. |
| Sais, use an entertainer to postpone growth at T251 | 96/100 food and +2 food per turn | Reassigning the worker on tile 19 left food at 96 with zero surplus and cost one shield per turn. Sais stayed size four at T254, when the original city grew and rioted. Its temple finished at T258 using existing shields. Restoring the worker brought it to size five at T261 without disorder. |
| Memphis, prepare a temple at T270 | 116/120 food and +2 food per turn | Paid 160 gold. Temple completed at T271 and Memphis grew at T273 without disorder. The replay later ran a four-gold deficit per turn, so repeat rushes carried a real budget cost. |

Start planning when the city can fill its food box in the next two processing turns. A completed settler can reduce population and use a surplus to expand. Time its completion before growth if the aim is to delay the new citizen. If the box is already full, reducing food output alone may be too late because the engine checks the starting food stock before collecting food or completing the build. Use a last-minute entertainer or another happiness measure and check the new shield balance before ending the turn. The management replay also lost one population in Amarna to starvation at T259. That is a separate failure exposed by the growth trial. The prompt now also displays food deficits and food debt. [Growth processing](https://github.com/diegoami/totengine/blob/ebcf3c06/crates/engine/src/growth.rs) · [Entertainer fallback](entertainer-before-riot.json) · [Full growth replay](manage-nile-growth.json)

## Research decisions and turn checks

The checked practice prompt held an unplanned discovery at T256 until I selected Ranged Fire Tactics. I then set the standing priorities to Masonry, Fortifications and Battering Ram. The plan survived intervening diplomacy questions and picked Masonry at T274 and Fortifications at T291. The original replay selected the same advances at T276 and T296 with separate instructions. This branch changed city management and production as well, so those date gains cannot be isolated to one decision. [Research and city log](manage-nile-growth.json)

Checked practice warns two food collections before the box can fill and stops at a full box when there is no visible happiness margin. It also stops on existing disorder or a support deficit. I checked the actual city after growth before spending the next turn. Government choices and research choices outside the standing plan require explicit answers. The tool records the decisions with the hand orders. [Prompt commands](../README.md)

## Questions for a reviewer

- At T206, choose the government and earliest safe switch turn for a Cretan campaign. Give the home-city moves, anarchy cost, expected science rate and a shield buffer for each of the three threatened cities. Explain what would justify a different choice once Republic becomes available.
- At T242, choose the least expensive no-disorder policy for Tanis and Sais. Compare a temple, temporary entertainers, existing garrisons and the empire luxury rate. Give exact changes, the supported-unit cost and the observations expected after growth. Keep Amarna fed while its garrison stays in place.
- At T291, give a budget that keeps the cities orderly and brings Battering Ram online. The board has 120 gold, a four-gold recurring deficit and 29 beakers per turn. Name the production or home assignments you would change, and the checkpoint at which to judge the result.

These are matched decisions from one campaign seed. Compare the next turn after the intervention and measure repeated results in a second seed before applying the same thresholds to every seat. [All-seven context](../ae3500-five-year/all-seven.md)

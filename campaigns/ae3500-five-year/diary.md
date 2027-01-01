# Ancient Empires 3500 BC · five-year test

Compare the five-year build with the archived ten-year attempts. Prince (2), Roving Bands (1), and `original-units-1` rivals. Persia uses seed 32105 and Evnt-P. Greece uses seed 32106 and Evnt-G. The original goals and objective thresholds carry over. The variant scores at T704 and grants 700 actionable turns. It doubles the final beaker cost and uses the original shield prices. [Scenario files on Drive](https://drive.google.com/file/d/1YN8Nm4yIfu9xVHMdxHObZWZ1wj5iswCH/view?usp=drivesdk)

Start with the same known settlements and rate order. Compare after the same number of played turns and again at the same calendar year. Use the additional time to plan guarded expansion in Persia and a workable transport base in Greece. If the greater calendar time only yields idle shields, unsupported units, or more hostile forces, revise the plan before treating the variant as easier. A scripted attack moving from T130 to T260 should still occur in 2220 BC.

Compare the published older T40 boards against the variant at T42 (equal elapsed turns) and T80 (equal calendar year). Prior T40 Persia had four towns, six units and 93 gold, with Rhagae's settler waiting on population. Greece had three towns, five units and 64 gold, with no shield surplus in Mycenae. Measure food and trade, military protection, actual tech dates, and the next frontier or transport milestone. [Original opening replays](https://github.com/diegoami/totengine/tree/main/docs/play/ae-openings)

## Matched hand-play results

| Seat | Original at 3120 BC | Five-year variant at 3120 BC | Five-year variant after 38 playable turns |
| --- | --- | --- | --- |
| Persia, 32105 | 4 towns, 6 units, 93 gold | T80, 8 towns, 13 units, 56 gold, two walled towns, 8 beakers per turn | T42, 4 towns, 7 units, 97 gold |
| Greece, 32106 | 3 towns, 5 units, 64 gold | T80, 7 towns, 14 units, 163 gold, two walled towns, 14 beakers per turn | T42, 4 towns, 8 units, 81 gold |

**Persia.** The horse went north around the fixed Warriors and then south across the mountain pass. It reached (114,34) by Nineveh at T123, 2905 BC. Assyria paid 400 gold for peace. The opposing response confirmed Nineveh at size one, with a full-health veteran Palace Guard. I used 320 gold to finish a School of Scribes at Nush-i Jan. It raised output from four to six beakers there and from ten to twelve across the empire. At T125 Persia had ten towns and held Ecbatana for 1/7. Projects waiting on population, the river approaches, and the low recurring income still matter. The earlier protected plateau had ten towns at T132, 2200 BC. [Five-year replay](../persians-five-year/west-passage-and-commerce.json) · [Original Persian report](https://github.com/diegoami/totengine/blob/play/ae3500-prince-review/docs/play/ae3500-prince-review/persians.md)

**Greece.** The first sails completed at T125, 2895 BC. A spear landed on Crete at T130, 2870 BC. Minoan contact led to war, and the spear held a counterattack at 8/10 before reboarding. The response confirmed size-three Knossos with its veteran Palace Guard. The scout and a separately ferried Founder landed on the same small island and held the new base. Walls completed at T137, 2835 BC. Greece then held 11 towns, 33 units and 430 gold. It held Mycenae for 1/7. In the previous run the first documented crewed landing was T96, 2560 BC. A support disband still cost the variant a swordsman in Corinth as its ship completed, and the Minoans refused a ceasefire. [Five-year replay](../greeks-five-year/first-defended-lift.json) · [Original Greek diary](../greeks-prince/diary.md)

The extra rounds brought forward expansion, western reconnaissance and Cretan logistics in calendar years. The hand play used the earlier lessons about guarded founding and home cities, so the results combine the rule change with those choices. Both seats still held one original scoring capital. The variant's effect on the four-capital target and the final five-capital win remains unmeasured.

## Verification

The variant opens for all seven seats with exactly doubled ToTEngine beaker prices, identical production tables and identical opening city and unit snapshots. The patched build is `7a85c9db`. All six research accounting tests passed, including 128 original-engine cost cases and the new exact multiplier test. A UI-seat fixture kept T703 playable at 5 BC and scored at T704. Another fixture triggered Sargon's attack on T260, 2220 BC, the original T130 date. Those fixtures tested timing with no campaign progress claimed. The two practice prefixes and their later branches replayed to matching visible-state digests.

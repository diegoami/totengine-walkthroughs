# Practice review · alexander-prince / fortified-infantry-t8

Can a fortified veteran infantry preserve Thebes through T8 without a rush purchase?

Source alex-convoy-31501 · Parent thebes
Engine ebcf3c06 · Seed 31501
Visible state 5feeed86f8d0feb97cec596d257fd9835965353642e9aee76028b4b381231517

`python3 tools/practice.py alexander-prince show fortified-infantry-t8`

```text
defence Thebes
> defence Thebes: {"city": "Thebes", "index": 24, "points": 1, "defenders": [94, 93, 8, 9], "need": 4, "short": 0, "threats": [34, 47, 54], "spare": [], "shield_estimate": 7.5, "other": [1, 13], "counterattack": [8, 9, 13, 93, 94], "nearby_estimates": [{"unit": 34, "attack": 3, "steps": 1, "full_moves_plain_estimate": 1, "known_land_moves_estimate": 1, "relation": "War"}, {"unit": 47, "attack": 3, "steps": 5, "full_moves_plain_estimate": 3, "known_land_moves_estimate": 4, "relation": "War"}, {"unit": 54, "attack": 2, "steps": 5, "full_moves_plain_estimate": 5, "known_land_moves_estimate": 2, "relation": "War"}], "walls": false, "terrain_defence": 2, "fortified": [], "veteran": [8, 94], "buildable_defenders": ["Infantry", "Phalanx", "Archers", "Lt. Cavalry", "Chariot", "Heavy Cavalry", "Immortals", "Companions", "+1 more; use json defence"], "building": {"name": "Diplomat", "unit_type": 46}, "price_current": 210, "turns": 5}

budget
> budget: {"gold": 566, "tax": 26, "upkeep": 13, "estimated_net": 13, "projected_5_turns": 631, "first_priority_build_cost": 78}

support
> support: {"city": "Ephesus", "index": 5, "priority": true, "building": "Barracks", "turns": 39, "shields": 1, "price": 78, "no_price": null, "gold_after": 488, "disorder": false, "food": 5, "support": 1}
{"city": "Pella", "index": 0, "priority": true, "building": "Catapult", "turns": 10, "shields": 3, "price": 95, "no_price": null, "gold_after": 471, "disorder": false, "food": 3, "support": 0}
{"city": "Athens", "index": 10, "priority": false, "building": "Diplomat", "turns": 10, "shields": 3, "price": 210, "no_price": null, "gold_after": 356, "disorder": false, "food": 2, "support": 0}
{"city": "Thebes", "index": 24, "priority": false, "building": "Diplomat", "turns": 5, "shields": 7, "price": 210, "no_price": null, "gold_after": 356, "disorder": false, "food": 1, "support": 0}

fleet
> fleet: {"ships": [{"ship": 13, "at": [2, 14], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": true, "escorts": [], "co_located_land": [1, 8, 9, 93, 94]}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 6, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [2, 6, 7, 53, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

fort 94
> fort 94: fortified | 94:Infantry* 2,14 hp 10/10 mv 0 F

e
> e:   * civ 2's Phalanx attacked at 13,19: won, we lost ["Phalanx", "Phalanx"]
  * civ 2's Phalanx attacked at 2,14: won, we lost ["Infantry"]
  * civ 3's Chariot attacked at 11,15: won, we lost ["Heavy Cavalry"]
turn 6 Mar 334 difficulty 2 (the file's 5) barbarians 2 gold 576 tax 7 lux 3 sci 0 cities 4 units 22

c
0:Pella 2,4 size 3 food +3 sh 3 tax 6 builds Catapult 15/40 price 81 units 1 [Palace,Barracks,Granary,Temple,MarketPlace]
5:Ephesus 12,20 size 2 food +5 sh 2 tax 4 builds Barracks 3/40 price 74 units 2 [MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 3/30 price 90 units 6 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 2 food +2 sh 7 tax 3 builds Diplomat 7/30 price 72 units 5 [Barracks,Granary,Temple,MarketPlace]

defence Thebes
> defence Thebes: {"city": "Thebes", "index": 24, "points": 1, "defenders": [93, 8, 9], "need": 3, "short": 0, "threats": [34, 54], "spare": [], "shield_estimate": 4.5, "other": [1, 13], "counterattack": [8, 9, 13, 93], "nearby_estimates": [{"unit": 34, "attack": 3, "steps": 1, "full_moves_plain_estimate": 1, "known_land_moves_estimate": 1, "relation": "War"}, {"unit": 54, "attack": 2, "steps": 4, "full_moves_plain_estimate": 4, "known_land_moves_estimate": 2, "relation": "War"}], "walls": false, "terrain_defence": 2, "fortified": [], "veteran": [8], "buildable_defenders": ["Infantry", "Phalanx", "Archers", "Lt. Cavalry", "Chariot", "Heavy Cavalry", "Immortals", "Companions", "+1 more; use json defence"], "building": {"name": "Diplomat", "unit_type": 46}, "price_current": 72, "turns": 4}

budget
> budget: {"gold": 576, "tax": 23, "upkeep": 13, "estimated_net": 10, "projected_5_turns": 626, "first_priority_build_cost": 74}

victory
> victory: {"turn": 6, "remaining": 144, "thresholds": {"decisive_defeat": 10, "decisive_victory": 28, "marginal_defeat": 16, "marginal_victory": 21, "protagonist": 1}, "held": 8, "target": 21, "margin": -13, "required": 13, "available_upper_bound": 30, "advice": "gain points"}

fleet
> fleet: {"ships": [{"ship": 13, "at": [2, 14], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": true, "escorts": [], "co_located_land": [1, 8, 9, 93]}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": true, "escorts": [], "co_located_land": [2, 6, 7, 53, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

e
> e:   * civ 2's Archers attacked at 4,20: beaten off, we lost []
  * civ 2's Phalanx attacked at 2,14: won, we lost ["Infantry"]
  * civ 3's Heavy Cavalry attacked at 14,20: beaten off, we lost []
turn 7 Apr 334 difficulty 2 (the file's 5) barbarians 2 gold 586 tax 7 lux 3 sci 0 cities 4 units 21

c
0:Pella 2,4 size 3 food +3 sh 3 tax 6 builds Catapult 18/40 price 68 units 1 [Palace,Barracks,Granary,Temple,MarketPlace]
5:Ephesus 12,20 size 2 food +5 sh 2 tax 4 builds Barracks 5/40 price 70 units 2 [MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 6/30 price 76 units 6 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 1 food +3 sh 2 tax 3 builds Diplomat 9/30 price 64 units 4 [Barracks,Granary,Temple,MarketPlace]

defence Thebes
> defence Thebes: {"city": "Thebes", "index": 24, "points": 1, "defenders": [8, 9], "need": 4, "short": 2, "threats": [17, 25, 34], "spare": [], "shield_estimate": 2.5, "other": [1, 13], "counterattack": [8, 9, 13], "nearby_estimates": [{"unit": 17, "attack": 1, "steps": 3, "full_moves_plain_estimate": 1, "known_land_moves_estimate": null, "relation": "War"}, {"unit": 25, "attack": 1, "steps": 4, "full_moves_plain_estimate": 2, "known_land_moves_estimate": null, "relation": "War"}, {"unit": 34, "attack": 3, "steps": 1, "full_moves_plain_estimate": 1, "known_land_moves_estimate": 1, "relation": "War"}], "walls": false, "terrain_defence": 2, "fortified": [], "veteran": [8], "buildable_defenders": ["Infantry", "Phalanx", "Archers", "Lt. Cavalry", "Chariot", "Heavy Cavalry", "Immortals", "Companions", "+1 more; use json defence"], "building": {"name": "Diplomat", "unit_type": 46}, "price_current": 64, "turns": 11}

f
33:Infantry* 9,5 hp 10/10 civ 7
34:Phalanx* 1,15 hp 5/10 civ 2
44:Phalanx* 13,17 hp 4/10 civ 2
17:Trireme 4,18 hp 10/10 civ 2
25:Trireme 5,19 hp 10/10 civ 6
96:Infantry 13,23 hp 10/10 civ 2

budget
> budget: {"gold": 586, "tax": 23, "upkeep": 13, "estimated_net": 10, "projected_5_turns": 636, "first_priority_build_cost": 70}

e
> e:   * civ 2's Phalanx attacked at 2,14: won, we lost ["Diplomat", "Archers", "Phalanx"]
  * civ 2 took Thebes, 0 gold, razed true
  * Ephesus grew
turn 8 May 334 difficulty 2 (the file's 5) barbarians 2 gold 597 tax 7 lux 3 sci 0 cities 3 units 18

c
0:Pella 2,4 size 3 food +3 sh 3 tax 6 builds Catapult 21/40 price 56 units 1 [Palace,Barracks,Granary,Temple,MarketPlace]
5:Ephesus 12,20 size 3 food +5 sh 3 tax 4 builds Barracks 8/40 price 64 units 2 [MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 9/30 price 64 units 6 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]

victory
> victory: {"turn": 8, "remaining": 142, "thresholds": {"decisive_defeat": 10, "decisive_victory": 28, "marginal_defeat": 16, "marginal_victory": 21, "protagonist": 1}, "held": 7, "target": 21, "margin": -14, "required": 14, "available_upper_bound": 29, "advice": "gain points"}

fleet
> fleet: {"ships": [{"ship": 13, "at": [2, 14], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": true, "escorts": [], "co_located_land": []}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": true, "escorts": [], "co_located_land": [2, 6, 7, 53, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[12, 20], [4, 20]], "no_visible_lift": []}

losses
> losses: {"at": [2, 14], "losses": 5, "latest": 8}
{"at": [11, 13], "losses": 3, "latest": 4}
{"at": [13, 19], "losses": 2, "latest": 6}
{"at": [12, 16], "losses": 2, "latest": 5}

turn 8 May 334 difficulty 2 (the file's 5) barbarians 2 gold 597 tax 7 lux 3 sci 0 cities 3 units 18
0:Pella 2,4 size 3 food +3 sh 3 tax 6 builds Catapult 21/40 price 56 units 1 [Palace,Barracks,Granary,Temple,MarketPlace]
5:Ephesus 12,20 size 3 food +5 sh 3 tax 4 builds Barracks 8/40 price 64 units 2 [MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 9/30 price 64 units 6 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
51:Phalanx* 2,4 hp 10/10 mv 1
92:Infantry 4,4 hp 10/10 mv 1
107:Infantry* 4,4 hp 10/10 mv 1
108:Phalanx* 3,5 hp 10/10 mv 1
78:Companions* 3,5 hp 10/10 mv 2 F
4:Archers* 8,6 hp 10/10 mv 1
5:Phalanx* 9,7 hp 10/10 mv 1
3:Catapult* 9,7 hp 10/10 mv 1
13:Trireme 2,14 hp 10/10 mv 3
7:Phalanx* 4,20 hp 10/10 mv 1
53:Phalanx* 4,20 hp 10/10 mv 1
109:Phalanx* 4,20 hp 10/10 mv 1
6:Lt. Cavalry* 4,20 hp 10/10 mv 2
14:Trireme 4,20 hp 10/10 mv 3
2:Diplomat 4,20 hp 10/10 mv 2
95:Infantry 12,20 hp 10/10 mv 1 F
81:Heavy Cavalry 12,20 hp 10/10 mv 2 sleeps
43:Archers* 14,20 hp 8/10 mv 1
33:Infantry* 9,5 hp 10/10 civ 7
34:Phalanx* 1,15 hp 2/10 civ 2
44:Phalanx* 13,17 hp 4/10 civ 2
26:Trireme 7,19 hp 10/10 civ 6
27:Trireme 6,20 hp 10/10 civ 6
96:Infantry 13,23 hp 10/10 civ 2

```

Reply with the node, first preventable mistake, alternate hand orders, expected outcome by a named turn, cost and stop condition.

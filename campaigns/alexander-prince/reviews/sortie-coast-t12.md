# Practice review · alexander-prince / sortie-coast-t12

Do equivalent coastal defenses preserve Thebes and Ephesus through T12 with the sortie reserve?

Source alex-convoy-31501 · Parent phalanx-sortie-t8
Engine ebcf3c06 · Seed 31501
Visible state 97eca3d0fe13bfbfdd0f7c3f9c0ffd8891cb725af533753fb6f7258fbf8aa9f1

`python3 tools/practice.py alexander-prince show sortie-coast-t12`

```text
defence Thebes
> defence Thebes: {"city": "Thebes", "index": 24, "points": 1, "defenders": [94, 93, 8, 9], "need": 4, "short": 0, "threats": [25, 26, 27], "spare": [], "shield_estimate": 7.5, "other": [1, 13], "counterattack": [8, 9, 13, 93, 94], "nearby_estimates": [{"unit": 25, "attack": 1, "steps": 1, "full_moves_plain_estimate": 1, "known_land_moves_estimate": null, "relation": "War"}, {"unit": 26, "attack": 1, "steps": 5, "full_moves_plain_estimate": 2, "known_land_moves_estimate": null, "relation": "War"}, {"unit": 27, "attack": 1, "steps": 5, "full_moves_plain_estimate": 2, "known_land_moves_estimate": null, "relation": "War"}], "walls": false, "terrain_defence": 2, "fortified": [], "veteran": [8, 94], "buildable_defenders": ["Infantry", "Phalanx", "Archers", "Lt. Cavalry", "Chariot", "Heavy Cavalry", "Immortals", "Companions", "+1 more; use json defence"], "building": {"name": "Diplomat", "unit_type": 46}, "price_current": 22, "turns": 2}

defence Ephesus
> defence Ephesus: {"city": "Ephesus", "index": 5, "points": 1, "defenders": [95, 81], "need": 4, "short": 2, "threats": [26, 27, 44, 83, 96], "spare": [], "shield_estimate": 3.0, "other": [], "counterattack": [81, 95], "nearby_estimates": [{"unit": 26, "attack": 1, "steps": 3, "full_moves_plain_estimate": 1, "known_land_moves_estimate": null, "relation": "War"}, {"unit": 27, "attack": 1, "steps": 3, "full_moves_plain_estimate": 1, "known_land_moves_estimate": null, "relation": "War"}, {"unit": 44, "attack": 3, "steps": 2, "full_moves_plain_estimate": 2, "known_land_moves_estimate": 1, "relation": "War"}, {"unit": 83, "attack": 2, "steps": 2, "full_moves_plain_estimate": 1, "known_land_moves_estimate": 1, "relation": "War"}, {"unit": 96, "attack": 1, "steps": 2, "full_moves_plain_estimate": 2, "known_land_moves_estimate": 1, "relation": "War"}], "walls": true, "terrain_defence": 2, "fortified": [95], "veteran": [], "buildable_defenders": ["Infantry", "Phalanx", "Archers", "Lt. Cavalry", "Chariot", "Heavy Cavalry", "Immortals", "Companions", "+1 more; use json defence"], "building": {"improvement": 2, "name": "Barracks"}, "price_current": 64, "turns": 11}

support
> support: {"city": "Ephesus", "index": 5, "priority": true, "building": "Barracks", "turns": 11, "shields": 3, "price": 64, "no_price": null, "gold_after": 541, "disorder": false, "food": 5, "support": 0}
{"city": "Pella", "index": 0, "priority": true, "building": "Catapult", "turns": 7, "shields": 3, "price": 56, "no_price": null, "gold_after": 549, "disorder": false, "food": 3, "support": 0}
{"city": "Athens", "index": 10, "priority": false, "building": "Diplomat", "turns": 7, "shields": 3, "price": 64, "no_price": null, "gold_after": 541, "disorder": false, "food": 2, "support": 0}
{"city": "Thebes", "index": 24, "priority": false, "building": "Diplomat", "turns": 2, "shields": 7, "price": 22, "no_price": null, "gold_after": 583, "disorder": false, "food": 1, "support": 0}

fleet
> fleet: {"ships": [{"ship": 13, "at": [2, 14], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": true, "escorts": [], "co_located_land": [1, 8, 9, 93, 94]}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": true, "escorts": [], "co_located_land": [2, 6, 7, 53, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

buy 5
> buy 5: production-bought

fort 81
> fort 81: fortified | 81:Heavy Cavalry 12,20 hp 10/10 mv 0 F

m 107 2,4
> m 107 2,4: moved | 107:Infantry* 2,4 hp 10/10 mv 0

fort 107
> fort 107: fortified | 107:Infantry* 2,4 hp 10/10 mv 0 F

budget
> budget: {"gold": 541, "tax": 26, "upkeep": 13, "estimated_net": 13, "projected_5_turns": 606, "first_priority_build_cost": null}

e
> e:   * civ 6's Trireme attacked at 2,14: beaten off, we lost []
  * Ephesus built Barracks
turn 9 June 334 difficulty 2 (the file's 5) barbarians 2 gold 553 tax 7 lux 3 sci 0 cities 4 units 22

build 5 Phalanx
> build 5 Phalanx: prod-set

c
0:Pella 2,4 size 3 food +3 sh 3 tax 6 builds Catapult 24/40 price 44 units 2 [Palace,Barracks,Granary,Temple,MarketPlace]
5:Ephesus 12,20 size 3 food +5 sh 3 tax 4 builds Phalanx 0/30 price 210 units 2 [Barracks,MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 12/30 price 52 units 6 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 3 food +1 sh 7 tax 6 builds Diplomat 28/30 price 4 units 6 [Barracks,Granary,Temple,MarketPlace]

f
26:Trireme 5,15 hp 10/10 civ 6
27:Trireme 5,15 hp 10/10 civ 6
44:Phalanx 13,17 hp 10/10 civ 2
28:Trireme 5,19 hp 10/10 civ 6
96:Infantry 13,23 hp 10/10 civ 2
25:Archers 13,23 hp 10/10 civ 2

support
> support: {"city": "Ephesus", "index": 5, "priority": true, "building": "Phalanx", "turns": 10, "shields": 3, "price": 210, "no_price": null, "gold_after": 343, "disorder": false, "food": 5, "support": 0}
{"city": "Pella", "index": 0, "priority": false, "building": "Catapult", "turns": 6, "shields": 3, "price": 44, "no_price": null, "gold_after": 509, "disorder": false, "food": 3, "support": 0}
{"city": "Athens", "index": 10, "priority": false, "building": "Diplomat", "turns": 6, "shields": 3, "price": 52, "no_price": null, "gold_after": 501, "disorder": false, "food": 2, "support": 0}
{"city": "Thebes", "index": 24, "priority": false, "building": "Diplomat", "turns": 1, "shields": 7, "price": 4, "no_price": null, "gold_after": 549, "disorder": false, "food": 1, "support": 0}

garrisons
> garrisons: {"city": "Ephesus", "index": 5, "points": 1, "defenders": [95, 81], "need": 4, "short": 2, "threats": [25, 28, 44, 96], "spare": [], "shield_estimate": 3.0, "other": [], "counterattack": [81, 95]}
{"city": "Athens", "index": 10, "points": 3, "defenders": [6, 7, 53, 109], "need": 4, "short": 0, "threats": [26, 27, 28], "spare": [], "shield_estimate": 6.0, "other": [2, 14], "counterattack": [6, 7, 14, 53, 109]}
{"city": "Thebes", "index": 24, "points": 1, "defenders": [94, 93, 8, 9], "need": 4, "short": 0, "threats": [26, 27, 28], "spare": [], "shield_estimate": 7.5, "other": [1, 13], "counterattack": [8, 9, 13, 93, 94]}
{"city": "Pella", "index": 0, "points": 3, "defenders": [107, 51], "need": 2, "short": 0, "threats": [], "spare": [], "shield_estimate": 4.5, "other": [], "counterattack": [51, 107]}

fleet
> fleet: {"ships": [{"ship": 13, "at": [2, 14], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [1, 8, 9, 93, 94]}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": true, "escorts": [], "co_located_land": [2, 6, 7, 53, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

budget
> budget: {"gold": 553, "tax": 26, "upkeep": 14, "estimated_net": 12, "projected_5_turns": 613, "first_priority_build_cost": 210}

e
> e:   * Independent Greeks units pillage at 13,21.
  * civ 6's Trireme attacked at 2,14: beaten off, we lost []
  * civ 6's Trireme attacked at 2,14: beaten off, we lost []
  * Thebes built a unit
turn 10 July 334 difficulty 2 (the file's 5) barbarians 2 gold 565 tax 7 lux 3 sci 0 cities 4 units 23

buy 5
> buy 5: production-bought

c
0:Pella 2,4 size 3 food +3 sh 3 tax 6 builds Catapult 27/40 price 34 units 2 [Palace,Barracks,Granary,Temple,MarketPlace]
5:Ephesus 12,20 size 3 food +3 sh 5 tax 4 builds Phalanx 30/30 price None units 2 [Barracks,MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 15/30 price 41 units 6 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 3 food +1 sh 7 tax 6 builds Diplomat 0/30 price 210 units 7 [Barracks,Granary,Temple,MarketPlace]

f
28:Trireme 4,14 hp 10/10 civ 6
44:Phalanx 13,17 hp 10/10 civ 2
34:Catapult 14,18 hp 10/10 civ 3
45:Phalanx 14,20 hp 10/10 civ 2
25:Archers 13,21 hp 10/10 civ 2
96:Infantry 13,23 hp 10/10 civ 2

support
> support: {"city": "Ephesus", "index": 5, "priority": true, "building": "Phalanx", "turns": 0, "shields": 5, "price": null, "no_price": "production is already funded", "gold_after": null, "disorder": false, "food": 3, "support": 0}
{"city": "Pella", "index": 0, "priority": false, "building": "Catapult", "turns": 5, "shields": 3, "price": 34, "no_price": null, "gold_after": 450, "disorder": false, "food": 3, "support": 0}
{"city": "Athens", "index": 10, "priority": false, "building": "Diplomat", "turns": 5, "shields": 3, "price": 41, "no_price": null, "gold_after": 443, "disorder": false, "food": 2, "support": 0}
{"city": "Thebes", "index": 24, "priority": false, "building": "Diplomat", "turns": 5, "shields": 7, "price": 210, "no_price": null, "gold_after": 274, "disorder": false, "food": 1, "support": 0}

garrisons
> garrisons: {"city": "Ephesus", "index": 5, "points": 1, "defenders": [95, 81], "need": 4, "short": 2, "threats": [25, 34, 44, 45, 96], "spare": [], "shield_estimate": 3.0, "other": [], "counterattack": [81, 95]}
{"city": "Athens", "index": 10, "points": 3, "defenders": [6, 7, 53, 109], "need": 4, "short": 0, "threats": [25, 28, 45], "spare": [], "shield_estimate": 6.0, "other": [2, 14], "counterattack": [6, 7, 14, 53, 109]}
{"city": "Thebes", "index": 24, "points": 1, "defenders": [93, 94, 8, 9], "need": 3, "short": 0, "threats": [28], "spare": [9], "shield_estimate": 8.5, "other": [1, 13, 26], "counterattack": [8, 9, 13, 93, 94]}
{"city": "Pella", "index": 0, "points": 3, "defenders": [107, 51], "need": 2, "short": 0, "threats": [], "spare": [], "shield_estimate": 4.5, "other": [], "counterattack": [51, 107]}

fleet
> fleet: {"ships": [{"ship": 13, "at": [2, 14], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": true, "escorts": [], "co_located_land": [1, 8, 9, 26, 93, 94]}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [2, 6, 7, 53, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

budget
> budget: {"gold": 484, "tax": 26, "upkeep": 14, "estimated_net": 12, "projected_5_turns": 544, "first_priority_build_cost": null}

e
> e:   * civ 2's Phalanx attacked at 12,20: won, we lost ["Infantry"]
  * civ 6's Trireme attacked at 2,14: beaten off, we lost []
  * Pella grew
  * Ephesus built a unit
turn 11 Aug 334 difficulty 2 (the file's 5) barbarians 2 gold 496 tax 7 lux 3 sci 0 cities 4 units 23

u Phalanx
51:Phalanx* 2,4 hp 10/10 mv 1
108:Phalanx* 3,5 hp 10/10 mv 1
5:Phalanx* 9,7 hp 10/10 mv 1
9:Phalanx 2,14 hp 10/10 mv 1
7:Phalanx* 4,20 hp 10/10 mv 1
53:Phalanx* 4,20 hp 10/10 mv 1
109:Phalanx* 4,20 hp 10/10 mv 1
28:Phalanx* 12,20 hp 10/10 mv 1

s
turn 11 Aug 334 difficulty 2 (the file's 5) barbarians 2 gold 496 tax 7 lux 3 sci 0 cities 4 units 23
[{"civ": 2, "name": "Independent Greeks", "relation": "War", "talks": true}, {"civ": 3, "name": "Persians", "relation": "War", "talks": true}, {"civ": 4, "name": "Indians", "relation": "Unspecified", "talks": false}, {"civ": 5, "name": "Egyptians", "relation": "War", "talks": true}, {"civ": 6, "name": "Phoenicians", "relation": "War", "talks": true}, {"civ": 7, "name": "Thracians and Allies", "relation": "Peace", "talks": false}]

defence Thebes
> defence Thebes: {"city": "Thebes", "index": 24, "points": 1, "defenders": [93, 94, 8, 9], "need": 2, "short": 0, "threats": [], "spare": [8, 9], "shield_estimate": 8.5, "other": [1, 13, 26], "counterattack": [8, 9, 13, 93, 94], "nearby_estimates": [], "walls": false, "terrain_defence": 2, "fortified": [], "veteran": [8, 93, 94], "buildable_defenders": ["Infantry", "Phalanx", "Archers", "Lt. Cavalry", "Chariot", "Heavy Cavalry", "Immortals", "Companions", "+1 more; use json defence"], "building": {"name": "Diplomat", "unit_type": 46}, "price_current": 72, "turns": 4}

defence Ephesus
> defence Ephesus: {"city": "Ephesus", "index": 5, "points": 1, "defenders": [28, 81], "need": 4, "short": 2, "threats": [25, 44, 45, 96], "spare": [], "shield_estimate": 2.5, "other": [], "counterattack": [28, 81], "nearby_estimates": [{"unit": 25, "attack": 2, "steps": 1, "full_moves_plain_estimate": 1, "known_land_moves_estimate": 1, "relation": "War"}, {"unit": 44, "attack": 3, "steps": 2, "full_moves_plain_estimate": 2, "known_land_moves_estimate": 1, "relation": "War"}, {"unit": 45, "attack": 3, "steps": 1, "full_moves_plain_estimate": 1, "known_land_moves_estimate": 1, "relation": "War"}, {"unit": 96, "attack": 1, "steps": 2, "full_moves_plain_estimate": 2, "known_land_moves_estimate": 1, "relation": "War"}], "walls": true, "terrain_defence": 2, "fortified": [81], "veteran": [28], "buildable_defenders": ["Infantry", "Phalanx", "Archers", "Lt. Cavalry", "Chariot", "Heavy Cavalry", "Immortals", "Companions", "+1 more; use json defence"], "building": {"name": "Phalanx", "unit_type": 3}, "price_current": 210, "turns": 6}

fleet
> fleet: {"ships": [{"ship": 13, "at": [2, 14], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [1, 8, 9, 26, 93, 94]}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [2, 6, 7, 53, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

f
44:Phalanx 13,17 hp 10/10 civ 2
45:Phalanx* 14,20 hp 6/10 civ 2
25:Archers 14,20 hp 10/10 civ 2
96:Infantry 13,23 hp 10/10 civ 2

support
> support: {"city": "Ephesus", "index": 5, "priority": true, "building": "Phalanx", "turns": 6, "shields": 5, "price": 210, "no_price": null, "gold_after": 286, "disorder": false, "food": 3, "support": 0}
{"city": "Pella", "index": 0, "priority": false, "building": "Catapult", "turns": 4, "shields": 3, "price": 25, "no_price": null, "gold_after": 471, "disorder": false, "food": 3, "support": 0}
{"city": "Athens", "index": 10, "priority": false, "building": "Diplomat", "turns": 4, "shields": 3, "price": 31, "no_price": null, "gold_after": 465, "disorder": false, "food": 2, "support": 0}
{"city": "Thebes", "index": 24, "priority": false, "building": "Diplomat", "turns": 4, "shields": 7, "price": 72, "no_price": null, "gold_after": 424, "disorder": false, "food": 1, "support": 0}

fort 28
> fort 28: fortified | 28:Phalanx* 12,20 hp 10/10 mv 0 F

sentry 1
> sentry 1: sentried | 1:Diplomat 2,14 hp 10/10 mv 2 sleeps

sentry 9
> sentry 9: sentried | 9:Phalanx 2,14 hp 10/10 mv 1 sleeps

m 13 4,14
> m 13 4,14: moved | 13:Trireme 4,14 hp 10/10 mv 2

m 13 6,14
> m 13 6,14: moved | 13:Trireme 6,14 hp 10/10 mv 1

m 13 7,15
> m 13 7,15: moved | 13:Trireme 7,15 hp 10/10 mv 0

garrisons
> garrisons: {"city": "Ephesus", "index": 5, "points": 1, "defenders": [28, 81], "need": 4, "short": 2, "threats": [25, 44, 45, 96], "spare": [], "shield_estimate": 2.5, "other": [], "counterattack": [81]}
{"city": "Athens", "index": 10, "points": 3, "defenders": [6, 7, 53, 109], "need": 3, "short": 0, "threats": [25, 45], "spare": [109], "shield_estimate": 6.0, "other": [2, 14], "counterattack": [6, 7, 14, 53, 109]}
{"city": "Pella", "index": 0, "points": 3, "defenders": [107, 51], "need": 2, "short": 0, "threats": [], "spare": [], "shield_estimate": 4.5, "other": [], "counterattack": [51, 107]}
{"city": "Thebes", "index": 24, "points": 1, "defenders": [93, 94, 8], "need": 2, "short": 0, "threats": [], "spare": [8], "shield_estimate": 7.5, "other": [26], "counterattack": [8, 93, 94]}

fleet
> fleet: {"ships": [{"ship": 13, "at": [7, 15], "capacity": 2, "moves_left": 0, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [1, 9]}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [2, 6, 7, 53, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

budget
> budget: {"gold": 496, "tax": 26, "upkeep": 14, "estimated_net": 12, "projected_5_turns": 556, "first_priority_build_cost": 210}

e
> e:   * civ 2's Phalanx attacked at 12,20: beaten off, we lost []
  * civ 2's Archers attacked at 12,20: beaten off, we lost []
turn 12 Sept 334 difficulty 2 (the file's 5) barbarians 2 gold 508 tax 7 lux 3 sci 0 cities 4 units 23

c
0:Pella 2,4 size 4 food +3 sh 3 tax 6 builds Catapult 33/40 price 16 units 2 [Palace,Barracks,Granary,Temple,MarketPlace]
5:Ephesus 12,20 size 3 food +4 sh 3 tax 4 builds Phalanx 3/30 price 90 units 2 [Barracks,MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 21/30 price 22 units 6 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 3 food +1 sh 7 tax 6 builds Diplomat 14/30 price 44 units 4 [Barracks,Granary,Temple,MarketPlace]

victory
> victory: {"turn": 12, "remaining": 138, "thresholds": {"decisive_defeat": 10, "decisive_victory": 28, "marginal_defeat": 16, "marginal_victory": 21, "protagonist": 1}, "held": 8, "target": 21, "margin": -13, "required": 13, "available_upper_bound": 30, "advice": "gain points"}

fleet
> fleet: {"ships": [{"ship": 13, "at": [7, 15], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [1, 9]}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [2, 6, 7, 53, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

losses
> losses: {"at": [11, 13], "losses": 3, "latest": 4}
{"at": [13, 19], "losses": 2, "latest": 6}
{"at": [12, 16], "losses": 2, "latest": 5}

turn 12 Sept 334 difficulty 2 (the file's 5) barbarians 2 gold 508 tax 7 lux 3 sci 0 cities 4 units 23
0:Pella 2,4 size 4 food +3 sh 3 tax 6 builds Catapult 33/40 price 16 units 2 [Palace,Barracks,Granary,Temple,MarketPlace]
5:Ephesus 12,20 size 3 food +4 sh 3 tax 4 builds Phalanx 3/30 price 90 units 2 [Barracks,MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 21/30 price 22 units 6 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 3 food +1 sh 7 tax 6 builds Diplomat 14/30 price 44 units 4 [Barracks,Granary,Temple,MarketPlace]
107:Infantry* 2,4 hp 10/10 mv 1 F
51:Phalanx* 2,4 hp 10/10 mv 1
92:Infantry 4,4 hp 10/10 mv 1
108:Phalanx* 3,5 hp 10/10 mv 1
78:Companions* 3,5 hp 10/10 mv 2 F
4:Archers* 8,6 hp 10/10 mv 1
5:Phalanx* 9,7 hp 10/10 mv 1
3:Catapult* 9,7 hp 10/10 mv 1
93:Infantry* 2,14 hp 10/10 mv 1
94:Infantry* 2,14 hp 10/10 mv 1
8:Archers* 2,14 hp 10/10 mv 1
26:Diplomat 2,14 hp 10/10 mv 2
9:Phalanx 7,15 hp 10/10 mv 1 sleeps
13:Trireme 7,15 hp 10/10 mv 3
1:Diplomat 7,15 hp 10/10 mv 2 sleeps
7:Phalanx* 4,20 hp 10/10 mv 1
53:Phalanx* 4,20 hp 10/10 mv 1
109:Phalanx* 4,20 hp 10/10 mv 1
6:Lt. Cavalry* 4,20 hp 10/10 mv 2
14:Trireme 4,20 hp 10/10 mv 3
2:Diplomat 4,20 hp 10/10 mv 2
28:Phalanx* 12,20 hp 10/10 mv 1 F
81:Heavy Cavalry 12,20 hp 10/10 mv 2 F
44:Phalanx 13,17 hp 10/10 civ 2
83:Lt. Cavalry 14,18 hp 10/10 civ 3
34:Catapult 15,19 hp 10/10 civ 3
96:Infantry 13,23 hp 10/10 civ 2

```

Reply with the node, first preventable mistake, alternate hand orders, expected outcome by a named turn, cost and stop condition.

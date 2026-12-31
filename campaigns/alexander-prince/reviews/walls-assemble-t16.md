# Practice review · alexander-prince / walls-assemble-t16

Can the lower-cash branch hold the coast and begin assembling a military alternative through T16?

Source alex-convoy-31501 · Parent walls-miletus-quote
Engine ebcf3c06 · Seed 31501
Visible state a513d5c1eed252ce936930a92f6330b5604e20926e8e1739557e3d7a098bd043

`python3 tools/practice.py alexander-prince show walls-assemble-t16`

```text
m 13 12,20
> m 13 12,20: moved | 13:Trireme 12,20 hp 10/10 mv 1

build 5 Catapult
> build 5 Catapult: prod-set

m 3 8,6
> m 3 8,6: moved | 3:Catapult* 8,6 hp 10/10 mv 0

m 3 7,5
> m 3 7,5: REFUSED no moves left

fort 116
> fort 116: fortified | 116:Phalanx* 12,20 hp 10/10 mv 0 F

c
0:Pella 2,4 size 4 food +3 sh 3 tax 6 builds Catapult 39/40 price 2 units 2 [Palace,Barracks,Granary,Temple,MarketPlace]
5:Ephesus 12,20 size 3 food +4 sh 3 tax 4 builds Catapult 3/40 price 142 units 7 [Barracks,MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 27/30 price 6 units 6 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 2 food +2 sh 7 tax 3 builds City Walls 56/80 price 48 units 2 [Barracks,Granary,Temple,MarketPlace,City Walls]

f
44:Phalanx* 13,17 hp 4/10 civ 2
79:Catapult 14,18 hp 10/10 civ 3
83:Lt. Cavalry 15,19 hp 10/10 civ 3
96:Infantry 13,23 hp 10/10 civ 2
45:Archers 13,23 hp 10/10 civ 2

garrisons
> garrisons: {"city": "Ephesus", "index": 5, "points": 1, "defenders": [95, 25, 116, 9, 81], "need": 4, "short": 0, "threats": [44, 45, 79, 83, 96], "spare": [81], "shield_estimate": 7.0, "other": [1, 13], "counterattack": [9, 13, 25, 81, 95]}
{"city": "Pella", "index": 0, "points": 3, "defenders": [107, 51], "need": 2, "short": 0, "threats": [], "spare": [], "shield_estimate": 4.5, "other": [], "counterattack": [51, 107]}
{"city": "Athens", "index": 10, "points": 3, "defenders": [6, 7, 53, 109], "need": 2, "short": 0, "threats": [], "spare": [53, 109], "shield_estimate": 6.0, "other": [2, 14], "counterattack": [6, 7, 14, 53, 109]}
{"city": "Thebes", "index": 24, "points": 1, "defenders": [93, 8], "need": 2, "short": 0, "threats": [], "spare": [], "shield_estimate": 4.5, "other": [], "counterattack": [8, 93]}

fleet
> fleet: {"ships": [{"ship": 13, "at": [12, 20], "capacity": 2, "moves_left": 3, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [1, 9, 25, 81, 95, 116]}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [2, 6, 7, 53, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

budget
> budget: {"gold": 95, "tax": 23, "upkeep": 14, "estimated_net": 9, "projected_5_turns": 140, "first_priority_build_cost": null}

e
> e:   * civ 3's Elephant attacked at 9,7: beaten off, we lost []
  * Athens built a unit
  * Pella built a unit
turn 15 Dec 334 difficulty 2 (the file's 5) barbarians 2 gold 104 tax 7 lux 3 sci 0 cities 4 units 25

m 3 7,5
> m 3 7,5: moved | 3:Catapult* 7,5 hp 10/10 mv 0.6667

fort 9
> fort 9: fortified | 9:Phalanx 12,20 hp 10/10 mv 0 F

c
0:Pella 2,4 size 4 food +3 sh 2 tax 6 builds Catapult 0/40 price 320 units 3 [Palace,Barracks,Granary,Temple,MarketPlace]
5:Ephesus 12,20 size 3 food +3 sh 5 tax 4 builds Catapult 8/40 price 115 units 7 [Barracks,MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 0/30 price 210 units 7 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 2 food +2 sh 7 tax 3 builds City Walls 63/80 price 34 units 2 [Barracks,Granary,Temple,MarketPlace,City Walls]

defence Ephesus
> defence Ephesus: {"city": "Ephesus", "index": 5, "points": 1, "defenders": [95, 25, 116, 81, 9], "need": 4, "short": 0, "threats": [35, 44, 45, 83, 96], "spare": [9], "shield_estimate": 7.0, "other": [1, 13], "counterattack": [13, 25, 81, 95, 116], "nearby_estimates": [{"unit": 35, "attack": 6, "steps": 2, "full_moves_plain_estimate": 2, "known_land_moves_estimate": 2, "relation": "War"}, {"unit": 44, "attack": 3, "steps": 2, "full_moves_plain_estimate": 2, "known_land_moves_estimate": 1, "relation": "War"}, {"unit": 45, "attack": 2, "steps": 1, "full_moves_plain_estimate": 1, "known_land_moves_estimate": 1, "relation": "War"}, {"unit": 83, "attack": 2, "steps": 1, "full_moves_plain_estimate": 1, "known_land_moves_estimate": 1, "relation": "War"}, {"unit": 96, "attack": 1, "steps": 2, "full_moves_plain_estimate": 2, "known_land_moves_estimate": 1, "relation": "War"}], "walls": true, "terrain_defence": 2, "fortified": [25, 81, 95, 116], "veteran": [25, 116], "buildable_defenders": ["Infantry", "Phalanx", "Archers", "Lt. Cavalry", "Chariot", "Heavy Cavalry", "Immortals", "Companions", "+1 more; use json defence"], "building": {"name": "Catapult", "unit_type": 23}, "price_current": 115, "turns": 7}

defence Thebes
> defence Thebes: {"city": "Thebes", "index": 24, "points": 1, "defenders": [93, 8], "need": 2, "short": 0, "threats": [], "spare": [], "shield_estimate": 4.5, "other": [], "counterattack": [8, 93], "nearby_estimates": [], "walls": true, "terrain_defence": 2, "fortified": [], "veteran": [8, 93], "buildable_defenders": ["Infantry", "Phalanx", "Archers", "Lt. Cavalry", "Chariot", "Heavy Cavalry", "Immortals", "Companions", "+1 more; use json defence"], "building": {"improvement": 8, "name": "City Walls"}, "price_current": 34, "turns": 3}

fleet
> fleet: {"ships": [{"ship": 13, "at": [12, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": true, "escorts": [], "co_located_land": [1, 25, 81, 95, 116, 9]}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [2, 6, 7, 53, 71, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

budget
> budget: {"gold": 104, "tax": 23, "upkeep": 14, "estimated_net": 9, "projected_5_turns": 149, "first_priority_build_cost": null}

e
> e:   * civ 2's Archers attacked at 12,20: beaten off, we lost []
  * civ 3's Lt. Cavalry attacked at 12,20: beaten off, we lost []
  * civ 3's Chariot attacked at 9,7: beaten off, we lost []
turn 16 Jan 333 difficulty 2 (the file's 5) barbarians 2 gold 113 tax 7 lux 3 sci 0 cities 4 units 25

c
0:Pella 2,4 size 4 food +3 sh 2 tax 6 builds Catapult 2/40 price 148 units 3 [Palace,Barracks,Granary,Temple,MarketPlace]
5:Ephesus 12,20 size 3 food +4 sh 3 tax 4 builds Catapult 11/40 price 100 units 7 [Barracks,MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 3/30 price 90 units 7 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 2 food +2 sh 7 tax 3 builds City Walls 70/80 price 20 units 2 [Barracks,Granary,Temple,MarketPlace,City Walls]

victory
> victory: {"turn": 16, "remaining": 134, "thresholds": {"decisive_defeat": 10, "decisive_victory": 28, "marginal_defeat": 16, "marginal_victory": 21, "protagonist": 1}, "held": 8, "target": 21, "margin": -13, "required": 13, "available_upper_bound": 30, "advice": "gain points"}

fleet
> fleet: {"ships": [{"ship": 13, "at": [12, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [1, 9, 25, 81, 95, 116]}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [2, 6, 7, 53, 71, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

losses
> losses: none

turn 16 Jan 333 difficulty 2 (the file's 5) barbarians 2 gold 113 tax 7 lux 3 sci 0 cities 4 units 25
0:Pella 2,4 size 4 food +3 sh 2 tax 6 builds Catapult 2/40 price 148 units 3 [Palace,Barracks,Granary,Temple,MarketPlace]
5:Ephesus 12,20 size 3 food +4 sh 3 tax 4 builds Catapult 11/40 price 100 units 7 [Barracks,MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 3/30 price 90 units 7 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 2 food +2 sh 7 tax 3 builds City Walls 70/80 price 20 units 2 [Barracks,Granary,Temple,MarketPlace,City Walls]
107:Infantry* 2,4 hp 10/10 mv 1 F
51:Phalanx* 2,4 hp 10/10 mv 1
111:Catapult* 2,4 hp 10/10 mv 1
92:Infantry 4,4 hp 10/10 mv 1
108:Phalanx* 3,5 hp 10/10 mv 1
78:Companions* 3,5 hp 10/10 mv 2 F
3:Catapult* 7,5 hp 10/10 mv 1
4:Archers* 8,6 hp 10/10 mv 1
5:Phalanx* 9,7 hp 3/10 mv 1
93:Infantry* 2,14 hp 10/10 mv 1
8:Archers* 2,14 hp 10/10 mv 1
7:Phalanx* 4,20 hp 10/10 mv 1
53:Phalanx* 4,20 hp 10/10 mv 1
109:Phalanx* 4,20 hp 10/10 mv 1
6:Lt. Cavalry* 4,20 hp 10/10 mv 2
14:Trireme 4,20 hp 10/10 mv 3
2:Diplomat 4,20 hp 10/10 mv 2
71:Diplomat 4,20 hp 10/10 mv 2
95:Infantry* 12,20 hp 10/10 mv 1 F
9:Phalanx 12,20 hp 10/10 mv 1 F
25:Phalanx* 12,20 hp 10/10 mv 1 F
116:Phalanx* 12,20 hp 10/10 mv 1 F
81:Heavy Cavalry 12,20 hp 10/10 mv 2 F
13:Trireme 12,20 hp 10/10 mv 3
1:Diplomat 12,20 hp 10/10 mv 2
44:Phalanx* 13,17 hp 4/10 civ 2
38:Chariot 14,18 hp 10/10 civ 3
79:Catapult 15,19 hp 10/10 civ 3
96:Infantry 13,23 hp 10/10 civ 2

```

Reply with the node, first preventable mistake, alternate hand orders, expected outcome by a named turn, cost and stop condition.

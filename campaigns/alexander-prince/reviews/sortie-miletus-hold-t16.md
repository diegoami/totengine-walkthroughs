# Practice review · alexander-prince / sortie-miletus-hold-t16

Does using the 348-gold Miletus quote lead to a usable port after two opposing turns?

Source alex-convoy-31501 · Parent sortie-miletus-quote
Engine ebcf3c06 · Seed 31501
Visible state c6eed389504e73fc5676e0ae92f20bd6b339ce7aefd4850187f987add7c4b98f

`python3 tools/practice.py alexander-prince show sortie-miletus-hold-t16`

```text
incite 1 3
> incite 1 3: mission-done 6 1 incited 348 0

c
0:Pella 2,4 size 4 food +3 sh 3 tax 6 builds Catapult 39/40 price 2 units 2 [Palace,Barracks,Granary,Temple,MarketPlace]
3:Miletus 13,23 size 2 food +5 sh 3 tax 3 builds Phalanx 0/30 price 210 units 2 [MarketPlace,City Walls]
5:Ephesus 12,20 size 3 food +4 sh 3 tax 4 builds Phalanx 3/30 price 90 units 4 [Barracks,MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 27/30 price 6 units 6 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 3 food +1 sh 7 tax 6 builds Diplomat 28/30 price 4 units 4 [Barracks,Granary,Temple,MarketPlace]

f
44:Phalanx 13,17 hp 10/10 civ 2
39:Chariot 14,18 hp 10/10 civ 3
34:Catapult 15,19 hp 10/10 civ 3

u Phalanx
51:Phalanx* 2,4 hp 10/10 mv 1
108:Phalanx* 3,5 hp 10/10 mv 1
5:Phalanx* 9,7 hp 10/10 mv 1
7:Phalanx* 4,20 hp 10/10 mv 1
53:Phalanx* 4,20 hp 10/10 mv 1
109:Phalanx* 4,20 hp 10/10 mv 1
9:Phalanx 12,20 hp 10/10 mv 1
28:Phalanx* 12,20 hp 10/10 mv 1 F
115:Phalanx* 12,20 hp 10/10 mv 1

fleet
> fleet: {"ships": [{"ship": 13, "at": [12, 22], "capacity": 2, "moves_left": 6, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": []}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [2, 6, 7, 53, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[13, 23], [12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

budget
> budget: {"gold": 122, "tax": 29, "upkeep": 15, "estimated_net": 14, "projected_5_turns": 192, "first_priority_build_cost": 210}

victory
> victory: {"turn": 14, "remaining": 136, "thresholds": {"decisive_defeat": 10, "decisive_victory": 28, "marginal_defeat": 16, "marginal_victory": 21, "protagonist": 1}, "held": 9, "target": 21, "margin": -12, "required": 12, "available_upper_bound": 30, "advice": "gain points"}

m 13 13,23
> m 13 13,23: moved | 13:Trireme 13,23 hp 10/10 mv 1

c
0:Pella 2,4 size 4 food +3 sh 3 tax 6 builds Catapult 39/40 price 2 units 2 [Palace,Barracks,Granary,Temple,MarketPlace]
3:Miletus 13,23 size 2 food +5 sh 3 tax 3 builds Phalanx 0/30 price 210 units 3 [MarketPlace,City Walls]
5:Ephesus 12,20 size 3 food +4 sh 3 tax 4 builds Phalanx 3/30 price 90 units 4 [Barracks,MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 27/30 price 6 units 6 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 3 food +1 sh 7 tax 6 builds Diplomat 28/30 price 4 units 4 [Barracks,Granary,Temple,MarketPlace]

defence Miletus
> defence Miletus: {"city": "Miletus", "index": 3, "points": 1, "defenders": [96, 117], "need": 4, "short": 2, "threats": [34, 39, 44], "spare": [], "shield_estimate": 3.0, "other": [13], "counterattack": [13, 96, 117], "nearby_estimates": [{"unit": 34, "attack": 6, "steps": 3, "full_moves_plain_estimate": 3, "known_land_moves_estimate": 3, "relation": "War"}, {"unit": 39, "attack": 3, "steps": 3, "full_moves_plain_estimate": 2, "known_land_moves_estimate": 1, "relation": "War"}, {"unit": 44, "attack": 3, "steps": 3, "full_moves_plain_estimate": 3, "known_land_moves_estimate": 2, "relation": "War"}], "walls": true, "terrain_defence": 2, "fortified": [96], "veteran": [], "buildable_defenders": ["Infantry", "Phalanx", "Archers", "Lt. Cavalry", "Chariot", "Heavy Cavalry", "Immortals", "Companions", "+1 more; use json defence"], "building": {"name": "Phalanx", "unit_type": 3}, "price_current": 210, "turns": 10}

defence Ephesus
> defence Ephesus: {"city": "Ephesus", "index": 5, "points": 1, "defenders": [28, 115, 9, 81], "need": 4, "short": 0, "threats": [34, 39, 44], "spare": [], "shield_estimate": 5.0, "other": [], "counterattack": [9, 28, 81, 115], "nearby_estimates": [{"unit": 34, "attack": 6, "steps": 2, "full_moves_plain_estimate": 2, "known_land_moves_estimate": 3, "relation": "War"}, {"unit": 39, "attack": 3, "steps": 2, "full_moves_plain_estimate": 1, "known_land_moves_estimate": 1, "relation": "War"}, {"unit": 44, "attack": 3, "steps": 2, "full_moves_plain_estimate": 2, "known_land_moves_estimate": 1, "relation": "War"}], "walls": true, "terrain_defence": 2, "fortified": [28, 81], "veteran": [28, 115], "buildable_defenders": ["Infantry", "Phalanx", "Archers", "Lt. Cavalry", "Chariot", "Heavy Cavalry", "Immortals", "Companions", "+1 more; use json defence"], "building": {"name": "Phalanx", "unit_type": 3}, "price_current": 90, "turns": 9}

fleet
> fleet: {"ships": [{"ship": 13, "at": [13, 23], "capacity": 2, "moves_left": 3, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [96, 117]}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [2, 6, 7, 53, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[13, 23], [12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

budget
> budget: {"gold": 122, "tax": 29, "upkeep": 15, "estimated_net": 14, "projected_5_turns": 192, "first_priority_build_cost": 210}

e
QUESTION {"ask": "emissary", "civ": 6, "default": 0, "gold": 0, "section": "EMISSARY"} -> {'answer': 1}
[14] civ 6: PROPOSECEASE 0 -> yes
QUESTION {"ask": "emissary", "civ": 6, "default": 0, "gold": 0, "section": "PROPOSECEASE"} -> {'answer': 1}
[14] civ 6: PROPOSEPEACE 0 -> no
QUESTION {"ask": "emissary", "civ": 6, "default": 0, "gold": 0, "section": "PROPOSEPEACE"} -> {'answer': 0}
> e:   * civ 6 says CEASEFIRE 0 About { civ: None, advance: None, offered: None, rows: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] }
  * civ 6 says NOPEACE 0 About { civ: None, advance: None, offered: None, rows: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] }
  * civ 6 says NOTORIOUSSMALL 0 About { civ: None, advance: None, offered: None, rows: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] }
  * Miletus grew
  * Thebes built a unit
  * Athens built a unit
  * Pella built a unit
turn 15 Dec 334 difficulty 2 (the file's 5) barbarians 2 gold 136 tax 7 lux 3 sci 0 cities 5 units 28

fort 117
> fort 117: fortified | 117:Archers 13,23 hp 10/10 mv 0 F

buy 3
> buy 3: production-bought

c
0:Pella 2,4 size 4 food +3 sh 2 tax 6 builds Catapult 0/40 price 320 units 3 [Palace,Barracks,Granary,Temple,MarketPlace]
3:Miletus 13,23 size 3 food +3 sh 3 tax 3 builds Phalanx 30/30 price None units 3 [MarketPlace,City Walls]
5:Ephesus 12,20 size 3 food +4 sh 3 tax 4 builds Phalanx 6/30 price 76 units 4 [Barracks,MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 0/30 price 210 units 7 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 3 food +1 sh 7 tax 6 builds Diplomat 0/30 price 210 units 5 [Barracks,Granary,Temple,MarketPlace]

defence Miletus
> defence Miletus: {"city": "Miletus", "index": 3, "points": 1, "defenders": [96, 117], "need": 4, "short": 2, "threats": [34, 44, 83], "spare": [], "shield_estimate": 3.0, "other": [13], "counterattack": [13, 96], "nearby_estimates": [{"unit": 34, "attack": 6, "steps": 2, "full_moves_plain_estimate": 2, "known_land_moves_estimate": 2, "relation": "War"}, {"unit": 44, "attack": 3, "steps": 3, "full_moves_plain_estimate": 3, "known_land_moves_estimate": 2, "relation": "War"}, {"unit": 83, "attack": 2, "steps": 3, "full_moves_plain_estimate": 2, "known_land_moves_estimate": 1, "relation": "War"}], "walls": true, "terrain_defence": 2, "fortified": [96], "veteran": [], "buildable_defenders": ["Infantry", "Phalanx", "Archers", "Lt. Cavalry", "Chariot", "Heavy Cavalry", "Immortals", "Companions", "+1 more; use json defence"], "building": {"name": "Phalanx", "unit_type": 3}, "price_current": null, "turns": 0}

defence Ephesus
> defence Ephesus: {"city": "Ephesus", "index": 5, "points": 1, "defenders": [28, 115, 9, 81], "need": 4, "short": 0, "threats": [34, 44, 83], "spare": [], "shield_estimate": 5.0, "other": [], "counterattack": [9, 28, 81, 115], "nearby_estimates": [{"unit": 34, "attack": 6, "steps": 1, "full_moves_plain_estimate": 1, "known_land_moves_estimate": 1, "relation": "War"}, {"unit": 44, "attack": 3, "steps": 2, "full_moves_plain_estimate": 2, "known_land_moves_estimate": 1, "relation": "War"}, {"unit": 83, "attack": 2, "steps": 2, "full_moves_plain_estimate": 1, "known_land_moves_estimate": 1, "relation": "War"}], "walls": true, "terrain_defence": 2, "fortified": [28, 81], "veteran": [28, 115], "buildable_defenders": ["Infantry", "Phalanx", "Archers", "Lt. Cavalry", "Chariot", "Heavy Cavalry", "Immortals", "Companions", "+1 more; use json defence"], "building": {"name": "Phalanx", "unit_type": 3}, "price_current": 76, "turns": 8}

fleet
> fleet: {"ships": [{"ship": 13, "at": [13, 23], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [96, 117]}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [2, 6, 7, 53, 71, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[13, 23], [12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

budget
> budget: {"gold": 46, "tax": 29, "upkeep": 15, "estimated_net": 14, "projected_5_turns": 116, "first_priority_build_cost": null}

e
> e:   * civ 3's Catapult attacked at 12,20: beaten off, we lost []
  * Miletus built a unit
turn 16 Jan 333 difficulty 2 (the file's 5) barbarians 2 gold 60 tax 7 lux 3 sci 0 cities 5 units 29

c
0:Pella 2,4 size 4 food +3 sh 2 tax 6 builds Catapult 2/40 price 148 units 3 [Palace,Barracks,Granary,Temple,MarketPlace]
3:Miletus 13,23 size 3 food +2 sh 5 tax 3 builds Phalanx 0/30 price 210 units 4 [MarketPlace,City Walls]
5:Ephesus 12,20 size 3 food +4 sh 3 tax 4 builds Phalanx 9/30 price 64 units 4 [Barracks,MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 3/30 price 90 units 7 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 3 food +1 sh 7 tax 6 builds Diplomat 7/30 price 72 units 5 [Barracks,Granary,Temple,MarketPlace]

victory
> victory: {"turn": 16, "remaining": 134, "thresholds": {"decisive_defeat": 10, "decisive_victory": 28, "marginal_defeat": 16, "marginal_victory": 21, "protagonist": 1}, "held": 9, "target": 21, "margin": -12, "required": 12, "available_upper_bound": 30, "advice": "gain points"}

fleet
> fleet: {"ships": [{"ship": 13, "at": [13, 23], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [34, 96, 117]}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [2, 6, 7, 53, 71, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[13, 23], [12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

losses
> losses: none

turn 16 Jan 333 difficulty 2 (the file's 5) barbarians 2 gold 60 tax 7 lux 3 sci 0 cities 5 units 29
0:Pella 2,4 size 4 food +3 sh 2 tax 6 builds Catapult 2/40 price 148 units 3 [Palace,Barracks,Granary,Temple,MarketPlace]
3:Miletus 13,23 size 3 food +2 sh 5 tax 3 builds Phalanx 0/30 price 210 units 4 [MarketPlace,City Walls]
5:Ephesus 12,20 size 3 food +4 sh 3 tax 4 builds Phalanx 9/30 price 64 units 4 [Barracks,MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 3/30 price 90 units 7 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 3 food +1 sh 7 tax 6 builds Diplomat 7/30 price 72 units 5 [Barracks,Granary,Temple,MarketPlace]
107:Infantry* 2,4 hp 10/10 mv 1 F
51:Phalanx* 2,4 hp 10/10 mv 1
120:Catapult* 2,4 hp 10/10 mv 1
92:Infantry 4,4 hp 10/10 mv 1
108:Phalanx* 3,5 hp 10/10 mv 1
78:Companions* 3,5 hp 10/10 mv 2 F
4:Archers* 8,6 hp 10/10 mv 1
5:Phalanx* 9,7 hp 10/10 mv 1
3:Catapult* 9,7 hp 10/10 mv 1
93:Infantry* 2,14 hp 10/10 mv 1
94:Infantry* 2,14 hp 10/10 mv 1
8:Archers* 2,14 hp 10/10 mv 1
1:Diplomat 2,14 hp 10/10 mv 2
26:Diplomat 2,14 hp 10/10 mv 2
7:Phalanx* 4,20 hp 10/10 mv 1
53:Phalanx* 4,20 hp 10/10 mv 1
109:Phalanx* 4,20 hp 10/10 mv 1
6:Lt. Cavalry* 4,20 hp 10/10 mv 2
14:Trireme 4,20 hp 10/10 mv 3
2:Diplomat 4,20 hp 10/10 mv 2
71:Diplomat 4,20 hp 10/10 mv 2
9:Phalanx 12,20 hp 10/10 mv 1
28:Phalanx* 12,20 hp 10/10 mv 1 F
115:Phalanx* 12,20 hp 10/10 mv 1
81:Heavy Cavalry 12,20 hp 10/10 mv 2 F
96:Infantry 13,23 hp 10/10 mv 1 F
34:Phalanx 13,23 hp 10/10 mv 1
117:Archers 13,23 hp 10/10 mv 1 F
13:Trireme 13,23 hp 10/10 mv 3
44:Phalanx 13,17 hp 10/10 civ 2
40:Chariot 14,18 hp 10/10 civ 3
83:Lt. Cavalry 15,19 hp 10/10 civ 3
80:Lt. Cavalry 14,24 hp 10/10 civ 6

```

Reply with the node, first preventable mistake, alternate hand orders, expected outcome by a named turn, cost and stop condition.

# Practice review · alexander-prince / walls-miletus-quote

Can the walls reserve pay the actual Miletus quote after a second identical Ephesus guard purchase?

Source alex-convoy-31501 · Parent walls-coast-t12
Engine ebcf3c06 · Seed 31501
Visible state a0b8c0f2df428d926190daf940b073f739fd0ddb19ce6ccdadc843c615d3afcb

`python3 tools/practice.py alexander-prince show walls-miletus-quote`

```text
buy 5
> buy 5: production-bought

m 13 9,15
> m 13 9,15: moved | 13:Trireme 9,15 hp 10/10 mv 2

m 13 10,16
> m 13 10,16: moved | 13:Trireme 10,16 hp 10/10 mv 1

m 13 9,17
> m 13 9,17: moved | 13:Trireme 9,17 hp 10/10 mv 0

c
0:Pella 2,4 size 4 food +3 sh 3 tax 6 builds Catapult 33/40 price 16 units 2 [Palace,Barracks,Granary,Temple,MarketPlace]
5:Ephesus 12,20 size 3 food +4 sh 3 tax 4 builds Phalanx 30/30 price None units 3 [Barracks,MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 21/30 price 22 units 6 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 2 food +2 sh 7 tax 3 builds City Walls 42/80 price 76 units 2 [Barracks,Granary,Temple,MarketPlace,City Walls]

f
44:Phalanx* 13,17 hp 4/10 civ 2
47:Chariot 14,18 hp 10/10 civ 3
45:Phalanx* 15,21 hp 6/10 civ 2
96:Infantry 13,23 hp 10/10 civ 2

garrisons
> garrisons: {"city": "Ephesus", "index": 5, "points": 1, "defenders": [95, 25, 81], "need": 4, "short": 1, "threats": [44, 45, 47, 96], "spare": [], "shield_estimate": 4.5, "other": [], "counterattack": [25, 81, 95]}
{"city": "Pella", "index": 0, "points": 3, "defenders": [107, 51], "need": 2, "short": 0, "threats": [], "spare": [], "shield_estimate": 4.5, "other": [], "counterattack": [51, 107]}
{"city": "Athens", "index": 10, "points": 3, "defenders": [6, 7, 53, 109], "need": 2, "short": 0, "threats": [], "spare": [53, 109], "shield_estimate": 6.0, "other": [2, 14], "counterattack": [6, 7, 14, 53, 109]}
{"city": "Thebes", "index": 24, "points": 1, "defenders": [93, 8], "need": 2, "short": 0, "threats": [], "spare": [], "shield_estimate": 4.5, "other": [], "counterattack": [8, 93]}

fleet
> fleet: {"ships": [{"ship": 13, "at": [9, 17], "capacity": 2, "moves_left": 0, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [1, 9]}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [2, 6, 7, 53, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

budget
> budget: {"gold": 77, "tax": 23, "upkeep": 14, "estimated_net": 9, "projected_5_turns": 122, "first_priority_build_cost": null}

e
> e:   * Ephesus built a unit
turn 13 Oct 334 difficulty 2 (the file's 5) barbarians 2 gold 86 tax 7 lux 3 sci 0 cities 4 units 23

m 13 9,19
> m 13 9,19: moved | 13:Trireme 9,19 hp 10/10 mv 2

m 13 10,20
> m 13 10,20: moved | 13:Trireme 10,20 hp 10/10 mv 1

m 13 12,20
> m 13 12,20: moved | 13:Trireme 12,20 hp 10/10 mv 0

f
44:Phalanx* 13,17 hp 4/10 civ 2
83:Lt. Cavalry 14,18 hp 10/10 civ 3
45:Phalanx* 14,20 hp 6/10 civ 2
96:Infantry 13,23 hp 10/10 civ 2

garrisons
> garrisons: {"city": "Athens", "index": 10, "points": 3, "defenders": [6, 7, 53, 109], "need": 3, "short": 0, "threats": [45], "spare": [109], "shield_estimate": 6.0, "other": [2, 14], "counterattack": [6, 7, 14, 53, 109]}
{"city": "Ephesus", "index": 5, "points": 1, "defenders": [95, 25, 116, 9, 81], "need": 4, "short": 0, "threats": [44, 45, 83, 96], "spare": [81], "shield_estimate": 7.0, "other": [1, 13], "counterattack": [9, 25, 81, 95, 116]}
{"city": "Pella", "index": 0, "points": 3, "defenders": [107, 51], "need": 2, "short": 0, "threats": [], "spare": [], "shield_estimate": 4.5, "other": [], "counterattack": [51, 107]}
{"city": "Thebes", "index": 24, "points": 1, "defenders": [93, 8], "need": 2, "short": 0, "threats": [], "spare": [], "shield_estimate": 4.5, "other": [], "counterattack": [8, 93]}

fleet
> fleet: {"ships": [{"ship": 13, "at": [12, 20], "capacity": 2, "moves_left": 0, "special_cargo": false, "adjacent_danger": true, "escorts": [], "co_located_land": [1, 9, 25, 81, 95, 116]}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [2, 6, 7, 53, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

budget
> budget: {"gold": 86, "tax": 23, "upkeep": 14, "estimated_net": 9, "projected_5_turns": 131, "first_priority_build_cost": null}

e
> e:   * civ 2's Phalanx attacked at 12,20: beaten off, we lost []
turn 14 Nov 334 difficulty 2 (the file's 5) barbarians 2 gold 95 tax 7 lux 3 sci 0 cities 4 units 23

sentry 1
> sentry 1: sentried | 1:Diplomat 12,20 hp 10/10 mv 2 sleeps

m 13 12,22
> m 13 12,22: moved | 13:Trireme 12,22 hp 10/10 mv 2

price 1 3
> price 1 3: Poor { price: 348 }

fleet
> fleet: {"ships": [{"ship": 13, "at": [12, 22], "capacity": 2, "moves_left": 6, "special_cargo": false, "adjacent_danger": true, "escorts": [], "co_located_land": [1]}, {"ship": 14, "at": [4, 20], "capacity": 2, "moves_left": 9, "special_cargo": false, "adjacent_danger": false, "escorts": [], "co_located_land": [2, 6, 7, 53, 109]}], "cargo": "assignment to individual ships unknown", "ports": [[12, 20], [4, 20], [2, 14]], "no_visible_lift": []}

f
44:Phalanx* 13,17 hp 4/10 civ 2
79:Catapult 14,18 hp 10/10 civ 3
83:Lt. Cavalry 15,19 hp 10/10 civ 3
96:Infantry 13,23 hp 10/10 civ 2
45:Archers 13,23 hp 10/10 civ 2

s
turn 14 Nov 334 difficulty 2 (the file's 5) barbarians 2 gold 95 tax 7 lux 3 sci 0 cities 4 units 23
[{"civ": 2, "name": "Independent Greeks", "relation": "War", "talks": true}, {"civ": 3, "name": "Persians", "relation": "War", "talks": true}, {"civ": 4, "name": "Indians", "relation": "Unspecified", "talks": false}, {"civ": 5, "name": "Egyptians", "relation": "War", "talks": true}, {"civ": 6, "name": "Phoenicians", "relation": "War", "talks": true}, {"civ": 7, "name": "Thracians and Allies", "relation": "Peace", "talks": false}]

budget
> budget: {"gold": 95, "tax": 23, "upkeep": 14, "estimated_net": 9, "projected_5_turns": 140, "first_priority_build_cost": null}

c
0:Pella 2,4 size 4 food +3 sh 3 tax 6 builds Catapult 39/40 price 2 units 2 [Palace,Barracks,Granary,Temple,MarketPlace]
5:Ephesus 12,20 size 3 food +4 sh 3 tax 4 builds Phalanx 3/30 price 90 units 5 [Barracks,MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 27/30 price 6 units 6 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 2 food +2 sh 7 tax 3 builds City Walls 56/80 price 48 units 2 [Barracks,Granary,Temple,MarketPlace,City Walls]

victory
> victory: {"turn": 14, "remaining": 136, "thresholds": {"decisive_defeat": 10, "decisive_victory": 28, "marginal_defeat": 16, "marginal_victory": 21, "protagonist": 1}, "held": 8, "target": 21, "margin": -13, "required": 13, "available_upper_bound": 30, "advice": "gain points"}

turn 14 Nov 334 difficulty 2 (the file's 5) barbarians 2 gold 95 tax 7 lux 3 sci 0 cities 4 units 23
0:Pella 2,4 size 4 food +3 sh 3 tax 6 builds Catapult 39/40 price 2 units 2 [Palace,Barracks,Granary,Temple,MarketPlace]
5:Ephesus 12,20 size 3 food +4 sh 3 tax 4 builds Phalanx 3/30 price 90 units 5 [Barracks,MarketPlace,City Walls]
10:Athens 4,20 size 5 food +2 sh 3 tax 10 builds Diplomat 27/30 price 6 units 6 [Granary,Temple,MarketPlace,Courthouse,City Walls,Oracle]
24:Thebes 2,14 size 2 food +2 sh 7 tax 3 builds City Walls 56/80 price 48 units 2 [Barracks,Granary,Temple,MarketPlace,City Walls]
107:Infantry* 2,4 hp 10/10 mv 1 F
51:Phalanx* 2,4 hp 10/10 mv 1
92:Infantry 4,4 hp 10/10 mv 1
108:Phalanx* 3,5 hp 10/10 mv 1
78:Companions* 3,5 hp 10/10 mv 2 F
4:Archers* 8,6 hp 10/10 mv 1
5:Phalanx* 9,7 hp 10/10 mv 1
3:Catapult* 9,7 hp 10/10 mv 1
93:Infantry* 2,14 hp 10/10 mv 1
8:Archers* 2,14 hp 10/10 mv 1
7:Phalanx* 4,20 hp 10/10 mv 1
53:Phalanx* 4,20 hp 10/10 mv 1
109:Phalanx* 4,20 hp 10/10 mv 1
6:Lt. Cavalry* 4,20 hp 10/10 mv 2
14:Trireme 4,20 hp 10/10 mv 3
2:Diplomat 4,20 hp 10/10 mv 2
95:Infantry 12,20 hp 10/10 mv 1 F
9:Phalanx 12,20 hp 10/10 mv 1
25:Phalanx* 12,20 hp 10/10 mv 1 F
116:Phalanx* 12,20 hp 10/10 mv 1
81:Heavy Cavalry 12,20 hp 10/10 mv 2 F
13:Trireme 12,22 hp 10/10 mv 2
1:Diplomat 12,22 hp 10/10 mv 2 sleeps
44:Phalanx* 13,17 hp 4/10 civ 2
79:Catapult 14,18 hp 10/10 civ 3
83:Lt. Cavalry 15,19 hp 10/10 civ 3
96:Infantry 13,23 hp 10/10 civ 2
45:Archers 13,23 hp 10/10 civ 2

```

Reply with the node, first preventable mistake, alternate hand orders, expected outcome by a named turn, cost and stop condition.

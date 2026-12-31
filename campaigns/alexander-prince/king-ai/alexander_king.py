"""Macedonian King player, trained on the hand opening and its campaign route."""
import json
from pathlib import Path

from alexander import (
    ANCYRA, ATHENS, CIV, EPHESUS, GAZA, HALICARNASSUS, MEMPHIS, MILETUS, PELLA,
    PELUSIUM, SARDIS, SCENARIO, THEBES, TYRE, Macedon,
)
from skills import LAND, OCEAN

GUN, SHIP, ENVOY, FOOT = 23, 32, 46, 2
WALLS, BARRACKS, TEMPLE, COURT, MARKET = 8, 2, 4, 7, 5
HOME = (PELLA, ATHENS, THEBES)
LANDINGS = {TYRE: ((27, 35), (28, 36)), PELUSIUM: ((16, 50), (15, 51))}
AEGEAN = [THEBES, (4, 14), (6, 14), (7, 15), (9, 15), (10, 16),
          (9, 17), (9, 19), (10, 20), EPHESUS]
SEA_ROUTES = {
    EPHESUS: AEGEAN,
    THEBES: AEGEAN[::-1],
    (27, 35): [HALICARNASSUS, (13, 29), (14, 30), (16, 30), (18, 30), (19, 29),
               (21, 29), (22, 30), (24, 30), (26, 30), (26, 32), (26, 34), (27, 35)],
    (24, 46): [TYRE, (27, 39), (26, 40), (25, 41), (25, 43), (25, 45), (24, 46)],
    (16, 50): [GAZA, (23, 47), (22, 48), (20, 48), (18, 48), (17, 49), (16, 50)],
}
ROAD = {
    MILETUS: ((13, 21), (13, 21)),
    HALICARNASSUS: ((12, 26), (12, 26)),
    ANCYRA: ((18, 16), (20, 16)),
    MEMPHIS: ((17, 55), (17, 57)),
    GAZA: ((27, 45), (26, 46)),
    PELUSIUM: ((20, 50), (18, 50)),
    SARDIS: ((12, 16), (12, 16)),
    EPHESUS: ((12, 18), (12, 18)),
}


class King(Macedon):
    def play(self):
        self.opening_orders = json.loads(Path(__file__).with_name("opening.json").read_text())
        self.rule.update(honest=False, tribute=0, sally=.84)
        self.convoys = {}
        self.last_cities = set()
        self.began = {"cities": []}
        return super().play()

    def turn(self):
        t = self.state["turn"]
        holdings = {c["name"] for c in self.cities}
        if holdings != self.last_cities:
            points = sum(self.objectives().get(self.at(c), 0) for c in self.cities)
            self.began["cities"].append([t, points, sorted(holdings - self.last_cities),
                                        sorted(self.last_cities - holdings)])
            self.last_cities = holdings
        if t <= len(self.opening_orders):
            self.open_coast(t)
            if t == len(self.opening_orders):
                self.offer_peace(6)
            return
        self.rule["honest"] = True
        self.blocked.clear()
        self.tally()
        self.counterfire()
        self.reinforce_ports()
        if t >= 28 and self.state["civ"]["luxury"] < 4 and any(c["disorder"] for c in self.cities):
            self.act("rates", tax=6, science=0)
            self.look()
        self.quiet()
        if t % 5 == 0:
            self.busy()
        self.fund_revolts(t)
        self.send_fleet()
        self.campaign_route(t)
        self.produce(t)
        for c in self.cities:
            for u in self.guards_at(self.at(c)):
                self.fortify(u)
        self.messages.clear()
        if t % 10 == 0:
            self.note(f"fleet {[(s['id'], self.at(s), self.convoys.get(s['id'])) for s in self.ships()]}")

    def open_coast(self, turn):
        """Use the hand formation for eight days, with live positions and diplomacy."""
        for recipe in self.opening_orders[turn - 1]:
            args = dict(recipe)
            action = args.pop("action")
            if "unit" in args:
                key, kind, x, y = args["unit"]
                actor = next((u for u in self.units if u["id"] == key and
                              u["type"] == kind and self.at(u) == (x, y)), None)
                if not actor:
                    continue
                args["unit"] = actor["index"]
            if "city" in args:
                p = tuple(args["city"])
                city = self.foreign_city_at(p) if action == "incite" else self.city_at(p)
                if not city:
                    continue
                args["city"] = city["index"]
            if action == "incite":
                self.revolt(p, actor)
            else:
                self.act(action, **args)

    def gold(self):
        return self.state["civ"]["gold"]

    def live(self, u):
        return next((a for a in self.units if a["id"] == u["id"]), None)

    def group(self, p, kind):
        return [u for u in self.here(p) if u["type"] == kind]

    def guards_at(self, p):
        return [u for u in self.here(p, LAND)
                if u["type"] != GUN and self.kind(u)["attack"]]

    def counterfire(self):
        for c in self.cities:
            p = self.at(c)
            for q in self.around(p):
                if self.foreign_city_at(q) or self.terrain(q) == OCEAN:
                    continue
                while self.enemies_at(q):
                    gun = next((u for u in self.group(p, GUN) if u["moves_left"] >= self.parts
                                and (self.odds(u, q) or 0) >= .78), None)
                    if not gun or not self.attack(gun, q):
                        break

    def reinforce_ports(self):
        for port, source, floor in ((ATHENS, THEBES, 4), (HALICARNASSUS, MILETUS, 4),
                                    (MILETUS, EPHESUS, 3), (PELUSIUM, GAZA, 4)):
            if not self.city_at(port) or not self.city_at(source):
                continue
            guns = self.group(port, GUN)
            reserve = 1 if source != GAZA else 2
            for u in self.group(source, GUN)[reserve:reserve + max(0, floor - len(guns))]:
                self.go(u, port)
            guards = self.guards_at(port)
            for u in self.guards_at(source)[2:2 + max(0, 3 - len(guards))]:
                self.go(u, port)
        if self.city_at(TYRE):
            for u in self.here((28, 36), LAND):
                self.go(u, TYRE)
            for u in self.group(HALICARNASSUS, GUN)[2:5]:
                if self.apart(self.at(u), TYRE) <= 12:
                    self.go(u, TYRE)

    def healthy(self, u):
        return u["hp"] * 4 >= u["hp_most"] * 3

    def revolt(self, target, envoy, reserve=30):
        city = self.foreign_city_at(target)
        if not (city and envoy and envoy["moves_left"] and self.apart(self.at(envoy), target) == 1):
            return False
        args = {"city": city["index"], "unit": envoy["index"]}
        price = self.act("price", **args).get("price")
        if self.state["turn"] % 5 == 0:
            self.note(f"{city['name']} quote {price}, treasury {self.gold()}")
        if price is None or price > self.gold() - reserve:
            return False
        if self.act("incite", **args).get("ok"):
            self.look()
            self.note(f"Paid {price} for {self.city_at(target)['name']}")
            return True
        return False

    def fund_revolts(self, turn):
        targets = {SARDIS: (12, 16), EPHESUS: (10, 20), MILETUS: (13, 21),
                   HALICARNASSUS: (12, 26), GAZA: (24, 46)}
        if self.city_at(EPHESUS) and self.city_at(SARDIS):
            if self.city_at(HALICARNASSUS) and turn >= 65:
                targets[ANCYRA] = (21, 17)
            if self.city_at(PELUSIUM) and turn >= 90:
                targets[MEMPHIS] = (17, 57)
        for target, approach in targets.items():
            if self.city_at(target):
                if target == GAZA:
                    for ship in self.ships():
                        if self.at(ship) == approach:
                            self.go(ship, target)
                continue
            if target == GAZA and not self.city_at(TYRE):
                continue
            for envoy in (u for u in self.units if u["type"] == ENVOY):
                if not self.revolt(target, envoy, reserve=0 if turn < 17 else 45):
                    if (target in (SARDIS, EPHESUS, MILETUS, HALICARNASSUS) and self.at(envoy)[0] >= 10 and
                            self.terrain(self.at(envoy)) != OCEAN and
                            self.apart(self.at(envoy), approach) <= 4 and
                            (target in (SARDIS, EPHESUS) or self.gold() >= 260)):
                        self.go(envoy, approach)
                    if (target == ANCYRA and self.gold() >= 500 and
                            self.apart(self.at(envoy), approach) <= 7):
                        self.go(envoy, approach)
                    continue
                break

    def prepare(self, city, kind, reserve=None, improvement=False):
        key = "improvement" if improvement else "unit_type"
        options = "improvements" if improvement else "units"
        if kind not in city["can_build"][options]:
            return
        if (city["building"] or {}).get(key) != kind:
            r = self.act("build", city=city["index"], **{key: kind})
            if not r.get("ok"):
                return
            city = r["city"]
        if reserve is not None and city["price"] and self.gold() >= city["price"] + reserve:
            self.act("buy", city=city["index"])

    def produce(self, turn):
        ships = len(self.ships())
        west = next((p for p in (MILETUS, HALICARNASSUS) if not self.city_at(p)), None)
        order = (TYRE, GAZA, PELUSIUM, EPHESUS, SARDIS, MILETUS, HALICARNASSUS)
        if turn in (10, 11) and self.city_at(EPHESUS) and self.city_at(SARDIS):
            for p in (SARDIS, EPHESUS) if turn == 10 else (PELLA, ATHENS):
                city = self.city_at(p)
                if city and any(i["id"] == 3 for i in city["improvements"]):
                    self.act("sell", city=city["index"], improvement=3)
        for c in sorted(self.cities, key=lambda city: order.index(self.at(city)) if self.at(city) in order else len(order)):
            p = self.at(c)
            imps = {i["id"] for i in c["improvements"]}
            guards, guns = len(self.guards_at(p)), len(self.group(p, GUN))
            threatened = any(self.foes_at(q) for q in self.around(p))
            east_port = self.city_at(EPHESUS) or self.city_at(SARDIS)
            reserve = 330 if not east_port else 45
            funding_gaza = self.city_at(TYRE) and not self.city_at(GAZA)
            if funding_gaza and (p != TYRE or not threatened):
                reserve = 540
            need = 3 if p in (TYRE, GAZA, MEMPHIS) else 2
            if p == THEBES:
                need = 4
            if p == ATHENS:
                need = 4
            if guards < 1:
                self.prepare(c, FOOT, 0)
            elif p in (EPHESUS, SARDIS) and west and guns < 4 and BARRACKS in imps:
                self.prepare(c, GUN, 35)
            elif p == TYRE and guns < 3 and threatened:
                self.prepare(c, GUN, 25)
            elif WALLS not in imps:
                self.prepare(c, WALLS, reserve if (threatened or p in HOME) else 160, True)
            elif p == ATHENS and not guns:
                self.prepare(c, GUN, 35)
            elif guards < need:
                self.prepare(c, FOOT, reserve if threatened else None)
            elif BARRACKS not in imps:
                self.prepare(c, BARRACKS, reserve + 70, True)
            elif c["disorder"] or c["specialists"] and TEMPLE not in imps:
                if TEMPLE not in imps:
                    self.prepare(c, TEMPLE, reserve + 50, True)
            elif p == ANCYRA and COURT not in imps:
                self.prepare(c, COURT, reserve, True)
            elif funding_gaza and p == TYRE and not self.group(p, ENVOY) and not any(
                trip[0] == (24, 46) for trip in self.convoys.values()
            ):
                self.prepare(c, ENVOY, 75)
            elif p == HALICARNASSUS and not self.city_at(TYRE) and guns < 4:
                self.prepare(c, GUN, 35)
            elif p == EPHESUS and not self.city_at(SARDIS) and not self.group(p, ENVOY):
                self.prepare(c, ENVOY, 280)
            elif p == SARDIS and not self.city_at(ANCYRA) and turn >= 50 and not self.group(p, ENVOY):
                self.prepare(c, ENVOY, 320)
            elif (p == ATHENS and ships < 3 or p in (HALICARNASSUS, GAZA) and ships < 5
                  or p in (THEBES, EPHESUS) and ships < 2):
                self.prepare(c, SHIP, max(90, reserve))
                ships += 1
            elif p in (PELLA, THEBES) and c["shields"] <= c["support"] + 1 and c["size"] < 8:
                if MARKET not in imps:
                    self.prepare(c, MARKET, None, True)
                else:
                    self.prepare(c, FOOT)
            elif p in (PELLA, THEBES, ATHENS) and guns >= 3 and not west and self.city_at(TYRE):
                self.prepare(c, MARKET if MARKET not in imps else FOOT, None, MARKET not in imps)
            else:
                self.prepare(c, GUN, (reserve if threatened or p in (GAZA, PELUSIUM, SARDIS)
                                      else reserve + 120) if guns < 4 and p not in HOME else None)

    def lift(self, ship, target, port, passengers):
        if not passengers or not ship["moves_left"]:
            return
        self.embark(ship, passengers)
        self.convoys[ship["id"]] = (target, port, tuple(u["id"] for u in passengers))
        self.navigate(ship, target)

    def navigate(self, ship, dest):
        if not ship or not ship["moves_left"] or self.at(ship) == dest:
            return
        before = self.at(ship)
        route = SEA_ROUTES.get(dest, ())
        if before in route:
            for p in route[route.index(before) + 1:]:
                ship = self.live(ship)
                if not ship or not ship["moves_left"]:
                    return
                if not self.act("move", unit=ship["index"], to=list(p)).get("ok"):
                    break
            ship = self.live(ship)
            if not ship or self.at(ship) != before:
                return
        ship = self.hug(ship, dest)
        if ship and self.at(ship) == before:
            self.go(ship, dest)

    def sail_to_beach(self, ships, target):
        sea, beach = LANDINGS[target]
        candidates = [s for s in ships if self.apart(self.at(s), beach) == 1]
        cargo = [u for s in candidates for u in self.cargo(s)]
        cargo = sorted({u["id"]: u for u in cargo}.values(), key=lambda u: u["type"] == GUN)
        fleet_present = sum(u["type"] == GUN for u in cargo)
        stranded = self.here(beach, LAND)
        if self.foes_at(beach):
            # Land around an occupied beach. A land unit cannot attack from its transport.
            pick = next((p for p in self.around(sea) if self.terrain(p) not in (None, OCEAN)
                         and not self.foes_at(p) and not self.foreign_city_at(p)), None)
            if pick is None:
                return
            beach = pick
        if fleet_present >= 3 or stranded or self.city_at(target):
            for u in cargo:
                u = self.live(u)
                if u and self.apart(self.at(u), beach) == 1 and u["moves_left"]:
                    self.act("move", unit=u["index"], to=list(beach), sure=True)
        for ship in candidates:
            _, _, passengers = self.convoys[ship["id"]]
            if not any(u["id"] in passengers for u in self.cargo(ship)):
                self.convoys.pop(ship["id"], None)
        people = self.here(beach, LAND)
        for u in people:
            if u["type"] == GUN and u["moves_left"] >= self.parts:
                threat = next((p for p in self.around(beach) if p != target and
                               any(e["type"] == GUN for e in self.foes_at(p)) and
                               (self.odds(u, p) or 0) >= .78), None)
                if threat:
                    self.attack(u, threat, sure=True)
        self.storm_from(target, beach, beach, people, 1)
        if beach != LANDINGS[target][1]:
            landing = LANDINGS[target][1]
            for u in people:
                self.advance_to(u, landing)
        if self.city_at(target):
            for u in self.here(beach, LAND):
                self.go(u, target)

    def send_fleet(self):
        ships = self.ships()
        self.convoys = {k: v for k, v in self.convoys.items() if any(s["id"] == k for s in ships)}
        self.sail_to_beach([s for s in ships if self.convoys.get(s["id"], [None])[0] == LANDINGS[TYRE][0]], TYRE)
        self.sail_to_beach([s for s in ships if self.convoys.get(s["id"], [None])[0] == LANDINGS[PELUSIUM][0]], PELUSIUM)
        if self.city_at(TYRE) and not self.city_at(GAZA):
            port, dest, kind = TYRE, (24, 46), ENVOY
        elif self.city_at(GAZA) and not self.city_at(PELUSIUM):
            port, dest, kind = GAZA, LANDINGS[PELUSIUM][0], GUN
        elif self.city_at(HALICARNASSUS) and not self.city_at(TYRE):
            port, dest, kind = HALICARNASSUS, LANDINGS[TYRE][0], GUN
        else:
            east_port = EPHESUS if self.city_at(EPHESUS) else SARDIS if self.city_at(SARDIS) else None
            port, dest, kind = THEBES, east_port or (10, 16), GUN

        # Home-built catapults bring veteran firepower to the first Asian port.
        for u in list(self.units):
            p = self.at(u)
            if u["type"] == GUN and p != THEBES and p[0] < 6 and p[1] < 21 and self.city_at(THEBES):
                if not self.city_at(p) or len(self.group(p, GUN)) > 1:
                    self.go(u, THEBES)
        idle = [s for s in ships if s["id"] not in self.convoys]
        for s in ships:
            s = self.live(s)
            if not s:
                continue
            p = self.at(s)
            mission = self.convoys.get(s["id"])
            if mission:
                water, origin, passengers = mission
                living = {u["id"] for u in self.cargo(s)} & set(passengers)
                if p == water:
                    if self.city_at(water):
                        for u in self.cargo(s):
                            if u["id"] in living:
                                self.act("wake", unit=u["index"])
                        del self.convoys[s["id"]]
                    elif water == (24, 46) and not living:
                        del self.convoys[s["id"]]
                elif not living and p != origin:
                    del self.convoys[s["id"]]
                else:
                    self.navigate(s, water)
                continue
            if not self.city_at(port):
                continue
            # One cross-Aegean shuttle keeps reinforcement flowing when the campaign moves south.
            if port != THEBES and len(idle) >= 4 and s["id"] == min(u["id"] for u in idle):
                self.shuttle(s, THEBES, EPHESUS)
                continue
            if dest not in (LANDINGS[TYRE][0], LANDINGS[PELUSIUM][0], (24, 46)):
                self.shuttle(s, port, dest)
                continue
            if p != port:
                self.navigate(s, port)
                continue
            if kind == ENVOY:
                if not any(m[0] == dest for m in self.convoys.values()):
                    self.lift(s, dest, port, self.group(port, ENVOY)[:1])
                continue
            guns = [u for u in self.group(port, GUN) if self.healthy(u)]
            guards = self.guards_at(port)
            already = sum(m[0] == dest for m in self.convoys.values())
            waiting = sum(self.at(a) == port and a["moves_left"] and a["id"] not in self.convoys for a in self.ships())
            # Three guns and at least one escort across two hulls, with a gun left in port.
            if already == 0 and waiting >= 2 and len(guns) >= 3 and len(guards) >= 2:
                self.lift(s, dest, port, [guns[0], guards[-1]])
            elif already == 1 and len(guns) >= 2:
                self.lift(s, dest, port, guns[:2])

    def shuttle(self, ship, port, dest):
        p = self.at(ship)
        if p == port:
            guns = self.group(port, GUN)
            envoys = self.group(port, ENVOY)
            if not self.city_at(dest):
                envoy = next(iter(envoys), None)
                if envoy:
                    self.lift(ship, dest, port, [envoy] + guns[:1])
                return
            if len(guns) > 1:
                self.lift(ship, dest, port, guns[1:3])
        elif self.cargo(ship) and self.terrain(p) == OCEAN:
            self.navigate(ship, dest)
        elif self.group(port, GUN) or self.group(port, ENVOY):
            self.navigate(ship, port)

    def campaign_route(self, turn):
        for target, sources in (
            (ATHENS, (THEBES,)), (SARDIS, (EPHESUS,)), (EPHESUS, (SARDIS, MILETUS)),
            (MILETUS, (EPHESUS, SARDIS)), (HALICARNASSUS, (MILETUS, EPHESUS)),
            (ANCYRA, (SARDIS,)), (GAZA, (TYRE,)), (PELUSIUM, (GAZA,)),
            (MEMPHIS, (PELUSIUM, GAZA)),
        ):
            if self.city_at(target) or not any(self.city_at(p) for p in sources):
                continue
            if target == ANCYRA and not self.city_at(HALICARNASSUS):
                continue
            if target == GAZA and not self.city_at(TYRE):
                continue
            if target == PELUSIUM and not self.city_at(GAZA):
                continue
            if target == MEMPHIS and not self.city_at(PELUSIUM):
                continue
            camp, fire = ((3, 19), (3, 19)) if target == ATHENS else ROAD[target]
            near = set(self.around(camp)) | {camp, fire}
            if target == ANCYRA:
                near.add((16, 16))
            group = [u for u in self.units if self.at(u) in near and
                     (u["type"] == GUN or u in self.guards_at(self.at(u))) and not self.city_at(self.at(u))]
            guns = [u for u in group if u["type"] == GUN]
            guards = [u for u in group if u["type"] != GUN]
            for p in sources:
                if not self.city_at(p):
                    continue
                keep_guns = 1 if p != TYRE else 2
                keep_guards = 1 if p in (EPHESUS, PELUSIUM, SARDIS) else 2
                ready = [u for u in self.group(p, GUN) if self.healthy(u)]
                guns += ready[keep_guns:keep_guns + max(0, 5 - len(guns))]
                ready = self.guards_at(p)
                guards += ready[keep_guards:keep_guards + max(0, 2 - len(guards))]
            threshold = 3 if target == MEMPHIS else 2
            if len(guns) < threshold or not guards:
                continue
            party = sorted(guards, key=lambda u: not self.healthy(u)) + guns
            for u in party:
                if target == ANCYRA and self.at(u) in (SARDIS, (16, 16), camp):
                    route = (SARDIS, (16, 16), camp, fire)
                    for step in route[route.index(self.at(u)) + 1:]:
                        self.advance_to(u, step)
                        live = self.live(u)
                        if not live or self.at(live) != step:
                            break
                elif self.at(u) not in (camp, fire):
                    self.advance_to(u, camp)
            self.storm_from(target, camp, fire, party, threshold)
            for u in guards:
                u = self.live(u)
                if u and self.at(u) in (camp, fire):
                    self.fortify(u)

    def advance_to(self, u, dest):
        u = self.live(u)
        if not u or self.at(u) == dest or not u["moves_left"]:
            return
        if self.apart(self.at(u), dest) == 1 and self.foes_at(dest):
            if u["type"] == GUN and (self.odds(u, dest) or 0) >= .7:
                self.attack(u, dest, sure=True)
            return
        self.go(u, dest)

    def storm_from(self, target, camp, fire, party, threshold):
        if self.city_at(target) or self.apart(fire, target) != 1:
            return
        live = [self.live(u) for u in party]
        live = [u for u in live if u and u["moves_left"] and self.at(u) in (camp, fire)]
        guns = [u for u in live if u["type"] == GUN and self.healthy(u)]
        guards = [u for u in live if u["type"] != GUN and self.kind(u)["attack"]]
        if not guards:
            return
        defenders = len(self.foes_at(target))
        if defenders and len(guns) < min(threshold, defenders + 1):
            return
        for u in sorted(guns, key=lambda u: (-u["moves_left"], not u["veteran"])):
            if not self.foes_at(target):
                break
            if self.at(u) != fire:
                self.advance_to(u, fire)
            u = self.live(u)
            if u and self.at(u) == fire and u["moves_left"] and (self.odds(u, target) or 0) >= .60:
                self.attack(u, target, sure=True)
        if self.foes_at(target):
            if camp != fire:
                for u in guns:
                    self.advance_to(u, camp)
            return
        for u in guards:
            self.advance_to(u, fire)
            u = self.live(u)
            if u and self.at(u) == fire and u["moves_left"]:
                self.act("move", unit=u["index"], to=list(target), sure=True)
                if self.city_at(target):
                    for gun in guns:
                        self.advance_to(gun, target)
                    return


PLAYER = King

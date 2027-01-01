"""Macedonian King player, trained on the hand opening and its campaign route."""
import json
import re
from pathlib import Path

from alexander import (
    ANCYRA, ATHENS, CIV, EPHESUS, GAZA, HALICARNASSUS, MEMPHIS, MILETUS, PELLA,
    PELUSIUM, SARDIS, SCENARIO, THEBES, TYRE, Macedon,
)
from skills import LAND, OCEAN

GUN, SHIP, ENVOY, FOOT = 23, 32, 46, 2
INDUSTRIAL_SABOTAGE = 3
WALLS, BARRACKS, TEMPLE, COURT, MARKET = 8, 2, 4, 7, 5
CARIA_HARBOR = (11, 29)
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
        self.egypt_post = {}
        self.forward = {}
        self.nile_column = set()
        self.tyre_shuttle = None
        self.ready_to_hold = False
        self.sardis_envoy = None
        self.tyre_since = None
        self.carian_column = set()
        self.caria_recovery = False
        self.gaza_quote = 0
        self.carian_quote = 0
        self.carian_incitement = True
        self.last_cities = set()
        self.began = {"cities": []}
        return super().play()

    def turn(self):
        t = self.state["turn"]
        points = sum(self.objectives().get(self.at(c), 0) for c in self.cities)
        holdings = {c["name"] for c in self.cities}
        if holdings != self.last_cities:
            self.began["cities"].append([t, points, sorted(holdings - self.last_cities),
                                        sorted(self.last_cities - holdings)])
            self.last_cities = holdings
        if t <= len(self.opening_orders):
            if t == 3 and self.foes_at((12, 16)):
                self.flank_sardis()
            elif self.sardis_envoy is not None and not self.city_at(SARDIS):
                self.recover_sardis()
            self.open_coast(t)
            if t == len(self.opening_orders):
                self.offer_peace(6)
            return
        self.rule["honest"] = True
        self.blocked.clear()
        self.tally()
        if self.city_at(TYRE):
            self.share_support()
            if self.tyre_since is None:
                self.tyre_since = t
        else:
            self.tyre_since = None
        needed = self.hello["scenario"]["thresholds"]["marginal_victory"]
        if points >= needed:
            self.ready_to_hold = True
            self.consolidate()
            return
        if self.ready_to_hold and self.city_at(MEMPHIS) and self.city_at(TYRE) and self.foreign_city_at(ANCYRA):
            self.consolidate(recover_ancyra=True)
            self.restore_ancyra()
            return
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
        if self.southern_advance_delayed(t):
            self.caria_recovery = True
            self.carian_siege()
        if self.gaza_delayed(t):
            self.rule.update(storm=.52, last=.48, field=.73, setout=.64)
            self.plan["guards"].update({TYRE: 3})
            self.campaign([GAZA], front="coast", belongs=lambda u: (
                self.kind(u)["domain"] == LAND and 23 <= self.at(u)[0] <= 32
                and 36 <= self.at(u)[1] <= 49
            ))
            if self.city_at(GAZA):
                self.secure_delta(GAZA)
        if self.caria_recovery and self.city_at(TYRE) and self.city_at(HALICARNASSUS):
            self.relieve_tyre()
        if self.city_at(TYRE) and t >= 88 and self.city_at(SARDIS) and self.foreign_city_at(ANCYRA):
            self.rule.update(storm=.52, last=.48, field=.73, setout=.66)
            self.campaign([ANCYRA], front="persia", belongs=lambda u: (
                self.kind(u)["domain"] == LAND and 13 <= self.at(u)[0] <= 23
                and 13 <= self.at(u)[1] <= 25
            ))
            if self.city_at(ANCYRA):
                self.secure_delta(ANCYRA)
        if self.city_at(GAZA) or self.city_at(PELUSIUM):
            self.delta_campaign()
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

    def flank_sardis(self):
        """When the main beach is guarded, put the original envoy ashore to its south."""
        water = (10, 16)
        people = self.here(water, LAND)
        envoy = next((u for u in people if u["type"] == ENVOY and u["moves_left"]), None)
        escort = next((u for u in people if u["type"] != ENVOY and u["moves_left"] >= 2 * self.parts), None)
        if not envoy or not escort:
            return
        for beach in ((10, 18), (11, 15), (10, 14)):
            if self.foes_at(beach):
                continue
            if self.act("move", unit=escort["index"], to=list(beach)).get("ok"):
                guard = self.live(escort)
                if guard:
                    self.fortify(guard)
                if self.act("move", unit=envoy["index"], to=list(beach)).get("ok"):
                    self.sardis_envoy = envoy["id"]
                break

    def recover_sardis(self):
        if self.city_at(SARDIS) or not self.foreign_city_at(SARDIS):
            return
        envoys = [u for u in self.units if u["type"] == ENVOY and self.at(u)[0] >= 10
                  and self.apart(self.at(u), SARDIS) <= 5 and self.terrain(self.at(u)) != OCEAN]
        envoy = min(envoys, key=lambda u: (u["id"] != self.sardis_envoy,
                                           self.apart(self.at(u), SARDIS)), default=None)
        if not envoy:
            return
        self.sardis_envoy = envoy["id"]
        if self.revolt(SARDIS, envoy, 0):
            self.secure_delta(SARDIS)
            return
        start = self.at(envoy)
        paths = {
            (10, 18): ((12, 18), (13, 17)),
            EPHESUS: ((12, 18), (13, 17)),
            (12, 18): ((13, 17),),
            (11, 15): ((13, 15),),
            (10, 14): ((11, 15), (13, 15)),
        }
        for p in paths.get(start, ((13, 17),)):
            self.advance_to(envoy, p)
            envoy = self.live(envoy)
            if not envoy or self.at(envoy) != p or not envoy["moves_left"]:
                return
        if self.revolt(SARDIS, envoy, 0):
            self.secure_delta(SARDIS)

    def consolidate(self, recover_ancyra=False):
        """Once the objectives suffice, bring the columns behind walls and keep them there."""
        self.rule["honest"] = True
        self.rule["tribute"] = 60
        self.quiet()
        self.counterfire()
        ceasefire = {r["civ"] for r in self.state["others"] if r["relation"] == "CeaseFire"}
        for front in (TYRE, ANCYRA):
            if not self.city_at(front):
                continue
            for p in self.around(front):
                if any(e["owner"] in ceasefire and e["type"] == GUN for e in self.foes_at(p)):
                    gun = next((u for u in self.group(front, GUN) if u["moves_left"] >= self.parts
                                and (self.odds(u, p) or 0) >= .9), None)
                    if gun:
                        self.attack(gun, p, sure=True)
        war = [r["civ"] for r in self.state["others"] if r["relation"] == "War" and r["civ"] in (3, 5, 6)]
        if war and self.state["turn"] % 3 == 0:
            self.offer_peace(war[0])
            self.look()

        # Send the newly victorious siege groups all the way inside their objectives.
        posts = (MEMPHIS, ANCYRA, TYRE, GAZA, PELUSIUM, HALICARNASSUS, MILETUS, SARDIS,
                 EPHESUS, ATHENS, THEBES, PELLA)
        held = [p for p in posts if self.city_at(p)]
        for u in self.units[:]:
            p = self.at(u)
            if self.kind(u)["domain"] != LAND or self.terrain(p) == OCEAN or self.city_at(p):
                continue
            if recover_ancyra and p[0] >= 14 and p[1] <= 20:
                continue
            home = min(held, key=lambda dst: self.apart(p, dst))
            if u["id"] in self.nile_column and self.city_at(MEMPHIS):
                home = MEMPHIS
            if max(abs(p[0] - home[0]), abs(p[1] - home[1])) <= 10:
                self.advance_to(u, home)
        for origin, target in ((PELUSIUM, MEMPHIS), (GAZA, MEMPHIS), (HALICARNASSUS, TYRE),
                               (GAZA, TYRE), (SARDIS, ANCYRA), (THEBES, ATHENS)):
            if not self.city_at(origin) or not self.city_at(target):
                continue
            guns = len(self.group(target, GUN))
            guards = len(self.guards_at(target))
            floor = 5 if target in (TYRE, ANCYRA) else 3
            for u in self.group(origin, GUN)[1:1 + max(0, floor - guns)]:
                self.advance_to(u, target)
            for u in self.guards_at(origin)[2:2 + max(0, floor - guards)]:
                self.advance_to(u, target)
        self.relieve_tyre()
        if self.gold() < 150:
            for c in self.cities:
                redundant = next((i["id"] for i in c["improvements"] if i["id"] in (3, 6, 9)
                                  and c["size"] >= 4), None)
                if redundant:
                    self.act("sell", city=c["index"], improvement=redundant)
                    if self.gold() >= 230:
                        break
        for p in sorted(held, key=lambda p: p not in (TYRE, ANCYRA)):
            c = self.city_at(p)
            imps = {i["id"] for i in c["improvements"]}
            pressure = any(self.foes_at(q) for q in self.around(p))
            reserve = 85 if p not in (TYRE, ANCYRA) and self.city_at(TYRE) else 0
            guns, guards = len(self.group(p, GUN)), self.guards_at(p)
            if WALLS not in imps:
                self.prepare(c, WALLS, reserve if pressure or p in (MEMPHIS, TYRE, ANCYRA) else None, True)
            elif p in (TYRE, ANCYRA) and len(guards) < 4:
                self.prepare(c, FOOT, 0)
            elif p in (TYRE, ANCYRA) and guns < 4:
                self.prepare(c, GUN, 0)
            elif p in (TYRE, ANCYRA) and COURT not in imps and len(guards) >= 2 and not pressure:
                self.prepare(c, COURT, 20, True)
            elif len(guards) < 3:
                self.prepare(c, FOOT, reserve if pressure or p in (MEMPHIS, TYRE, ANCYRA) else 85)
            elif guns < 3:
                self.prepare(c, GUN, reserve if pressure else 85)
            elif p in (MEMPHIS, ANCYRA, TYRE) and COURT not in imps:
                self.prepare(c, COURT, 45, True)
            elif BARRACKS not in imps:
                self.prepare(c, BARRACKS, 85, True)
            elif guns < 5:
                self.prepare(c, GUN, 100 if pressure else None)
            else:
                self.prepare(c, FOOT)
            for u in guards:
                self.fortify(u)
        self.messages.clear()

    def restore_ancyra(self):
        """Recover the one-point frontier town after a Persian counterattack."""
        approach = (21, 17)
        envoys = [u for u in self.units if u["type"] == ENVOY and self.apart(self.at(u), ANCYRA) <= 8]
        if envoys:
            envoy = min(envoys, key=lambda u: self.apart(self.at(u), approach))
            self.advance_to(envoy, approach)
            if self.revolt(ANCYRA, self.live(envoy), 0):
                self.secure_delta(ANCYRA)
                return
        elif self.city_at(SARDIS):
            self.prepare(self.city_at(SARDIS), ENVOY, 20)
        self.campaign([ANCYRA], front="persia", belongs=lambda u: (
            self.kind(u)["domain"] == LAND and 13 <= self.at(u)[0] <= 23
            and 13 <= self.at(u)[1] <= 25
        ))
        if self.city_at(ANCYRA):
            self.secure_delta(ANCYRA)

    def relieve_tyre(self):
        if not self.city_at(HALICARNASSUS) or not self.city_at(TYRE):
            return
        ships = self.ships()
        if not ships:
            return
        ship = next((s for s in ships if s["id"] == self.tyre_shuttle), None)
        guns = len(self.group(TYRE, GUN))
        guards = len(self.guards_at(TYRE))
        if not ship and (guns < 5 or guards < 5):
            ship = min(ships, key=lambda s: (self.apart(self.at(s), HALICARNASSUS), s["id"]))
            self.tyre_shuttle = ship["id"]
        if not ship:
            return
        p = self.at(ship)
        if p == TYRE:
            for u in self.cargo(ship):
                if u["orders"] == 3:
                    self.act("wake", unit=u["index"])
            if guns >= 5 and guards >= 5:
                return
        if self.terrain(p) == OCEAN and self.cargo(ship):
            self.navigate(ship, TYRE, SEA_ROUTES[(27, 35)] + [(27, 37), TYRE])
            return
        if p != HALICARNASSUS:
            self.navigate(ship, HALICARNASSUS)
            ship = self.live(ship)
        if ship and self.at(ship) == HALICARNASSUS:
            spare_guns = self.group(HALICARNASSUS, GUN)[2:]
            spare_guards = self.guards_at(HALICARNASSUS)[3:]
            passengers = (spare_guards + spare_guns) if guards <= guns else (spare_guns + spare_guards)
            if passengers and ship["moves_left"]:
                self.embark(ship, passengers[:2])
                self.navigate(ship, TYRE, SEA_ROUTES[(27, 35)] + [(27, 37), TYRE])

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
        if self.city_at(GAZA):
            arriving = [u for u in self.units if self.forward.get(u["id"]) == GAZA and self.at(u) != GAZA]
            free = len(self.group(GAZA, GUN)) + len(arriving)
            for u in self.group(TYRE, GUN)[2:2 + max(0, 4 - free)]:
                self.forward[u["id"]] = GAZA
                arriving.append(u)
            for u in arriving:
                self.advance_to(u, GAZA)
        if self.city_at(PELUSIUM):
            for u in self.units[:]:
                x, y = self.at(u)
                if 18 <= x <= 25 and 47 < y <= 51 and self.kind(u)["domain"] == LAND:
                    self.advance_to(u, PELUSIUM)

    def share_support(self):
        """Relieve crowded workshops by rehoming troops in the ports they now defend."""
        cities = {c["index"]: c for c in self.cities}
        places = {self.at(c): c for c in self.cities}
        counts = {}
        for u in self.units:
            if self.kind(u)["role"] < 6:
                counts[u["home_city"]] = counts.get(u["home_city"], 0) + 1
        moved = False
        for u in self.units[:]:
            home, port = cities.get(u["home_city"]), places.get(self.at(u))
            if not (home and port and home != port and self.kind(u)["role"] < 6):
                continue
            src, dst = home["index"], port["index"]
            if counts[src] <= 3 or home["shields"] > 4 or (
                counts.get(dst, 0) >= 3 and port["shields"] - home["shields"] <= 3
            ):
                continue
            if self.act("home_city", unit=u["index"]).get("ok"):
                counts[src] -= 1
                counts[dst] = counts.get(dst, 0) + 1
                moved = True
        if moved:
            self.look()

    def secure_delta(self, target):
        self.quiet()
        city = self.city_at(target)
        if city:
            improvements = {i["id"] for i in city["improvements"]}
            if WALLS not in improvements:
                self.prepare(city, WALLS, 0, True)
            elif len(self.guards_at(target)) < 3:
                self.prepare(city, FOOT, 0)

    def southern_advance_delayed(self, turn):
        return turn >= 45 and self.city_at(MILETUS) and self.foreign_city_at(HALICARNASSUS)

    def carian_siege(self):
        target = self.foreign_city_at(HALICARNASSUS)
        camp = (12, 26)
        party = [u for u in self.units if u["id"] in self.carian_column]
        for port in (MILETUS, EPHESUS, SARDIS):
            if not self.city_at(port):
                continue
            guards = [u for u in self.guards_at(port) if u["id"] not in self.carian_column]
            guns = [u for u in self.group(port, GUN) if u["id"] not in self.carian_column and self.healthy(u)]
            need = max(0, 3 - sum(u["type"] not in (GUN, ENVOY) for u in party))
            party += guards[2:2 + need]
            need = max(0, 7 - sum(u["type"] == GUN for u in party))
            party += guns[1:1 + need]
        envoys = [u for u in self.units if u["type"] == ENVOY and self.kind(u)["domain"] == LAND
                  and self.terrain(self.at(u)) != OCEAN and self.apart(self.at(u), MILETUS) <= 5]
        if not any(u["type"] == ENVOY for u in party):
            party += envoys[:1]
        if sum(u["type"] == GUN for u in party) < 3 or not any(u["type"] == FOOT for u in party):
            return
        self.carian_column = {u["id"] for u in party}
        route = ((13, 25), camp)
        for p in route:
            here = [u for u in map(self.live, party) if u and self.apart(self.at(u), p) == 1
                    and self.at(u) != camp and u["moves_left"]]
            for u in here:
                if u["type"] == GUN and self.foes_at(p) and (self.odds(u, p) or 0) >= .64:
                    self.attack(u, p, sure=True)
            for u in sorted(here, key=lambda u: (u["type"] != ENVOY, u["type"] == GUN)):
                self.advance_to(u, p)
        for u in party:
            u = self.live(u)
            if u and self.at(u) not in route:
                self.advance_to(u, MILETUS)
        for u in map(self.live, party):
            if u and self.at(u) == camp and u["type"] == ENVOY and u["moves_left"]:
                if not self.revolt(HALICARNASSUS, u, 35) and target["walled"]:
                    self.act("mission", unit=u["index"], city=target["index"], mission=INDUSTRIAL_SABOTAGE, sure=True)
                    self.look()
                break
        self.storm_from(HALICARNASSUS, camp, camp, party, 2)
        if self.city_at(HALICARNASSUS):
            self.secure_delta(HALICARNASSUS)
            for u in party:
                self.advance_to(u, HALICARNASSUS)

    def gaza_delayed(self, turn):
        return (self.tyre_since is not None and turn - self.tyre_since >= 12
                and not self.city_at(GAZA) and self.foreign_city_at(GAZA))

    def delta_campaign(self):
        """Raise an Egyptian expedition without stripping Gaza's garrison."""
        if self.city_at(PELUSIUM):
            self.memphis_siege()
            return
        target = PELUSIUM
        camp = fire = (18, 50)
        self.egypt_post = {u["id"]: self.egypt_post[u["id"]] for u in self.units
                           if u["id"] in self.egypt_post and self.egypt_post[u["id"]] == target}
        party = [u for u in self.units if self.egypt_post.get(u["id"]) == target
                 and not self.city_at(self.at(u))]
        guns = [u for u in self.group(GAZA, GUN) if self.healthy(u)]
        guards = self.guards_at(GAZA)
        have = sum(u["type"] == GUN for u in party)
        party += guns[1:1 + max(0, 7 - have)]
        have = sum(u["type"] != GUN for u in party)
        party += guards[2:2 + max(0, 4 - have)]
        guns = [u for u in party if u["type"] == GUN]
        guards = [u for u in party if u["type"] != GUN]
        if self.state["turn"] % 5 == 0:
            self.note(f"Egypt {target}: {[(u['type'], self.at(u), u['moves_left']) for u in party]}")
        if len(guns) < 3 or not guards:
            return
        for u in party:
            self.egypt_post[u["id"]] = target
        route = ((25, 49), (22, 50), (21, 49), (19, 49), (18, 50))
        for u in guards + guns:
            u = self.live(u)
            if not u or self.at(u) in (camp, fire):
                continue
            start = self.at(u)
            if start in route:
                steps = route[route.index(start) + 1:]
            else:
                steps = route
            for step in steps:
                self.advance_to(u, step)
                u = self.live(u)
                if not u or self.at(u) != step or not u["moves_left"]:
                    break
        self.storm_from(target, camp, fire, party, 3)
        if self.city_at(target):
            self.secure_delta(target)
            for u in guards + guns:
                self.advance_to(u, target)
        else:
            for u in guards:
                u = self.live(u)
                if u and self.at(u) in (camp, fire):
                    self.fortify(u)

    def memphis_siege(self):
        if self.city_at(MEMPHIS):
            return
        route = (PELUSIUM, (16, 52), (15, 53), (14, 54), (13, 55))
        camp, fire = route[-1], (14, 56)
        army = [u for u in self.units if u["id"] in self.nile_column]
        n_guns = sum(u["type"] == GUN for u in army)
        n_guards = sum(u["type"] == FOOT for u in army)
        guns = [u for u in self.group(PELUSIUM, GUN) if u["id"] not in self.nile_column and self.healthy(u)]
        guards = [u for u in self.guards_at(PELUSIUM) if u["id"] not in self.nile_column]
        if not army and (len(guns) < 4 or len(guards) < 3):
            return
        army += guards[1:1 + max(0, 3 - n_guards)]
        army += guns[1:1 + max(0, 8 - n_guns)]
        envoy = next((u for u in self.group(PELUSIUM, ENVOY) if u not in army), None)
        if envoy:
            army.append(envoy)
        self.nile_column = {u["id"] for u in army}
        for u in army:
            at = self.at(u)
            if u["type"] == GUN and u["moves_left"] >= self.parts:
                threats = [p for p in self.around(at) if p != MEMPHIS and self.terrain(p) != OCEAN
                           and not self.foreign_city_at(p)
                           and any(self.kind(e)["attack"] for e in self.foes_at(p))]
                for p in threats:
                    if (self.odds(u, p) or 0) >= .76:
                        self.attack(u, p, sure=True)
                        break
        for start, step in zip(route, route[1:]):
            column = [self.live(u) for u in army]
            here = [u for u in column if u and self.at(u) == start and u["moves_left"]]
            if not here:
                continue
            at_step = [u for u in column if u and self.at(u) == step]
            ready = here + at_step
            if (not at_step and sum(u["type"] == GUN for u in ready) < 3
                    or not any(u["type"] not in (GUN, ENVOY) for u in ready)):
                continue
            if self.foes_at(step):
                for u in here:
                    if u["type"] == GUN and (self.odds(u, step) or 0) >= .68:
                        self.attack(u, step, sure=True)
            for u in sorted(here, key=lambda u: (u["type"] != ENVOY, u["type"] == GUN)):
                self.advance_to(u, step)
        army = [u for u in map(self.live, army) if u]
        if self.state["turn"] % 5 == 0:
            self.note(f"Nile column: {[(u['type'], self.at(u)) for u in army]}")
        if self.caria_recovery:
            self.open_memphis_fire(camp, fire, army)
        for u in army:
            if u["type"] == ENVOY and self.at(u) == camp and any(self.at(g) == camp for g in army if g["type"] == FOOT):
                self.advance_to(u, fire)
        self.storm_from(MEMPHIS, camp, fire, army, 3)
        if self.city_at(MEMPHIS):
            self.secure_delta(MEMPHIS)
            for u in army:
                self.advance_to(u, MEMPHIS)
        else:
            for u in army:
                u = self.live(u)
                if u and u["type"] not in (GUN, ENVOY):
                    self.fortify(u)

    def open_memphis_fire(self, camp, fire, army):
        """A diplomat can lead the column through the defenders' zone of control."""
        target = self.foreign_city_at(MEMPHIS)
        ready = [u for u in army if u["type"] == GUN and self.at(u) in (camp, fire)
                 and u["moves_left"] >= 2]
        if not target or len(ready) < 3:
            return
        envoys = [u for u in self.units if u["type"] == ENVOY and self.at(u)[1] >= 51
                  and self.apart(self.at(u), camp) <= 5]
        envoy = min(envoys, key=lambda u: self.apart(self.at(u), fire), default=None)
        if not envoy:
            return
        if self.at(envoy) not in (camp, fire):
            self.advance_to(envoy, camp)
        envoy = self.live(envoy)
        if envoy and self.at(envoy) == camp and envoy["moves_left"]:
            foes = self.foes_at(fire)
            if len(foes) == 1 and self.gold() >= 120:
                self.act("bribe", unit=envoy["index"], to=list(fire), sure=True)
            if not self.foes_at(fire):
                self.advance_to(envoy, fire)
        envoy = self.live(envoy)
        if envoy and self.apart(self.at(envoy), MEMPHIS) == 1:
            if self.revolt(MEMPHIS, envoy, 15):
                self.secure_delta(MEMPHIS)
            elif target["walled"] and envoy["moves_left"]:
                self.act("mission", unit=envoy["index"], city=target["index"], mission=INDUSTRIAL_SABOTAGE, sure=True)
                self.look()

    def healthy(self, u):
        return u["hp"] * 4 >= u["hp_most"] * 3

    def revolt(self, target, envoy, reserve=30):
        city = self.foreign_city_at(target)
        if not (city and envoy and envoy["moves_left"] and self.apart(self.at(envoy), target) == 1):
            return False
        args = {"city": city["index"], "unit": envoy["index"]}
        quote = self.act("price", **args)
        price = quote.get("price")
        if target == GAZA and self.caria_recovery:
            short = re.search(r"Poor.*price: (\d+)", str(quote.get("error", "")))
            if short:
                self.gaza_quote = int(short[1])
            elif price is not None:
                self.gaza_quote = price
        if target == HALICARNASSUS and self.caria_recovery:
            short = re.search(r"Poor.*price: (\d+)", str(quote.get("error", "")))
            if short:
                self.carian_quote = int(short[1])
            elif price is not None:
                self.carian_quote = price
            elif quote.get("error") in ("TooClose", "Democracy"):
                self.carian_incitement = False
        if self.state["turn"] % 5 == 0:
            self.note(f"{city['name']} quote {price or quote.get('error')}, treasury {self.gold()}")
        if price is None or price > self.gold() - reserve:
            return False
        if self.act("incite", **args).get("ok"):
            self.look()
            self.note(f"Paid {price} for {self.city_at(target)['name']}")
            return True
        return False

    def fund_revolts(self, turn):
        if not self.city_at(SARDIS):
            self.recover_sardis()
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
                if not self.city_at(SARDIS) and envoy["id"] == self.sardis_envoy:
                    continue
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
        order = (PELUSIUM, TYRE, GAZA, EPHESUS, SARDIS, MILETUS, HALICARNASSUS)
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
            if not self.city_at(SARDIS) and self.city_at(EPHESUS) and self.foreign_city_at(SARDIS):
                reserve = 480
            funding_gaza = self.city_at(TYRE) and not self.city_at(GAZA)
            if funding_gaza and (p != TYRE or not threatened):
                reserve = 540
                if self.caria_recovery:
                    reserve = min(1100, max(540, self.gaza_quote + 25))
            if self.caria_recovery and self.carian_incitement and not self.city_at(HALICARNASSUS):
                reserve = max(reserve, min(850, max(350, self.carian_quote + 25)))
            need = 3 if p in (TYRE, GAZA, MEMPHIS) else 2
            if p == THEBES:
                need = 4
            if p == ATHENS:
                need = 4
            if p == TYRE and threatened and WALLS not in imps:
                self.prepare(c, WALLS, 5, True)
            elif p == TYRE and self.caria_recovery and funding_gaza and guards >= 2 and WALLS in imps and not self.group(p, ENVOY) and not any(
                trip[0] == (24, 46) for trip in self.convoys.values()
            ):
                self.prepare(c, ENVOY, 20)
            elif p == TYRE and self.city_at(GAZA) and guards < 3 and threatened:
                self.prepare(c, FOOT, 0)
            elif p == TYRE and self.gaza_delayed(turn) and WALLS in imps and BARRACKS in imps:
                if guards < 4:
                    self.prepare(c, FOOT, 30)
                elif guns < 6:
                    self.prepare(c, GUN, 35)
                else:
                    self.prepare(c, ENVOY)
            elif p == MILETUS and self.southern_advance_delayed(turn) and guards >= 2 and BARRACKS in imps:
                if not any(u["type"] == ENVOY and self.apart(self.at(u), MILETUS) <= 5 for u in self.units):
                    self.prepare(c, ENVOY, 60)
                elif guns < 5:
                    self.prepare(c, GUN, 35)
                else:
                    self.prepare(c, FOOT)
            elif p in (GAZA, PELUSIUM, MEMPHIS) and WALLS not in imps and guards:
                self.prepare(c, WALLS, 0, True)
            elif p in (GAZA, PELUSIUM, MEMPHIS) and (
                guards < 2 or p == PELUSIUM and guards < 3 and guns >= 3 and not self.city_at(MEMPHIS)
            ):
                self.prepare(c, FOOT, 25)
            elif p == PELUSIUM and self.caria_recovery and not self.city_at(MEMPHIS) and guns >= 3 and not any(
                u["type"] == ENVOY and self.apart(self.at(u), MEMPHIS) <= 6 for u in self.units
            ):
                self.prepare(c, ENVOY, 20)
            elif p in (GAZA, PELUSIUM, MEMPHIS) and guns < 7 and BARRACKS in imps:
                self.prepare(c, GUN, 0)
            elif p in (GAZA, PELUSIUM, MEMPHIS) and BARRACKS not in imps:
                self.prepare(c, BARRACKS, 35, True)
            elif guards < 1:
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
            elif TEMPLE not in imps and (c["disorder"] or c["specialists"]):
                self.prepare(c, TEMPLE, reserve + 50, True)
            elif p == ANCYRA and COURT not in imps:
                self.prepare(c, COURT, reserve, True)
            elif funding_gaza and p == TYRE and not self.group(p, ENVOY) and not any(
                trip[0] == (24, 46) for trip in self.convoys.values()
            ):
                self.prepare(c, ENVOY, 75)
            elif p == HALICARNASSUS and not self.city_at(TYRE) and guns < 4:
                self.prepare(c, GUN, 35)
            elif p == HALICARNASSUS and self.caria_recovery and not self.city_at(GAZA) and not self.group(p, ENVOY):
                self.prepare(c, ENVOY, 30)
            elif p == EPHESUS and not self.city_at(SARDIS) and not self.group(p, ENVOY):
                self.prepare(c, ENVOY, 280)
            elif p == SARDIS and not self.city_at(ANCYRA) and self.city_at(TYRE) and turn >= 65:
                if guards < 3:
                    self.prepare(c, FOOT, 55)
                else:
                    self.prepare(c, GUN, 75 if guns < 4 else None)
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

    def navigate(self, ship, dest, route=None):
        if not ship or not ship["moves_left"] or self.at(ship) == dest:
            return
        before = self.at(ship)
        if route is None:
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
        diplomatic_ship = None
        if self.caria_recovery and self.carian_incitement and self.city_at(MILETUS) and self.foreign_city_at(HALICARNASSUS):
            if idle and not self.foes_at(CARIA_HARBOR) and not any(m[0] == CARIA_HARBOR for m in self.convoys.values()):
                diplomat = next((u for u in self.units if u["type"] == ENVOY and self.at(u) in (MILETUS, EPHESUS)), None)
                ship = min(idle, key=lambda s: (self.apart(self.at(s), MILETUS), s["id"]))
                if diplomat:
                    self.advance_to(diplomat, MILETUS)
                    diplomat = self.live(diplomat)
                    self.navigate(ship, MILETUS)
                    ship = self.live(ship)
                    if ship:
                        diplomatic_ship = ship["id"]
                        if diplomat and self.at(diplomat) == self.at(ship) == MILETUS:
                            self.lift(ship, CARIA_HARBOR, MILETUS, [diplomat])
        for s in ships:
            if s["id"] == diplomatic_ship:
                continue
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
                    elif water in ((24, 46), CARIA_HARBOR) and not living:
                        del self.convoys[s["id"]]
                    elif water == CARIA_HARBOR and (
                        self.city_at(HALICARNASSUS) or not self.carian_incitement
                    ):
                        self.navigate(s, MILETUS)
                        del self.convoys[s["id"]]
                elif not living and p != origin:
                    del self.convoys[s["id"]]
                else:
                    self.navigate(s, water)
                continue
            if not self.city_at(port):
                continue
            if self.city_at(GAZA) and self.city_at(PELUSIUM) and not self.city_at(MEMPHIS) and s["id"] == min(u["id"] for u in idle):
                if self.at(s) == GAZA:
                    guns = self.group(GAZA, GUN)
                    if len(guns) >= 3:
                        self.lift(s, PELUSIUM, GAZA, guns[2:4])
                else:
                    self.navigate(s, GAZA)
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
            elif already == 2 and port == HALICARNASSUS and self.caria_recovery:
                envoys = self.group(port, ENVOY)
                if envoys:
                    self.lift(s, dest, port, envoys[:1] + guns[1:2])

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
            (ANCYRA, (SARDIS,)), (GAZA, (TYRE,)),
        ):
            if self.city_at(target) or not any(self.city_at(p) for p in sources):
                continue
            if target == ANCYRA and not self.city_at(HALICARNASSUS):
                continue
            if target == HALICARNASSUS and self.southern_advance_delayed(turn):
                continue
            if target == ANCYRA and self.city_at(TYRE) and turn >= 88:
                continue
            if target == GAZA and not self.city_at(TYRE):
                continue
            if target == GAZA and self.gaza_delayed(turn):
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
            threshold = 2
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
        guns = [u for u in live if u["type"] == GUN and (
            self.healthy(u) or target == MEMPHIS and self.caria_recovery and u["hp"] >= 5
        )]
        guards = [u for u in live if u["type"] != GUN and self.kind(u)["attack"]]
        if target == MEMPHIS and not guards and len(guns) >= 4:
            # A reserve gun can occupy cleared walls when the infantry is delayed.
            occupier = min(guns, key=lambda u: (self.at(u) != fire, u["veteran"], u["hp"]))
            guns.remove(occupier)
            guards.append(occupier)
        if not guards:
            return
        if camp != fire and not self.foes_at(target) and not self.here(fire, LAND):
            # The city may be mapped but its garrison out of sight from the camp.
            if len(guns) < threshold:
                return
            scout = max(guards, key=lambda u: (self.kind(u)["defense"], u["moves_left"]))
            self.advance_to(scout, fire)
            scout = self.live(scout)
            if not scout or self.at(scout) != fire:
                return
            self.look()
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

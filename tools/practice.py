"""Private, replayable hand practice. No installation files or binary saves in git."""
import argparse
import hashlib
import json
import re
import sys

from walkthrough import ROOT, engine_dir, record_dir, valid_name

BASE = ROOT / "campaigns"


def digest(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


def replay(game, turn=None):
    from hand import Prompt

    class Review(Prompt):
        research_choices = ()
        research_plan = ()
        check_turns = False
        food_rows = None

        def pick_answer(self, kind, options):
            print(f"Enter {kind}-pick ID from the offered choices.", flush=True)
            while line := sys.stdin.readline():
                match = re.fullmatch(rf"{kind}-pick (\d+)", line.strip())
                if match and int(match[1]) in options:
                    return int(match[1])
                print(f"Choose a listed ID with {kind}-pick ID.", flush=True)
            raise SystemExit(f"No answer to {kind} question. Practice branch discarded.")

        def on_question(self, q):
            if self.playback:
                return next(self.answers)
            if self.check_turns and q.get("ask") == "government":
                options = {option["id"]: option["text"] for option in q["options"]}
                print("Government choices " + ", ".join(f"{i} {name}" for i, name in options.items()), flush=True)
                self.replies.insert(0, {"answer": self.pick_answer("government", options)})
            if q.get("ask") == "research":
                options = {option["id"]: option["text"] for option in q["options"]}
                offered = ", ".join(f"{number} {name}" for number, name in options.items())
                self.out.append("Research choices " + offered)
                choices = (*self.research_choices, *self.research_plan)
                self.research_choices = ()
                choice = next((number for number in choices if number in options), None)
                if choice is None and self.check_turns:
                    print("Research choices " + offered, flush=True)
                    choice = self.pick_answer("research", options)
                if choice is not None:
                    self.replies.insert(0, {"answer": choice})
                elif choices:
                    self.out.append("No requested advance is available.")
            return super().on_question(q)

        def on_refused(self, q, why):
            if self.playback:
                raise ValueError(why)
            if self.check_turns and q.get("ask") in ("research", "government"):
                options = {option["id"]: option["text"] for option in q["options"]}
                print(f"Refused {why}. Choices " + ", ".join(f"{i} {name}" for i, name in options.items()), flush=True)
                answer = {"answer": self.pick_answer(q["ask"], options)}
                self.out.append(f"Explicit replacement answer {answer}")
                return answer
            return super().on_refused(q, why)

    orders = game["orders"]
    Review.answers = iter(o for o in orders if "action" not in o)
    Review.playback = True
    p = Review(game["scenario"], game["civ"], game["seed"], policy=game["policy"],
               corrections=game["corrections"], difficulty=game["difficulty"],
               barbarians=game["barbarian_level"])
    for key in ("commit", "corrections", "difficulty", "barbarian_level"):
        if p.recorded().get(key) != game[key]:
            raise ValueError(f"{key} mismatch, expected {game[key]}")
    for order in orders:
        if p.over or (turn is not None and p.state["turn"] >= turn):
            break
        if "action" not in order:
            continue
        action = dict(order)
        name = action.pop("action")
        if name in ("save", "load", "quit"):
            raise ValueError(name)
        r = p.act(name, **action)
        if r.get("ok") is False:
            raise ValueError(r)
    p.playback = False
    if turn is not None and (p.over or p.state["turn"] != turn):
        raise ValueError("requested turn unavailable")
    expected = orders if turn is None else orders[:len(p.orders)]
    if p.orders != expected:
        raise ValueError("order or answer mismatch")
    if not p.over:
        p.look()
    p.out.clear()
    p.messages.clear()
    return p


def position(p):
    return digest(p.over or p.state)


def civic_snapshot(p):
    info = dict(p.state["civ"])
    info["city_science"] = sum(city["science"] for city in p.state["cities"])
    info["research_name"] = next((tech["name"] for tech in p.hello["advances"]
                                 if tech["id"] == info["researching"]), None)
    return json.dumps(info, ensure_ascii=False)


def turn_check(p):
    p.look()
    state = p.state
    blocks, cautions = [], []
    for city in state["cities"]:
        label = f"{city['name']} ({city['index']})"
        if city["disorder"]:
            blocks.append(f"{label} disorder, {city['happy']} happy and {city['unhappy']} unhappy")
        food_box = city['food_box']
        if food_box is not None and food_box >= 32768:
            food_box -= 65536
        surplus = city['food'] or 0
        if food_box is not None and (food_box < 0 or food_box + 2 * min(surplus, 0) < 0):
            watch = f"{label} starvation watch, food {food_box} ({surplus:+d} per turn)"
            if food_box >= 0 and food_box + surplus <= 0:
                blocks.append(watch + ". No food reserve at the current surplus.")
            else:
                cautions.append(watch)
        if p.food_rows and food_box is not None and food_box >= 0:
            capacity = (city['size'] + 1) * p.food_rows
            if food_box + 2 * max(surplus, 0) >= capacity:
                watch = (f"{label} growth watch, food {food_box}/{capacity} ({surplus:+d}), "
                         f"mood {city['happy']} happy and {city['unhappy']} unhappy")
                if food_box >= capacity and city['happy'] == city['unhappy']:
                    blocks.append(watch + ". Review the next citizen's mood before growing.")
                else:
                    cautions.append(watch)
        build = city['building'] or {}
        for key, group in (("unit_type", "units"), ("improvement", "improvements")):
            if key in build and build[key] not in city['can_build'][group]:
                cautions.append(f"{label} has {build['name']} queued outside its current production choices")
        if city["shields"] is None or city["shields"] > 0:
            continue
        if city["shields"] < 0:
            homes = ", ".join(f"{u['index']} {u['name']}" for u in state["units"]
                              if u["home_city"] == city["index"])
            blocks.append(f"{label} {city['shields']} net shields with {city['support']} paid support. Homed: {homes}")
        elif city["support"]:
            cautions.append(f"{label} has no spare shields after {city['support']} paid support")
    civ = state["civ"]
    research = next((a['name'] for a in p.hello['advances'] if a['id'] == civ['researching']), 'none')
    beakers = sum(city['science'] or 0 for city in state['cities'])
    line = (f"T{state['turn']} · government {civ['government']} · research {research} "
            f"{civ['research_progress']}/{civ['research_cost']}, {beakers} beakers per turn")
    if all(city['tax'] is not None and city['upkeep'] is not None for city in state['cities']):
        balance = sum(city['tax'] - city['upkeep'] for city in state['cities'])
        if balance < 0:
            cautions.append(f"Treasury {civ['gold']} gold, city budget {balance:+d} per turn")
    return blocks, "\n".join([line, *blocks, *cautions])


def coast(p, points):
    offsets = ((0, 0), (0, -2), (1, -1), (2, 0), (1, 1),
               (0, 2), (-1, 1), (-2, 0), (-1, -1))
    lines = []
    for x, y in points:
        neighbors = []
        for dx, dy in offsets:
            nx = x + dx if p.flat else (x + dx) % p.width
            neighbors.append(p.squares.get((nx, y + dy)))
        land = [f"{tile[0]},{tile[1]}" for tile in neighbors if tile and tile[2] != 10]
        if land:
            status = "known land at " + " ".join(land)
        elif all(neighbors):
            status = "open water"
        else:
            status = "no known land; unseen squares nearby"
        lines.append(f"{x},{y}: {status}")
    return "\n".join(lines)


def load(folder, name):
    return json.loads((folder / (valid_name(name) + ".json")).read_text())


def tree(folder, parent=None, indent=""):
    for file in sorted(folder.glob("*.json")):
        data = load(folder, file.stem)
        if data["parent"] == parent:
            print(indent + file.stem, data["summary"], "-", data["question"])
            tree(folder, file.stem, indent + "  ")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("campaign", type=valid_name)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("init")
    sub.add_parser("tree")
    for action in ("root", "fork", "checkpoint", "show", "review", "research"):
        cmd = sub.add_parser(action)
        cmd.add_argument("name", type=valid_name)
        if action == "root":
            cmd.add_argument("record", type=valid_name)
            cmd.add_argument("turn", type=int)
        if action == "fork":
            cmd.add_argument("parent", type=valid_name)
        if action == "checkpoint":
            cmd.add_argument("from_node", type=valid_name)
            cmd.add_argument("turn", type=int)
        if action in ("root", "fork", "checkpoint"):
            cmd.add_argument("question")
        if action == "fork":
            cmd.add_argument("--check-turns", action="store_true", help="review disorder and support before ending turns")
            cmd.add_argument("--food-rows", type=int, help="human food-box rows from the scenario's rules, for growth warnings")
    args = parser.parse_args()
    if args.action == "fork" and args.food_rows is not None and args.food_rows <= 0:
        parser.error("--food-rows must be positive")
    folder = BASE / args.campaign
    if args.action == "init":
        folder.mkdir()
        (folder / "diary.md").write_text((BASE / "TEMPLATE.md").read_text())
        return
    if not (folder / "diary.md").is_file():
        parser.error("run init first")
    if args.action == "tree":
        return tree(folder)
    sys.path.insert(0, str(engine_dir() / "tools/player"))
    path = folder / (args.name + ".json")
    if args.action in ("root", "fork", "checkpoint") and path.exists():
        parser.error("choose a new node name")
    log = []
    parent = getattr(args, "parent", None)
    if args.action == "root":
        source = args.record
        game = json.loads((record_dir(source) / "orders.json").read_text())
        p = replay(game, args.turn)
        if p.over:
            parser.error("choose an earlier turn")
    elif args.action == "checkpoint":
        node = load(folder, args.from_node)
        source = node["source"]
        p = replay(node["game"], args.turn)
        parent = args.from_node
        while parent and len(node["game"]["orders"]) > len(p.orders):
            parent = node["parent"]
            if parent:
                node = load(folder, parent)
    else:
        node = load(folder, args.parent if args.action == "fork" else args.name)
        source = node["source"]
        p = replay(node["game"])
        if position(p) != node["visible_sha256"]:
            parser.error("visible state changed. Check installation, events and engine")
        if args.action == "research":
            print(p.over or civic_snapshot(p))
            p.close()
            return
        if args.action == "review":
            print(f"# Practice review · {args.campaign} / {args.name}\n")
            print(node["question"], "\n")
            print("Source", source, "· Parent", node["parent"] or "opening")
            if "checkpoint" in node:
                print("Replay prefix", node["checkpoint"]["node"], "· Turn", node["checkpoint"]["turn"])
            print("Engine", node["game"]["commit"], "· Seed", node["game"]["seed"])
            print("Visible state", node["visible_sha256"])
            print(f"\n`python3 tools/practice.py {args.campaign} show {args.name}`")
            print("\n```text")
            for command, result in node["commands"]:
                print(command, result, sep="\n")
            print(p.over or (p.head() + "\n" + p.run("c\nu\nf")))
            print("```\n")
            print("Reply with the node, first preventable mistake, alternate hand orders, "
                  "expected outcome by a named turn, cost and stop condition.")
            return
        print(node["question"])
        if p.over:
            print(p.over)
            if args.action == "show":
                return
            parser.error("fork an earlier node")
        print(p.head(), p.run("c\nu\nf"), sep="\n")
        if args.action == "show":
            return
        p.check_turns = args.check_turns
        p.food_rows = args.food_rows
        print("Practice only. ? for hand commands, research for live research. :keep records this child, :cancel discards it.")
        if p.check_turns:
            print("Turn checks enabled. Use turn-check, research-plan ID ..., and end-reviewed REASON if a risk is accepted.", flush=True)
        for line in sys.stdin:
            line = line.strip()
            if line == ":cancel":
                return
            if line == ":keep":
                if p.replies:
                    print("Cannot keep while replies are queued. Use reply clear.", flush=True)
                    continue
                if p.research_choices:
                    print("Cannot keep with unused research priorities. Use research-next clear.", flush=True)
                    continue
                break
            if not line or line.split()[0] in ("py", "w", "d", "load", "save", "quit", "raw"):
                print("Use individual hand orders or :keep")
                continue
            if p.over and line not in ("reply clear", "research-next clear"):
                print("Use individual hand orders or :keep")
                continue
            mission = re.fullmatch(r"mission (\d+) (\d+) (\d+) (yes|no)", line)
            improvement = re.fullmatch(r"improve (\d+) (\d+)", line)
            research = re.fullmatch(r"research-next(?: (\d+(?: \d+)*|clear))", line)
            plan = re.fullmatch(r"research-plan (\d+(?: \d+)*|clear)", line)
            worker = re.fullmatch(r"work (\d+) (\d+)", line)
            shore = re.fullmatch(r"coast (\d+,\d+(?: \d+,\d+)*)", line)
            if line == "research":
                result = civic_snapshot(p)
            elif line == "turn-check":
                _, result = turn_check(p)
            elif p.check_turns and (line == "e" or line.startswith("end-reviewed ")):
                blocks, status = turn_check(p)
                if blocks and line == "e":
                    result = status + "\nTurn held. Resolve the city issues or use end-reviewed REASON."
                else:
                    result = status + "\n" + p.run("e")
            elif p.check_turns and line.split()[0] in ("e", "end-reviewed", "end_turn"):
                result = "Use e to check the turn or end-reviewed REASON to accept a reported risk."
            elif line == "reply clear":
                p.replies.clear()
                result = "Queued replies cleared"
            elif shore:
                result = coast(p, (tuple(map(int, point.split(","))) for point in shore[1].split()))
            elif research:
                options = research[1]
                p.research_choices = () if options == "clear" else tuple(map(int, options.split()))
                result = f"Research priorities {list(p.research_choices)}"
            elif plan:
                p.research_plan = () if plan[1] == "clear" else tuple(map(int, plan[1].split()))
                result = f"Standing research priorities {list(p.research_plan)}"
            elif mission:
                unit, city, number, sure = mission.groups()
                result = p.run("raw " + json.dumps(dict(action="mission", unit=int(unit),
                               city=int(city), mission=int(number), sure=sure == "yes")))
            elif improvement:
                city, item = map(int, improvement.groups())
                available = next((c["can_build"]["improvements"] for c in p.state["cities"]
                                  if c["index"] == city), ())
                result = (p.result(p.act("build", city=city, improvement=item))
                          if item in available else "REFUSED improvement unavailable")
            elif worker:
                city, square = map(int, worker.groups())
                result = (p.result(p.act("work", city=city, square=square))
                          if square <= 20 else "REFUSED invalid city radius tile")
            else:
                result = p.run(line)
            log.append([line, result])
            print(result, flush=True)
        else:
            parser.error("missing :keep, no branch written")
        if not p.over:
            p.look()
    record = p.recorded()
    p.close()
    check = replay(record)
    check.close()
    if position(check) != position(p):
        parser.error("branch did not reproduce")
    data = dict(practice=True, source=source, parent=parent,
                question=args.question, summary=str(p.over) if p.over else p.head(),
                visible_sha256=position(p), commands=log, game=record)
    if args.action == "checkpoint":
        data["checkpoint"] = {"node": args.from_node, "turn": args.turn}
    with path.open("x") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(args.name, data["summary"], position(p)[:12])


if __name__ == "__main__":
    main()
